#!/usr/bin/env python3
"""skirt3d_sc.py (shootout_com0 copy of donut_3d/skirt3d_a_trim.py + pillow_3d retry + time budget) -- 3-D quasi-static fluid-structure model of the taped plastic-sheet
PILLOW skirt (blower race build), implementation "A".

    python skirt3d_a.py --help
    python skirt3d_a.py --cases B1 --volts 12.2                # one case, prints a summary
    python skirt3d_a.py --cases B1,B2,B3,B4,B5 --volts 12.2,11.0,9.9 --jobs 2 --out results/results.json
    python skirt3d_a.py --validate                             # axisymmetric-equivalent check vs first_principles_model.py
    python skirt3d_a.py --convergence                          # mesh / floor-grid study on B1 at 12.2 V
    python skirt3d_a.py --plots results/results.json           # maps + side views from saved fields

From Python:  from skirt3d_a import solve, benchmark;  res = solve(benchmark("B1", 11.0))

Units inside: SI (m, Pa, N, kg).  Config and reports use mm / g / L/s where marked.

Method (two scales; outer root-find on the bag pressure)
--------------------------------------------------------
GLOBAL  sheet = unstructured CST triangles on the flat 480 x 470 sheet minus a 13 mm wrap per side
        (the free sheet, a 454 x 444 rectangle in sheet coordinates); its edge is pinned to the deck
        ridge outline at z = -10.84 (deck frame).  Mid-side runs map 1:1; the last ~92 mm of each
        side towards a corner is crammed onto the ridge corner arc (a parcel fold).
        Green strain, St Venant-Kirchhoff plane stress, tension-field (wrinkling) law
        (taut if S2 > 0, slack if e1 <= 0, else uniaxial E e1 n1 n1).  No bending except the PLA
        wear pad (membrane E_pad t_pad + E t, no wrinkling, plus a cotangent-Laplacian plate
        bending energy D = E t^3/12(1-nu^2)).  Follower pressure p_b on the bag side, p_f(x,y)
        (from the floor grid) under downward-facing triangles, gravity, frictionless penalty floor,
        tension-only tie cords.  Rigid deck with 3 DOF (height, roll, pitch; x, y, yaw held),
        loaded by p_b x ridge area, the sheet's edge forces, the ties and W_deck at the COM.
        Solved by explicit dynamic relaxation with fictitious (stiffness-scaled) masses and
        kinetic damping.
LOCAL   2 mm Cartesian floor grid.  Sheet heights z_g, the projected membrane tension tensor and
        the material coordinates are rasterised from the near-floor triangles.  Cells with
        z_g < 3 mm carry film-pressure unknowns, cells with z_g < 2 mm also carry the membrane gap
        h; cells with larger gaps are lumped by connected component: the one touching the grid edge
        is ambient (p = 0), enclosed ones are plenums with one pressure each.
        Membrane:  T:grad grad h - div grad(D lap h) = p_b + w - p_f - p_c(h)  (softplus contact)
        Film:      finite-volume Reynolds, face law  dp = 12 mu D q / h^3 + 1/2 rho alpha q|q| phi,
                   phi = max(0, 1/h_dn^2 - 1/h_up^2) (accelerating only; no recovery)
        Holes:     throat pressure per hole; orifice (C_o A_h) from the bag; rim faces (lengths
                   scaled to pi d) carry the CFD-fitted curtain + near-field viscous law
                   (hole_law.json from hole_law_fit.py) with the local rim gap and local p_f.
        Fan:       p_b = fan(V, sum Q) - port loss.
        Solved together by pseudo-transient continuation (squeeze-film + membrane damping) and
        Newton with an assembled sparse Jacobian (per-face finite differences).
OUTER   for a held p_b the global + local solves (1-2 film-feedback passes, film field under-
        relaxed) give Q(p_b); Q rises with p_b and the fan's p(Q) falls, so
        r = fan_p(Q(p_b)) - p_b has one root in [1.1 W / A_att, shut-off]: Illinois regula falsi
        to |r| < 3 Pa (or a 4 Pa bracket: then Q jumps there, a lift-off threshold).

All assumptions are listed in ASSUMPTIONS below and copied into every result.
"""
import argparse
import json
import math
import os
import sys
import time

if __name__ == "__main__":
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(_v, "1")

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy import ndimage
from scipy.spatial import Delaunay

RHO, MU, G = 1.20, 1.81e-5, 9.81
HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.join(HERE, "..", "research")
Z_ATT = -0.01084          # m, ridge bottom = rib bottoms (deck frame, top face z = 0)

ASSUMPTIONS = [
    "W (2641 g etc.) is the whole craft incl. sheet and pad; the deck system carries W - free sheet - pad.",
    "COM height 20.1 mm above the deck top face (estimate from geometry_spec.json, not measured).",
    "Free sheet = 480 x 470 minus a 13.0 mm wrap per side (taped up the 10.84 mm lip and round the ridge): 60.4 mm free past the ridge at mid-side.",
    "Sheet edge pinned on the ridge outline (edge + 1.6 mm) at z = -10.84; the corners are a crammed parcel fold (last 92/97 mm of each side onto the ~35 mm corner arc). No self-contact.",
    "LDPE 76 um, E 180 MPa, nu 0.45, 70 g/m^2, linear (SVK) up to any strain; tension-field wrinkling; no bending.",
    "Wear pad Dia 140 x 0.48 PLA, E 3.5 GPa, nu 0.35, 9.15 g, bonded to the sheet centre (laminate, no wrinkling).",
    "Floor flat, frictionless, rigid; film conductance floor h_min = 10 um (sheet-on-floor roughness; assumed, it only sets how sealed patches equilibrate, leak < 1e-4 L/s).",
    "Rigid deck: height, roll, pitch free; x, y, yaw held (horizontal forces assumed reacted / symmetric).",
    "Bag pressure uniform (no jet impingement from the port on the sheet); port loss 8 Pa at 13 L/s ~ Q^2.",
    "Fan (real): p/pmax = 1 - 0.757x - 0.251x^3.74, x = Q/Qmax, pmax 1020 (V/12)^2 Pa, Qmax 28.5 (V/12) L/s (blower_curve.md digitised).",
    "Fan current I = 3.30 (V/12)^2 (0.55 + 0.45 x) A: the free-air figure is from the datasheet; the shape vs flow is an UNVERIFIED assumption (no power curve found).",
    "Hole law: orifice C_o + curtain C_c(h/d, Re_g) + near-field viscous excess, fitted to the 2-D axisymmetric OpenFOAM sweep (k-omega SST, parallel land); the film grid then supplies the land itself.",
    "Film inertia: alpha_e = 1.1 on accelerating faces only, no pressure recovery (eta_r = 0), per CFD (no recovery at small gaps).",
    "Near-hole sub-ambient suction ring (CFD: -1.36 x 1/2 rho v_rim^2 for Re_g > ~730) is NOT applied to the sheet (reported only).",
    "Quasi-static: no flutter, no dynamic skirt modes, no surface roughness, no air compressibility.",
    "Contact: softplus penalty k_c = 5e8 Pa/m (local), 2e8 Pa/m (global).",
]

CFG_DEFAULT = dict(
    name="custom",
    geometry="deck",              # "deck" (real ridge outline) | "circle" (validation)
    R_a_mm=181.4, L_mm=246.4,     # circle geometry only: attach radius, free sheet radius
    holes=[(-100.0, 0.0, 24.0), (100.0, 0.0, 24.0)],   # (x, y, d) mm, sheet/deck coordinates
    ring=None,                    # validation: dict(r_mm, N, d_mm, Cd, law) smeared ring source
    pad=dict(d=140.0, t=0.48, E=3.5e9, nu=0.35, mass_g=9.15),
    ties=[],                      # (x, y, cord_length) mm; sheet point (x,y) to deck rib bottom (x,y,-10.84)
    tie_EA=500.0,                 # N, cord axial stiffness (unverified; only matters when taut)
    sheet=dict(Lx=480.0, Ly=470.0, wrap=13.0, t_um=76.0, E=180e6, nu=0.45, gsm=70.0),
    W_g=2641.0, com_mm=(3.7, -1.7, 20.1),
    V=12.2, fan="real", fan_p_scale=1.0, fan_q_scale=1.0,
    hole_law_file=os.path.join(HERE, "results", "hole_law.json"),
    alpha_e=1.1,
    mesh_mm=8.0, grid_mm=2.0, grid_half_mm=210.0,
    H0_mm=92.0,                   # initial lip height guess
    start="sit",                  # local film start: "sit" (sheet on floor) | "float" (+0.3 mm)
    max_outer=12, relax=0.6,
    dr_tol=2e-3, dr_maxit=60000,
    verbose=1,
)


def benchmark(case, V, **over):
    """the shared benchmark cases."""
    c = dict(CFG_DEFAULT, name=f"{case}@{V:.1f}V", V=V)
    six = lambda r, d: [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), d) for a in range(0, 360, 60)]
    ties4 = [(sx * 35.0, sy * 35.0, 25.0) for sx in (1, -1) for sy in (1, -1)]
    if case == "B1":
        pass
    elif case == "B2":
        c["holes"] = six(100.0, 16.0)
    elif case == "B3":
        c["holes"] = six(80.0, 16.0); c["ties"] = ties4
    elif case == "B4":
        c["W_g"] = 2730.0
    elif case == "B5":
        c["holes"] = six(80.0, 16.0); c["ties"] = ties4; c["W_g"] = 1700.0
    else:
        raise ValueError(case)
    c.update(over)
    return c


def validation_config(V, **over):
    """axisymmetric equivalent of first_principles_model.py defaults (law 'full', straight fan)."""
    A_deck = 0.330 * 0.320 - 5e-3 * (2 * 0.330 + 2 * 0.320) / 3 - (4 - math.pi) * 0.010 ** 2
    R_a = math.sqrt(A_deck / math.pi) * 1e3
    c = dict(CFG_DEFAULT, name=f"VAL@{V:.1f}V", V=V, geometry="circle", R_a_mm=R_a, L_mm=R_a + 65.0,
             holes=[], ring=dict(r_mm=100.0, N=2, d_mm=24.0, Cd=0.62), fan="line",
             W_g=26.8 / G * 1e3, com_mm=(0.0, 0.0, 20.1))
    c["pad"] = dict(c["pad"], mass_g=0.48e-3 * 1240 * math.pi * 0.07 ** 2 * 1e3)
    c["sheet"] = dict(c["sheet"], gsm=76e-6 * 920 * 1e3)
    c.update(over)
    return c


# ----------------------------------------------------------------------------------------- fan
def fan_p(Q, cfg):
    """bag pressure available at flow Q (m^3/s), port loss included.  Returns (p, dp/dQ)."""
    s = cfg["V"] / 12.0
    k = 8.0 / 0.013 ** 2
    if cfg["fan"] == "line":
        p0, q0 = 1020.0 * s * s, 28.5e-3 * s
        return p0 * (1 - Q / q0) - k * Q * Q, -p0 / q0 - 2 * k * Q
    pm = 1020.0 * s * s * cfg["fan_p_scale"]
    qm = 28.5e-3 * s * cfg["fan_q_scale"]
    x = max(Q, 0.0) / qm
    p = pm * (1 - 0.757 * x - 0.251 * x ** 3.74) - k * Q * Q
    dp = pm * (-0.757 - 0.251 * 3.74 * x ** 2.74) / qm - 2 * k * Q
    return p, dp


def fan_current(Q, cfg):
    s = cfg["V"] / 12.0
    x = max(Q, 0.0) / (28.5e-3 * s * cfg["fan_q_scale"])
    return 3.30 * s * s * cfg["fan_p_scale"] * (0.55 + 0.45 * min(x, 1.0))


# ------------------------------------------------------------------------------------ hole law
class HoleLaw:
    def __init__(self, path):
        d = json.load(open(path))
        self.form = d["law"]["form"]
        self.par = d["law"]["par"]
        if self.form == "hd":
            self.Co, self.ci, self.cp, self.x0, self.s, self.lam, self.Re0 = self.par
        else:
            self.Co, self.c0, self.c1, self.Re0, self.lam = self.par
        self.suction = d.get("suction")
        self.src = path

    def cc(self, Re, x):
        if self.form == "hd":
            return (self.ci + self.cp * np.exp(-np.log(x / self.x0) ** 2 / (2 * self.s ** 2))) * np.sqrt(np.tanh(Re / self.Re0))
        return self.c0 + (self.c1 * np.tanh(Re / self.Re0) if self.form == "re" else 0.0)

    def rim(self, dp, h, l, d):
        """flow through rim face(s) of length l at gap h for throat-to-cell drop dp (vectorised)."""
        h = np.maximum(h, 1e-7)
        x = h / d
        Cc = np.full(np.shape(dp), 0.7)
        B = 6 * MU * self.lam * d / (l * h ** 3)
        ad = np.abs(dp)
        for _ in range(10):
            A = 0.5 * RHO / (np.maximum(Cc, 0.02) * l * h) ** 2
            Q = 2 * ad / (B + np.sqrt(B * B + 4 * A * ad))
            Cc = self.cc(RHO * Q / (l * MU) + 1e-9, x)
        return np.sign(dp) * Q

    def orifice(self, dp, d):
        Ah = math.pi * d * d / 4
        c = 0.5 * RHO / (self.Co * Ah) ** 2
        Ro = 1e3
        return 2 * dp / (Ro + np.sqrt(Ro * Ro + 4 * c * np.abs(dp)))

    def total_dp(self, Q, d, h):
        """bag-to-land drop of a single hole with uniform rim gap h (no land), for reports."""
        Ah = math.pi * d * d / 4
        Re = RHO * Q / (math.pi * d * MU)
        Cc = float(self.cc(Re + 1e-9, h / d))
        return 0.5 * RHO * Q * Q * (1 / (self.Co * Ah) ** 2 + 1 / (max(Cc, .02) * math.pi * d * h) ** 2) + 6 * MU * Q * self.lam / (math.pi * h ** 3)


def fp_ring_dp(Q, hbar, ring):
    """first_principles_model.py 'full' law (smeared ring), returns dp."""
    N, d, Cd, r = ring["N"], ring["d_mm"] * 1e-3, ring["Cd"], ring["r_mm"] * 1e-3
    A_h = N * math.pi * d * d / 4
    hb = max(hbar, 1e-7)
    A_c = N * math.pi * d * hb
    R_s = max(d / 2 * 1.5, 2 * math.pi * r / N / 4)
    return 0.5 * RHO * (Q / Cd) ** 2 * (1 / A_h ** 2 + 1 / A_c ** 2) + 6 * MU * (Q / N) * math.log(R_s / (d / 2)) / (math.pi * hb ** 3)


