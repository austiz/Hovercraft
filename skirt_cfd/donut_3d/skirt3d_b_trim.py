#!/usr/bin/env python
"""skirt3d_b.py -- 3-D quasi-static fluid-structure model of the taped bag skirt
(race build: Delta BFB1212GH blower lift).  Implementation B: implicit Newton.

Unknowns
  * every free sheet node: position (x, y, z) and film pressure p_f under it
  * globals g = (p_b, H, theta_x, theta_y): bag pressure, lip-bottom height of the
    deck centre above the floor, pitch (about +x, + = front up) and theta_y (about +y)

Solution: the field (x, y, z, p_f of every node) is solved monolithically by
pseudo-transient-continuation Newton (sparse LU) at fixed globals; the globals are
then updated by Newton on the reduced (Schur-complement) Jacobian dG/dg with the
field held in equilibrium, and the field re-solved (nested, quadratic at the end).
The fully monolithic variant (coupling="mono") 2-cycles: the folded corners and the
wrinkled wall make the deck rows non-linear on a sub-micron scale.

Equations
  * membrane equilibrium: relaxed (tension-field) St.Venant CST film, no bending,
    switch C1-smoothed over a strain band tf_w = 2e-4 (the PLA pad is linear),
    p_b on the bag side, p_f on the floor side (consistent P1 load), gravity,
    C1 penalty contact with the floor (z = 0, frictionless), tension-only tie cords
  * film mass balance: finite volumes on the sheet's own mesh (reference cotangent
    weights), conductance h^3/(12 mu) capped for large gaps, Bernoulli correction
    for the gap change along each edge (full loss when accelerating, recovery
    eta_r when decelerating), p_f = 0 where the sheet is taped to the deck
  * holes: per rim node, CFD-calibrated orifice + curtain law on the local rim gap
    and local p_f (sources in the film balance)
  * fan: p_b = fan(sum Q) - k_port (sum Q)^2
  * deck: rigid, free in heave/pitch/roll; Fz, Mx, My about the CoM balance the
    sheet reactions at the taped outline, the tie cords, p_b on the ceiling and W

Units: SI internally (m, Pa, N, m^3/s); configs and reports use mm, g, L/s, deg.
Frame: deck frame as in the repo (origin deck centre top face, +x right, +y front,
+z up).  World: floor z = 0, x/y as the deck frame when level.

API:   solve(config) -> results (dict)            CLI: python skirt3d_b.py --help
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # donut_3d: 1 thread per process

import argparse
import copy
import json
import math
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import least_squares
from scipy.spatial import Delaunay

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.normpath(os.path.join(HERE, "..", "research"))
RESULTS = os.path.join(HERE, "results")
GRAV = 9.81
Z_LIP_D = -10.84e-3          # lip / rib bottom, deck frame (m)

# --------------------------------------------------------------------------------------
# hole law: fitted to the axisymmetric OpenFOAM hole sweep (tools/cfd/hole_cd.py)
# --------------------------------------------------------------------------------------
HD_KNOTS = np.array([0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 1.0])


def cc_of_hd(hd, cc_knots):
    x = np.log(np.clip(hd, HD_KNOTS[0], HD_KNOTS[-1]))
    return np.interp(x, np.log(HD_KNOTS), cc_knots)


def _cfd_q_model(d, h, dp, lgap, Co, cc_knots, rho, mu):
    a = d / 2
    Ah = math.pi * a * a
    Cc = cc_of_hd(h / d, cc_knots)
    K = 0.5 * rho * (1 / (Co * Ah) ** 2 + 1 / (Cc * math.pi * d * h) ** 2)
    Rv = 6 * mu / (math.pi * h ** 3) * np.log((a + lgap) / a)
    return 2 * dp / (Rv + np.sqrt(Rv * Rv + 4 * K * dp))


def fit_hole_law(path=None, save=True, rho=1.204, mu=1.825e-5):
    """Fit C_o and C_c(h/d) so that  turn law + laminar radial run  reproduces the CFD Q.
    The CFD wedge includes the viscous radial run to r = d/2 + lgap at p = 0; the fit
    removes it analytically (6 mu Q ln(r_out/a) / (pi h^3)) because the 3-D film model
    resolves that run itself.  What is left (C_c) lumps the 90-degree turn, the gap
    entrance and radial-spreading inertia."""
    path = path or os.path.join(RESULTS, "hole_cfd_points.json")
    allp = [p for p in json.load(open(path)) if p.get("model", "kOmegaSST") == "kOmegaSST"]
    # h/d < 0.02 (h = 0.25 mm) is excluded: there the CFD Q is ~30 % BELOW the laminar
    # viscous limit alone (gap under-resolved and/or spurious SST eddy viscosity), and in that
    # regime the 3-D film model resolves the viscous run itself.
    pts = [p for p in allp if p["h_mm"] / p["d_mm"] >= 0.02]
    d = np.array([p["d_mm"] for p in pts]) * 1e-3
    h = np.array([p["h_mm"] for p in pts]) * 1e-3
    dp = np.array([p["dp_Pa"] for p in pts])
    lg = np.array([p["lgap_mm"] for p in pts]) * 1e-3
    Q = np.array([p["Q_Ls"] for p in pts]) * 1e-3

    def res(x):
        Co, cc = x[0], x[1:]
        return np.log(_cfd_q_model(d, h, dp, lg, Co, cc, rho, mu)) - np.log(Q)

    x0 = np.r_[0.61, np.full(len(HD_KNOTS), 0.7)]
    lo = np.r_[0.45, np.full(len(HD_KNOTS), 0.2)]
    hi = np.r_[0.80, np.full(len(HD_KNOTS), 1.2)]
    sol = least_squares(res, x0, bounds=(lo, hi))
    sol.x[1] = sol.x[2]   # knot h/d = 0.01 has no data left: hold it at the 0.02 value
    r = res(sol.x)
    rall = [math.log(_cfd_q_model(p["d_mm"] * 1e-3, p["h_mm"] * 1e-3, p["dp_Pa"], p["lgap_mm"] * 1e-3,
                                  sol.x[0], sol.x[1:], rho, mu) / (p["Q_Ls"] * 1e-3)) for p in allp]
    out = dict(Co=float(sol.x[0]), hd_knots=HD_KNOTS.tolist(), Cc_knots=sol.x[1:].tolist(),
               n_points=len(pts), rms_logQ=float(np.sqrt(np.mean(r ** 2))),
               max_abs_logQ=float(np.max(np.abs(r))),
               excluded_h_lt_0p02d_err_pct=[dict(case=p["case"], err_pct=float(100 * (math.exp(e) - 1)))
                                            for p, e in zip(allp, rall) if p["h_mm"] / p["d_mm"] < 0.02],
               worst=[dict(case=pts[i]["case"], err_pct=float(100 * (math.exp(r[i]) - 1)))
                      for i in np.argsort(-np.abs(r))[:5]],
               note="CFD: steady kOmegaSST, axisymmetric wedge, t_sheet 0.15 mm, not converged to "
                    "machine level (3000 it); laminar duplicates excluded from the fit.")
    if save:
        with open(os.path.join(RESULTS, "hole_law_fit.json"), "w") as f:
            json.dump(out, f, indent=1)
    return out


def load_hole_law():
    p = os.path.normpath(os.path.join(HERE, "..", "sheet3d_b", "results", "hole_law_fit.json"))   # donut_3d: the original's fit
    if os.path.exists(p):
        return json.load(open(p))
    p = os.path.join(RESULTS, "hole_law_fit.json")
    if os.path.exists(p):
        return json.load(open(p))
    if os.path.exists(os.path.join(RESULTS, "hole_cfd_points.json")):
        return fit_hole_law()
    # fallback defaults (orifice 0.61, curtain 0.7): unverified
    return dict(Co=0.61, hd_knots=HD_KNOTS.tolist(), Cc_knots=[0.7] * len(HD_KNOTS))


# --------------------------------------------------------------------------------------
# fan
# --------------------------------------------------------------------------------------
def fan_p(Q, V, kind="real", pscale=1.0, qscale=1.0):
    s = V / 12.0
    pmax = 1020.0 * s * s * pscale
    qmax = 28.5e-3 * s * qscale
    x = Q / qmax
    if kind == "linear":
        return pmax * (1 - x)
    xp = max(x, 0.0)
    return pmax * (1 - 0.757 * x - 0.251 * xp ** 3.74)


def fan_current(Q, V, qscale=1.0):
    """UNVERIFIED: I_free = 3.30 (V/12)^2 A (blower_curve.md s.4), with the draw assumed to
    fall linearly to 55 % of that at shut-off (Delta publishes no power-flow curve)."""
    s = V / 12.0
    x = Q / (28.5e-3 * s * qscale)
    return 3.30 * s * s * (0.55 + 0.45 * min(max(x, 0.0), 1.0))


# --------------------------------------------------------------------------------------
# configuration
# --------------------------------------------------------------------------------------
def default_config():
    return dict(
        name="B1",
        holes=[[100.0, 0.0, 24.0], [-100.0, 0.0, 24.0]],    # x, y, d  (mm, material = deck xy)
        ring_sources=[],               # [[r_h, N_h, d_h, Cd]] smeared ring (validation only)
        pad=dict(d=140.0, t=0.48, E=3.5e9, nu=0.35, m_g=9.15),
        ties=[],                       # [[x, y, cord_length]] mm; deck end at (x, y, -10.84)
        tie_k=5000.0,                  # N/m cord stiffness (assumed)
        sheet=dict(X=480.0, Y=470.0, wrap=13.0, t=76e-6, E=180e6, nu=0.45, areal=0.070),
        attach="ridge",                # "ridge" (repo outline) or ["circle", R_a_mm, R_material_mm]
        side_lim=140.0,                # mm, |side coordinate| mapped 1:1 onto the ridge
        W_g=2641.0, com=[3.7, -1.7, 20.1],   # total craft weight (incl. sheet + pad), CoM (mm, deck frame)
        V=12.2, fan="real", fan_pscale=1.0, fan_qscale=1.0,
        port_dp=8.0, port_Q=13e-3,     # port / guard loss: 8 Pa at 13 L/s, ~Q^2
        rho=1.204, mu=1.825e-5,
        hole_law="cfd",                # "cfd" (fit) or {"Co":..,"Cc":..}
        film=dict(inertia=True, alpha=1.2, eta_r=0.1, h_r=5e-6, h_cap=5e-3, h_soft=5e-6),
        contact=dict(k=1e8, delta=2e-5),
        mesh=dict(h=5.0, core=140.0, h_edge=14.0),
        reg=1e-4, reg_pad=1e-2,
        tf_w=2e-4,                     # strain band of the C1-smoothed tension-field switch
        free_pose=["H", "tx", "ty"],   # subset of H, tx, ty left free
        H0=90.0, pb0=None,
        tol=dict(x=0.1, p=0.05, fan=0.01, F=1e-4, M=1e-5),
        maxit=120, verbose=1,
    )


def merge(base, over):
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


# --------------------------------------------------------------------------------------
# geometry helpers
# --------------------------------------------------------------------------------------
def graded_axis(half, core, h, h_edge):
    pts = [0.0]
    x = 0.0
    while True:
        hl = h if x < core else h + (h_edge - h) * min(1.0, (x - core) / max(half - core, 1e-9))
        if x + hl >= half - 0.45 * hl:
            break
        x += hl
        pts.append(x)
    pts.append(half)
    a = np.array(pts)
    return np.concatenate([-a[:0:-1], a])


def local_h(P, core, h, h_edge, half):
    r = np.max(np.abs(P), axis=1)
    return np.where(r < core, h, h + (h_edge - h) * np.clip((r - core) / max(half - core, 1e-9), 0, 1))


class RidgeQuadrant:
    """(+,+) quadrant of the ridge outline (deck edge + 1.6), mm, CCW from +x to +y."""

    def __init__(self):
        js = json.load(open(os.path.join(RESEARCH, "geometry_spec.json")))
        P = np.array(js["deck"]["ridge_outline_polyline"]["points"], float)
        ang = np.arctan2(P[:, 1], P[:, 0])
        q = P[(ang >= -1e-3) & (ang <= math.pi / 2 + 1e-3)]
        q = q[np.argsort(np.arctan2(q[:, 1], q[:, 0]))]
        x0 = np.interp(0.0, P[np.abs(P[:, 1]) < 20][:, 1][np.argsort(P[np.abs(P[:, 1]) < 20][:, 1])],
                       P[np.abs(P[:, 1]) < 20][:, 0][np.argsort(P[np.abs(P[:, 1]) < 20][:, 1])])
        sel = np.abs(P[:, 0]) < 20
        xs, ys = P[sel][:, 0], P[sel][:, 1]
        ys, xs = ys[ys > 0], xs[ys > 0]
        o = np.argsort(xs)
        y0 = np.interp(0.0, xs[o], ys[o])
        q = np.vstack([[x0, 0.0], q[(q[:, 1] > 1e-3) & (q[:, 0] > 1e-3)], [0.0, y0]])
        self.P = q
        self.s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        self.half = (x0, y0)

    def at_s(self, s):
        return np.c_[np.interp(s, self.s, self.P[:, 0]), np.interp(s, self.s, self.P[:, 1])]

    def s_at_y_right(self, y):     # right side, x > 140
        m = self.P[:, 0] > 120
        return np.interp(y, self.P[m, 1], self.s[m])

    def s_at_x_top(self, x):       # top side, y > 140
        m = self.P[:, 1] > 120
        xs, ss = self.P[m, 0][::-1], self.s[m][::-1]
        return np.interp(x, xs, ss)


# --------------------------------------------------------------------------------------
# the model
# --------------------------------------------------------------------------------------
class Model:
    def __init__(self, cfg):
        self.cfg = cfg
        self.rho, self.mu = cfg["rho"], cfg["mu"]
        sh = cfg["sheet"]
        if cfg.get("sheet_poly") is not None:     # donut_3d patch: convex free-sheet polygon (mm, CCW)
            self.kind = "poly"
            self.poly = np.asarray(cfg["sheet_poly"], float)
            self.a = self.poly[:, 0].max() * 1e-3
            self.b = self.poly[:, 1].max() * 1e-3
            A_ = self.poly
            B_ = np.roll(A_, -1, axis=0)
            e_ = B_ - A_
            n_ = np.c_[e_[:, 1], -e_[:, 0]]
            n_ /= np.linalg.norm(n_, axis=1)[:, None]
            self.pe_n = n_
            self.pe_c = (n_ * A_).sum(1)
            js = json.load(open(os.path.join(RESEARCH, "geometry_spec.json")))
            Rp = np.array(js["deck"]["ridge_outline_polyline"]["points"], float)
            self.rA, self.rB = Rp, np.roll(Rp, -1, axis=0)
        elif cfg["attach"] == "ridge":
            self.kind = "rect"
            self.a = (sh["X"] / 2 - sh["wrap"]) * 1e-3
            self.b = (sh["Y"] / 2 - sh["wrap"]) * 1e-3
            self.ridge = RidgeQuadrant()
        else:
            self.kind = "disc"
            self.Ra = cfg["attach"][1] * 1e-3
            self.Rm = cfg["attach"][2] * 1e-3
        hl = cfg["hole_law"]
        if hl == "cfd":
            f = load_hole_law()
            self.Co, self.cc_knots = f["Co"], np.array(f["Cc_knots"])
        else:
            self.Co, self.cc_knots = hl["Co"], np.full(len(HD_KNOTS), hl["Cc"])
        self.build_mesh()
        self.build_props()
        self.build_film()
        self.build_boundary()
        self.build_deck()

    # ---------------- mesh ----------------
    def build_mesh(self):
        c = self.cfg
        m = c["mesh"]
        h, core, he = m["h"], m["core"], m["h_edge"]
        if self.kind == "rect":
            a, b = self.a * 1e3, self.b * 1e3
            xs = graded_axis(a, core, h, he)
            ys = graded_axis(b, core, h, he)
            X, Y = np.meshgrid(xs, ys)
            P = np.c_[X.ravel(), Y.ravel()]
            bnd = (np.abs(np.abs(P[:, 0]) - a) < 1e-9) | (np.abs(np.abs(P[:, 1]) - b) < 1e-9)
            half = max(a, b)
        elif self.kind == "poly":
            a, b = self.a * 1e3, self.b * 1e3
            xs = graded_axis(a, core, h, he)
            ys = graded_axis(b, core, h, he)
            X, Y = np.meshgrid(xs, ys)
            P = np.c_[X.ravel(), Y.ravel()]
            hl0 = local_h(P, core, h, he, max(a, b))
            sd = (P @ self.pe_n.T - self.pe_c[None, :]).max(1)       # signed distance (convex), < 0 inside
            P = P[sd < -0.6 * hl0]
            Pb = self._poly_boundary_points(h)      # boundary at the core size, as the rect mid-sides
            bnd = np.r_[np.zeros(len(P), bool), np.ones(len(Pb), bool)]
            P = np.vstack([P, Pb])
            half = max(a, b)
        else:
            Rm = self.Rm * 1e3
            xs = graded_axis(Rm, core, h, he)
            X, Y = np.meshgrid(xs, xs)
            P = np.c_[X.ravel(), Y.ravel()]
            hl = local_h(P, core, h, he, Rm)
            P = P[np.hypot(P[:, 0], P[:, 1]) < Rm - 0.6 * hl]
            nb = int(math.ceil(2 * math.pi * Rm / he))
            t = np.linspace(0, 2 * math.pi, nb, endpoint=False)
            Pb = np.c_[Rm * np.cos(t), Rm * np.sin(t)]
            bnd = np.r_[np.zeros(len(P), bool), np.ones(nb, bool)]
            P = np.vstack([P, Pb])
            half = Rm
        hl = local_h(P, core, h, he, half)
        rings = []      # (cx, cy, R, spacing, kind, id, clear_inside)
        for k, (hx, hy, hd) in enumerate(c["holes"]):
            rings.append((hx, hy, hd / 2, min(h / 2, math.pi * hd / 16), "rim", k, True))
            rings.append((hx, hy, hd / 2 + 0.6 * h, 0.8 * h, "rim2", k, False))
        if c["pad"]:
            rings.append((0.0, 0.0, c["pad"]["d"] / 2, h, "pad", 0, False))
        for k, rs in enumerate(c["ring_sources"]):
            rings.append((0.0, 0.0, rs[0], 0.7 * h, "src", k, False))
        keep = np.ones(len(P), bool)
        for (cx, cy, R, spc, kind, k, inside) in rings:
            dd = np.hypot(P[:, 0] - cx, P[:, 1] - cy)
            kill = np.abs(dd - R) < 0.55 * hl
            if inside:
                kill |= dd < R
            keep &= ~(kill & ~bnd)
        for (tx, ty, L) in c["ties"]:
            dd = np.hypot(P[:, 0] - tx, P[:, 1] - ty)
            keep &= ~((dd < 0.6 * hl) & ~bnd)
        P, bnd = P[keep], bnd[keep]
        tags = [np.full(len(P), -1)]
        kinds = [np.full(len(P), "", dtype=object)]
        newP = [P]
        newb = [bnd]
        for (cx, cy, R, spc, kind, k, inside) in rings:
            n = max(12, int(math.ceil(2 * math.pi * R / spc)))
            t = np.linspace(0, 2 * math.pi, n, endpoint=False) + (0.5 * 2 * math.pi / n if kind == "rim2" else 0)
            Q = np.c_[cx + R * np.cos(t), cy + R * np.sin(t)]
            if kind != "rim":   # drop ring points that collide with other features
                okk = np.ones(n, bool)
                for (cx2, cy2, R2, s2, kd2, k2, in2) in rings:
                    if (cx2, cy2, R2) == (cx, cy, R):
                        continue
                    d2 = np.hypot(Q[:, 0] - cx2, Q[:, 1] - cy2)
                    okk &= ~(np.abs(d2 - R2) < 0.4 * spc) & ~((d2 < R2) & (kd2 == "rim"))
                Q = Q[okk]
            newP.append(Q)
            newb.append(np.zeros(len(Q), bool))
            tags.append(np.full(len(Q), k))
            kinds.append(np.full(len(Q), kind, dtype=object))
        for k, (tx, ty, L) in enumerate(c["ties"]):
            newP.append(np.array([[tx, ty]]))
            newb.append(np.zeros(1, bool))
            tags.append(np.array([k]))
            kinds.append(np.array(["tie"], dtype=object))
        P = np.vstack(newP)
        bnd = np.concatenate(newb)
        tag = np.concatenate(tags)
        kind = np.concatenate(kinds)
        tri = Delaunay(P).simplices
        cen = P[tri].mean(axis=1)
        ok = np.ones(len(tri), bool)
        for (hx, hy, hd) in c["holes"]:
            ok &= np.hypot(cen[:, 0] - hx, cen[:, 1] - hy) > hd / 2
        tri = tri[ok]
        A2 = ((P[tri[:, 1], 0] - P[tri[:, 0], 0]) * (P[tri[:, 2], 1] - P[tri[:, 0], 1])
              - (P[tri[:, 2], 0] - P[tri[:, 0], 0]) * (P[tri[:, 1], 1] - P[tri[:, 0], 1]))
        tri = tri[np.abs(A2) > 1e-6]
        A2 = A2[np.abs(A2) > 1e-6]
        flip = A2 < 0
        tri[flip] = tri[flip][:, [0, 2, 1]]
        used = np.zeros(len(P), bool)
        used[tri.ravel()] = True
        remap = -np.ones(len(P), int)
        remap[used] = np.arange(used.sum())
        self.Xm = P[used] * 1e-3
        self.bnd = bnd[used]
        self.tag = tag[used]
        self.nkind = kind[used]
        self.tri = remap[tri]
        self.N = len(self.Xm)
        self.nt = len(self.tri)
        # area check
        Xm = self.Xm
        a2 = ((Xm[self.tri[:, 1], 0] - Xm[self.tri[:, 0], 0]) * (Xm[self.tri[:, 2], 1] - Xm[self.tri[:, 0], 1])
              - (Xm[self.tri[:, 2], 0] - Xm[self.tri[:, 0], 0]) * (Xm[self.tri[:, 1], 1] - Xm[self.tri[:, 0], 1]))
        self.A0 = 0.5 * a2
        if self.kind == "rect":
            Aref = 4 * self.a * self.b
        elif self.kind == "poly":
            x_, y_ = self.poly[:, 0] * 1e-3, self.poly[:, 1] * 1e-3
            Aref = 0.5 * (x_ * np.roll(y_, -1) - np.roll(x_, -1) * y_).sum()
        else:
            Aref = 0.5 * len(Pb) * (self.Rm ** 2) * math.sin(2 * math.pi / len(Pb))
        Aholes = sum(math.pi * (hd * 1e-3 / 2) ** 2 for (_, _, hd) in c["holes"])
        self.area_check = (self.A0.sum(), Aref - Aholes)

    def _poly_boundary_points(self, hm, brk_deg=20.0):
        P = self.poly
        n = len(P)
        E = np.roll(P, -1, axis=0) - P
        ang = np.degrees(np.arctan2(E[:, 1], E[:, 0]))
        turn = np.abs((ang - np.roll(ang, 1) + 180) % 360 - 180)
        keep = turn > brk_deg
        if not keep.any():
            keep[0] = True
        ks = np.where(keep)[0]
        out = []
        for j, k0 in enumerate(ks):
            k1 = ks[(j + 1) % len(ks)]
            idx = [(k0 + i) % n for i in range(((k1 - k0) % n or n) + 1)]
            seg = P[idx]
            sl = np.r_[0, np.cumsum(np.hypot(*np.diff(seg, axis=0).T))]
            m = max(1, int(round(sl[-1] / hm)))
            s_ = np.linspace(0, sl[-1], m, endpoint=False)
            out.append(np.c_[np.interp(s_, sl, seg[:, 0]), np.interp(s_, sl, seg[:, 1])])
        return np.vstack(out)

    # ---------------- membrane properties ----------------
    def build_props(self):
        c = self.cfg
        sh = c["sheet"]
        Xm, tri = self.Xm, self.tri
        cen = Xm[tri].mean(axis=1)
        Dm = np.stack([Xm[tri[:, 1]] - Xm[tri[:, 0]], Xm[tri[:, 2]] - Xm[tri[:, 0]]], axis=2)  # (nt,2,2)
        self.DmI = np.linalg.inv(Dm)
        nt = self.nt
        self.Et = np.full(nt, sh["E"] * sh["t"])
        self.nu = np.full(nt, sh["nu"])
        self.reg = np.full(nt, c["reg"])
        self.tf_w = float(c.get("tf_w", 2e-4))
        areal = np.full(nt, sh["areal"])
        self.r_pad = 0.0
        self.tp = np.zeros(self.N)
        if c["pad"]:
            pd = c["pad"]
            self.r_pad = pd["d"] / 2 * 1e-3
            ispad = np.hypot(cen[:, 0], cen[:, 1]) < self.r_pad
            self.ispad_tri = ispad
            Etp = pd["E"] * pd["t"] * 1e-3
            self.Et[ispad] += Etp
            self.nu[ispad] = (sh["nu"] * sh["E"] * sh["t"] + pd["nu"] * Etp) / (sh["E"] * sh["t"] + Etp)
            self.reg[ispad] = 1.0   # PLA disc: linear plane stress, carries compression (strains ~3e-5, inside any tension-field band)
            areal[ispad] += pd["m_g"] * 1e-3 / self.A0[ispad].sum()
            self.tp[np.hypot(Xm[:, 0], Xm[:, 1]) <= self.r_pad + 1e-7] = pd["t"] * 1e-3
        else:
            self.ispad_tri = np.zeros(nt, bool)
        for (tx, ty, L) in c["ties"]:
            near = np.hypot(cen[:, 0] - tx * 1e-3, cen[:, 1] - ty * 1e-3) < 10e-3
            self.Et[near] *= 50.0
            self.reg[near] = c["reg_pad"]
        self.areal = areal
        # lumped node area and mass
        self.An = np.bincount(tri.ravel(), np.repeat(self.A0 / 3, 3), self.N)
        self.mn = np.bincount(tri.ravel(), np.repeat(self.A0 * areal / 3, 3), self.N)
        self.m_model = self.mn.sum()
        self.m_sheet_only = (self.A0 * sh["areal"]).sum()

    # ---------------- film: edges, cot weights, sources ----------------
    def build_film(self):
        c = self.cfg
        tri, Xm = self.tri, self.Xm
        E = []
        W = []
        for k in range(3):
            i, j, o = tri[:, k], tri[:, (k + 1) % 3], tri[:, (k + 2) % 3]
            u = Xm[i] - Xm[o]
            v = Xm[j] - Xm[o]
            cot = (u * v).sum(1) / np.abs(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0])
            E.append(np.sort(np.c_[i, j], axis=1))
            W.append(0.5 * cot)
        E = np.vstack(E)
        W = np.concatenate(W)
        key = E[:, 0] * self.N + E[:, 1]
        uk, inv = np.unique(key, return_inverse=True)
        w = np.bincount(inv, W)
        self.ei = (uk // self.N).astype(int)
        self.ej = (uk % self.N).astype(int)
        self.w_raw = w
        self.we = np.maximum(w, 1e-3)
        L = np.hypot(*(Xm[self.ei] - Xm[self.ej]).T)
        self.Le = L
        self.ldual = self.we * L
        # hole rim sources
        src_node, src_hole, src_l, src_Ah, src_d, src_Co, src_Cc = [], [], [], [], [], [], []
        for k, (hx, hy, hd) in enumerate(c["holes"]):
            nodes = np.where((self.nkind == "rim") & (self.tag == k))[0]
            n = len(nodes)
            d = hd * 1e-3
            src_node += list(nodes)
            src_hole += [k] * n
            src_l += [math.pi * d / n] * n
            src_Ah += [math.pi * d * d / 4 / n] * n
            src_d += [d] * n
            src_Co += [self.Co] * n
            src_Cc += [np.nan] * n          # nan -> CFD C_c(h/d)
        self.n_holes = len(c["holes"])
        for k, (rh, Nh, dh, Cd) in enumerate(c["ring_sources"]):
            nodes = np.where((self.nkind == "src") & (self.tag == k))[0]
            n = len(nodes)
            src_node += list(nodes)
            src_hole += [self.n_holes + k] * n
            src_l += [2 * math.pi * rh * 1e-3 / n] * n
            src_Ah += [Nh * math.pi * (dh * 1e-3) ** 2 / 4 / n] * n
            src_d += [dh * 1e-3] * n
            src_Co += [Cd] * n
            src_Cc += [Cd] * n
        self.sn = np.array(src_node, int)
        self.sh = np.array(src_hole, int)
        self.sl = np.array(src_l)
        self.sAh = np.array(src_Ah)
        self.sd = np.array(src_d)
        self.sCo = np.array(src_Co)
        self.sCc = np.array(src_Cc)
        self.n_src_groups = self.n_holes + len(c["ring_sources"])
        # ties
        self.tie_node = np.array([np.where((self.nkind == "tie") & (self.tag == k))[0][0]
                                  for k in range(len(c["ties"]))], int)
        self.tie_D = np.array([[t[0] * 1e-3, t[1] * 1e-3, Z_LIP_D] for t in c["ties"]]).reshape(-1, 3)
        self.tie_L = np.array([t[2] * 1e-3 for t in c["ties"]])
        self.tie_k = c["tie_k"]

    # ---------------- boundary: material outline -> deck outline ----------------
    def map_boundary(self, B):
        """B (n,2) material points on the material boundary (m) -> deck-frame xy (m)."""
        if self.kind == "disc":
            r = np.hypot(B[:, 0], B[:, 1])
            return B * (self.Ra / r)[:, None]
        if self.kind == "poly":   # closest point on the ridge polyline (monotone for an offset curve)
            X = B * 1e3
            out = np.zeros((len(B), 2))
            d = self.rB - self.rA
            dd = (d * d).sum(1)
            for i0 in range(0, len(X), 512):
                Xc = X[i0:i0 + 512]
                t = np.clip(((Xc[:, None, :] - self.rA[None]) * d[None]).sum(2) / dd[None], 0, 1)
                Q = self.rA[None] + t[..., None] * d[None]
                k = np.argmin(((Q - Xc[:, None, :]) ** 2).sum(2), axis=1)
                out[i0:i0 + 512] = Q[np.arange(len(Xc)), k]
            return out * 1e-3
        sl = self.cfg["side_lim"]
        a, b = self.a * 1e3, self.b * 1e3
        X, Y = np.abs(B[:, 0]) * 1e3, np.abs(B[:, 1]) * 1e3
        sx, sy = np.sign(B[:, 0] + 1e-15), np.sign(B[:, 1] + 1e-15)
        R = self.ridge
        out = np.zeros((len(B), 2))
        onx = np.abs(X - a) < 1e-6
        ony = np.abs(Y - b) < 1e-6
        s = np.zeros(len(B))
        side_r = onx & (Y <= sl)
        side_t = ony & (X <= sl) & ~side_r
        s[side_r] = R.s_at_y_right(Y[side_r])
        s[side_t] = R.s_at_x_top(X[side_t])
        cor = ~(side_r | side_t)
        L1, L2 = b - sl, a - sl
        f = np.where(onx, (Y - sl) / (L1 + L2), (L1 + (a - X)) / (L1 + L2))
        s1, s2 = R.s_at_y_right(sl), R.s_at_x_top(sl)
        s[cor] = s1 + f[cor] * (s2 - s1)
        q = R.at_s(s)
        out[:, 0] = sx * q[:, 0] * 1e-3
        out[:, 1] = sy * q[:, 1] * 1e-3
        return out

    def ray_boundary(self, U):
        """unit material directions U (n,2) -> material boundary distance (m)."""
        if self.kind == "disc":
            return np.full(len(U), self.Rm)
        if self.kind == "poly":
            nu = U @ self.pe_n.T
            t = np.where(nu > 1e-12, self.pe_c[None, :] / np.where(nu > 1e-12, nu, 1.0), np.inf)
            return t.min(1) * 1e-3
        ux = np.abs(U[:, 0]) + 1e-15
        uy = np.abs(U[:, 1]) + 1e-15
        return np.minimum(self.a / ux, self.b / uy)

    def build_boundary(self):
        bi = np.where(self.bnd)[0]
        ang = np.arctan2(self.Xm[bi, 1], self.Xm[bi, 0])
        bi = bi[np.argsort(ang)]
        self.bi = bi
        Bd = self.map_boundary(self.Xm[bi])
        self.Bd = np.c_[Bd, np.full(len(bi), Z_LIP_D)]
        # attachment polygon: area and centroid (deck frame, z = Z_LIP_D)
        x, y = Bd[:, 0], Bd[:, 1]
        x2, y2 = np.roll(x, -1), np.roll(y, -1)
        cr = x * y2 - x2 * y
        A = 0.5 * cr.sum()
        self.A_attach = A
        self.poly_c = np.array([((x + x2) * cr).sum() / (6 * A), ((y + y2) * cr).sum() / (6 * A), Z_LIP_D])
        self.free_node = ~self.bnd

    def build_deck(self):
        c = self.cfg
        self.W = c["W_g"] * 1e-3 * GRAV
        self.W_pay = self.W - self.m_model * GRAV
        self.com_d = np.array(c["com"]) * 1e-3

    # ---------------- pose ----------------
    @staticmethod
    def rot(tx, ty):
        cx, sx, cy, sy = math.cos(tx), math.sin(tx), math.cos(ty), math.sin(ty)
        Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        return Rx @ Ry

    def to_world(self, Pd, g):
        R = self.rot(g[2], g[3])
        return (Pd - np.array([0, 0, Z_LIP_D])) @ R.T + np.array([0, 0, g[1]])

    def set_boundary(self, U, g):
        U[self.bi, :3] = self.to_world(self.Bd, g)
        U[self.bi, 3] = 0.0

    # ---------------- initial shape ----------------
    def initial_state(self, H, pb):
        Xm = self.Xm
        N = self.N
        r = np.hypot(Xm[:, 0], Xm[:, 1])
        u = Xm / np.maximum(r, 1e-12)[:, None]
        u[r < 1e-12] = [1.0, 0.0]
        rb = self.ray_boundary(u)
        Bm = u * rb[:, None]
        if self.kind == "rect":   # snap onto the rectangle exactly
            Bm[:, 0] = np.clip(Bm[:, 0], -self.a, self.a)
            Bm[:, 1] = np.clip(Bm[:, 1], -self.b, self.b)
            onx = np.abs(np.abs(Bm[:, 0]) - self.a) < np.abs(np.abs(Bm[:, 1]) - self.b)
            Bm[onx, 0] = np.sign(Bm[onx, 0]) * self.a
            Bm[~onx, 1] = np.sign(Bm[~onx, 1]) * self.b
        A = self.map_boundary(Bm)
        Hc = H   # lip height (world z of the outline, level deck)
        rf_grid = np.linspace(0, 1, 241)

        def arc(rf):
            Pf = u * rf[:, None]
            Dv = A - Pf
            D = np.hypot(Dv[:, 0], Dv[:, 1])
            Rc = (D * D + Hc * Hc) / (2 * Hc)
            phi = np.arctan2(D, Rc - Hc)
            return D, Rc, phi, Dv

        best = np.zeros(N)
        bestres = np.full(N, np.inf)
        root = np.full(N, np.nan)
        prev = None
        ra = np.hypot(A[:, 0], A[:, 1])
        for f in rf_grid:
            rf = f * np.minimum(rb, ra) * 0.995
            D, Rc, phi, _ = arc(rf)
            res = rf + Rc * phi - rb
            better = np.abs(res) < bestres
            best[better] = rf[better]
            bestres[better] = np.abs(res[better])
            if prev is not None:
                cross = (np.sign(res) != np.sign(prev[0])) & np.isnan(root)
                t = prev[0] / (prev[0] - res + 1e-30)
                root[cross] = (prev[1] + t * (rf - prev[1]))[cross]
            prev = (res, rf)
        rf = np.where(np.isnan(root), best, root)
        D, Rc, phi, Dv = arc(rf)
        e = Dv / np.maximum(D, 1e-12)[:, None]
        Larc = Rc * phi
        frac = np.clip((r - rf) / np.maximum(rb - rf, 1e-9), 0, 1)
        ph = frac * phi
        U = np.zeros((N, 4))
        flat = r <= rf
        U[:, 0] = np.where(flat, Xm[:, 0], (u * rf[:, None])[:, 0] + e[:, 0] * Rc * np.sin(ph))
        U[:, 1] = np.where(flat, Xm[:, 1], (u * rf[:, None])[:, 1] + e[:, 1] * Rc * np.sin(ph))
        U[:, 2] = np.where(flat, 0.0, Rc * (1 - np.cos(ph))) + self.tp + 0.5 * self.cfg["contact"]["delta"]
        g = np.array([pb, H, 0.0, 0.0])
        self.set_boundary(U, g)
        return U, g

    # ---------------- kernels ----------------
    def tri_kernel(self, Xl, pb):
        """Xl (nt,12): x0 y0 z0 x1 y1 z1 x2 y2 z2 p0 p1 p2 -> residual (nt,9)."""
        X0, X1, X2 = Xl[:, 0:3], Xl[:, 3:6], Xl[:, 6:9]
        D1, D2 = X1 - X0, X2 - X0
        DmI = self.DmI
        F0 = D1 * DmI[:, 0, 0][:, None] + D2 * DmI[:, 1, 0][:, None]
        F1 = D1 * DmI[:, 0, 1][:, None] + D2 * DmI[:, 1, 1][:, None]
        E11 = 0.5 * ((F0 * F0).sum(1) - 1)
        E22 = 0.5 * ((F1 * F1).sum(1) - 1)
        E12 = 0.5 * (F0 * F1).sum(1)
        Et, nu, reg = self.Et, self.nu, self.reg
        lam = Et * nu / (1 - nu * nu)
        mu2 = Et / (1 + nu)
        tr = E11 + E22
        T11 = lam * tr + mu2 * E11
        T22 = lam * tr + mu2 * E22
        T12 = mu2 * E12
        m = 0.5 * tr
        rr = np.sqrt((0.5 * (E11 - E22)) ** 2 + E12 * E12)
        e1, e2 = m + rr, m - rr
        # tension field, C1-smoothed over a strain band w (taut <-> wrinkled <-> slack).
        # The sharp switch made Newton 2-cycle: a 4 um step changed the residual non-linearly.
        w = self.tf_w
        if w > 0:
            x = np.clip((e2 + nu * e1) / w, -1.0, 1.0)
            wt = 0.5 + 0.75 * x - 0.25 * x ** 3
            ramp = np.where(e1 > w, e1, np.where(e1 > -w, (e1 + w) ** 2 / (4 * w), 0.0))
        else:
            wt = ((e1 > 0) & (e2 > -nu * e1)).astype(float)
            ramp = np.maximum(e1, 0.0)
        sw = Et * ramp * (1 - wt)
        # n1 n1 without the angle, regularised at e1 = e2 (isotropic strain) so it is smooth there
        dk = np.sqrt((2 * rr) ** 2 + (w if w > 0 else 1e-12) ** 2)
        n11 = 0.5 + 0.5 * (E11 - E22) / dk
        n22 = 1.0 - n11
        n12 = E12 / dk
        S11 = reg * T11 + (1 - reg) * (wt * T11 + sw * n11)
        S22 = reg * T22 + (1 - reg) * (wt * T22 + sw * n22)
        S12 = reg * T12 + (1 - reg) * (wt * T12 + sw * n12)
        P0 = F0 * S11[:, None] + F1 * S12[:, None]
        P1 = F0 * S12[:, None] + F1 * S22[:, None]
        A0 = self.A0[:, None]
        g1 = A0 * (P0 * DmI[:, 0, 0][:, None] + P1 * DmI[:, 0, 1][:, None])
        g2 = A0 * (P0 * DmI[:, 1, 0][:, None] + P1 * DmI[:, 1, 1][:, None])
        g0 = -g1 - g2
        n = 0.5 * np.cross(D1, D2)
        p = Xl[:, 9:12]
        ps = p.sum(1)
        out = np.empty((len(Xl), 9))
        for k, gk in enumerate((g0, g1, g2)):
            q = -pb / 3 + (p[:, k] + ps) / 12
            out[:, 3 * k:3 * k + 3] = gk - n * q[:, None]
        return out

    def hflow(self, z, tp):
        fl = self.cfg["film"]
        g = z - tp
        hs = fl["h_soft"]
        return hs * np.logaddexp(0.0, g / hs) + fl["h_r"]

    def edge_kernel(self, zi, zj, pi, pj, film_on_mask=None):
        fl = self.cfg["film"]
        hi = self.hflow(zi, self.tp[self.ei])
        hj = self.hflow(zj, self.tp[self.ej])
        he3 = 2 * hi * hi * hj * hj / (hi + hj)
        hc3 = fl["h_cap"] ** 3
        he3 = he3 * hc3 / (he3 + hc3)
        G = self.we * he3 / (12 * self.mu)
        dp = pi - pj
        if not fl["inertia"]:
            return G * dp
        c = 1 / (hj * hj) - 1 / (hi * hi)
        cd = np.where(dp >= 0, c, -c)
        ce = np.where(cd > 0, cd, fl["eta_r"] * cd)
        a = 0.5 * self.rho * fl["alpha"] * ce / self.ldual ** 2
        adp = np.abs(dp)
        iG = 1 / G
        disc = np.maximum(iG * iG + 4 * a * adp, (0.1 * iG) ** 2)
        return np.sign(dp) * 2 * adp / (iG + np.sqrt(disc))

    def src_kernel(self, z, p, pb):
        h = self.hflow(z, self.tp[self.sn])
        Cc = np.where(np.isnan(self.sCc), cc_of_hd(h / self.sd, self.cc_knots), self.sCc)
        inv2 = 1 / (self.sCo * self.sAh) ** 2 + 1 / (Cc * self.sl * h) ** 2
        Aeff = 1 / np.sqrt(inv2)
        dp = pb - p
        return Aeff * math.sqrt(2 / self.rho) * dp / (dp * dp + 0.25) ** 0.25

    def contact_p(self, z):
        k, d = self.cfg["contact"]["k"], self.cfg["contact"]["delta"]
        g = z - self.tp
        return np.where(g >= d, 0.0, np.where(g > 0, k * (d - g) ** 2 / (2 * d), k * (d / 2 - g)))

    def contact_dp(self, z):
        k, d = self.cfg["contact"]["k"], self.cfg["contact"]["delta"]
        g = z - self.tp
        return np.where(g >= d, 0.0, np.where(g > 0, -k * (d - g) / d, -k))

    def tie_kernel(self, x, D, L):
        dv = x - D
        dist = np.sqrt((dv * dv).sum(-1))
        e = dist - L
        eps = 2e-4
        s = 0.5 * (e + np.sqrt(e * e + eps * eps))
        return self.tie_k * s[..., None] * dv / dist[..., None]

    # ---------------- residual ----------------
    def residual(self, U, g, film=True, tie_scale=1.0):
        pb = g[0]
        N = self.N
        tri = self.tri
        Xl = np.concatenate([U[tri, :3].reshape(-1, 9), U[tri, 3] if film else np.zeros((self.nt, 3))], axis=1)
        ft = self.tri_kernel(Xl, pb)
        R = np.zeros((N, 4))
        for d in range(3):
            R[:, d] = np.bincount(tri.ravel(), ft[:, d::3].ravel(), N)
        R[:, 2] += self.mn * GRAV
        pc = self.contact_p(U[:, 2])
        R[:, 2] -= pc * self.An
        aux = dict(pc=pc)
        Rt = np.zeros((len(self.tie_node), 3))
        if len(self.tie_node):
            Dw = self.to_world(self.tie_D, g)
            Rt = self.tie_kernel(U[self.tie_node, :3], Dw, self.tie_L * tie_scale)
            np.add.at(R, (self.tie_node[:, None], np.arange(3)[None, :]), Rt)
            aux["Dw"] = Dw
        aux["Rt"] = Rt
        Qs = np.zeros(len(self.sn))
        if film:
            F = self.edge_kernel(U[self.ei, 2], U[self.ej, 2], U[self.ei, 3], U[self.ej, 3])
            R[:, 3] = np.bincount(self.ei, F, N) - np.bincount(self.ej, F, N)
            if len(self.sn):
                Qs = self.src_kernel(U[self.sn, 2], U[self.sn, 3], pb)
                R[:, 3] -= np.bincount(self.sn, Qs, N)
        aux["Qs"] = Qs
        return R, aux

    def global_rows(self, U, g, R, aux):
        c = self.cfg
        Qt = aux["Qs"].sum()
        kp = c["port_dp"] / c["port_Q"] ** 2
        fan = g[0] - (fan_p(Qt, c["V"], c["fan"], c["fan_pscale"], c["fan_qscale"]) - kp * Qt * abs(Qt))
        Rot = self.rot(g[2], g[3])
        cw = self.to_world(self.com_d[None, :], g)[0]
        xb = U[self.bi, :3]
        Fb = -R[self.bi, :3]
        Avec = Rot @ np.array([0, 0, self.A_attach])
        pc_w = self.to_world(self.poly_c[None, :], g)[0]
        F = Fb.sum(0) + g[0] * Avec + np.array([0, 0, -self.W_pay])
        M = np.cross(xb - cw, Fb).sum(0) + np.cross(pc_w - cw, g[0] * Avec)
        if len(self.tie_node):
            F += aux["Rt"].sum(0)
            M += np.cross(aux["Dw"] - cw, aux["Rt"]).sum(0)
        return np.array([fan, F[2], M[0], M[1]]), dict(F=F, M=M, cw=cw, Q=Qt)

    # ---------------- Jacobian (element FD, vectorised) ----------------
    def jacobian(self, U, g, film=True, tie_scale=1.0):
        N, tri, nt = self.N, self.tri, self.nt
        pb = g[0]
        Xl = np.concatenate([U[tri, :3].reshape(-1, 9), U[tri, 3] if film else np.zeros((nt, 3))], axis=1)
        ncol = 12 if film else 9
        Jl = np.empty((nt, 9, ncol))
        for k in range(ncol):
            eps = 1e-7 if k < 9 else 1.0
            Xp = Xl.copy()
            Xp[:, k] += eps
            Xm_ = Xl.copy()
            Xm_[:, k] -= eps
            Jl[:, :, k] = (self.tri_kernel(Xp, pb) - self.tri_kernel(Xm_, pb)) / (2 * eps)
        node_of_row = tri[:, np.arange(9) // 3]
        rows = 4 * node_of_row + (np.arange(9) % 3)[None, :]
        colk = np.arange(ncol)
        cn = np.where(colk < 9, colk // 3, colk - 9)
        cd = np.where(colk < 9, colk % 3, 3)
        cols = 4 * tri[:, cn] + cd[None, :]
        I = [np.broadcast_to(rows[:, :, None], (nt, 9, ncol)).ravel()]
        Jc = [np.broadcast_to(cols[:, None, :], (nt, 9, ncol)).ravel()]
        V = [Jl.ravel()]
        # contact
        I.append(4 * np.arange(N) + 2)
        Jc.append(4 * np.arange(N) + 2)
        V.append(-self.contact_dp(U[:, 2]) * self.An)
        # ties
        if len(self.tie_node):
            Dw = self.to_world(self.tie_D, g)
            for t, nd in enumerate(self.tie_node):
                x = U[nd, :3]
                for k in range(3):
                    e = np.zeros(3)
                    e[k] = 1e-7
                    col = (self.tie_kernel(x + e, Dw[t], self.tie_L[t] * tie_scale)
                           - self.tie_kernel(x - e, Dw[t], self.tie_L[t] * tie_scale)) / 2e-7
                    I.append(4 * nd + np.arange(3))
                    Jc.append(np.full(3, 4 * nd + k))
                    V.append(col)
        if film:
            ei, ej = self.ei, self.ej
            args = [U[ei, 2], U[ej, 2], U[ei, 3], U[ej, 3]]
            colsE = [4 * ei + 2, 4 * ej + 2, 4 * ei + 3, 4 * ej + 3]
            for k in range(4):
                eps = 1e-8 if k < 2 else 1e-3
                ap = list(args)
                am = list(args)
                ap[k] = args[k] + eps
                am[k] = args[k] - eps
                dF = (self.edge_kernel(*ap) - self.edge_kernel(*am)) / (2 * eps)
                I += [4 * ei + 3, 4 * ej + 3]
                Jc += [colsE[k], colsE[k]]
                V += [dF, -dF]
            if len(self.sn):
                z, p = U[self.sn, 2], U[self.sn, 3]
                dQz = (self.src_kernel(z + 1e-8, p, pb) - self.src_kernel(z - 1e-8, p, pb)) / 2e-8
                dQp = (self.src_kernel(z, p + 1e-3, pb) - self.src_kernel(z, p - 1e-3, pb)) / 2e-3
                I += [4 * self.sn + 3, 4 * self.sn + 3]
                Jc += [4 * self.sn + 2, 4 * self.sn + 3]
                V += [-dQz, -dQp]
                self._dQ = (dQz, dQp)
        J = sp.csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(Jc))), shape=(4 * N, 4 * N))
        return J

    # ---------------- Newton with pseudo-transient continuation ----------------
    def dof_index(self, film):
        fn = np.where(self.free_node)[0]
        d = [4 * fn + k for k in range(3)]
        if film:
            d.append(4 * fn + 3)
        return np.sort(np.concatenate(d))

    def newton(self, U, g, film=True, free_g=(), tie_scale=1.0, maxit=None, label="", tau0=0.5):
        c = self.cfg
        tol = c["tol"]
        maxit = maxit or c["maxit"]
        free_g = [k for k in free_g]
        ng = len(free_g)
        u_idx = self.dof_index(film)
        is_p = (u_idx % 4) == 3
        eps_g = np.array([0.5, 1e-6, 1e-6, 1e-6])
        gscale = np.array([tol["fan"], tol["F"], tol["M"], tol["M"]])
        tau = tau0
        hist = []
        U = U.copy()
        g = g.copy()
        self.set_boundary(U, g)
        t0 = time.time()

        def evaluate(U, g):
            R, aux = self.residual(U, g, film, tie_scale)
            G, gi = self.global_rows(U, g, R, aux)
            return R, aux, G, gi

        R, aux, G, gi = evaluate(U, g)
        self._nclip = 0
        status = "maxit"
        for it in range(maxit):
            J = self.jacobian(U, g, film, tie_scale)
            A = J[u_idx][:, u_idx].tocsc()
            dA = np.abs(A.diagonal())
            dA = np.where(dA > 0, dA, 1.0)
            r = R.ravel()[u_idx]
            rs = self.scaled(r, u_idx, is_p, dA)
            rx = rs[~is_p].max() if (~is_p).any() else 0.0
            rp = rs[is_p].max() if is_p.any() else 0.0
            Gf = G[free_g] if ng else np.zeros(0)
            gconv = np.all(np.abs(Gf) < gscale[free_g]) if ng else True
            merit = math.sqrt((np.sum((rs[~is_p] / tol["x"]) ** 2) + np.sum((rs[is_p] / tol["p"]) ** 2)) / len(rs)
                              + (np.sum((Gf / gscale[free_g]) ** 2) if ng else 0.0))
            hist.append(dict(it=it, rx_Pa=float(rx), rp=float(rp), G=[float(v) for v in G], tau=tau, merit=merit))
            if c["verbose"] > 1 or (c["verbose"] and (it % 5 == 0)):
                print(f"   [{label}] it {it:3d} rf={rx:.2e} Pa rp={rp:.2e} Pa clip={self._nclip} G={np.array2string(G, precision=4)} "
                      f"g=({g[0]:.1f} Pa, {g[1]*1e3:.2f} mm, {math.degrees(g[2]):.3f}, {math.degrees(g[3]):.3f}) "
                      f"tau={tau:.2g} t={time.time()-t0:.0f}s", flush=True)
            if rx < tol["x"] and rp < tol["p"] and gconv:
                status = "converged"
                break
            # PTC-regularised system with row/column equilibration
            Ap = (A + sp.diags(dA / tau)).tocsr()
            rmax = np.asarray(abs(Ap).max(axis=1).todense()).ravel()
            Dr = sp.diags(1 / np.where(rmax > 0, rmax, 1))
            Ar = (Dr @ Ap).tocsc()
            cmax = np.asarray(abs(Ar).max(axis=0).todense()).ravel()
            Dc = sp.diags(1 / np.where(cmax > 0, cmax, 1))
            As = (Ar @ Dc).tocsc()
            try:
                lu = spla.splu(As, permc_spec="COLAMD", diag_pivot_thresh=0.1)
            except RuntimeError as e:
                status = f"splu failed: {e}"
                break

            def Asolve(b):
                return Dc @ lu.solve(Dr @ b)

            du_r = Asolve(r)
            dg = np.zeros(4)
            if ng:
                # border by FD on the globals
                Bc = np.zeros((len(u_idx), ng))
                Dg = np.zeros((4, ng))
                for jj, k in enumerate(free_g):
                    gp, gm = g.copy(), g.copy()
                    gp[k] += eps_g[k]
                    gm[k] -= eps_g[k]
                    Up, Um = U.copy(), U.copy()
                    self.set_boundary(Up, gp)
                    self.set_boundary(Um, gm)
                    Rp_, ap_, Gp_, _ = evaluate(Up, gp)
                    Rm_, am_, Gm_, _ = evaluate(Um, gm)
                    Bc[:, jj] = (Rp_.ravel()[u_idx] - Rm_.ravel()[u_idx]) / (2 * eps_g[k])
                    Dg[:, jj] = (Gp_ - Gm_) / (2 * eps_g[k])
                Cr = self.global_row_jac(U, g, J, aux, u_idx, film)
                XB = np.column_stack([Asolve(Bc[:, jj]) for jj in range(ng)])
                Cf = Cr[free_g]
                S = Dg[free_g] - Cf @ XB
                rhs = -G[free_g] + Cf @ du_r
                dgf = np.linalg.solve(S, rhs)
                du = -du_r - XB @ dgf
                dg[free_g] = dgf
                self._Kcond = dict(S=S.tolist(), free=free_g)
            else:
                du = -du_r
            # step limiting: per node (3 mm, 200 Pa), so one floppy node does not stall the rest
            dun = du.copy()
            nd_u = u_idx // 4
            xs = ~is_p
            mag = np.zeros(self.N)
            np.add.at(mag, nd_u[xs], du[xs] ** 2)
            mag = np.sqrt(mag)
            clipf = np.minimum(1.0, 3e-3 / np.maximum(mag, 1e-30))
            dun[xs] *= clipf[nd_u[xs]]
            dun[is_p] = np.clip(du[is_p], -200.0, 200.0)
            nclip = int((clipf < 1).sum())
            fac = min(1.0, 50.0 / max(abs(dg[0]), 1e-30), 3e-3 / max(abs(dg[1]), 1e-30),
                      0.01 / max(abs(dg[2]), abs(dg[3]), 1e-30))
            du = dun
            self._nclip = nclip
            accepted = False
            for attempt in range(4):
                Un = U.copy()
                Un.ravel()[u_idx] += fac * du
                gn = g + fac * dg
                self.set_boundary(Un, gn)
                Rn, auxn, Gn, gin = evaluate(Un, gn)
                rn = Rn.ravel()[u_idx]
                rsn = self.scaled(rn, u_idx, is_p, dA)
                Gfn = Gn[free_g] if ng else np.zeros(0)
                mn = math.sqrt((np.sum((rsn[~is_p] / tol["x"]) ** 2) + np.sum((rsn[is_p] / tol["p"]) ** 2)) / len(rsn)
                               + (np.sum((Gfn / gscale[free_g]) ** 2) if ng else 0.0))
                if np.isfinite(mn) and mn < 3.0 * merit:
                    accepted = True
                    break
                fac *= 0.3
                tau = max(tau * 0.25, 1e-4)
            if not accepted:
                status = "stalled"
                break
            tau = float(np.clip(tau * np.clip(merit / max(mn, 1e-300), 0.3, 4.0), 1e-4, 1e12))
            if fac == 1.0 and mn < merit:
                tau = max(tau, min(tau * 2, 1e12))
            U, g, R, aux, G, gi = Un, gn, Rn, auxn, Gn, gin
        info = dict(status=status, iters=len(hist), time_s=time.time() - t0, hist_tail=hist[-3:])
        return U, g, info

    def schur(self, U, g, film, free_g, tie_scale=1.0):
        """Reduced Jacobian dG/dg of the globals with the field kept in equilibrium (tau = inf),
        and the field's linear response XB = A^-1 dR/dg (du = -XB dg)."""
        eps_g = np.array([0.5, 1e-6, 1e-6, 1e-6])
        u_idx = self.dof_index(film)
        R, aux = self.residual(U, g, film, tie_scale)
        G, _ = self.global_rows(U, g, R, aux)
        J = self.jacobian(U, g, film, tie_scale)
        A = J[u_idx][:, u_idx].tocsc()
        rmax = np.asarray(abs(A).max(axis=1).todense()).ravel()
        Dr = sp.diags(1 / np.where(rmax > 0, rmax, 1))
        Ar = (Dr @ A).tocsc()
        cmax = np.asarray(abs(Ar).max(axis=0).todense()).ravel()
        Dc = sp.diags(1 / np.where(cmax > 0, cmax, 1))
        lu = spla.splu((Ar @ Dc).tocsc(), permc_spec="COLAMD", diag_pivot_thresh=0.1)
        ng = len(free_g)
        Bc = np.zeros((len(u_idx), ng))
        Dg = np.zeros((4, ng))
        for jj, k in enumerate(free_g):
            gp, gm = g.copy(), g.copy()
            gp[k] += eps_g[k]
            gm[k] -= eps_g[k]
            Up, Um = U.copy(), U.copy()
            self.set_boundary(Up, gp)
            self.set_boundary(Um, gm)
            Rp, ap = self.residual(Up, gp, film, tie_scale)
            Rm, am = self.residual(Um, gm, film, tie_scale)
            Bc[:, jj] = (Rp.ravel()[u_idx] - Rm.ravel()[u_idx]) / (2 * eps_g[k])
            Dg[:, jj] = (self.global_rows(Up, gp, Rp, ap)[0] - self.global_rows(Um, gm, Rm, am)[0]) / (2 * eps_g[k])
        Cr = self.global_row_jac(U, g, J, aux, u_idx, film)
        XB = np.column_stack([Dc @ lu.solve(Dr @ Bc[:, jj]) for jj in range(ng)])
        S = Dg[free_g] - Cr[free_g] @ XB
        return S, XB, G, u_idx

    def solve_outer(self, U, g, film, free_g, tie_scale=1.0, maxout=30, label="outer"):
        """Nested solve: field to equilibrium at fixed globals (PTC Newton), then a Newton step on
        the globals with the reduced Jacobian.  Robust where the monolithic step 2-cycles
        (the wrinkled wall and the folded corners are non-linear on a sub-micron scale)."""
        c = self.cfg
        tol = c["tol"]
        gscale = np.array([tol["fan"], tol["F"], tol["M"], tol["M"]])
        t0 = time.time()
        hist = []
        status = "maxit"
        inner_its = 0
        for k in range(maxout):
            U, g, inf = self.newton(U, g, film, free_g=[], tie_scale=tie_scale, label=f"{label}{k}",
                                    tau0=0.5 if k == 0 else 50.0, maxit=c["maxit"])
            inner_its += inf["iters"]
            S, XB, G, u_idx = self.schur(U, g, film, free_g, tie_scale)
            Gf = G[free_g]
            hist.append(dict(k=k, G=[float(v) for v in G], g=[float(v) for v in g], inner=inf["status"],
                             inner_its=inf["iters"]))
            if c["verbose"]:
                print(f"  [{label}] outer {k}: inner {inf['status']} ({inf['iters']} it) G={np.array2string(G, precision=5)} "
                      f"g=({g[0]:.2f} Pa, {g[1]*1e3:.3f} mm, {math.degrees(g[2]):.4f}, {math.degrees(g[3]):.4f}) t={time.time()-t0:.0f}s",
                      flush=True)
            if np.all(np.abs(Gf) < gscale[free_g]) and inf["status"] == "converged":
                status = "converged"
                break
            dgf = -np.linalg.solve(S, Gf)
            dg = np.zeros(4)
            dg[free_g] = dgf
            fac = min(1.0, 80.0 / max(abs(dg[0]), 1e-30), 4e-3 / max(abs(dg[1]), 1e-30),
                      0.02 / max(abs(dg[2]), abs(dg[3]), 1e-30))
            du = -XB @ (fac * dgf)
            g = g + fac * dg
            # linear field predictor, scaled as a whole (per-node clipping distorts elements);
            # keep the fraction with the smallest equivalent-pressure residual
            xs = (u_idx % 4) != 3
            nd = u_idx // 4
            best = None
            for frac in (1.0, 0.5, 0.25, 0.0):
                Un = U.copy()
                Un.ravel()[u_idx] += frac * du
                self.set_boundary(Un, g)
                Rn, _ = self.residual(Un, g, film, tie_scale)
                rn = Rn.ravel()[u_idx]
                m = float(np.sqrt(np.mean((rn[xs] / self.An[nd[xs]]) ** 2)))
                if np.isfinite(m) and (best is None or m < best[0]):
                    best = (m, frac, Un)
            U = best[2]
            hist[-1]["predictor_frac"] = best[1]
            self._Kcond = dict(S=S.tolist(), free=list(free_g))
        info = dict(status=status, iters=inner_its, outer=len(hist), time_s=time.time() - t0, hist_tail=hist[-3:])
        return U, g, info

    def scaled(self, r, u_idx, is_p, dA):
        """force rows -> equivalent pressure |R| / A_node (Pa); film rows -> |R| / |J_ii| (Pa)."""
        out = np.abs(r) / dA
        nd = u_idx[~is_p] // 4
        out[~is_p] = np.abs(r[~is_p]) / self.An[nd]
        return out

    def global_row_jac(self, U, g, J, aux, u_idx, film):
        """d(fan, Fz, Mx, My)/d(u) at fixed globals."""
        c = self.cfg
        nu = len(u_idx)
        pos = -np.ones(4 * self.N, int)
        pos[u_idx] = np.arange(nu)
        C = np.zeros((4, nu))
        # fan row
        if film and len(self.sn):
            Qt = aux["Qs"].sum()
            h = 1e-6
            kp = c["port_dp"] / c["port_Q"] ** 2
            dfan = (fan_p(Qt + h, c["V"], c["fan"], c["fan_pscale"], c["fan_qscale"])
                    - fan_p(Qt - h, c["V"], c["fan"], c["fan_pscale"], c["fan_qscale"])) / (2 * h) - 2 * kp * abs(Qt)
            dQz, dQp = self._dQ
            for cols, vals in ((4 * self.sn + 2, dQz), (4 * self.sn + 3, dQp)):
                pc_ = pos[cols]
                ok = pc_ >= 0
                np.add.at(C[0], pc_[ok], -dfan * vals[ok])
        # deck rows from boundary rows of J
        cw = self.to_world(self.com_d[None, :], g)[0]
        xb = U[self.bi, :3] - cw
        nb = len(self.bi)
        Tb = np.zeros((3, 3 * nb))
        Tb[0, 2::3] = -1.0
        Tb[1, 1::3] = xb[:, 2]
        Tb[1, 2::3] = -xb[:, 1]
        Tb[2, 0::3] = -xb[:, 2]
        Tb[2, 2::3] = xb[:, 0]
        brows = (4 * self.bi[:, None] + np.arange(3)[None, :]).ravel()
        Jb = J[brows][:, u_idx]
        C[1:4] = (sp.csr_matrix(Tb) @ Jb).toarray()
        if len(self.tie_node):
            Dw = aux["Dw"]
            for t, nd in enumerate(self.tie_node):
                d = Dw[t] - cw
                Tt = np.array([[0, 0, 1.0], [0, -d[2], d[1]], [d[2], 0, -d[0]]])
                rows = 4 * nd + np.arange(3)
                Jt = J[rows][:, u_idx].toarray()   # contains membrane + tie terms
                # only the tie part belongs to the deck: recompute tie Jacobian
                x = U[nd, :3]
                Jtie = np.zeros((3, 3))
                for k in range(3):
                    e = np.zeros(3)
                    e[k] = 1e-7
                    Jtie[:, k] = (self.tie_kernel(x + e, Dw[t], self.tie_L[t] * self._tie_scale)
                                  - self.tie_kernel(x - e, Dw[t], self.tie_L[t] * self._tie_scale)) / 2e-7
                cols = pos[4 * nd + np.arange(3)]
                C[1:4][:, cols] += Tt @ Jtie
        return C

    _tie_scale = 1.0