# ------------------------------------------------------------------------------------ geometry
def ridge_outline():
    g = json.load(open(os.path.join(RESEARCH, "geometry_spec.json")))
    P = np.array(g["deck"]["ridge_outline_polyline"]["points"], float) * 1e-3
    return P


def poly_area_centroid(P):
    x, y = P[:, 0], P[:, 1]
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    cr = x * y1 - x1 * y
    A = cr.sum() / 2
    return A, np.array([((x + x1) * cr).sum() / (6 * A), ((y + y1) * cr).sum() / (6 * A)])


class Geometry:
    """sheet reference domain + map of its edge onto the deck attach line."""

    def __init__(self, cfg):
        self.cfg = cfg
        sh = cfg["sheet"]
        if cfg["geometry"] == "circle":
            self.kind = "circle"
            self.L = cfg["L_mm"] * 1e-3
            self.Ra = cfg["R_a_mm"] * 1e-3
            self.A_att = math.pi * self.Ra ** 2
            self.c_att = np.zeros(2)
            self.outline = np.c_[self.Ra * np.cos(np.linspace(0, 2 * np.pi, 361)), self.Ra * np.sin(np.linspace(0, 2 * np.pi, 361))]
        elif cfg.get("sheet_poly") is not None:
            # donut_3d patch: free-sheet material outline given as a convex CCW polygon (mm, sheet
            # coordinates = deck xy when flat); each edge point is taped at the CLOSEST ridge point.
            self.kind = "poly"
            self.poly = np.asarray(cfg["sheet_poly"], float) * 1e-3
            self.outline = ridge_outline()
            self.A_att, self.c_att = poly_area_centroid(self.outline)
            A = self.poly
            B = np.roll(A, -1, axis=0)
            e = B - A
            n = np.c_[e[:, 1], -e[:, 0]]
            n /= np.linalg.norm(n, axis=1)[:, None]
            self.pe_A, self.pe_n = A, n
            self.pe_c = (n * A).sum(1)              # n . x <= c inside
            R = self.outline
            self.rA, self.rB = R, np.roll(R, -1, axis=0)
        else:
            self.kind = "deck"
            self.ax = sh["Lx"] / 2e3 - sh["wrap"] * 1e-3
            self.ay = sh["Ly"] / 2e3 - sh["wrap"] * 1e-3
            self.outline = ridge_outline()
            self.A_att, self.c_att = poly_area_centroid(self.outline)
            P = self.outline
            seg = np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1)
            self.s = np.r_[0, np.cumsum(seg)]
            self.Pc = np.vstack([P, P[:1]])
            self.tc = 0.130

    # outline point at arc length s (periodic)
    def _at(self, s):
        S = self.s[-1]
        s = np.mod(s, S)
        return np.c_[np.interp(s, self.s, self.Pc[:, 0]), np.interp(s, self.s, self.Pc[:, 1])]

    def _s_of_side(self, side, t):
        """arc length of the outline point on a side (+x,-x,+y,-y) at tangential coordinate t."""
        P = self.Pc
        if side in ("+x", "-x"):
            sel = P[:, 0] > 0 if side == "+x" else P[:, 0] < 0
            key = 1
        else:
            sel = P[:, 1] > 0 if side == "+y" else P[:, 1] < 0
            key = 0
        best = None
        for k in range(len(P) - 1):
            if not (sel[k] and sel[k + 1]):
                continue
            a, b = P[k, key], P[k + 1, key]
            if (a - t) * (b - t) <= 0 and a != b:
                f = (t - a) / (b - a)
                best = self.s[k] + f * (self.s[k + 1] - self.s[k])
                break
        return best

    # ---- donut_3d patch: polygon helpers
    def closest_ridge(self, X):
        X = np.atleast_2d(X)
        out = np.zeros_like(X)
        A, B = self.rA, self.rB
        d = B - A
        L2 = (d * d).sum(1)
        for k0 in range(0, len(X), 512):
            P = X[k0:k0 + 512]
            t = np.clip(((P[:, None, :] - A[None]) * d[None]).sum(2) / L2[None], 0, 1)
            Q = A[None] + t[..., None] * d[None]
            dd = ((Q - P[:, None, :]) ** 2).sum(2)
            j = np.argmin(dd, axis=1)
            out[k0:k0 + 512] = Q[np.arange(len(P)), j]
        return out

    def poly_inside(self, P, margin):
        """signed distance (convex polygon) > margin."""
        sd = (self.pe_c[None] - P @ self.pe_n.T).min(1)
        return sd > margin

    def ray_dist(self, U):
        """distance from the origin to the polygon edge along unit directions U (n,2)."""
        nu = U @ self.pe_n.T
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(nu > 1e-12, self.pe_c[None] / nu, np.inf)
        return t.min(1)

    def boundary_points(self, hm, brk_deg=20.0):
        """resample the polygon at ~hm, keeping the vertices where it turns by > brk_deg."""
        A = self.poly
        n = len(A)
        e = np.roll(A, -1, axis=0) - A
        ang = np.degrees(np.arctan2(e[:, 1], e[:, 0]))
        turn = np.abs((ang - np.roll(ang, 1) + 180) % 360 - 180)
        keep = np.where(turn > brk_deg)[0]
        if len(keep) == 0:
            keep = np.array([0])
        pts = []
        for a, b in zip(keep, np.r_[keep[1:], keep[0] + n]):
            idx = [k % n for k in range(a, b + 1)]
            seg = A[idx]
            sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(seg, axis=0), axis=1))]
            m = max(1, int(round(sl[-1] / hm)))
            s = np.linspace(0, sl[-1], m + 1)[:-1]
            pts.append(np.c_[np.interp(s, sl, seg[:, 0]), np.interp(s, sl, seg[:, 1])])
        return np.vstack(pts)

    def _s_corner(self, sx, sy):
        P = self.Pc[:-1]
        k = int(np.argmax(sx * P[:, 0] + sy * P[:, 1]))
        return self.s[k]

    def attach_xy(self, X):
        """map sheet-edge reference points X (n,2) to attach points on the outline (n,2)."""
        if self.kind == "circle":
            th = np.arctan2(X[:, 1], X[:, 0])
            return np.c_[self.Ra * np.cos(th), self.Ra * np.sin(th)]
        if self.kind == "poly":
            return self.closest_ridge(X)
        out = np.zeros_like(X)
        S = self.s[-1]
        for n, (x, y) in enumerate(X):
            onx = abs(abs(x) - self.ax) < 1e-9
            if onx:
                side = "+x" if x > 0 else "-x"
                t, tmax = y, self.ay
            else:
                side = "+y" if y > 0 else "-y"
                t, tmax = x, self.ax
            if abs(t) <= self.tc:
                s = self._s_of_side(side, t)
            else:
                sgn = 1 if t > 0 else -1
                s0 = self._s_of_side(side, sgn * self.tc)
                if side in ("+x", "-x"):
                    sx, sy = (1 if side == "+x" else -1), sgn
                else:
                    sx, sy = sgn, (1 if side == "+y" else -1)
                s1 = self._s_corner(sx, sy)
                ds = (s1 - s0 + S / 2) % S - S / 2
                u = (abs(t) - self.tc) / (tmax - self.tc)
                s = s0 + u * ds
            out[n] = self._at(np.array([s]))[0]
        return out


# ---------------------------------------------------------------------------------------- mesh
class Mesh:
    def __init__(self, cfg, geo):
        hm = cfg["mesh_mm"] * 1e-3
        pts = []
        if geo.kind == "circle":
            L = geo.L
            nb = int(math.ceil(2 * math.pi * L / hm))
            th = np.linspace(0, 2 * np.pi, nb, endpoint=False)
            bnd = np.c_[L * np.cos(th), L * np.sin(th)]
            inside = lambda P, m: np.hypot(P[:, 0], P[:, 1]) < L - m
        elif geo.kind == "poly":
            bnd = geo.boundary_points(hm)
            inside = lambda P, m: geo.poly_inside(P, m)
        else:
            ax, ay = geo.ax, geo.ay
            nx, ny = int(math.ceil(2 * ax / hm)), int(math.ceil(2 * ay / hm))
            xs, ys = np.linspace(-ax, ax, nx + 1), np.linspace(-ay, ay, ny + 1)
            bnd = np.vstack([np.c_[xs, np.full_like(xs, -ay)], np.c_[xs, np.full_like(xs, ay)],
                             np.c_[np.full(ny - 1, -ax), ys[1:-1]], np.c_[np.full(ny - 1, ax), ys[1:-1]]])
            inside = lambda P, m: (np.abs(P[:, 0]) < ax - m) & (np.abs(P[:, 1]) < ay - m)
        # hexagonal lattice
        R = 0.26
        dy = hm * math.sqrt(3) / 2
        rows = np.arange(-R, R + dy, dy)
        lat = []
        for k, y in enumerate(rows):
            xs = np.arange(-R, R + hm, hm) + (hm / 2 if k % 2 else 0)
            lat.append(np.c_[xs, np.full_like(xs, y)])
        lat = np.vstack(lat)
        lat = lat[inside(lat, 0.45 * hm)]
        circles = []      # (cx, cy, r, kind, index)
        holes = [(x * 1e-3, y * 1e-3, d * 1e-3) for (x, y, d) in cfg["holes"]]
        pad_r = cfg["pad"]["d"] / 2e3 if cfg["pad"] else 0
        keep = np.ones(len(lat), bool)
        extra = []
        self.hole_nodes = []
        if pad_r > 0:
            r = np.hypot(lat[:, 0], lat[:, 1])
            keep &= np.abs(r - pad_r) > 0.4 * hm
            n = int(math.ceil(2 * math.pi * pad_r / hm))
            th = np.linspace(0, 2 * np.pi, n, endpoint=False)
            extra.append(np.c_[pad_r * np.cos(th), pad_r * np.sin(th)])
        for (hx, hy, d) in holes:
            r = np.hypot(lat[:, 0] - hx, lat[:, 1] - hy)
            hl = min(hm, math.pi * d / 16)
            keep &= r > d / 2 + 0.6 * hl
            n = max(16, int(math.ceil(math.pi * d / hl)))
            th = np.linspace(0, 2 * np.pi, n, endpoint=False)
            ring1 = np.c_[hx + d / 2 * np.cos(th), hy + d / 2 * np.sin(th)]
            r2 = d / 2 + 0.8 * hl
            n2 = max(16, int(math.ceil(2 * math.pi * r2 / hl)))
            th2 = np.linspace(0, 2 * np.pi, n2, endpoint=False) + np.pi / n2
            ring2 = np.c_[hx + r2 * np.cos(th2), hy + r2 * np.sin(th2)]
            r = np.hypot(lat[:, 0] - hx, lat[:, 1] - hy)
            keep &= r > r2 + 0.55 * hl
            extra.append(ring1); extra.append(ring2)
        for (tx, ty, _) in cfg["ties"]:
            r = np.hypot(lat[:, 0] - tx * 1e-3, lat[:, 1] - ty * 1e-3)
            keep &= r > 0.5 * hm
            extra.append(np.array([[tx * 1e-3, ty * 1e-3]]))
        lat = lat[keep]
        P = np.vstack([bnd, lat] + extra)
        nb = len(bnd)
        self.X = P
        self.bnd = np.arange(nb)
        tri = Delaunay(P).simplices
        Xe = P[tri]
        a2 = (Xe[:, 1, 0] - Xe[:, 0, 0]) * (Xe[:, 2, 1] - Xe[:, 0, 1]) - (Xe[:, 2, 0] - Xe[:, 0, 0]) * (Xe[:, 1, 1] - Xe[:, 0, 1])
        tri[a2 < 0] = tri[a2 < 0][:, [0, 2, 1]]
        cen = P[tri].mean(1)
        good = np.abs(a2) > 1e-4 * hm * hm
        for (hx, hy, d) in holes:
            good &= np.hypot(cen[:, 0] - hx, cen[:, 1] - hy) > d / 2
        tri = tri[good]
        used = np.unique(tri)
        # drop nodes that only belonged to removed triangles (none expected except hole interiors)
        remap = -np.ones(len(P), int)
        remap[used] = np.arange(len(used))
        self.X = P[used]
        self.tri = remap[tri]
        self.bnd = remap[self.bnd[np.isin(self.bnd, used)]]
        self.N, self.M = len(self.X), len(self.tri)
        # hole rim nodes
        for (hx, hy, d) in holes:
            r = np.hypot(self.X[:, 0] - hx, self.X[:, 1] - hy)
            self.hole_nodes.append(np.where(np.abs(r - d / 2) < 1e-9)[0])
        self.holes = holes
        self.tie_nodes = [int(np.argmin(np.hypot(self.X[:, 0] - tx * 1e-3, self.X[:, 1] - ty * 1e-3))) for (tx, ty, _) in cfg["ties"]]
        Xe = self.X[self.tri]
        D = np.stack([Xe[:, 1] - Xe[:, 0], Xe[:, 2] - Xe[:, 0]], axis=2)   # M,2(comp),2(edge)
        det = D[:, 0, 0] * D[:, 1, 1] - D[:, 0, 1] * D[:, 1, 0]
        self.A0 = 0.5 * det
        inv = np.empty_like(D)
        inv[:, 0, 0] = D[:, 1, 1] / det; inv[:, 1, 1] = D[:, 0, 0] / det
        inv[:, 0, 1] = -D[:, 0, 1] / det; inv[:, 1, 0] = -D[:, 1, 0] / det
        # grad N_a (reference) : N1 = 1 - xi - eta, N2 = xi, N3 = eta ; [xi,eta] = inv @ (X - X1)
        g2 = inv[:, 0, :]; g3 = inv[:, 1, :]
        self.dN = np.stack([-g2 - g3, g2, g3], axis=1)          # M,3,2
        cen = Xe.mean(1)
        self.pad_el = (np.hypot(cen[:, 0], cen[:, 1]) < pad_r) if pad_r > 0 else np.zeros(self.M, bool)
        self.hm = hm
        # node areas (lumped)
        self.An = np.bincount(self.tri.ravel(), np.repeat(self.A0 / 3, 3), self.N)
        self.free = np.ones(self.N, bool)
        self.free[self.bnd] = False


def cot_laplacian(X, tri, sel):
    """cotangent Laplacian (N x N) on the sub-mesh tri[sel] (reference, flat), lumped areas."""
    N = len(X)
    T = tri[sel]
    I, J, V = [], [], []
    for k in range(3):
        i, j, o = T[:, k], T[:, (k + 1) % 3], T[:, (k + 2) % 3]
        u = X[i] - X[o]; v = X[j] - X[o]
        cot = (u * v).sum(1) / np.abs(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0])
        w = 0.5 * cot
        I += [i, j, i, j]; J += [j, i, i, j]; V += [w, w, -w, -w]
    Lm = sp.csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(N, N))
    return Lm


# -------------------------------------------------------------------------- global DR solver
class GlobalModel:
    def __init__(self, cfg, geo, mesh):
        self.cfg, self.geo, self.m = cfg, geo, mesh
        sh = cfg["sheet"]
        t = sh["t_um"] * 1e-6
        m = mesh
        self.Et = np.full(m.M, sh["E"] * t)
        self.nu = np.full(m.M, sh["nu"])
        self.wrinkle = np.ones(m.M, bool)
        pad = cfg["pad"]
        self.pad_mass = 0.0
        if pad:
            tp = pad["t"] * 1e-3
            Etp = pad["E"] * tp
            self.Et[m.pad_el] = Etp + sh["E"] * t
            self.nu[m.pad_el] = (Etp * pad["nu"] + sh["E"] * t * sh["nu"]) / (Etp + sh["E"] * t)
            self.wrinkle[m.pad_el] = False
            self.pad_mass = pad["mass_g"] * 1e-3
            Dp = pad["E"] * tp ** 3 / (12 * (1 - pad["nu"] ** 2))
            Lm = cot_laplacian(m.X, m.tri, m.pad_el)
            pad_nodes = np.unique(m.tri[m.pad_el])
            # interior pad nodes: all their triangles are pad triangles
            nonpad_nodes = np.unique(m.tri[~m.pad_el])
            interior = np.setdiff1d(pad_nodes, nonpad_nodes)
            Apad = np.bincount(m.tri[m.pad_el].ravel(), np.repeat(m.A0[m.pad_el] / 3, 3), m.N)
            Crow = Lm[interior]
            W = sp.diags(1.0 / Apad[interior])
            self.Kb = (Dp * (Crow.T @ W @ Crow)).tocsr()
            self.Dpad = Dp
        else:
            self.Kb = None
            self.Dpad = 0.0
        # donut_3d patch: stiffened band (folded-up corner + tape) along given edge segments
        band = cfg.get("band")
        self.band_el = np.zeros(m.M, bool)
        if band:
            cen = m.X[m.tri].mean(1)
            for (x1, y1, x2, y2) in band["segments"]:
                a = np.array([x1, y1]) * 1e-3; b = np.array([x2, y2]) * 1e-3
                d = b - a
                t = np.clip(((cen - a) @ d) / (d @ d), 0, 1)
                dist = np.linalg.norm(cen - (a + t[:, None] * d), axis=1)
                self.band_el |= dist < band["width_mm"] * 1e-3
            self.band_el &= ~m.pad_el
            self.Et[self.band_el] *= band["factor"]
        # masses for gravity
        gsm = sh["gsm"] * 1e-3
        el_mass = m.A0 * gsm
        if band:
            el_mass[self.band_el] *= band["factor"]
        if pad:
            A_pad = m.A0[m.pad_el].sum()
            el_mass[m.pad_el] += self.pad_mass * m.A0[m.pad_el] / A_pad
        self.mg = np.bincount(m.tri.ravel(), np.repeat(el_mass / 3, 3), m.N)
        self.sheet_mass = float(el_mass.sum() - (self.pad_mass if pad else 0))
        self.W = cfg["W_g"] * 1e-3 * G
        self.W_deck = self.W - G * self.mg.sum()
        self.com = np.array(cfg["com_mm"]) * 1e-3
        # attach points (deck frame)
        Xb = m.X[m.bnd]
        self.att = np.c_[geo.attach_xy(Xb), np.full(len(Xb), Z_ATT)]
        self.ties = [(m.tie_nodes[k], np.array([tx * 1e-3, ty * 1e-3, Z_ATT]), L * 1e-3) for k, (tx, ty, L) in enumerate(cfg["ties"])]
        self.k_floor = 2e8
        # fictitious masses
        k_el = self.Et / (1 - self.nu ** 2) * m.A0 * (m.dN ** 2).sum(2).T     # 3,M
        S = np.bincount(m.tri.T.ravel(), k_el.ravel(), m.N) * 1.0
        S += self.k_floor * m.An
        if self.Kb is not None:
            S += np.abs(self.Kb).sum(1).A1
        for (n, _, _) in self.ties:
            S[n] += cfg["tie_EA"] / 0.025
        self.S = S
        self.mass = 1.2 * S             # dt = 1
        mb = self.mass[m.bnd]
        self.deck_mass = np.array([mb.sum(), (mb * (self.att[:, 1] ** 2 + Z_ATT ** 2)).sum(),
                                   (mb * (self.att[:, 0] ** 2 + Z_ATT ** 2)).sum()]) * 2.0
        self.x = None
        self.q = None
        self._tie_Lcur, self._tie_ramp = None, 0

    # deck pose
    @staticmethod
    def rot(q):
        _, a, b = q
        ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
        Rx = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
        Ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
        return Rx @ Ry

    def to_world(self, P, q):
        return P @ self.rot(q).T + np.array([0, 0, q[0]])

    def initial_shape(self, H_lip):
        """circular-arc meridians from each attach point to a flat footprint (warm start)."""
        m, geo = self.m, self.geo
        q = np.array([H_lip - Z_ATT, 0.0, 0.0])
        X = m.X
        x = np.c_[X, np.zeros(m.N)]
        za = H_lip
        if geo.kind == "circle":
            rho = np.hypot(X[:, 0], X[:, 1]) / geo.L
        elif geo.kind == "poly":
            rr = np.hypot(X[:, 0], X[:, 1])
            U = X / np.maximum(rr, 1e-12)[:, None]
            U[rr < 1e-12] = [1.0, 0.0]
            rho = rr / geo.ray_dist(U)
        else:
            rho = np.maximum(np.abs(X[:, 0]) / geo.ax, np.abs(X[:, 1]) / geo.ay)
        rho = np.maximum(rho, 1e-9)
        Xb = X / rho[:, None]
        Bxy = geo.attach_xy(Xb)
        Lray = np.hypot(Xb[:, 0], Xb[:, 1])
        Xu = Xb / Lray[:, None]
        s_from_c = rho * Lray
        for n in range(m.N):
            L, B, u = Lray[n], Bxy[n], Xu[n]
            # meridian: flat along the reference ray to C = u rc, then a circular arc (tangent to the
            # floor at C) running horizontally from C straight to the attach point B, rising to za
            def arc(rc):
                lh = max(np.hypot(*(B - u * rc)), 1e-6)
                R = (lh ** 2 + za * za) / (2 * za)
                phi = math.atan2(lh, -(za - R))
                if phi < 0:
                    phi += 2 * math.pi
                return R, phi, lh
            lo, hi = 0.0, L
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                R, phi, lh = arc(mid)
                if R * phi - (L - mid) > 0 or lh < 1e-5:
                    hi = mid
                else:
                    lo = mid
            rc = 0.5 * (lo + hi)
            R, phi, lh = arc(rc)
            s = s_from_c[n]
            if s <= rc:
                continue
            ang = min((s - rc) / R, phi)
            C = u * rc
            x[n, :2] = C + (B - C) / lh * R * math.sin(ang)
            x[n, 2] = R - R * math.cos(ang)
        x[m.bnd] = self.to_world(self.att, q)
        self.x, self.q = x, q
        # The warm start leaves tied nodes on the floor, far below their deck anchors (92 mm
        # apart for a 25 mm cord): pulling them in at full stiffness from there throws the deck
        # and diverges (seen on B5). The first relaxation therefore shortens each cord's rest
        # length from its present span to its real length over tie_ramp iterations.
        self._tie_L0 = [float(np.linalg.norm(self.to_world(P[None], q)[0] - x[n])) for (n, P, _) in self.ties]
        self._tie_ramp = int(self.cfg.get("tie_ramp", 8000)) if self.ties else 0
        self._tie_Lcur = None

    # ---- forces
    def element_state(self, x):
        m = self.m
        xe = x[m.tri]
        F = np.einsum('mai,maj->mij', xe, m.dN)          # M,3,2
        C11 = (F[:, :, 0] ** 2).sum(1); C22 = (F[:, :, 1] ** 2).sum(1); C12 = (F[:, :, 0] * F[:, :, 1]).sum(1)
        E11, E22, E12 = 0.5 * (C11 - 1), 0.5 * (C22 - 1), 0.5 * C12
        k = self.Et / (1 - self.nu ** 2)
        S11 = k * (E11 + self.nu * E22); S22 = k * (E22 + self.nu * E11); S12 = k * (1 - self.nu) * E12
        sm = 0.5 * (S11 + S22); sd = np.sqrt(0.25 * (S11 - S22) ** 2 + S12 ** 2)
        s2 = sm - sd
        em = 0.5 * (E11 + E22); ed = np.sqrt(0.25 * (E11 - E22) ** 2 + E12 ** 2)
        e1 = em + ed
        wr = self.wrinkle & (s2 <= 0)
        slack = wr & (e1 <= 0)
        uni = wr & ~slack
        th = 0.5 * np.arctan2(2 * E12, E11 - E22)
        c, s = np.cos(th), np.sin(th)
        su = self.Et * e1
        S11 = np.where(uni, su * c * c, S11); S22 = np.where(uni, su * s * s, S22); S12 = np.where(uni, su * c * s, S12)
        S11[slack] = 0; S22[slack] = 0; S12[slack] = 0
        state = np.where(slack, 0, np.where(uni, 1, 2))
        return F, S11, S22, S12, state

    def forces(self, x, q, p_b, psamp):
        m = self.m
        f = np.zeros((m.N, 3))
        kgeo = np.zeros(m.N)
        nrm = np.zeros((m.N, 3))
        state = np.zeros(m.M, np.int64)
        if psamp is None:
            pf, gx0, gD, use = np.zeros((2, 2)), 0.0, 1.0, False
        else:
            pf, gx0, gD, use = psamp.field, psamp.x0, psamp.D, True
        _mem_forces(x, m.tri, m.dN, m.A0, self.Et, self.nu, self.wrinkle, float(p_b), pf, gx0, gD, use, f, kgeo, nrm, state)
        self._kgeo, self._nrm = kgeo, nrm
        if self.Kb is not None:
            f -= self.Kb @ x
        f[:, 2] -= self.mg * G
        pen = np.minimum(x[:, 2], 0.0)
        fc = -self.k_floor * m.An * pen
        f[:, 2] += fc
        # ties
        tie_f = []
        R = self.rot(q)
        for k, (n, Pd, L) in enumerate(self.ties):
            if self._tie_Lcur is not None:
                L = self._tie_Lcur[k]
            Pw = R @ Pd + np.array([0, 0, q[0]])
            dvec = Pw - x[n]
            dist = np.linalg.norm(dvec)
            T = self.cfg["tie_EA"] * max(dist - L, 0.0) / L
            fn = T * dvec / max(dist, 1e-12)
            f[n] += fn
            tie_f.append((Pw, -fn, T))
        # deck generalised force
        b = m.bnd
        fb = f[b]
        O = np.array([0, 0, q[0]])
        r = x[b] - O
        Ftot = fb.sum(0)
        Mtot = np.cross(r, fb).sum(0)
        nrm = R @ np.array([0, 0, 1.0])
        cpt = R @ np.array([self.geo.c_att[0], self.geo.c_att[1], Z_ATT])
        Fp = p_b * self.geo.A_att * nrm
        Ftot += Fp; Mtot += np.cross(cpt, Fp)
        cw = R @ self.com
        Fw = np.array([0, 0, -self.W_deck])
        Ftot += Fw; Mtot += np.cross(cw, Fw)
        for (Pw, ft, _) in tie_f:
            Ftot += ft; Mtot += np.cross(Pw - O, ft)
        gen = np.array([Ftot[2], Mtot[0], Mtot[1]])
        return f, gen, dict(fc=fc, state=state, tie_T=[t[2] for t in tie_f])

    def relax(self, p_b, psamp, tol=None, maxit=None, verbose=0, fix_deck=False):
        """kinetic-damping dynamic relaxation to static equilibrium.
        Fictitious masses are anisotropic per node: in the surface tangent plane they come from the
        material stiffness; along the node normal from geometric (stress) + active floor + bending +
        tie stiffness, floored at dr_nfrac x the tangential mass (curvature couples the two)."""
        cfg, m = self.cfg, self.m
        tol = tol or cfg["dr_tol"]
        maxit = maxit or cfg["dr_maxit"]
        nfrac = cfg.get("dr_nfrac", 1.0)
        x, q = self.x.copy(), self.q.copy()
        v = np.zeros_like(x)
        vq = np.zeros(3)
        fr = m.free
        mt = self.mass
        kb = np.abs(self.Kb).sum(1).A1 if self.Kb is not None else 0.0
        ktie = np.zeros(m.N)
        for (n, _, L) in self.ties:
            ktie[n] += cfg["tie_EA"] / L
        KE_old = 0.0
        fscale = max(p_b, 50.0) * m.An.mean()
        t0 = time.time()
        res = rf = rrms = rd = np.inf
        resets = 0
        ramp = getattr(self, "_tie_ramp", 0)
        self._tie_ramp = 0                       # only the first relaxation after initial_shape
        for it in range(1, maxit + 1):
            if ramp:
                s = min(it / ramp, 1.0)
                self._tie_Lcur = [L + (L0 - L) * (1 - s) for (_, _, L), L0 in zip(self.ties, self._tie_L0)]
                if s >= 1.0:
                    ramp, self._tie_Lcur = 0, None
            f, gen, aux = self.forces(x, q, p_b, psamp)
            f[~fr] = 0
            nn = self._nrm / np.maximum(np.linalg.norm(self._nrm, axis=1), 1e-30)[:, None]
            kfl = np.where(x[:, 2] < 3e-3, self.k_floor * m.An, 0.0)
            mn = 1.2 * (self._kgeo + kfl + kb + ktie + p_b * m.hm)
            mn = np.minimum(np.maximum(mn, nfrac * mt), mt)
            fn = (f * nn).sum(1)
            a = f / mt[:, None] + (fn * (1 / mn - 1 / mt))[:, None] * nn
            v += a
            if not fix_deck:
                vq += gen / self.deck_mass
            vn = (v * nn).sum(1)
            vt = v - vn[:, None] * nn
            KE = (mt * (vt * vt).sum(1)).sum() + (mn * vn * vn).sum() + (self.deck_mass * vq * vq).sum()
            if KE < KE_old:
                # kinetic damping: peak passed -> back half a step, zero velocities
                x -= 0.5 * v
                q = q - 0.5 * vq
                v[:] = 0; vq[:] = 0
                resets += 1
                x[m.bnd] = self.to_world(self.att, q)
                KE_old = 0.0
                continue
            KE_old = KE
            x += v
            q = q + vq
            x[m.bnd] = self.to_world(self.att, q)
            if it % 50 == 0:
                rf = np.abs(f[fr]).max() / fscale
                rrms = np.sqrt((f[fr] ** 2).sum(1).mean()) / fscale
                rd = 0.0 if fix_deck else max(abs(gen[0]) / self.W, abs(gen[1]) / (self.W * 0.1), abs(gen[2]) / (self.W * 0.1))
                res = max(rrms, 0.1 * rf, rd)
                if not np.isfinite(res):
                    raise FloatingPointError(f"dynamic relaxation diverged at iteration {it} (p_b {p_b:.0f} Pa)")
                if ramp:
                    res = max(res, 10 * tol)      # not converged while cords are still being drawn in
                if verbose >= 2 and it % 2000 == 0:
                    print(f"      DR {it:6d}  res node max {rf:.2e} rms {rrms:.2e} deck {rd:.2e}  H_lip {1e3 * (q[0] + Z_ATT):.2f} mm "
                          f"roll {math.degrees(q[1]):+.3f} pitch {math.degrees(q[2]):+.3f}  resets {resets}  {time.time() - t0:.0f}s", flush=True)
                if res < tol:
                    break
        self.x, self.q = x, q
        f, gen, aux = self.forces(x, q, p_b, psamp)
        return dict(it=it, res=float(res), res_max=float(rf), res_rms=float(rrms), res_deck=float(rd),
                    resets=resets, t=time.time() - t0, gen=gen, aux=aux)