# --------------------------------------------------------------------------------------
# solve driver
# --------------------------------------------------------------------------------------
def solve(config=None, warm=None, model=None):
    """config: dict (see default_config()).  Returns a JSON-serialisable results dict.
    warm: (U, g) from a previous solve on the same mesh (skips staging)."""
    cfg = merge(default_config(), config or {})
    t0 = time.time()
    M = model or Model(cfg)
    if model is not None:
        M.cfg = cfg
        M.build_deck()
    log = []
    pose_keys = {"H": 1, "tx": 2, "ty": 3}
    free_pose = [pose_keys[k] for k in cfg["free_pose"]]
    has_src = len(M.sn) > 0
    if warm is None:
        s = cfg["V"] / 12
        pb0 = cfg["pb0"] or 0.9 * 1020 * s * s * cfg["fan_pscale"]
        U, g = M.initial_state(cfg["H0"] * 1e-3, pb0)
        # stage 1: membrane + contact, no film, fixed p_b and pose
        U, g, inf = M.newton(U, g, film=False, free_g=[], label="membrane")
        log.append(("membrane", inf["status"], inf["iters"], round(inf["time_s"], 1)))
        # tie continuation (fixed globals)
        if len(M.tie_node):
            d0 = np.linalg.norm(U[M.tie_node, :3] - M.to_world(M.tie_D, g), axis=1)
            sc0 = max(1.0, float((d0 / M.tie_L).max()) * 1.02)
            nst = max(2, int(math.ceil(math.log(sc0) / math.log(1.35))))
            for sc in np.geomspace(sc0, 1.0, nst + 1)[1:]:
                M._tie_scale = sc
                U, g, inf = M.newton(U, g, film=False, free_g=[], tie_scale=sc, label=f"tie x{sc:.2f}")
                log.append((f"tie {sc:.2f}", inf["status"], inf["iters"], round(inf["time_s"], 1)))
            M._tie_scale = 1.0
        # stage 2: free p_b + pose without film (sealed equilibrium), stage 3 with film
        if has_src:
            U, g, inf = M.newton(U, g, film=True, free_g=[], label="film")
            log.append(("film", inf["status"], inf["iters"], round(inf["time_s"], 1)))
    else:
        U, g = warm[0].copy(), warm[1].copy()
    film = has_src
    free = ([0] if has_src else []) + free_pose
    if not has_src:   # sealed: p_b = shut-off minus nothing
        g[0] = fan_p(0.0, cfg["V"], cfg["fan"], cfg["fan_pscale"], cfg["fan_qscale"])
    if cfg.get("coupling", "outer") == "outer":
        U, g, inf = M.solve_outer(U, g, film, free, label="coupled")
    else:
        U, g, inf = M.newton(U, g, film=film, free_g=free, label="coupled")
    log.append(("coupled", inf["status"], inf["iters"], round(inf["time_s"], 1)))
    res = postprocess(M, U, g, film)
    res["solver"] = dict(log=log, status=inf["status"], total_time_s=round(time.time() - t0, 1),
                         nodes=M.N, triangles=M.nt, unknowns=int(len(M.dof_index(film)) + len(free)),
                         hist_tail=inf["hist_tail"],
                         area_check_m2=[float(v) for v in M.area_check])
    if hasattr(M, "_Kcond"):
        res["solver"]["condensed_jacobian"] = M._Kcond
    res["config"] = cfg
    res["_state"] = (U, g)
    res["_model"] = M
    return res