from numba import njit


@njit(cache=True)
def _mem_forces(x, tri, dN, A0, Et, nu, wrinkle, p_b, pf, gx0, gD, use_p, f, kgeo, nrm, state):
    """CST membrane (SVK + tension field) internal forces, follower pressure, geometric-stiffness
    diagonal and area-weighted node normals.  p_low sampled bilinearly from pf at the centroid of
    floor-facing triangles."""
    M = tri.shape[0]
    n = pf.shape[0]
    for e in range(M):
        i0, i1, i2 = tri[e, 0], tri[e, 1], tri[e, 2]
        g1x = g1y = g1z = g2x = g2y = g2z = 0.0
        for k in range(3):
            nd = tri[e, k]
            g1x += x[nd, 0] * dN[e, k, 0]; g1y += x[nd, 1] * dN[e, k, 0]; g1z += x[nd, 2] * dN[e, k, 0]
            g2x += x[nd, 0] * dN[e, k, 1]; g2y += x[nd, 1] * dN[e, k, 1]; g2z += x[nd, 2] * dN[e, k, 1]
        C11 = g1x * g1x + g1y * g1y + g1z * g1z
        C22 = g2x * g2x + g2y * g2y + g2z * g2z
        C12 = g1x * g2x + g1y * g2y + g1z * g2z
        E11 = 0.5 * (C11 - 1); E22 = 0.5 * (C22 - 1); E12 = 0.5 * C12
        kk = Et[e] / (1 - nu[e] * nu[e])
        S11 = kk * (E11 + nu[e] * E22); S22 = kk * (E22 + nu[e] * E11); S12 = kk * (1 - nu[e]) * E12
        st = 2
        if wrinkle[e]:
            sm = 0.5 * (S11 + S22); sd = math.sqrt(0.25 * (S11 - S22) ** 2 + S12 * S12)
            if sm - sd <= 0:
                em = 0.5 * (E11 + E22); ed = math.sqrt(0.25 * (E11 - E22) ** 2 + E12 * E12)
                e1 = em + ed
                if e1 <= 0:
                    S11 = S22 = S12 = 0.0
                    st = 0
                else:
                    th = 0.5 * math.atan2(2 * E12, E11 - E22)
                    c = math.cos(th); s = math.sin(th)
                    su = Et[e] * e1
                    S11 = su * c * c; S22 = su * s * s; S12 = su * c * s
                    st = 1
        state[e] = st
        P0x = g1x * S11 + g2x * S12; P0y = g1y * S11 + g2y * S12; P0z = g1z * S11 + g2z * S12
        P1x = g1x * S12 + g2x * S22; P1y = g1y * S12 + g2y * S22; P1z = g1z * S12 + g2z * S22
        # area vector
        ax_ = x[i1, 0] - x[i0, 0]; ay_ = x[i1, 1] - x[i0, 1]; az_ = x[i1, 2] - x[i0, 2]
        bx_ = x[i2, 0] - x[i0, 0]; by_ = x[i2, 1] - x[i0, 1]; bz_ = x[i2, 2] - x[i0, 2]
        nx = 0.5 * (ay_ * bz_ - az_ * by_); ny = 0.5 * (az_ * bx_ - ax_ * bz_); nz = 0.5 * (ax_ * by_ - ay_ * bx_)
        pl = 0.0
        if use_p and nz > 0:
            cx = (x[i0, 0] + x[i1, 0] + x[i2, 0]) / 3; cy = (x[i0, 1] + x[i1, 1] + x[i2, 1]) / 3
            fi = (cx - gx0) / gD - 0.5; fj = (cy - gx0) / gD - 0.5
            ii = int(math.floor(fi)); jj = int(math.floor(fj))
            if ii < 0: ii = 0
            if ii > n - 2: ii = n - 2
            if jj < 0: jj = 0
            if jj > n - 2: jj = n - 2
            a = min(max(fi - ii, 0.0), 1.0); b = min(max(fj - jj, 0.0), 1.0)
            pl = ((1 - a) * (1 - b) * pf[ii, jj] + a * (1 - b) * pf[ii + 1, jj]
                  + (1 - a) * b * pf[ii, jj + 1] + a * b * pf[ii + 1, jj + 1])
        dp = (p_b - pl) / 3.0
        A = A0[e]
        for k in range(3):
            nd = tri[e, k]
            d0 = dN[e, k, 0]; d1 = dN[e, k, 1]
            f[nd, 0] += -A * (P0x * d0 + P1x * d1) - dp * nx
            f[nd, 1] += -A * (P0y * d0 + P1y * d1) - dp * ny
            f[nd, 2] += -A * (P0z * d0 + P1z * d1) - dp * nz
            kg = A * (S11 * d0 * d0 + 2 * S12 * d0 * d1 + S22 * d1 * d1)
            if kg > 0:
                kgeo[nd] += kg
            nrm[nd, 0] += nx; nrm[nd, 1] += ny; nrm[nd, 2] += nz


# ------------------------------------------------------------------------------- floor grid
class FloorGrid:
    def __init__(self, cfg):
        self.D = cfg["grid_mm"] * 1e-3
        half = cfg["grid_half_mm"] * 1e-3
        self.n = int(round(2 * half / self.D))
        self.x0 = -half
        self.xc = self.x0 + (np.arange(self.n) + 0.5) * self.D
        self.shape = (self.n, self.n)
        self.p = np.zeros(self.shape)

    def sampler(self, field):
        D, x0, n = self.D, self.x0, self.n

        def f(x, y):
            fi = (x - x0) / D - 0.5
            fj = (y - x0) / D - 0.5
            i = np.clip(np.floor(fi).astype(int), 0, n - 2)
            j = np.clip(np.floor(fj).astype(int), 0, n - 2)
            a = np.clip(fi - i, 0, 1); b = np.clip(fj - j, 0, 1)
            return ((1 - a) * (1 - b) * field[i, j] + a * (1 - b) * field[i + 1, j]
                    + (1 - a) * b * field[i, j + 1] + a * b * field[i + 1, j + 1])
        f.field, f.x0, f.D = np.ascontiguousarray(field, dtype=float), float(x0), float(D)
        return f

    def rasterise(self, gm, zmax=0.03):
        """lowest downward-facing sheet surface over each cell: z, tension tensor, material coords."""
        m = gm.m
        x = gm.x
        F, S11, S22, S12, state = gm.element_state(x)
        xe = x[m.tri]
        a = 0.5 * np.cross(xe[:, 1] - xe[:, 0], xe[:, 2] - xe[:, 0])
        J = np.linalg.norm(a, axis=1) / m.A0
        sel = (a[:, 2] > 0) & (xe[:, :, 2].min(1) < zmax)
        idx = np.where(sel)[0]
        if len(idx) == 0:
            raise RuntimeError("no sheet within %.0f mm of the floor (sheet lifted clear or diverged)" % (zmax * 1e3))
        P = xe[idx]
        D, x0, n = self.D, self.x0, self.n
        lo = np.floor((P[:, :, :2].min(1) - x0) / D - 0.5).astype(int)
        hi = np.ceil((P[:, :, :2].max(1) - x0) / D - 0.5).astype(int)
        K = int(max((hi - lo).max() + 1, 1))
        K = min(K, 12)
        cells, tris, bary = [], [], []
        x1, y1 = P[:, 0, 0], P[:, 0, 1]
        e1x, e1y = P[:, 1, 0] - x1, P[:, 1, 1] - y1
        e2x, e2y = P[:, 2, 0] - x1, P[:, 2, 1] - y1
        det = e1x * e2y - e2x * e1y
        ok = np.abs(det) > 1e-14
        for di in range(K):
            for dj in range(K):
                i = lo[:, 0] + di; j = lo[:, 1] + dj
                cx = x0 + (i + 0.5) * D; cy = x0 + (j + 0.5) * D
                px, py = cx - x1, cy - y1
                with np.errstate(divide="ignore", invalid="ignore"):
                    l2 = (px * e2y - e2x * py) / det
                    l3 = (e1x * py - px * e1y) / det
                l1 = 1 - l2 - l3
                ins = ok & (l1 >= -1e-9) & (l2 >= -1e-9) & (l3 >= -1e-9) & (i >= 0) & (i < n) & (j >= 0) & (j < n)
                w = np.where(ins)[0]
                cells.append(i[w] * n + j[w]); tris.append(w); bary.append(np.c_[l1[w], l2[w], l3[w]])
        cells = np.concatenate(cells); tris = np.concatenate(tris); bary = np.vstack(bary)
        z = (bary * P[tris, :, 2]).sum(1)
        order = np.lexsort((z, cells))
        cells, tris, bary, z = cells[order], tris[order], bary[order], z[order]
        first = np.r_[True, cells[1:] != cells[:-1]]
        cells, tris, bary, z = cells[first], tris[first], bary[first], z[first]
        g = dict()
        zg = np.full(n * n, np.inf)
        zg[cells] = z
        el = idx[tris]
        # projected membrane stress  sigma = F S F^T / J (3x3), xy block
        Fe = F[el]
        S = np.zeros((len(el), 2, 2))
        S[:, 0, 0] = S11[el]; S[:, 1, 1] = S22[el]; S[:, 0, 1] = S[:, 1, 0] = S12[el]
        sig = np.einsum('mij,mjk,mlk->mil', Fe, S, Fe) / J[el][:, None, None]
        T = np.zeros((n * n, 3))
        T[cells, 0] = sig[:, 0, 0]; T[cells, 1] = sig[:, 0, 1]; T[cells, 2] = sig[:, 1, 1]
        Xr = np.full((n * n, 2), np.nan)
        Xe = m.X[m.tri[el]]
        Xr[cells] = (bary[:, :, None] * Xe).sum(1)
        self.zg = zg.reshape(n, n)
        self.T = T.reshape(n, n, 3)
        self.Xr = Xr.reshape(n, n, 2)
        # holes (deformed rim nodes)
        hole = -np.ones((n, n), int)
        self.hole_info = []
        XX, YY = np.meshgrid(self.xc, self.xc, indexing="ij")
        for k, nodes in enumerate(m.hole_nodes):
            c = x[nodes].mean(0)
            r = np.hypot(x[nodes, 0] - c[0], x[nodes, 1] - c[1]).mean()
            ins = np.hypot(XX - c[0], YY - c[1]) < r
            if not ins.any():
                ii = np.unravel_index(np.argmin(np.hypot(XX - c[0], YY - c[1])), (n, n))
                ins[ii] = True
            hole[ins & (hole < 0)] = k
            self.hole_info.append(dict(c=c, r=r, z=float(c[2]), d=m.holes[k][2]))
        self.hole = hole
        pad_r = gm.cfg["pad"]["d"] / 2e3 if gm.cfg["pad"] else 0.0
        rr = np.hypot(self.Xr[:, :, 0], self.Xr[:, :, 1])
        self.pad = np.nan_to_num(rr, nan=1.0) < pad_r
        self.rref = rr
        # weight per area
        sh = gm.cfg["sheet"]
        self.w = np.full((n, n), sh["gsm"] * 1e-3 * G)
        if pad_r > 0:
            self.w[self.pad] += gm.pad_mass * G / (math.pi * pad_r ** 2)
        self.Dpad = gm.Dpad


# -------------------------------------------------------------------------- local film solver
def softplus(x):
    return np.where(x > 30, x, np.log1p(np.exp(np.minimum(x, 30))))


def sigmoid(x):
    return 0.5 * (1 + np.tanh(0.5 * x))


class LocalSolver:
    Z_F, Z_N = 3e-3, 2e-3          # film / membrane-unknown thresholds
    DELTA = 0.2e-6                 # softplus width
    HMIN = 10e-6                   # conductance floor: effective sheet-on-floor roughness gap (assumed)
    KC = 5e8                       # contact stiffness Pa/m
    TMIN = 1.0                     # N/m

    def __init__(self, grid, cfg, law, rigid=None):
        """rigid: dict(W=N, Mx=N m, My=N m) (whole-craft weight and its moments about the world
        z axis).  When a plenum exists, three more unknowns (heave, roll, pitch increments of the
        deck) shift every fixed height in the window and three rows close the craft's vertical
        force and moment balance on the floor here: a plenum can carry the weight with no contact,
        where the global relaxation with a frozen film field has no restoring force."""
        self.g, self.cfg, self.law = grid, cfg, law
        n = grid.n
        D = grid.D
        zg = grid.zg
        hole = grid.hole
        nonhole = hole < 0
        film = nonhole & (zg < self.Z_F)
        memb = nonhole & (zg < self.Z_N)
        lump = nonhole & ~film
        lab, nl = ndimage.label(lump)
        edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])
        amb = set(int(e) for e in edge if e > 0)
        plen = [l for l in range(1, nl + 1) if l not in amb]
        self.film, self.memb, self.lump, self.lab = film, memb, lump, lab
        N = n * n
        fl = film.ravel(); mb = memb.ravel()
        self.h_cells = np.where(mb)[0]
        self.f_cells = np.where(fl)[0]
        nh, nf = len(self.h_cells), len(self.f_cells)
        nc = len(plen)
        self.ring = cfg.get("ring")
        nk = 1 if self.ring else len(grid.hole_info)
        self.nh, self.nf, self.nc, self.nk = nh, nf, nc, nk
        self.rig = rigid if (rigid is not None and nc > 0 and not self.ring) else None
        nr = 3 if self.rig else 0
        self.nr = nr
        self.i_f = nh
        self.i_c = nh + nf
        self.i_k = nh + nf + nc
        self.i_r = nh + nf + nc + nk
        self.i_b = self.i_r + nr
        self.nu = self.i_b + 1
        hcol = -np.ones(N, int); hcol[self.h_cells] = np.arange(nh)
        node = -np.ones(N, int); node[self.f_cells] = self.i_f + np.arange(nf)
        labr = lab.ravel()
        for c, l in enumerate(plen):
            node[labr == l] = self.i_c + c
        if not self.ring:
            hr = hole.ravel()
            for k in range(nk):
                node[hr == k] = self.i_k + k
        self.hcol, self.node, self.plen = hcol, node, plen
        zr = zg.ravel()
        self.hfix = np.minimum(np.where(np.isfinite(zr), zr, 1.0), self.Z_F)
        self.hraw = np.minimum(np.where(np.isfinite(zr), zr, 1.0), 0.05)
        # faces
        I = np.arange(N).reshape(n, n)
        pa = np.r_[I[:-1, :].ravel(), I[:, :-1].ravel()]
        pb = np.r_[I[1:, :].ravel(), I[:, 1:].ravel()]
        nhr = nonhole.ravel()
        isf = nhr[pa] & nhr[pb] & (fl[pa] | fl[pb])
        self.fa, self.fb = pa[isf], pb[isf]
        # rim faces
        hr = hole.ravel()
        rim_a, rim_b, rim_k = [], [], []
        if not self.ring:
            m1 = (hr[pa] >= 0) & nhr[pb]
            m2 = (hr[pb] >= 0) & nhr[pa]
            rim_a = np.r_[pa[m1], pb[m2]]          # hole cell
            rim_b = np.r_[pb[m1], pa[m2]]          # neighbour cell
            rim_k = hr[rim_a]
            cnt = np.bincount(rim_k, minlength=nk)
            dks = np.array([h["d"] for h in grid.hole_info])
            self.rim_l = np.pi * dks[rim_k] / np.maximum(cnt[rim_k], 1)
            self.rim_d = dks[rim_k]
            self.hole_d = dks
            self.rim_cnt = cnt
        self.rim_a, self.rim_b, self.rim_k = np.asarray(rim_a, int), np.asarray(rim_b, int), np.asarray(rim_k, int)
        # smeared ring (validation)
        if self.ring:
            rr = grid.rref.ravel()
            r0 = self.ring["r_mm"] * 1e-3
            band = np.where(np.abs(np.nan_to_num(rr, nan=9) - r0) <= D)[0]
            self.ring_cells = band
            self.ring_w = np.full(len(band), 1.0 / len(band))
        # membrane operator
        self._build_membrane()
        self.w = grid.w.ravel()[self.h_cells]
        if self.rig:
            XX, YY = np.meshgrid(grid.xc, grid.xc, indexing="ij")
            # height shift of a deck increment (dz, a, b): dz + a y - b x  (rot(q) = Rx(a) Ry(b))
            self.B = np.c_[np.ones(N), YY.ravel(), -XX.ravel()]
            nm = np.ones(N); nm[self.h_cells] = 0.0
            self.Gm = np.asarray(self._Opm @ (nm[:, None] * self.B))       # nh x 3
            self.A_ref, self.L_ref = 0.01, 0.1
            self.cells_p = np.where(self.node >= 0)[0]                     # cells whose pressure acts on the floor
            self.cm_r = self.cfg.get("ptc_cm", 1e4) * D * D * np.array([nh, (self.B[self.h_cells, 1] ** 2).sum() / self.L_ref,
                                                                       (self.B[self.h_cells, 2] ** 2).sum() / self.L_ref]) / self.A_ref
        self.pb_set = None
        self._perm = None

    def _build_membrane(self):
        g = self.g
        n, D = g.n, g.D
        N = n * n
        I = np.arange(N).reshape(n, n)

        def shift(di, dj):
            ii = np.clip(np.arange(n)[:, None] + di, 0, n - 1)
            jj = np.clip(np.arange(n)[None, :] + dj, 0, n - 1)
            return sp.csr_matrix((np.ones(N), (I.ravel(), I[ii, jj].ravel())), shape=(N, N))
        E, Wm, Nn, S = shift(1, 0), shift(-1, 0), shift(0, 1), shift(0, -1)
        NE, NW, SE, SW = shift(1, 1), shift(-1, 1), shift(1, -1), shift(-1, -1)
        Id = sp.identity(N, format="csr")
        Dxx = (E - 2 * Id + Wm) / D ** 2
        Dyy = (Nn - 2 * Id + S) / D ** 2
        Dxy = (NE - SE - NW + SW) / (4 * D * D)
        Lap = Dxx + Dyy
        T = g.T.reshape(N, 3)
        Txx = sp.diags(T[:, 0] + self.TMIN); Txy = sp.diags(T[:, 1]); Tyy = sp.diags(T[:, 2] + self.TMIN)
        Db = sp.diags(np.where(g.pad.ravel(), g.Dpad, 0.0))
        Op = (Txx @ Dxx + 2 * Txy @ Dxy + Tyy @ Dyy - Lap @ Db @ Lap).tocsr()
        # full field H = Pm h + c
        zr = g.zg.ravel()
        c = np.minimum(np.where(np.isfinite(zr), zr, 0.05), 0.05)
        rows, cols, vals = [], [], []
        mb = self.h_cells
        rows.append(mb); cols.append(np.arange(self.nh)); vals.append(np.ones(self.nh))
        c[mb] = 0.0
        hr = g.hole.ravel()
        if not self.ring:
            for k in range(self.nk):
                hk = np.where(hr == k)[0]
                rimc = np.unique(self.rim_b[self.rim_k == k])
                if len(rimc) == 0:
                    continue
                ins = self.hcol[rimc]
                cval = np.where(ins < 0, c[rimc], 0.0).mean()
                c[hk] = cval
                for cell in hk:
                    u = ins[ins >= 0]
                    rows.append(np.full(len(u), cell)); cols.append(u); vals.append(np.full(len(u), 1.0 / len(rimc)))
        Pm = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, self.nh))
        Opm = Op[mb]
        self._Opm = Opm
        self.Kmem = (Opm @ Pm).tocsr()
        self.cmem = Opm @ c

    # ---- pieces
    def heff(self, h):
        return self.DELTA * softplus(h / self.DELTA) + self.HMIN

    def dheff(self, h):
        return sigmoid(h / self.DELTA)

    def pc(self, h):
        return self.KC * self.DELTA * softplus(-h / self.DELTA)

    def dpc(self, h):
        return -self.KC * sigmoid(-h / self.DELTA)

    def film_q(self, dp, ha, hb):
        D = self.g.D
        hf = 0.5 * (ha + hb)
        R = 12 * MU * D / hf ** 3
        fwd = dp >= 0
        hu = np.where(fwd, ha, hb); hd = np.where(fwd, hb, ha)
        phi = np.maximum(0.0, 1 / hd ** 2 - 1 / hu ** 2)
        c = 0.5 * RHO * self.cfg["alpha_e"] * phi
        s = np.sqrt(R * R + 4 * c * np.abs(dp))
        return 2 * dp / (R + s) * D

    def residual(self, u, jac=True, dt=None, uold=None):
        nh = self.nh
        h = u[:nh]
        he = self.heff(h)
        dhe = self.dheff(h)
        p_b = u[self.i_b]
        Pfull = np.zeros(self.nu + 1)
        Pfull[:self.nu] = u
        # map node -1 -> index nu (fixed 0)
        def pidx(nd):
            return np.where(nd < 0, self.nu, nd)
        R = np.zeros(self.nu)
        rows, cols, vals = [], [], []

        def add(r, c, v):
            ok = (r >= 0) & (r != self.i_b) & (c >= 0) & (c < self.nu)
            rows.append(r[ok]); cols.append(c[ok]); vals.append(v[ok])

        rig = self.rig is not None
        if rig:
            rv = u[self.i_r:self.i_r + 3]
            shf = self.B @ rv                       # height shift of every fixed cell
            ir = self.i_r + np.arange(3)
        else:
            shf = np.zeros(len(self.hfix))
        # ---------------- membrane rows
        hc = self.h_cells
        pcell = u[self.node[hc]]
        F = self.Kmem @ h + self.cmem - p_b - self.w + pcell + self.pc(h)
        if rig:
            F = F + self.Gm @ rv
        R[:nh] = -F
        if jac:
            Jm = -self.Kmem - sp.diags(self.dpc(h))
            Jm = Jm.tocoo()
            rows.append(Jm.row); cols.append(Jm.col); vals.append(Jm.data)
            ar = np.arange(nh)
            rows.append(ar); cols.append(self.node[hc]); vals.append(-np.ones(nh))
            rows.append(ar); cols.append(np.full(nh, self.i_b)); vals.append(np.ones(nh))
            if rig:
                for k3 in range(3):
                    rows.append(ar); cols.append(np.full(nh, ir[k3])); vals.append(-self.Gm[:, k3])
        # ---------------- film faces
        a, b = self.fa, self.fb
        na, nb = self.node[a], self.node[b]
        ca, cb = self.hcol[a], self.hcol[b]
        ha = np.where(ca >= 0, he[np.maximum(ca, 0)], np.maximum(self.hfix[a] + shf[a], self.HMIN))
        hb = np.where(cb >= 0, he[np.maximum(cb, 0)], np.maximum(self.hfix[b] + shf[b], self.HMIN))
        pa, pb = Pfull[pidx(na)], Pfull[pidx(nb)]
        dp = pa - pb
        Q = self.film_q(dp, ha, hb)
        np.add.at(R, na[na >= 0], Q[na >= 0])
        np.add.at(R, nb[nb >= 0], -Q[nb >= 0])
        if jac:
            ep = 1e-3 + 1e-6 * np.abs(dp)
            dQp = (self.film_q(dp + ep, ha, hb) - self.film_q(dp - ep, ha, hb)) / (2 * ep)
            eh = 1e-4 * ha
            dQa = (self.film_q(dp, ha + eh, hb) - self.film_q(dp, ha - eh, hb)) / (2 * eh)
            eh = 1e-4 * hb
            dQb = (self.film_q(dp, ha, hb + eh) - self.film_q(dp, ha, hb - eh)) / (2 * eh)
            if rig:
                # fixed-height faces move with the deck increment
                ga = np.where(ca < 0, dQa, 0.0)[:, None] * self.B[a] + np.where(cb < 0, dQb, 0.0)[:, None] * self.B[b]
                for rr, sgn in ((na, 1.0), (nb, -1.0)):
                    for k3 in range(3):
                        add(rr, np.full(len(rr), ir[k3]), sgn * ga[:, k3])
            dQa = np.where(ca >= 0, dQa * dhe[np.maximum(ca, 0)], 0.0)
            dQb = np.where(cb >= 0, dQb * dhe[np.maximum(cb, 0)], 0.0)
            for rr, sgn in ((na, 1.0), (nb, -1.0)):
                add(rr, na, sgn * dQp)
                add(rr, nb, -sgn * dQp)
                add(rr, np.where(ca >= 0, ca, -1), sgn * dQa)
                add(rr, np.where(cb >= 0, cb, -1), sgn * dQb)
        # ---------------- holes
        Qtot = 0.0
        dQtot = {}
        if not self.ring and self.nk:
            ra, rb, rk = self.rim_a, self.rim_b, self.rim_k
            nt = self.i_k + rk
            nn = self.node[rb]
            cn = self.hcol[rb]
            # he is empty when the whole sheet has lifted clear (no film cells): every rim is then a raw gap
            he_c = he[np.maximum(cn, 0)] if he.size else np.zeros(len(cn))
            hs = np.where(cn >= 0, he_c, np.maximum(self.hraw[rb] + shf[rb], self.HMIN))
            pt = u[nt]
            pn = Pfull[pidx(nn)]
            dps = pt - pn
            l, d = self.rim_l, self.rim_d
            Qs = self.law.rim(dps, hs, l, d)
            np.add.at(R, nt, Qs)
            np.add.at(R, nn[nn >= 0], -Qs[nn >= 0])
            if jac:
                ep = 1e-3 + 1e-5 * np.abs(dps)
                dQp = (self.law.rim(dps + ep, hs, l, d) - self.law.rim(dps - ep, hs, l, d)) / (2 * ep)
                eh = 1e-4 * hs
                dQh = (self.law.rim(dps, hs + eh, l, d) - self.law.rim(dps, hs - eh, l, d)) / (2 * eh)
                if rig:
                    gr = np.where(cn < 0, dQh, 0.0)[:, None] * self.B[rb]
                    for rr, sgn in ((nt, 1.0), (nn, -1.0)):
                        for k3 in range(3):
                            add(rr, np.full(len(rr), ir[k3]), sgn * gr[:, k3])
                dQh = np.where(cn >= 0, dQh * dhe[np.maximum(cn, 0)], 0.0)
                hcn = np.where(cn >= 0, cn, -1)
                for rr, sgn in ((nt, 1.0), (nn, -1.0)):
                    add(rr, nt, sgn * dQp)
                    add(rr, nn, -sgn * dQp)
                    add(rr, hcn, sgn * dQh)
            # orifices
            for k in range(self.nk):
                dpo = p_b - u[self.i_k + k]
                d = self.hole_d[k]
                Qo = float(self.law.orifice(np.array([dpo]), d)[0])
                eo = 1e-3 + 1e-6 * abs(dpo)
                dQo = float((self.law.orifice(np.array([dpo + eo]), d) - self.law.orifice(np.array([dpo - eo]), d))[0] / (2 * eo))
                R[self.i_k + k] -= Qo
                Qtot += Qo
                dQtot[self.i_k + k] = -dQo
                dQtot[self.i_b] = dQtot.get(self.i_b, 0.0) + dQo
                if jac:
                    add(np.array([self.i_k + k]), np.array([self.i_k + k]), np.array([dQo]))
                    add(np.array([self.i_k + k]), np.array([self.i_b]), np.array([-dQo]))
        if self.ring:
            iq = self.i_k
            Qr = u[iq]
            rc = self.ring_cells
            w = self.ring_w
            nn = self.node[rc]
            cn = self.hcol[rc]
            hs = np.where(cn >= 0, he[np.maximum(cn, 0)], self.hfix[rc])
            pn = Pfull[pidx(nn)]
            hbar = float((w * hs).sum()); pbar = float((w * pn).sum())
            np.add.at(R, nn[nn >= 0], -Qr * w[nn >= 0])
            dpr = fp_ring_dp(Qr, hbar, self.ring)
            R[iq] = (p_b - pbar - dpr)
            Qtot = Qr
            dQtot[iq] = 1.0
            if jac:
                add(nn, np.full(len(nn), iq), -w)
                eq = 1e-9 + 1e-6 * abs(Qr)
                ddq = (fp_ring_dp(Qr + eq, hbar, self.ring) - fp_ring_dp(Qr - eq, hbar, self.ring)) / (2 * eq)
                ehh = 1e-4 * hbar
                ddh = (fp_ring_dp(Qr, hbar + ehh, self.ring) - fp_ring_dp(Qr, hbar - ehh, self.ring)) / (2 * ehh)
                add(np.array([iq]), np.array([self.i_b]), np.array([1.0]))
                add(np.array([iq]), np.array([iq]), np.array([-ddq]))
                add(np.full(len(nn), iq), nn, -w)
                add(np.full(len(cn), iq), np.where(cn >= 0, cn, -1), np.where(cn >= 0, -ddh * w * dhe[np.maximum(cn, 0)], 0.0))
        # plenum regularisation (tiny leak to ambient)
        if self.nc:
            ic = self.i_c + np.arange(self.nc)
            R[ic] += 1e-13 * u[ic]
            if jac:
                add(ic, ic, np.full(self.nc, 1e-13))
        # ---------------- craft balance on the floor (rigid deck increments)
        if rig:
            D2 = self.g.D ** 2
            cp = self.cells_p
            pcp = u[self.node[cp]]
            pch = self.pc(h)
            Bp, Bh = self.B[cp], self.B[hc]
            Fz = D2 * (pcp.sum() + pch.sum())
            My = D2 * ((pcp * Bp[:, 1]).sum() + (pch * Bh[:, 1]).sum())       # sum p y
            Mx = -D2 * ((pcp * Bp[:, 2]).sum() + (pch * Bh[:, 2]).sum())      # sum p x
            A, L = self.A_ref, self.L_ref
            rg = self.rig
            # signs chosen so a rise of each increment raises its own row (positive effective stiffness)
            R[ir[0]] = (rg["W"] - Fz) / A
            R[ir[1]] = -(My - rg["My"]) / (A * L)
            R[ir[2]] = (Mx - rg["Mx"]) / (A * L)
            if jac:
                wts = (np.c_[-np.ones(len(cp)), -Bp[:, 1] / L, -Bp[:, 2] / L] * D2 / A)
                # d(sum p x)/dp = x = -B2, so row 2 weight = -B2 / (A L)
                for k3 in range(3):
                    add(np.full(len(cp), ir[k3]), self.node[cp], wts[:, k3])
                dpch = self.dpc(h)
                wh = np.c_[-np.ones(nh), -Bh[:, 1] / L, -Bh[:, 2] / L] * (D2 / A) * dpch[:, None]
                for k3 in range(3):
                    add(np.full(nh, ir[k3]), np.arange(nh), wh[:, k3])
        # ---------------- fan row (or fixed bag pressure when the outer loop root-finds p_b)
        brow_c, brow_v = [self.i_b], [1.0]
        if self.pb_set is not None:
            R[self.i_b] = p_b - self.pb_set
        else:
            pf, dpf = fan_p(Qtot, self.cfg)
            R[self.i_b] = p_b - pf
            for col, dq in dQtot.items():
                if col == self.i_b:
                    brow_v[0] += -dpf * dq
                else:
                    brow_c.append(col); brow_v.append(-dpf * dq)
        self.Qtot = Qtot
        if not jac:
            return R
        # pseudo-time terms
        if dt is not None:
            cm = self.cfg.get("ptc_cm", 1e4)
            ar = np.arange(nh)
            rows.append(ar); cols.append(ar); vals.append(np.full(nh, cm / dt))
            # squeeze film on film cells with unknown h
            fc = self.node[hc]
            rows.append(fc); cols.append(ar); vals.append(self.g.D ** 2 * dhe / dt)
            if rig:
                rows.append(ir); cols.append(ir); vals.append(self.cm_r / dt)
        r = np.concatenate(rows + [np.full(len(brow_c), self.i_b)])
        c = np.concatenate(cols + [np.array(brow_c)])
        v = np.concatenate(vals + [np.array(brow_v)])
        J = sp.csc_matrix((v, (r, c)), shape=(self.nu, self.nu))
        return R, J

    def scale(self, J=None):
        """residual scales: membrane rows 1 Pa; flow rows by their own conductance (the diagonal
        dQ/dp), so every row reads as a pressure error in Pa and tol 0.5 means 0.5 Pa.  (A fixed
        flow scale left the pressure in sealed contact patches undetermined by ~1e5 Pa.)"""
        s = np.ones(self.nu)
        if J is None:
            s[self.nh:self.i_b] = 2e-9
        else:
            dg = np.abs(J.diagonal())
            s[self.nh:self.i_b] = np.maximum(dg[self.nh:self.i_b], 1e-16)
        if self.ring:
            s[self.i_k] = 1.0
        s[self.i_r:self.i_b] = 1.0        # rigid rows are already in Pa
        s[self.i_b] = 1.0
        return s

    def ordering(self):
        """geometric nested-dissection permutation of the unknowns (cells on a 2-D grid, separators
        two cells thick for the 13-point membrane stencil); global unknowns last.  Lets SuperLU
        factor with little fill (permc_spec NATURAL)."""
        n = self.g.n
        cell = np.full(self.nu, -1)
        cell[:self.nh] = self.h_cells
        cell[self.i_f:self.i_c] = self.f_cells
        loc = np.where(cell >= 0)[0]
        ci, cj = cell[loc] // n, cell[loc] % n
        out = []

        def rec(idx):
            if len(idx) <= 96:
                out.append(idx[np.lexsort((cell[loc[idx]], ))])
                return
            a, b = ci[idx], cj[idx]
            if a.max() - a.min() >= b.max() - b.min():
                c = a
            else:
                c = b
            m = int(np.median(c))
            left, sep, right = idx[c < m], idx[(c >= m) & (c <= m + 1)], idx[c > m + 1]
            if len(left) == 0 or len(right) == 0:
                out.append(idx)
                return
            rec(left); rec(right)
            out.append(sep[np.argsort(cell[loc[sep]], kind="stable")])
        rec(np.arange(len(loc)))
        order = loc[np.concatenate(out)]
        rest = np.setdiff1d(np.arange(self.nu), order)
        return np.r_[order, rest]

    def lin_solve(self, J, b):
        if self._perm is None:
            self._perm = self.ordering()
        P = self._perm
        Jp = J[P][:, P].tocsc()
        bp = b[P]
        # no pivoting keeps the nested-dissection fill (1.8 s vs 12.8 s with pivoting at 39k unknowns);
        # fall back to threshold pivoting if the unpivoted factor is inaccurate
        for thr in (0.0, 0.01):
            try:
                lu = spla.splu(Jp, permc_spec="NATURAL", diag_pivot_thresh=thr, options=dict(SymmetricMode=True))
                y = lu.solve(bp)
            except RuntimeError:
                continue
            if np.all(np.isfinite(y)) and np.abs(Jp @ y - bp).max() <= 1e-6 * max(np.abs(bp).max(), 1e-30):
                break
        x = np.empty_like(b)
        x[P] = y
        return x

    def initial(self, p_b, prev=None):
        u = np.zeros(self.nu)
        zr = self.g.zg.ravel()
        h0 = np.minimum(zr[self.h_cells], self.Z_N)
        if self.cfg["start"] == "float":
            h0 = h0 + 0.3e-3
        u[:self.nh] = h0
        u[self.i_f:self.i_c] = 0.5 * p_b
        u[self.i_c:self.i_k] = 0.9 * p_b
        u[self.i_k:self.i_r] = 0.95 * p_b if not self.ring else 1e-4
        u[self.i_r:self.i_b] = 0.0
        u[self.i_b] = p_b
        if prev is not None:
            hp, pp, ppl, pk, pbp = prev
            ok = np.isfinite(hp.ravel()[self.h_cells])
            u[:self.nh][ok] = hp.ravel()[self.h_cells][ok]
            ok = np.isfinite(pp.ravel()[self.f_cells])
            u[self.i_f:self.i_c][ok] = pp.ravel()[self.f_cells][ok]
            if self.nc:
                # plenum: previous mean pressure over its cells
                for c, l in enumerate(self.plen):
                    v = pp.ravel()[self.lab.ravel() == l]
                    v = v[np.isfinite(v) & (v > 0)]
                    if len(v):
                        u[self.i_c + c] = float(np.mean(v))
            if pk is not None and len(pk) == self.nk:
                u[self.i_k:self.i_r] = pk
            u[self.i_b] = pbp
        return u

    def solve(self, p_b, prev=None, maxit=150, tol=0.5, verbose=0, pb_fixed=True):
        """PTC/Newton.  pb_fixed: bag pressure held at p_b (outer loop finds it on the fan curve);
        otherwise the fan row closes the system here."""
        self.pb_set = p_b if pb_fixed else None
        self._perm = None
        u = self.initial(p_b, prev)
        if pb_fixed:
            u[self.i_b] = p_b
        dt = self.cfg.get("ptc_dt0", 1e-2) * (10.0 if prev is not None else 1.0)
        nrej = 0
        R, J0 = self.residual(u, jac=True, dt=None)
        sc = self.scale(J0)
        rn = np.linalg.norm(R / sc) / math.sqrt(self.nu)
        t0 = time.time()
        hist = []
        conv = False
        for it in range(maxit):
            R, J = self.residual(u, jac=True, dt=dt)
            if it % 5 == 0:
                _, J0 = self.residual(u, jac=True, dt=None)
                sc = self.scale(J0)
                rn = np.linalg.norm(R / sc) / math.sqrt(self.nu)
            try:
                du = self.lin_solve(J, -R)
            except Exception:
                dt *= 0.1
                continue
            if not np.all(np.isfinite(du)):
                dt *= 0.1
                continue
            # step limits
            al = 1.0
            mh = np.abs(du[:self.nh]).max() if self.nh else 0
            if mh > 0.3e-3:
                al = min(al, 0.3e-3 / mh)
            if self.nr:
                dr_ = np.abs(du[self.i_r:self.i_b]) / np.array([0.3e-3, 1.5e-3, 1.5e-3])
                if dr_.max() > 1:
                    al = min(al, 1 / dr_.max())
            mp = np.abs(du[self.nh:]).max()
            pscale = max(u[self.i_b], 100.0)
            # pressures: limit to 0.5 p_b (ring Q is tiny so not limited by this)
            mpp = np.abs(du[self.i_f:self.i_k]).max() if self.i_k > self.i_f else 0
            if mpp > 0.5 * pscale:
                al = min(al, 0.5 * pscale / mpp)
            un = u + al * du
            Rn = self.residual(un, jac=False)
            rnn = np.linalg.norm(Rn / sc) / math.sqrt(self.nu)
            if not np.isfinite(rnn):
                dt *= 0.1
                continue
            if rnn > 3 * rn and dt > 1e-9:
                dt *= 0.25
                nrej += 1
                continue
            u = un
            if rnn < 1.5 * rn and al == 1.0:
                # full Newton step accepted: grow (squeeze-film drainage is slow in pseudo-time,
                # a residual that wobbles while the film opens is no reason to shrink dt)
                dt = dt * min(max(rn / rnn, 1.3), 5.0)
            else:
                dt = dt * min(max(rn / max(rnn, 1e-30), 0.5), 1.0) * (1.0 if al == 1.0 else 0.7)
            dt = min(dt, 1e8)
            rn = rnn
            rinf = np.abs(Rn / sc).max()
            hist.append((it, rn, rinf, dt, al))
            if verbose >= 3:
                print(f"        PTC {it:3d} |R| {rn:.3e} max {rinf:.3e} dt {dt:.2e} al {al:.2f} rej {nrej} pb {u[self.i_b]:.1f} Q {self.Qtot * 1e3:.4f}", flush=True)
            if rinf < tol and dt > 1.0:
                conv = True
                break
        self.u = u
        self.converged = conv
        self.iters = it + 1
        self.nrej = nrej
        self.rinf = float(np.abs(self.residual(u, jac=False) / sc).max())
        self.sc = sc
        self.time = time.time() - t0
        return u

    def fields(self, u):
        """full-grid h (gap), p (film/plenum/throat), p_c, flags."""
        g = self.g
        n = g.n
        N = n * n
        h = np.where(np.isfinite(g.zg.ravel()), g.zg.ravel(), np.nan)
        hh = u[:self.nh]
        h[self.h_cells] = hh
        p = np.zeros(N)
        nd = self.node
        p[nd >= 0] = u[nd[nd >= 0]]
        if self.nr:
            # fixed cells moved with the deck increment
            fixed = np.ones(N, bool); fixed[self.h_cells] = False
            h[fixed] = h[fixed] + self.B[fixed] @ u[self.i_r:self.i_b]
        pc = np.zeros(N)
        pc[self.h_cells] = self.pc(hh)
        return h.reshape(n, n), p.reshape(n, n), pc.reshape(n, n)

    def rigid_increment(self, u):
        return u[self.i_r:self.i_b].copy() if self.nr else np.zeros(3)