def postprocess(M, U, g, film):
    c = M.cfg
    R, aux = M.residual(U, g, film)
    G, gi = M.global_rows(U, g, R, aux)
    pc = aux["pc"]
    gap = U[:, 2] - M.tp
    Fc_node = pc * M.An
    Fc = float(Fc_node.sum())
    # film load (vertical) = sum over triangles of p_f * n_z
    tri = M.tri
    X = U[tri, :3]
    n = 0.5 * np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0])
    pf_tri = U[tri, 3].mean(1) if film else np.zeros(M.nt)
    F_film = float((pf_tri * n[:, 2]).sum())
    Qs = aux["Qs"]
    Qh = [float(Qs[M.sh == k].sum()) for k in range(M.n_src_groups)]
    Qt = float(Qs.sum())
    A_holes = sum(math.pi * (d * 1e-3 / 2) ** 2 for (_, _, d) in c["holes"])
    delta = c["contact"]["delta"]
    incontact = pc > 1.0
    on_floor = gap < 0.5e-3
    A_c = float(M.An[incontact].sum())
    A_fp = float(M.An[on_floor].sum())
    free = M.free_node
    imin = np.argmin(np.where(free, gap, np.inf))
    xy_w = U[:, :2]
    # gap at holes
    hole_gaps = []
    for k in range(M.n_holes):
        nd = M.sn[M.sh == k]
        hole_gaps.append(dict(min_mm=float(gap[nd].min() * 1e3), mean_mm=float(gap[nd].mean() * 1e3),
                              max_mm=float(gap[nd].max() * 1e3),
                              p_f_rim_mean_Pa=float(U[nd, 3].mean()), Q_Ls=Qh[k] * 1e3))
    padn = M.tp > 0
    pad = None
    if padn.any():
        pad = dict(min_clearance_mm=float(gap[padn].min() * 1e3), mean_clearance_mm=float(gap[padn].mean() * 1e3),
                   contact_force_N=float(Fc_node[padn].sum()))
    # plan size: deck ridge outline and the sheet, world xy
    allxy = np.vstack([xy_w, M.to_world(M.Bd, g)[:, :2]])
    span = allxy.max(0) - allxy.min(0)
    outline_w = M.to_world(M.Bd, g)
    Vv = c["V"]
    s = Vv / 12
    floats = (Fc < 0.01 * M.W) and (gap[free].min() > delta)
    # vertical balance check: floor reaction = film + contact + p_b * hole area (jets)
    floor = F_film + Fc + g[0] * A_holes
    r_mat = np.hypot(M.Xm[:, 0], M.Xm[:, 1])
    ic = int(np.argmin(r_mat))
    x_axis = np.abs(M.Xm[:, 1]) < 1e-9
    prof = np.argsort(M.Xm[x_axis, 0])
    xi = np.where(x_axis)[0][prof]
    res = dict(
        name=c["name"], V=Vv, W_g=c["W_g"],
        p_b_Pa=float(g[0]), Q_Ls=Qt * 1e3, Q_per_hole_Ls=[q * 1e3 for q in Qh],
        fan_current_A_unverified=fan_current(Qt, Vv, c["fan_qscale"]),
        fan_operating_point=dict(x_Q_over_Qmax=Qt / (28.5e-3 * s * c["fan_qscale"])),
        lip_bottom_height_mm=dict(centre=float(g[1] * 1e3), min=float(outline_w[:, 2].min() * 1e3),
                                  max=float(outline_w[:, 2].max() * 1e3)),
        pitch_deg_front_up=float(math.degrees(g[2])), roll_deg_right_up=float(-math.degrees(g[3])),
        footprint_area_cm2_gap_lt_0p5mm=A_fp * 1e4, contact_area_cm2=A_c * 1e4,
        contact_force_N=Fc, contact_force_frac_W=Fc / M.W,
        film_lift_N=F_film, jet_lift_N_pb_Ahole=g[0] * A_holes, W_N=M.W,
        vertical_balance_floor_over_W=floor / M.W,
        min_gap_mm=float(gap[imin] * 1e3), min_gap_at_mm=[float(U[imin, 0] * 1e3), float(U[imin, 1] * 1e3)],
        min_gap_material_mm=[float(M.Xm[imin, 0] * 1e3), float(M.Xm[imin, 1] * 1e3)],
        gap_at_holes=hole_gaps, pad=pad,
        p_f_max_Pa=float(U[:, 3].max()), p_f_min_Pa=float(U[:, 3].min()),
        plan_size_mm=[float(span[0] * 1e3), float(span[1] * 1e3)],
        rule3a_margin_mm=float(400 - span.max() * 1e3),
        sheet_puff_past_ridge_mm=dict(
            x=float((np.abs(U[:, 0]).max() - M.to_world(M.Bd, g)[:, 0].max()) * 1e3),
            y=float((np.abs(U[:, 1]).max() - M.to_world(M.Bd, g)[:, 1].max()) * 1e3)),
        bag_depth_below_lip_mm=float((g[1] - U[:, 2].min()) * 1e3),
        floats=bool(floats),
        float_margin=(dict(min_gap_mm=float(gap[free].min() * 1e3)) if floats else
                      dict(contact_force_N=Fc, contact_frac_W=Fc / M.W)),
        centre=dict(gap_mm=float(gap[ic] * 1e3), p_f_Pa=float(U[ic, 3]), contact_p_Pa=float(pc[ic]),
                    p_f_mean_r_lt_30mm_Pa=float(U[r_mat < 0.03, 3].mean())),
        tie_tension_N=[float(np.linalg.norm(t)) for t in aux["Rt"]],
        deck_residual=dict(fan_Pa=float(G[0]), Fz_N=float(G[1]), Mx_Nm=float(G[2]), My_Nm=float(G[3])),
        profile_y0=dict(x_mm=(U[xi, 0] * 1e3).tolist(), z_mm=(U[xi, 2] * 1e3).tolist(),
                        p_f_Pa=U[xi, 3].tolist(), gap_mm=(gap[xi] * 1e3).tolist(),
                        p_contact_Pa=pc[xi].tolist()),
    )
    return res