# ------------------------------------------------------------------------------- outer solve
def solve(config):
    """quasi-static equilibrium of craft + skirt + film.  config: dict (see CFG_DEFAULT).
    Returns a dict of results (SI fields converted to mm / g / L/s where named).

    Outer loop: with the bag pressure p_b held, the skirt + film solve gives the hole flow Q(p_b).
    Q rises with p_b (a higher bag pressure carries the weight on a smaller footprint and lifts
    the sheet off the holes), the fan's p(Q) falls, so r(p_b) = fan_p(Q(p_b)) - p_b falls
    monotonically and has one root in [~1.1 W/A_att, fan shut-off].  Illinois regula falsi on it.
    Each evaluation = global DR (p_b, film field) -> rasterise -> local film/membrane solve at
    fixed p_b, with 1-2 film-feedback passes."""
    cfg = dict(CFG_DEFAULT)
    cfg.update(config)
    vb = cfg["verbose"]
    t0 = time.time()
    law = HoleLaw(cfg["hole_law_file"])
    geo = Geometry(cfg)
    mesh = Mesh(cfg, geo)
    gm = GlobalModel(cfg, geo, mesh)
    grid = FloorGrid(cfg)
    if vb:
        print(f"[{cfg['name']}] mesh {mesh.N} nodes / {mesh.M} tris, grid {grid.n}^2 @ {grid.D * 1e3:.1f} mm, "
              f"W {cfg['W_g']:.0f} g (deck sys {gm.W_deck / G * 1e3:.0f} g)", flush=True)
    gm.initial_shape(cfg["H0_mm"] * 1e-3)
    p0 = fan_p(0.0, cfg)[0]
    lo = min(1.1 * gm.W / geo.A_att, 0.8 * p0)
    if cfg.get("p_lo_Pa"):              # optional: raise the bracket's low end (a sagging bag can diverge near lo)
        lo = min(float(cfg["p_lo_Pa"]), 0.95 * p0)
    hist = []
    st = dict(pgrid=None, pb=None, prev=None, local=None, u=None, dr=None, rigid=False)
    om = cfg["relax"]

    def balance_targets():
        """whole-craft weight and its moments sum(W_i x_i), sum(W_i y_i) about the world origin."""
        cw = gm.rot(gm.q) @ gm.com
        ws = gm.mg * G
        return dict(W=gm.W, Mx=float(gm.W_deck * cw[0] + (ws * gm.x[:, 0]).sum()),
                    My=float(gm.W_deck * cw[1] + (ws * gm.x[:, 1]).sum()))

    def evaluate(p_b, nfb, tag):
        pg = None
        if st["pgrid"] is not None:
            pg = st["pgrid"] * (p_b / st["pb"])
        prev = st["prev"]
        if prev is not None:
            hp, pp, _, pk, pbp = prev
            sc = p_b / pbp
            prev = (hp, pp * sc, None, None if pk is None else pk * sc, p_b)
        Qs = []
        k, kmax = 0, nfb
        while k < kmax:
            _x0, _q0 = gm.x.copy(), gm.q.copy()
            for _fac in (1.0, 0.7, 0.4, 0.0):
                _pg = None if (pg is None or _fac == 0.0) else pg * _fac
                dr = gm.relax(p_b, grid.sampler(_pg) if _pg is not None else None, verbose=vb, fix_deck=st["rigid"])
                try:
                    grid.rasterise(gm)
                    break
                except RuntimeError:
                    if _fac == 0.0:
                        raise
                    if vb:
                        print(f"    sheet lifted clear with film field x{_fac}; retry smaller", flush=True)
                    gm.x, gm.q = _x0.copy(), _q0.copy()
            pg = _pg
            local = LocalSolver(grid, cfg, law, rigid=balance_targets())
            u = local.solve(p_b, prev=prev, verbose=vb)
            h, p, pc = local.fields(u)
            dq = local.rigid_increment(u)
            if local.nr:
                # plenum present: the local solve set the deck's heave/roll/pitch increment; move the
                # deck and the sheet with it, and hold the deck there in the next relaxation
                st["rigid"] = True
                kmax = max(kmax, cfg.get("rigid_fb", 5))
                xs = gm.x
                gm.x = xs + np.c_[np.zeros((len(xs), 2)), dq[0] + dq[1] * xs[:, 1] - dq[2] * xs[:, 0]]
                gm.q = gm.q + dq
                gm.x[gm.m.bnd] = gm.to_world(gm.att, gm.q)
            else:
                st["rigid"] = False
            Q = float(local.Qtot)
            H = gm.q[0] + Z_ATT
            Fc_loc = float(pc.sum() * grid.D ** 2)
            hist.append(dict(stage=tag, fb=k, p_b=float(p_b), Q_Ls=Q * 1e3, r_Pa=float(fan_p(Q, cfg)[0] - p_b),
                             H_lip_mm=H * 1e3, roll_deg=math.degrees(gm.q[1]), pitch_deg=math.degrees(gm.q[2]),
                             dr_it=dr["it"], dr_res=dr["res"], dr_s=round(dr["t"], 1), ptc_it=local.iters,
                             ptc_conv=bool(local.converged), ptc_res=local.rinf, ptc_s=round(local.time, 1),
                             F_contact_local=Fc_loc, F_contact_global=float(dr["aux"]["fc"].sum()),
                             n_film=local.nf, n_memb=local.nh, n_plenum=local.nc,
                             p_plenum=[float(u[local.i_c + c]) for c in range(local.nc)],
                             deck_incr=[float(dq[0] * 1e3), float(math.degrees(dq[1])), float(math.degrees(dq[2]))]))
            if vb:
                print(f"  {tag} fb{k}: p_b {p_b:.1f} Pa  Q {Q * 1e3:.4f} L/s  r {hist[-1]['r_Pa']:+.1f}  H_lip {H * 1e3:.2f} mm  "
                      f"DR {dr['it']} it res {dr['res']:.1e} ({dr['t']:.0f}s)  PTC {local.iters} it conv={local.converged} "
                      f"res {local.rinf:.1e} ({local.time:.0f}s)  Fc loc/glob {Fc_loc:.1f}/{hist[-1]['F_contact_global']:.1f} N  "
                      f"plen {local.nc} {np.round(hist[-1]['p_plenum'], 0).tolist() if local.nc else ''}"
                      f"{'  dz %+.3f mm' % (dq[0] * 1e3) if local.nr else ''}  t {time.time() - t0:.0f}s", flush=True)
            pnew = np.where(np.isfinite(p), p, 0.0)
            pg = pnew if pg is None else pg + om * (pnew - pg)
            prev = (h, p, None, u[local.i_k:local.i_k + local.nk].copy(), p_b)
            Qs.append(Q)
            k += 1
            small = (not local.nr) or (abs(dq[0]) < 0.05e-3 and max(abs(dq[1]), abs(dq[2])) < 3e-4)
            if k >= 2 and abs(Qs[-1] - Qs[-2]) <= 0.02 * max(Qs[-1], 1e-6) + 2e-6 and small:
                break
        st.update(pgrid=pg, pb=p_b, prev=prev, local=local, u=u, dr=dr)
        return Q, fan_p(Q, cfg)[0] - p_b

    # Illinois regula falsi.  r(lo) is not evaluated: its upper bound p0 - lo stands in (Q(lo) >= 0).
    a, ra, a_real = lo, p0 - lo, False
    b, rb = p0, None
    if cfg.get("p_hi_Pa"):              # optional: cap the bracket below shut-off; at p0 the sheet can blow
        b = max(min(float(cfg["p_hi_Pa"]), p0), lo + 10.0)   # into a lifted-off state that later evals inherit
    tol_r = cfg.get("root_tol_Pa", 3.0)
    tol_w = cfg.get("root_width_Pa", 4.0)
    side = 0
    evals = []
    pm = a + 0.5 * (b - a)
    if cfg.get("p_first_Pa"):           # optional: first guess nearer the expected root
        pm = min(max(float(cfg["p_first_Pa"]), a + 0.05 * (b - a)), b - 0.05 * (b - a))
    nfb = 2
    root = None
    budget_hit = False
    for ev in range(cfg.get("max_eval", 10)):
        if ev > 0 and time.time() - t0 > cfg.get("time_budget_s", 1e12):
            budget_hit = True
            if vb:
                print(f"  time budget {cfg['time_budget_s']:.0f} s hit after {ev} evals; bracket {a:.1f}..{b:.1f} Pa", flush=True)
            break
        Q, r = evaluate(pm, nfb, f"eval{ev}")
        nfb = 1
        evals.append((pm, Q, r))
        if abs(r) < tol_r:
            root = pm
            break
        if r > 0:
            a, ra, a_real = pm, r, True
            if side == +1 and rb is not None:
                rb *= 0.5
            side = +1
        else:
            b, rb = pm, r
            if side == -1:
                ra *= 0.5
            side = -1
        if b - a < tol_w:
            break
        if rb is None:
            pm = a + 0.5 * (b - a)
        else:
            pm = (a * rb - b * ra) / (rb - ra)
            pm = min(max(pm, a + 0.05 * (b - a)), b - 0.05 * (b - a))
    if root is None:
        # bracket closed without |r| small: Q(p_b) jumps (lift-off threshold) or the budget ran out.
        # Final state at the interpolated point, with two feedback passes.
        pm = a + 0.5 * (b - a) if rb is None else (a * rb - b * ra) / (rb - ra)
        Q, r = evaluate(pm, 2, "final")
        evals.append((pm, Q, r))
    else:
        if len(hist) and hist[-1]["fb"] == 0:
            Q, r = evaluate(pm, 2, "final")
            evals.append((pm, Q, r))
    local, u = st["local"], st["u"]
    root_info = dict(p_b_Pa=float(pm), r_Pa=float(r), bracket_Pa=[float(a), float(b)], bracket_lo_evaluated=a_real,
                     p_shutoff_Pa=float(p0), p_lo_Pa=float(lo), n_eval=len(evals), tol_Pa=tol_r,
                     evals=[dict(p_b=float(e[0]), Q_Ls=float(e[1] * 1e3), r=float(e[2])) for e in evals],
                     converged=bool(abs(r) < max(tol_r, 0.01 * pm)), time_budget_hit=budget_hit)
    res = post(cfg, gm, grid, local, u, law, hist, time.time() - t0, root_info, st["dr"])
    if vb:
        print(f"[{cfg['name']}] done in {res['run_s']:.0f} s: p_b {res['p_b_Pa']:.0f} Pa Q {res['Q_Ls']:.3f} L/s "
              f"H_lip {res['lip_height_mm']['centre']:.1f} mm  contact {res['F_contact_N']:.2f} N  floats={res['floats']}  r {r:+.1f}", flush=True)
    return res


def post(cfg, gm, grid, local, u, law, hist, run_s, root=None, dr=None):
    D = grid.D
    h, p, pc = local.fields(u)
    p_b = float(u[local.i_b])
    Q = float(local.Qtot)
    q = gm.q
    x = gm.x
    W = gm.W
    att_w = gm.to_world(gm.att, q)
    XX, YY = np.meshgrid(grid.xc, grid.xc, indexing="ij")
    nonhole = grid.hole < 0
    gap = np.where(np.isfinite(h), np.maximum(h, 0.0), np.nan)
    cont = pc > 1.0
    film = local.film
    F_c = float(pc.sum() * D * D)
    F_film = float(np.where(film, p, 0).sum() * D * D)
    plen_mask = np.isin(local.lab, local.plen) if local.nc else np.zeros_like(film)
    F_plen = float(np.where(plen_mask, p, 0).sum() * D * D)
    near = nonhole & np.isfinite(h) & (h < 1e-3)
    out = dict(name=cfg["name"], V=cfg["V"], W_g=cfg["W_g"], holes_mm=cfg["holes"], ties_mm=cfg["ties"],
               mesh_mm=cfg["mesh_mm"], grid_mm=cfg["grid_mm"], start=cfg["start"],
               p_b_Pa=p_b, Q_Ls=Q * 1e3, fan_I_A=fan_current(Q, cfg))
    # per hole
    holes = []
    if not local.ring:
        for k, hi in enumerate(grid.hole_info):
            sel = local.rim_k == k
            rb = local.rim_b[sel]
            hr = np.nan_to_num(h.ravel()[rb], nan=0.05)
            pt = float(u[local.i_k + k])
            Qo = float(law.orifice(np.array([p_b - pt]), hi["d"])[0])
            hm = float(np.mean(np.minimum(hr, 0.05)))
            vr = Qo / (math.pi * hi["d"] * max(hm, 1e-6))
            Reg = RHO * Qo / (math.pi * hi["d"] * MU)
            su = law.suction
            Cs = su["Cmax"] / (1 + math.exp(-(Reg - su["Re1"]) / su["w"])) if su else 0
            holes.append(dict(x_mm=float(hi["c"][0] * 1e3), y_mm=float(hi["c"][1] * 1e3), d_mm=hi["d"] * 1e3,
                              Q_Ls=Qo * 1e3, p_throat_Pa=pt, dp_orifice_Pa=p_b - pt,
                              rim_gap_mean_mm=hm * 1e3, rim_gap_min_mm=float(hr.min() * 1e3), rim_gap_max_mm=float(hr.max() * 1e3),
                              rim_p_mean_Pa=float(np.mean(p.ravel()[rb])), Re_g=Reg,
                              suction_dip_est_Pa=-Cs * 0.5 * RHO * vr * vr))
    else:
        rc = local.ring_cells
        holes.append(dict(ring=True, Q_Ls=Q * 1e3, h_ring_mm=float(np.mean(local.heff(u[:local.nh])[np.maximum(local.hcol[rc], 0)] * (local.hcol[rc] >= 0) + local.hfix[rc] * (local.hcol[rc] < 0)) * 1e3),
                          p_ring_Pa=float(np.mean(p.ravel()[rc]))))
    out["holes"] = holes
    # min gap: film region, outside contact
    fr = film & ~cont & nonhole
    if fr.any():
        k = np.argmin(np.where(fr, h, np.inf))
        i, j = np.unravel_index(k, h.shape)
        out["min_gap_film_mm"] = float(h[i, j] * 1e3)
        out["min_gap_where_mm"] = [float(grid.xc[i] * 1e3), float(grid.xc[j] * 1e3)]
    padm = grid.pad & nonhole & np.isfinite(h)
    if padm.any():
        out["pad"] = dict(min_clearance_mm=float(np.nanmin(np.where(padm, h, np.nan)) * 1e3),
                          mean_clearance_mm=float(np.nanmean(np.where(padm, h, np.nan)) * 1e3),
                          contact_force_N=float(np.where(padm, pc, 0).sum() * D * D),
                          contact_area_cm2=float((padm & cont).sum() * D * D * 1e4))
    out["F_contact_N"] = F_c
    out["F_film_N"] = F_film
    out["F_plenum_N"] = F_plen
    out["F_floor_total_N"] = F_c + float(np.where(film | plen_mask, p, 0).sum() * D * D) - F_film + F_film
    out["W_N"] = W
    out["contact_area_cm2"] = float(cont.sum() * D * D * 1e4)
    out["footprint_area_cm2_h_lt_0.5mm"] = float((nonhole & np.isfinite(h) & (h < 0.5e-3)).sum() * D * D * 1e4)
    out["film_area_cm2"] = float(film.sum() * D * D * 1e4)
    out["plenum_area_cm2"] = float(plen_mask.sum() * D * D * 1e4)
    out["n_plenums"] = int(local.nc)
    if local.nc:
        out["p_plenum_Pa"] = [float(u[local.i_c + c]) for c in range(local.nc)]
    # donut_3d patch: land gap and contact per sector (4 corners on the diagonals, 4 mid-sides), r > 100 mm
    RR = np.hypot(XX, YY)
    TH = np.degrees(np.arctan2(YY, XX))
    sect = {}
    for nm, ang in (("corner_FR", 45), ("corner_FL", 135), ("corner_BL", -135), ("corner_BR", -45),
                    ("side_R", 0), ("side_F", 90), ("side_L", 180), ("side_B", -90)):
        dth = np.abs((TH - ang + 180) % 360 - 180)
        msk = nonhole & np.isfinite(h) & (RR > 0.100) & (dth < 22.5)
        if msk.any():
            hh = np.where(msk, h, np.inf)
            k = np.argmin(hh)
            i, j = np.unravel_index(k, h.shape)
            sect[nm] = dict(min_gap_mm=float(max(h[i, j], 0) * 1e3), at_mm=[float(grid.xc[i] * 1e3), float(grid.xc[j] * 1e3)],
                            contact_N=float(np.where(msk, pc, 0).sum() * D * D),
                            contact_cm2=float((msk & cont).sum() * D * D * 1e4))
        else:
            sect[nm] = dict(min_gap_mm=None, contact_N=0.0, contact_cm2=0.0)
    out["sectors"] = sect
    cg = [sect[k]["min_gap_mm"] for k in sect if k.startswith("corner") and sect[k]["min_gap_mm"] is not None]
    sg = [sect[k]["min_gap_mm"] for k in sect if k.startswith("side") and sect[k]["min_gap_mm"] is not None]
    out["worst_corner_gap_mm"] = float(min(cg)) if cg else None
    out["worst_side_gap_mm"] = float(min(sg)) if sg else None
    landm = nonhole & np.isfinite(h) & (RR > 0.100)
    out["land_min_gap_mm"] = float(max(np.nanmin(np.where(landm, h, np.nan)), 0) * 1e3) if landm.any() else None
    out["airborne_fraction"] = 1 - F_c / W
    out["floats"] = bool(F_c < 0.01 * W)
    # lip and attitude
    out["lip_height_mm"] = dict(centre=float((q[0] + Z_ATT) * 1e3), min=float(att_w[:, 2].min() * 1e3), max=float(att_w[:, 2].max() * 1e3))
    out["roll_deg"] = float(math.degrees(q[1]))
    out["pitch_deg"] = float(math.degrees(q[2]))
    out["deck_top_height_mm"] = float(q[0] * 1e3)
    # plan size (rule 3a): sheet extents vs deck ridge
    ext = np.r_[x[:, :2].min(0), x[:, :2].max(0)] * 1e3
    out["plan_mm"] = dict(x=[float(ext[0]), float(ext[2])], y=[float(ext[1]), float(ext[3])],
                          size_x=float(ext[2] - ext[0]), size_y=float(ext[3] - ext[1]),
                          puff_x=float((ext[2] - ext[0]) / 2 - 166.6), puff_y=float((ext[3] - ext[1]) / 2 - 161.6))
    out["height_mm_est"] = float(q[0] * 1e3 + 125.25)
    out["rule3a_ok"] = bool(max(out["plan_mm"]["size_x"], out["plan_mm"]["size_y"]) <= 400 and out["height_mm_est"] <= 400)
    out["tie_tension_N"] = [float(t) for t in gm.forces(x, q, p_b, None)[2]["tie_T"]] if gm.ties else []
    # profiles along the hole axis (y = 0) and x = 0
    j0 = int(np.argmin(np.abs(grid.xc)))
    sel = np.isfinite(h[:, j0])
    out["profile_y0"] = dict(x_mm=(grid.xc[sel] * 1e3).round(1).tolist(), h_mm=(h[sel, j0] * 1e3).round(4).tolist(),
                             p_Pa=p[sel, j0].round(2).tolist(), pc_Pa=pc[sel, j0].round(2).tolist())
    sel = np.isfinite(h[j0, :])
    out["profile_x0"] = dict(y_mm=(grid.xc[sel] * 1e3).round(1).tolist(), h_mm=(h[j0, sel] * 1e3).round(4).tolist(),
                             p_Pa=p[j0, sel].round(2).tolist(), pc_Pa=pc[j0, sel].round(2).tolist())
    out["history"] = hist
    last = hist[-1]
    out["root"] = root
    out["dr_final"] = None if dr is None else dict(it=dr["it"], res=dr["res"], res_max=dr["res_max"], res_deck=dr["res_deck"])
    out["deck_held_by_plenum_balance"] = bool(local.nr)
    out["last_deck_increment"] = dict(dz_mm=last["deck_incr"][0], droll_deg=last["deck_incr"][1], dpitch_deg=last["deck_incr"][2])
    out["converged"] = bool(root is not None and root["converged"] and last["ptc_conv"]
                            and (dr is None or dr["res"] < 2 * cfg["dr_tol"])
                            and abs(last["deck_incr"][0]) < 0.1)
    out["run_s"] = run_s
    out["hole_law"] = dict(src=os.path.relpath(law.src, HERE), form=law.form, par=law.par)
    out["mass"] = dict(sheet_free_g=gm.sheet_mass * 1e3, pad_g=gm.pad_mass * 1e3, deck_system_g=gm.W_deck / G * 1e3)
    out["_fields"] = dict(h=h, p=p, pc=pc, xc=grid.xc, x=x, tri=gm.m.tri, hole=grid.hole, film=film)
    return out