# --------------------------------------------------------------------------------------
# plots
# --------------------------------------------------------------------------------------
def plot_maps(res, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.tri as mtri
    M = res["_model"]
    U, g = res["_state"]
    gap = (U[:, 2] - M.tp) * 1e3
    T = mtri.Triangulation(U[:, 0] * 1e3, U[:, 1] * 1e3, M.tri)
    pc = M.contact_p(U[:, 2])
    fig, ax = plt.subplots(1, 3, figsize=(17, 5.6))
    ol = M.to_world(M.Bd, g) * 1e3
    lg = np.log10(np.clip(gap, 1e-3, 100))
    lv = np.linspace(-3, 2, 41)
    a0 = ax[0].tricontourf(T, lg, levels=lv, cmap="viridis")
    cb = fig.colorbar(a0, ax=ax[0], ticks=[-3, -2, -1, 0, 1, 2])
    cb.ax.set_yticklabels(["0.001", "0.01", "0.1", "1", "10", "100"])
    cb.set_label("gap to floor (mm, log)")
    a1 = ax[1].tricontourf(T, U[:, 3], levels=40, cmap="magma")
    fig.colorbar(a1, ax=ax[1]).set_label("film pressure p_f (Pa)")
    a2 = ax[2].tricontourf(T, pc, levels=40, cmap="Blues")
    fig.colorbar(a2, ax=ax[2]).set_label("contact pressure (Pa)")
    for a, t in zip(ax, ("gap", "film pressure", "floor contact")):
        a.plot(np.r_[ol[:, 0], ol[0, 0]], np.r_[ol[:, 1], ol[0, 1]], "w--", lw=0.8)
        a.plot(np.r_[ol[:, 0], ol[0, 0]], np.r_[ol[:, 1], ol[0, 1]], "k:", lw=0.8)
        for (hx, hy, hd) in M.cfg["holes"]:
            a.add_patch(plt.Circle((hx, hy), hd / 2, fill=False, color="r", lw=0.8))
        a.set_aspect("equal")
        a.set_title(f"{res['name']} {res['V']} V: {t}")
        a.set_xlabel("x (mm, + right)")
        a.set_ylabel("y (mm, + front)")
    fig.suptitle(f"p_b={res['p_b_Pa']:.0f} Pa  Q={res['Q_Ls']:.2f} L/s  lip {res['lip_bottom_height_mm']['centre']:.1f} mm  "
                 f"contact {res['contact_force_N']:.2f} N  floats={res['floats']}  (dashed: ridge outline)"
                 + (f"\n{res['plot_note']}" if res.get("plot_note") else "")
                 + (f"\nsolver NOT converged ({res['solver']['status']}): last iterate, not an equilibrium"
                    if res.get("solver", {}).get("status", "converged") != "converged" else ""))
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def plot_side(results, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(3, 1, figsize=(12, 11), gridspec_kw=dict(height_ratios=[1, 1, 0.8]))
    for res in results:
        M = res["_model"]
        U, g = res["_state"]
        for j, (axis, lab) in enumerate(((1, "y = 0 section (x across)"), (0, "x = 0 section (y fore-aft)"))):
            sel = np.abs(M.Xm[:, axis]) < 1e-9
            o = np.argsort(M.Xm[sel, 1 - axis])
            P = U[sel][o]
            ln, = ax[j].plot(P[:, 1 - axis] * 1e3, P[:, 2] * 1e3, "-", lw=1.2, label=f"{res['name']} {res['V']} V")
            # the attachment chord (deck lip underside, through the two end nodes of the section)
            ax[j].plot([P[0, 1 - axis] * 1e3, P[-1, 1 - axis] * 1e3], [P[0, 2] * 1e3, P[-1, 2] * 1e3], ":",
                       color=ln.get_color(), lw=0.9)
            ax[j].set_title(lab + "  (dotted chord: sheet attachment at the lip)")
            if j == 0:
                ax[2].plot(P[:, 0] * 1e3, P[:, 3], "-", color=ln.get_color(), lw=1.2,
                           label=f"{res['name']} {res['V']} V (p_b {res['p_b_Pa']:.0f} Pa)")
    ax[2].axhline(0, color="k", lw=0.8)
    ax[2].set_xlabel("x (mm), y = 0 section")
    ax[2].set_ylabel("film pressure p_f (Pa)")
    ax[2].set_title("film pressure under the sheet along y = 0 (material section)")
    ax[2].legend(fontsize=7, ncol=3)
    for j in range(2):
        ax[j].axhline(0, color="k", lw=0.8)
        ax[j].axvline(166.6, color="gray", ls=":", lw=0.8)
        ax[j].axvline(-166.6, color="gray", ls=":", lw=0.8)
        ax[j].axvline(200, color="r", ls="--", lw=0.8)
        ax[j].axvline(-200, color="r", ls="--", lw=0.8)
        ax[j].set_aspect("equal")
        ax[j].set_xlabel("mm (red dashed: rule 3a 400 mm box half-width; dotted: ridge)")
        ax[j].set_ylabel("z above floor (mm)")
        ax[j].legend(fontsize=7, ncol=3)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


# --------------------------------------------------------------------------------------
# benchmark / validation configs
# --------------------------------------------------------------------------------------
def ring_holes(n, r, d, start=0.0):
    return [[r * math.cos(math.radians(start + 360 * k / n)), r * math.sin(math.radians(start + 360 * k / n)), d]
            for k in range(n)]


BENCH = {
    "B1": dict(holes=[[100.0, 0.0, 24.0], [-100.0, 0.0, 24.0]], ties=[], W_g=2641.0),
    "B2": dict(holes=ring_holes(6, 100.0, 16.0), ties=[], W_g=2641.0),
    "B3": dict(holes=ring_holes(6, 80.0, 16.0), ties=[[35, 35, 25], [-35, 35, 25], [-35, -35, 25], [35, -35, 25]],
               W_g=2641.0),
    "B4": dict(holes=[[100.0, 0.0, 24.0], [-100.0, 0.0, 24.0]], ties=[], W_g=2730.0),
    "B5": dict(holes=ring_holes(6, 80.0, 16.0), ties=[[35, 35, 25], [-35, 35, 25], [-35, -35, 25], [35, -35, 25]],
               W_g=1700.0),
}


def axisym_config(V, flowing):
    A_deck = 0.330 * 0.320 - 5e-3 * (2 * 0.330 + 2 * 0.320) / 3 - (4 - math.pi) * 0.010 ** 2
    Ra = math.sqrt(A_deck / math.pi) * 1e3
    cfg = dict(name=("AX-ring" if flowing else "AX-sealed"), attach=["circle", Ra, Ra + 65.0], holes=[],
               ring_sources=([[100.0, 2, 24.0, 0.62]] if flowing else []),
               W_g=26.8 / GRAV * 1e3, com=[0.0, 0.0, 20.1], V=V, fan="linear",
               rho=1.20, mu=1.81e-5, film=dict(inertia=False), free_pose=["H"])
    return cfg


def jsonable(res):
    return {k: v for k, v in res.items() if not k.startswith("_")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default="B1", help="B1..B5, AX-sealed, AX-ring, or 'none' with --config")
    ap.add_argument("--V", type=float, nargs="+", default=[12.2], help="supply volts (several = warm-started sweep)")
    ap.add_argument("--h", type=float, default=None, help="core mesh size (mm), default 5")
    ap.add_argument("--config", help="JSON file merged over the case config")
    ap.add_argument("--fit-holes", action="store_true", help="refit the CFD hole law and exit")
    ap.add_argument("--out", help="write results JSON here")
    ap.add_argument("--maps", help="write gap / p_f / contact PNG for the LAST voltage here")
    ap.add_argument("--side", help="write the side-view PNG here")
    ap.add_argument("--maps-V", type=float, default=None, help="voltage of the run drawn by --maps (default: last)")
    ap.add_argument("--states", help="directory: save each run's state (U, g, config) as <name>_<V>V.npz")
    ap.add_argument("--from-states", nargs="+", help="state .npz files: rebuild and draw --side / --maps, no solve")
    ap.add_argument("--note", help="with --from-states: extra line under the --maps title")
    ap.add_argument("-v", type=int, default=1, help="verbosity 0/1/2")
    a = ap.parse_args()
    if a.from_states:
        outs = []
        for fpath in a.from_states:
            z = np.load(fpath, allow_pickle=False)
            cfg = json.loads(str(z["cfg"]))
            M = Model(cfg)
            r = postprocess(M, z["U"], z["g"], len(M.sn) > 0)
            r["_model"], r["_state"] = M, (z["U"], z["g"])
            r["plot_note"] = a.note
            outs.append(r)
        if a.side:
            plot_side(outs, a.side)
        if a.maps:
            plot_maps(outs[-1], a.maps)
        return
    if a.fit_holes:
        print(json.dumps(fit_hole_law(), indent=1))
        return
    base = {}
    if a.case in BENCH:
        base = dict(BENCH[a.case], name=a.case)
    elif a.case.startswith("AX"):
        base = axisym_config(a.V[0], a.case == "AX-ring")
    if a.config:
        base = merge(base, json.load(open(a.config)))
    if a.h:
        base = merge(base, dict(mesh=dict(h=a.h)))
    base["verbose"] = a.v
    outs = []
    warm = None
    model = None
    for V in a.V:
        cfg = merge(base, dict(V=V))
        r = solve(cfg, warm=warm, model=model)
        warm, model = r["_state"], r["_model"]
        outs.append(r)
        if a.states:
            os.makedirs(a.states, exist_ok=True)
            np.savez(os.path.join(a.states, f"{r['name']}_h{cfg.get('mesh', {}).get('h', 5.0):g}_{V:g}V.npz"),
                     U=r["_state"][0], g=r["_state"][1], cfg=json.dumps(r["config"], default=float))
        j = jsonable(r)
        j.pop("profile_y0", None)
        j.pop("config", None)
        print(json.dumps({k: j[k] for k in ("name", "V", "p_b_Pa", "Q_Ls", "lip_bottom_height_mm", "contact_force_N",
                                            "min_gap_mm", "floats", "plan_size_mm")}, indent=None))
        print("   solver:", r["solver"]["log"], r["solver"]["total_time_s"], "s")
    if a.out:
        with open(a.out, "w") as f:
            json.dump([jsonable(r) for r in outs], f, indent=1, default=float)
    if a.maps:
        pick = [r for r in outs if a.maps_V is not None and abs(r["V"] - a.maps_V) < 1e-9] or outs[-1:]
        plot_maps(pick[0], a.maps)
    if a.side:
        plot_side(outs, a.side)


if __name__ == "__main__":
    main()