# ---------------------------------------------------------------------------------- plotting
def plot_maps(res, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LogNorm
    f = res["_fields"]
    xc = f["xc"] * 1e3
    ext = [xc[0], xc[-1], xc[0], xc[-1]]
    h = np.where(np.isfinite(f["h"]), f["h"], np.nan) * 1e3
    fig, ax = plt.subplots(1, 3, figsize=(16, 5.2))
    im = ax[0].imshow(np.clip(h, 1e-3, 30).T, origin="lower", extent=ext, norm=LogNorm(1e-3, 30), cmap="viridis")
    fig.colorbar(im, ax=ax[0], label="gap h (mm, log; contact ~1e-3)")
    ax[0].set_title("gap")
    pm = np.where(f["hole"] >= 0, np.nan, f["p"])
    im = ax[1].imshow(pm.T, origin="lower", extent=ext, cmap="magma")
    fig.colorbar(im, ax=ax[1], label="film / plenum pressure (Pa)")
    ax[1].set_title(f"film pressure (p_b = {res['p_b_Pa']:.0f} Pa)")
    im = ax[2].imshow(np.where(f["pc"] > 0.1, f["pc"], np.nan).T, origin="lower", extent=ext, cmap="inferno")
    fig.colorbar(im, ax=ax[2], label="contact pressure (Pa)")
    ax[2].set_title(f"contact (F = {res['F_contact_N']:.2f} N of W = {res['W_N']:.2f} N)")
    for a in ax:
        a.set_xlim(-200, 200); a.set_ylim(-200, 200); a.set_aspect("equal")
        a.set_xlabel("x (mm)"); a.set_ylabel("y (mm)")
        for hl in res["holes"]:
            if "x_mm" in hl:
                a.add_patch(plt.Circle((hl["x_mm"], hl["y_mm"]), hl["d_mm"] / 2, fill=False, ec="c", lw=0.8))
    fig.suptitle(f"{res['name']}: Q {res['Q_Ls']:.3f} L/s, lip {res['lip_height_mm']['centre']:.1f} mm, "
                 f"roll {res['roll_deg']:.2f} deg, pitch {res['pitch_deg']:.2f} deg")
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def section(x, tri, axis, val=0.0):
    """segments of the deformed sheet cut by plane x[axis] = val."""
    P = x[tri]
    segs = []
    s = P[:, :, axis] - val
    for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        pass
    pts = []
    for e0, e1 in ((0, 1), (1, 2), (2, 0)):
        sa, sb = s[:, e0], s[:, e1]
        cr = (sa * sb) < 0
        t = np.where(cr, sa / np.where(cr, sa - sb, 1), 0)
        pt = P[:, e0] + t[:, None] * (P[:, e1] - P[:, e0])
        pts.append(np.where(cr[:, None], pt, np.nan))
    pts = np.stack(pts, 1)        # M,3,3
    ok = np.isfinite(pts[:, :, 0]).sum(1) == 2
    for m in np.where(ok)[0]:
        q = pts[m][np.isfinite(pts[m][:, 0])]
        segs.append(q)
    return segs


def plot_side(results, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    fig, ax = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    for k, res in enumerate(results):
        f = res["_fields"]
        for a, (axis, other, lab) in enumerate(((1, 0, "y = 0 section (x-z)"), (0, 1, "x = 0 section (y-z)"))):
            segs = section(f["x"], f["tri"], axis)
            lines = [np.c_[s[:, other], s[:, 2]] * 1e3 for s in segs]
            ax[a].add_collection(LineCollection(lines, colors=f"C{k}", lw=1.0, label=res["name"]))
            ax[a].set_title(lab)
    for a in ax:
        a.axhline(0, c="k", lw=0.8)
        a.axvline(-200, c="r", lw=0.5, ls="--"); a.axvline(200, c="r", lw=0.5, ls="--")
        a.set_xlim(-215, 215); a.set_ylim(-5, 120); a.set_aspect("equal")
        a.set_ylabel("z above floor (mm)")
        a.legend(loc="upper right", fontsize=8)
    ax[1].set_xlabel("mm (red dashed: rule 3a 400 mm box)")
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def strip(res):
    return {k: v for k, v in res.items() if k != "_fields"}


def _run_one(args):
    kind, case, V, over = args
    cfg = validation_config(V, **over) if kind == "val" else benchmark(case, V, **over)
    try:
        r = solve(cfg)
    except Exception as e:      # keep the batch going; report the failure
        import traceback
        traceback.print_exc()
        return dict(name=cfg["name"], error=repr(e)), None
    return strip(r), r["_fields"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", default="B1", help="comma list of B1..B5")
    ap.add_argument("--volts", default="12.2", help="comma list of supply voltages")
    ap.add_argument("--mesh", type=float, default=CFG_DEFAULT["mesh_mm"], help="global triangle size, mm")
    ap.add_argument("--grid", type=float, default=CFG_DEFAULT["grid_mm"], help="floor grid cell, mm")
    ap.add_argument("--start", default="sit", choices=("sit", "float"))
    ap.add_argument("--fan", default="real", choices=("real", "line"))
    ap.add_argument("--fan-p-scale", type=float, default=1.0)
    ap.add_argument("--fan-q-scale", type=float, default=1.0)
    ap.add_argument("--jobs", type=int, default=1, help="parallel processes (1 core each)")
    ap.add_argument("--validate", action="store_true", help="axisymmetric-equivalent run vs first_principles_model.py")
    ap.add_argument("--convergence", action="store_true", help="mesh/grid study on B1 at 12.2 V")
    ap.add_argument("--out", default=None, help="results JSON")
    ap.add_argument("--maps", default=None, help="comma list of case names to map, e.g. B1@11.0V,B3@11.0V")
    ap.add_argument("--plotdir", default=os.path.join(HERE, "results"))
    ap.add_argument("--hole-law", default=CFG_DEFAULT["hole_law_file"], help="hole-law JSON from hole_law_fit.py")
    ap.add_argument("--tag", default="", help="suffix added to each case name")
    ap.add_argument("--plots", default=None, help="redraw maps (--maps, default B1@11.0V,B3@11.0V) and the side view from a saved results JSON")
    ap.add_argument("-v", "--verbose", type=int, default=1)
    a = ap.parse_args()
    os.makedirs(a.plotdir, exist_ok=True)
    if a.plots:
        d = json.load(open(a.plots))
        z = np.load(os.path.splitext(a.plots)[0] + "_fields.npz")
        want = (a.maps or "B1@11.0V,B3@11.0V").split(",")
        full = []
        for r in d["results"]:
            if r["name"] not in want or "error" in r:
                continue
            f = {k.split("__", 1)[1]: z[k] for k in z.files if k.split("__", 1)[0] == r["name"]}
            rr = dict(r, _fields=f)
            full.append(rr)
            plot_maps(rr, os.path.join(a.plotdir, f"map_{r['name'].replace('@', '_').replace('.', 'p')}.png"))
        if full:
            plot_side(full, os.path.join(a.plotdir, "side_view.png"))
        print("plotted", [r["name"] for r in full], "->", a.plotdir)
        return
    over = dict(mesh_mm=a.mesh, grid_mm=a.grid, start=a.start, verbose=a.verbose, fan=a.fan,
                fan_p_scale=a.fan_p_scale, fan_q_scale=a.fan_q_scale, hole_law_file=os.path.abspath(a.hole_law))
    jobs = []
    volts = [float(v) for v in a.volts.split(",")]
    if a.validate:
        o = dict(over); o.pop("fan")
        jobs = [("val", None, V, dict(o, name=f"VAL@{V:.1f}V{a.tag}")) for V in volts]
    elif a.convergence:
        for (m, g) in ((10.0, 2.0), (8.0, 2.0), (6.0, 2.0), (8.0, 3.0), (8.0, 1.5)):
            jobs.append(("bench", "B1", 12.2, dict(over, mesh_mm=m, grid_mm=g, name=f"B1@12.2V_m{m}_g{g}")))
    else:
        for c in a.cases.split(","):
            for V in volts:
                jobs.append(("bench", c.strip(), V, dict(over, name=f"{c.strip()}@{V:.1f}V{a.tag}")))
    t0 = time.time()
    if a.jobs > 1 and len(jobs) > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(a.jobs) as pool:
            outs = pool.map(_run_one, jobs, chunksize=1)
    else:
        outs = [_run_one(j) for j in jobs]
    results = [o[0] for o in outs]
    payload = dict(model="skirt3d_a", assumptions=ASSUMPTIONS, wall_s=time.time() - t0, results=results)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump(payload, open(a.out, "w"), indent=1, default=float)
        np.savez_compressed(os.path.splitext(a.out)[0] + "_fields.npz",
                            **{f"{r['name']}__{k}": v for (r, f) in outs if f is not None for k, v in f.items()})
    want = set(a.maps.split(",")) if a.maps else set()
    full = []
    for (r, f) in outs:
        if f is None:
            continue
        rr = dict(r, _fields=f)
        full.append(rr)
        if r["name"] in want:
            plot_maps(rr, os.path.join(a.plotdir, f"map_{r['name'].replace('@', '_').replace('.', 'p')}.png"))
    if want and full:
        plot_side([r for r in full if r["name"] in want] or full, os.path.join(a.plotdir, "side_view.png"))
    for r in results:
        if "error" in r:
            print(f"{r['name']}: ERROR {r['error']}")
            continue
        print(f"{r['name']:14s} p_b {r['p_b_Pa']:6.1f} Pa  Q {r['Q_Ls']:6.3f} L/s  I {r['fan_I_A']:.2f} A  lip {r['lip_height_mm']['centre']:5.1f} mm  "
              f"roll {r['roll_deg']:+.2f} pitch {r['pitch_deg']:+.2f}  contact {r['F_contact_N']:5.2f} N ({r['contact_area_cm2']:.0f} cm2)  "
              f"plan {r['plan_mm']['size_x']:.0f} x {r['plan_mm']['size_y']:.0f}  floats={r['floats']}  conv={r['converged']}  {r['run_s']:.0f}s")


if __name__ == "__main__":
    main()
