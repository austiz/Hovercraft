#!/usr/bin/env python
"""Heave / pitch / roll dynamics, bounce-flutter checks, trim and drag for the skirt candidates.

Built on skirt_cfd/axisym2/axisym2.py (imported, not modified): its quasi-static membrane + film
shooting model gives the operating points; this script linearises it with frozen-pressure solves
and adds the air capacitances, the fan's slope / inertance / lag, the hole and land flow laws
and the craft's mass and inertia.

Run from the repo root:
    python skirt_cfd/dynamics/dynamics.py ops        # operating points + frozen partials (~1 min, 6 procs)
    python skirt_cfd/dynamics/dynamics.py analyze    # eigen, time sims, flutter, trim, drag, plots (~20 s)
    python skirt_cfd/dynamics/dynamics.py all        # both
Options: --jobs N (default 6), --cases top1,B1 (prefix filter).
Outputs: skirt_cfd/dynamics/results/{derivs.json, dynamics.json, dynamics_summary.txt, *.png}
"""
import argparse
import json
import math
import os
import sys
import time

import numpy as np
from scipy.linalg import eig, expm, solve as lsolve
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
AX = os.path.join(os.path.dirname(HERE), "axisym2")
sys.path.insert(0, AX)
import axisym2 as A  # noqa: E402

RHO, MU, G = A.RHO, A.MU, A.G
GAMMA, P_ATM = 1.4, 101325.0
# ---------------------------------------------------------------- assumptions (all stated in dynamics.md)
V_RIBS = 1.0e-3        # m^3: rib egg-crate above the lip-bottom plane (0.1035 m^2 x 10.84 mm minus ribs), estimate
V_SCROLL = 0.5e-3      # m^3: blower scroll + port air that is compressed with the bag, ASSUMED
L_F = RHO * 0.15 / 1.6e-3   # fan + port inertance: 0.15 m path / 60x26.7 mm outlet, ASSUMED (~112 kg/m^4)
TAU_F = 13.6e-3        # s: fan pressure lag, one rotor revolution at 4400 rpm (Chung's unsteady-fan lag, size unverified)
TAU_SWEEP = [0.0, 5e-3, 13.6e-3, 30e-3, 50e-3, 300e-3]   # 300 ms = motor speed lag (BLDC, unregulated), ASSUMED
LF_SWEEP = [0.5, 1.0, 2.0]
RH_SWEEP = [0.25, 0.5, 1.0, 2.0, 4.0]   # hole resistance multiplier (Chung's ratio sensitivity)
Z_G_TOP = 0.0201       # COM above the deck top face (geometry_spec z estimate), +-15 mm
Z_FAN_TOP = 0.0494     # thrust-fan axis above the top face (geometry_spec)
T_THRUST = (0.03, 0.21, 0.34)   # N: needed at TT 18 s / at TT 6 s / open window (EC 8.8)
MARGIN = A.THRUST_MARGIN
MU_FRIC = (0.2, 0.4)   # PLA/LDPE on gym floor, unverified
ETA_LDPE = 0.05        # LDPE loss factor, from memory, unverified
CASE_FILES = dict(stiff=os.path.join(AX, "results", "stiffness.json"),
                  bench=os.path.join(AX, "results", "bench.json"))
BENCH_KEEP = ["B1_12.2", "B1_11.0", "B1_9.9", "B2_12.2", "B2_11.0", "B2_9.9", "B3_12.2", "B3_11.0", "B3_9.9",
              "B4_12.2", "B4_11.0", "B4_9.9", "B5_12.2", "B5_11.0", "B5_9.9"]


# ================================================================ mass properties
def mass_props():
    """Inertia about the COM from the BAL list (geometry_spec.json) with each item as a solid box.
    Box sizes are estimates (tray 50x160x20, deck plate 330x320x12, skirt as a ring at the lip)."""
    with open(os.path.join(os.path.dirname(HERE), "research", "geometry_spec.json")) as f:
        gs = json.load(f)
    items = []   # (m kg, x, y, z, ax, ay, az) in m, box dims
    for it in gs["mass"]["bal_list_blower_build"]:
        g = it["g"] / 1e3
        x, y = it["xy"][0] / 1e3, it["xy"][1] / 1e3
        z = (it.get("z_est") or 20.0) / 1e3
        nm = it["item"]
        if nm.startswith("deck quarters"):
            items.append((0.212, 0, 0, -0.004, 0.330, 0.320, 0.012))
            # skirt + pad: a ring at the lip, ~25 mm below the lip bottom on average
            for k in range(16):
                th = 2 * math.pi * k / 16
                items.append((0.035 / 16, 0.17 * math.cos(th), 0.17 * math.sin(th), -0.035, 0.02, 0.02, 0.02))
            for sx in (-1, 1):
                items.append((0.425, sx * 0.118, 0, 0.004, 0.050, 0.160, 0.020))
        elif nm.startswith("blower"):
            items.append((g, 0, 0, 0.0653, 0.120, 0.032, 0.120))
        elif nm.startswith("thrust"):
            items.append((g, x, y, z, 0.092, 0.038, 0.092))
        elif nm.startswith("coin"):
            items.append((g, x, y, z, 0.060, 0.060, 0.024))
        elif nm.startswith("stick"):
            items.append((g, x, y, z, 0.046, 0.036, 0.040))
        elif nm.startswith("two switches"):
            for sx in (-1, 1):
                items.append((g / 2, sx * 0.118, y, z, 0.03, 0.02, 0.02))
        else:
            fp = it.get("footprint", [50, 50])
            items.append((g, x, y, z, fp[0] / 1e3, fp[1] / 1e3, it.get("height", 20) / 1e3))
    m = sum(i[0] for i in items)
    c = np.array([sum(i[0] * i[k] for i in items) / m for k in (1, 2, 3)])
    I = np.zeros((3, 3))
    for (mi, x, y, z, ax, ay, az) in items:
        d = np.array([x, y, z]) - c
        Ib = mi / 12 * np.diag([ay ** 2 + az ** 2, ax ** 2 + az ** 2, ax ** 2 + ay ** 2])
        I += Ib + mi * (np.dot(d, d) * np.eye(3) - np.outer(d, d))
    return dict(m=m, com_mm=(c * 1e3).tolist(), I_pitch=I[0, 0], I_roll=I[1, 1], I_yaw=I[2, 2],
                I_xy=I[0, 1], n_items=len(items))


# ================================================================ frozen solves
def _profile(info):
    segs = info["segs"]
    r = np.concatenate([Y[0] for _, t, Y in segs])
    z = np.concatenate([Y[1] for _, t, Y in segs])
    zone = np.concatenate([[zn] * len(t) for zn, t, Y in segs])
    p = np.concatenate([Y[3] for _, t, Y in segs])
    return r, z, zone, p


def geom_from_info(info, P, kind):
    """Volumes, land gap, hole gap, land inertance and exhaust momentum from one shot."""
    r, z, zone, p = _profile(info)
    near = zone != "B"
    # bag volume above the membrane and below the lip-bottom plane (Green: V = int pi r^2 dz)
    Vb = float(np.sum(math.pi * 0.5 * (r[1:] ** 2 + r[:-1] ** 2) * np.diff(z)))
    rn, zn = r[near], z[near]
    mask = rn >= P["r_h"] - 1e-9
    if not mask.any():
        mask = np.ones_like(rn, bool)
    i_min = int(np.argmin(np.where(mask, zn, 1e9)))
    h_min, r_hmin = float(zn[i_min]), float(rn[i_min])
    # plenum: under the membrane from the axis out to the land
    Vc = float(np.sum(2 * math.pi * 0.5 * (rn[1:i_min + 1] * zn[1:i_min + 1] + rn[:i_min] * zn[:i_min])
                      * np.diff(rn[:i_min + 1])))
    if kind == "donut":
        Vc += math.pi * P["s0"] ** 2 * (zn[0] - 0.5 * info.get("sag", 0.0))
    # land width: where the gap is under 2 h_min around the minimum
    lw = np.where((zn < 2 * h_min) & (np.abs(rn - r_hmin) < 0.05))[0]
    b_land = float(rn[lw].max() - rn[lw].min()) if len(lw) > 1 else 0.0
    # land-film inertance from the holes to the bulge (zone F)
    f = zone == "F"
    rf, zf = r[f], np.maximum(z[f], 1e-5)
    L_l = float(np.sum(RHO / (2 * math.pi * 0.5 * (rf[1:] * zf[1:] + rf[:-1] * zf[:-1])) * np.abs(np.diff(rf)))) \
        if f.sum() > 2 else 0.0
    Q = info["Q"]
    M_r = 1.2 * RHO * Q ** 2 / (2 * math.pi * r_hmin * max(h_min, 1e-5)) if Q > 1e-7 else 0.0
    p_min = float(p[near].min())
    return dict(Vb=Vb, Vc=max(Vc, 0.0), h_min=h_min, r_hmin=r_hmin, b_land=b_land, L_l=L_l, M_r=M_r,
                p_min_film=p_min)


def make_P(cfg):
    return A.derived(dict(A.default_config(), **cfg))


def fstate(P, kind, zg, H, p_b, p_c=None):
    """Frozen-pressure state.  kind 'donut': p_b and p_c held, land flow free.
    'pillow': p_b held, p_c and Q free with the hole law (zero plenum volume).
    'sealed': pillow sitting on its pad with the holes shut (Q = 0), p_b held.
    zg is the warm start of the unknowns; returns (dict, zg) or (None, zg)."""
    lbq, ubq = math.log(0.01), math.log(3000.0)
    if kind == "donut":
        P2 = dict(P, pb_frozen=p_b)
        ld = math.log(p_b - p_c)
        lb, ub = A._bounds(P)
        lo, hi = np.r_[lbq, lb[1:]], np.r_[ubq, ub[1:]]

        def mk(z):
            return np.r_[z[0], ld, z[1:]]

        def f(z):
            x = mk(z)
            y, info = A.shoot(x, P2)
            if y is None:
                return np.ones(4) * 10
            return np.array([(info["r_L"] - P["R_a"]) / P["R_a"] * 10, info["p_exit"] / p_b,
                             (info["H"] - H) / 0.01, (info["H"] - x[4] * 1e-3 - P["L_t"]) / 0.01])
        xs = [0.5, 0.3, 0.2, 5.0]
    elif kind == "pillow":
        P2 = dict(P, pb_frozen=p_b)
        lb, ub = A._bounds(P)
        lo, hi = np.r_[lbq, lb], np.r_[ubq, ub]

        def mk(z):
            return np.array(z)

        def f(z):
            y, info = A.shoot(z, P2)
            if y is None:
                return np.ones(4) * 10
            return np.array([(info["r_L"] - P["R_a"]) / P["R_a"] * 10, info["p_exit"] / p_b,
                             (info["H"] - H) / 0.01,
                             (info["delta"] - A.hole_dp(info["Q"], info["h_h"], P)) / p_b])
        xs = [0.5, 0.3, 0.3, 0.3]
    else:   # sealed
        P2 = dict(P, rc_cap=P["L"] - 0.03, mode="pillow", eta=0, accel=False, s0=P["r_p"])
        lq, ld = math.log(1e-6), math.log(max(p_b - 0.01, 1.0))
        lo = np.array([math.log(2.0), -1 - (P2["rc_cap"] - P["r_p"]) / 0.010])
        hi = np.array([math.log(3000.0), -1.0001])

        def mk(z):
            return np.r_[lq, ld, z]

        def f(z):
            x = mk(z)
            y, info = A.shoot(x, dict(P2, pb_frozen=p_b))
            if y is None:
                return np.ones(2) * 10
            return np.array([(info["r_L"] - P["R_a"]) / P["R_a"] * 10, (info["H"] - H) / 0.01])
        xs = [0.3, 0.3]
        P2 = dict(P2, pb_frozen=p_b)
    r = least_squares(f, np.clip(zg, lo + 1e-9, hi - 1e-9), bounds=(lo, hi), method="trf", x_scale=xs,
                      max_nfev=300, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    x = mk(r.x)
    y, info = A.shoot(x, P2, want_profile=True)
    if y is None or r.cost > 1e-9:
        return None, zg
    gm = geom_from_info(info, P, "donut" if kind == "donut" else "pillow")
    out = dict(F=info["Iw"] + info["F_c"], F_c=info["F_c"], Q=info["Q"], p_b=info["p_b"], p_c=info["p_c"],
               h_h=info["h_h"], h0=info.get("h0", 0.0), H=info["H"], r_c=info.get("r_c", 0.0), cost=r.cost, **gm)
    return out, r.x


def refine_x(P, x):
    """Polish a stored operating point on the full residuals (fan + hole law + weight)."""
    don = P["mode"] == "donut"
    lb, ub = A._bounds(P)
    lo, hi = np.r_[math.log(0.05), lb], np.r_[math.log(3000.0), ub]
    r = least_squares(lambda z: A.residuals(z, P), np.clip(x, lo + 1e-9, hi - 1e-9), bounds=(lo, hi),
                      method="trf", x_scale=[0.3, 0.3, 0.3, 0.2, 5.0] if don else [0.3, 0.3, 0.3, 0.3],
                      max_nfev=200, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    return r.x, r.cost


# ================================================================ one case: operating point + partials
def case_list():
    cases = []
    st = json.load(open(CASE_FILES["stiff"]))
    for k, v in st.items():
        sm = v["summary"]
        c = v["config"]
        x = [math.log(sm["Q_Ls"]), math.log(sm["delta"]), math.log(sm["T0"]), sm["phi0"], sm["H_mm"] - c["L_t"] * 1e3]
        cases.append(dict(name=k, cfg=c, x=x, status=v["status"], stiff=v["stiffness"], summary_ax=sm))
    be = json.load(open(CASE_FILES["bench"]))
    for k in BENCH_KEEP:
        v = be[k]
        d = dict(name=k, cfg=v["config"], status=v["status"], stiff=v.get("stiff"))
        if v.get("best_x"):
            d["x"] = v["best_x"]
            d["summary_ax"] = v.get("best")
        elif v["status"] == "sealed":
            d["sealed"] = v["sealed"]
        else:
            continue
        cases.append(d)
    return cases


def run_case(c):
    t0 = time.time()
    P = make_P(c["cfg"])
    out = dict(name=c["name"], status=c["status"], mode=P["mode"], W_g=P["W_g"], V=P["V"],
               cfg={k: P[k] for k in ("N_h", "d_h", "r_h", "r_t", "L_t", "r_p", "t_p", "mode", "slack")},
               cfg_full={k: v for k, v in c["cfg"].items() if k in A.default_config()})
    try:
        if c["status"] == "sealed":
            kind = "sealed"
            s = c["sealed"]
            p_b = s["p_b"]
            zg = np.array([math.log(s["T0"]), -1 - (s["r_c"] - P["r_p"]) / 0.010])
            base, zg = fstate(P, kind, zg, s["H"], p_b)
            op = dict(Q=0.0, p_b=p_b, p_c=0.0, H=s["H"], F_c=s["F_c"], r_c=s["r_c"], h_h=0.0, floats=False,
                      h_min=0.0, current_A=A.fan_current(1e-9, P["V"], P["variant"]))
        else:
            x, cost = refine_x(P, np.array(c["x"], float))
            info = A.finish(x, P, cost)
            kind = "donut" if P["mode"] == "donut" else "pillow"
            op = {k: info.get(k) for k in ("Q", "p_b", "p_c", "delta", "H", "F_c", "F_tie", "h_h", "h_min", "r_hmin",
                                          "h0", "current_A", "floats", "p_min", "r_c", "g_land", "r_f")}
            op["plan"] = {k: v for k, v in info["plan"].items() if k in ("width_mm", "length_mm", "rule3a_ok")}
            op["resid_max"] = float(max(abs(v) for v in info["resid"]))
            if kind == "donut":
                zg = np.r_[x[0], x[2:]]
            else:
                zg = np.array(x)
            base, zg = fstate(P, kind, zg, info["H"], info["p_b"], info["p_c"])
        if base is None:
            out["error"] = "base frozen solve failed"
            return out
        out.update(op=op, kind=kind, base=base)
        H, p_b, p_c = base["H"], base["p_b"], base["p_c"]
        steps = dict(H=0.4e-3, p_b=0.02 * p_b, p_c=0.02 * max(p_c, 1.0))
        keys = ["F", "Q", "h_h", "h_min", "h0", "Vb", "Vc", "M_r", "F_c", "r_c"]
        der = {}
        for var in (("H", "p_b", "p_c") if kind == "donut" else ("H", "p_b")):
            vals = []
            for sgn in (1, -1):
                a = dict(H=H, p_b=p_b, p_c=p_c)
                a[var] += sgn * steps[var]
                if var == "p_b" and kind == "donut":
                    pass          # p_c held: delta grows with p_b
                s, _ = fstate(P, kind, zg, a["H"], a["p_b"], a["p_c"])
                vals.append(s)
            if vals[0] is None or vals[1] is None:
                out.setdefault("warn", []).append(f"partial {var} failed")
                continue
            der[var] = {k: (vals[0][k] - vals[1][k]) / (2 * steps[var]) for k in keys}
        out["der"] = der
        # one large-step check of linearity in H (+-2 mm)
        lin = []
        for dH in (-2e-3, 2e-3):
            s, _ = fstate(P, kind, zg, H + dH, p_b, p_c)
            if s:
                lin.append(dict(dH_mm=dH * 1e3, dF=s["F"] - base["F"], dh_min=s["h_min"] - base["h_min"],
                                dQ=s["Q"] - base["Q"]))
        out["lin_check"] = lin
    except Exception as e:  # keep the batch going; report why
        out["error"] = repr(e)
    out["runtime_s"] = time.time() - t0
    return out


def run_ops(jobs, filt=None):
    cases = case_list()
    if filt:
        cases = [c for c in cases if any(c["name"].startswith(f) for f in filt)]
    t0 = time.time()
    if jobs > 1:
        from multiprocessing import Pool
        with Pool(jobs) as pool:
            res = pool.map(run_case, cases)
    else:
        res = [run_case(c) for c in cases]
    for c, r in zip(cases, res):
        r["stiff_axisym2"] = c.get("stiff")
        print(f"{r['name']:22s} {r.get('kind', '?'):7s} {r['runtime_s']:5.1f}s {r.get('error', '')} {r.get('warn', '')}",
              flush=True)
    os.makedirs(RES, exist_ok=True)
    path = os.path.join(RES, "derivs.json")
    old = {}
    if filt and os.path.exists(path):
        old = {d["name"]: d for d in json.load(open(path))}
    for r in res:
        old[r["name"]] = r
    json.dump(list(old.values()), open(path, "w"), indent=1, default=float)
    print(f"ops: {len(res)} cases in {time.time() - t0:.0f} s -> {path}")


# ================================================================ linear heave model
STATES = ["z", "w", "p_b", "p_c", "Q_f", "p_g", "Q_h", "Q_l"]


def heave_model(d, tau_f=TAU_F, lf_mult=1.0, rh_mult=1.0, c_extra=0.0):
    """Descriptor model E x' = A x + B u (deviations; u = vertical force on the deck, N).
    donut: 8 states (z, w, p_b, p_c, fan flow, fan pressure, hole flow, land flow).
    pillow/sealed: p_c is algebraic (no plenum volume) and eliminated: 5 states + leak."""
    P = make_P(d["cfg_full"])
    m = d["W_g"] / 1e3
    b, D = d["base"], d["der"]
    Q0 = b["Q"]
    s_fan = (A.fan_pb(Q0 + 1e-5, d["V"], k_port=0) - A.fan_pb(max(Q0 - 1e-5, 0.0), d["V"], k_port=0)) / \
        (2e-5 if Q0 > 1e-5 else 1e-5 + Q0)
    s_port = -2 * A.K_PORT * Q0
    Cb = (b["Vb"] + V_RIBS + V_SCROLL) / (GAMMA * P_ATM)
    Cc = b["Vc"] / (GAMMA * P_ATM)
    Lf = L_F * lf_mult
    # squeeze film at the land (both edges vented strip), referred to deck motion through dh_min/dH
    hm, bl = max(b["h_min"], 1e-5), b["b_land"]
    c_land = MU * bl ** 3 / hm ** 3 * 2 * math.pi * b["r_hmin"] if b["Q"] > 0 else 0.0
    c_sq = c_land * D["H"]["h_min"] ** 2 + c_extra
    info = dict(s_fan=s_fan, s_port=s_port, Cb=Cb, Cc=Cc, Lf=Lf, c_sq=c_sq, c_land=c_land, m=m)
    if d["kind"] == "donut":
        n = 8
        E, Am, B = np.zeros((n, n)), np.zeros((n, n)), np.zeros(n)
        Nh, dh = P["N_h"], P["d_h"]
        Lh = RHO * 0.85 * dh / (Nh * math.pi * dh ** 2 / 4)
        hh = b["h_h"]
        e = 1e-7
        Rh = (A.hole_dp(Q0 + e, hh, P) - A.hole_dp(Q0 - e, hh, P)) / (2 * e) * rh_mult
        Dh = (A.hole_dp(Q0, hh + 1e-5, P) - A.hole_dp(Q0, hh - 1e-5, P)) / 2e-5 * rh_mult
        # land-flow inertia: L_l Q' = R_l (Q_qs - Q) with R_l the film's own resistance at FIXED geometry
        # (between viscous p/Q and inertial 2p/Q: 1.5 p_c/Q, ASSUMED); the membrane's opening of the gap
        # with p_c is quasi-static and already inside Q_qs.
        R_l = 1.5 * b["p_c"] / Q0
        tau_l = b["L_l"] / R_l
        info.update(Lh=Lh, Rh=Rh, Dh=Dh, tau_l=tau_l, L_l=b["L_l"],
                    f_helm=math.sqrt((1 / Cb + 1 / Cc) / Lh) / (2 * math.pi))
        E[0, 0] = 1; Am[0, 1] = 1
        E[1, 1] = m; Am[1, 0] = D["H"]["F"]; Am[1, 2] = D["p_b"]["F"]; Am[1, 3] = D["p_c"]["F"]; Am[1, 1] = -c_sq
        B[1] = 1
        E[2, 2] = Cb + D["p_b"]["Vb"]; E[2, 3] = D["p_c"]["Vb"]; E[2, 0] = D["H"]["Vb"]; Am[2, 4] = 1; Am[2, 6] = -1
        E[3, 3] = Cc + D["p_c"]["Vc"]; E[3, 2] = D["p_b"]["Vc"]; E[3, 0] = D["H"]["Vc"]; Am[3, 6] = 1; Am[3, 7] = -1
        E[4, 4] = Lf; Am[4, 5] = 1; Am[4, 4] = s_port; Am[4, 2] = -1
        E[5, 5] = tau_f; Am[5, 4] = s_fan; Am[5, 5] = -1
        E[6, 6] = Lh; Am[6, 2] = 1 - Dh * D["p_b"]["h_h"]; Am[6, 3] = -1 - Dh * D["p_c"]["h_h"]
        Am[6, 6] = -Rh; Am[6, 0] = -Dh * D["H"]["h_h"]
        E[7, 7] = tau_l; Am[7, 0] = D["H"]["Q"]; Am[7, 2] = D["p_b"]["Q"]; Am[7, 3] = D["p_c"]["Q"]; Am[7, 7] = -1
        # outputs y = C x: h_min, h_h, centre clearance, current-proxy Q_f
        C = {}
        for k in ("h_min", "h_h", "h0", "F_c"):
            row = np.zeros(n)
            row[0], row[2], row[3] = D["H"][k], D["p_b"][k], D["p_c"][k]
            C[k] = row
        states = STATES
    else:
        n = 5   # z, w, p_b, Q_f, p_g ; leak Q(H, p_b) quasi-static (pillow: hole law with p_c algebraic)
        E, Am, B = np.zeros((n, n)), np.zeros((n, n)), np.zeros(n)
        E[0, 0] = 1; Am[0, 1] = 1
        E[1, 1] = m; Am[1, 0] = D["H"]["F"]; Am[1, 2] = D["p_b"]["F"]; Am[1, 1] = -c_sq; B[1] = 1
        E[2, 2] = Cb + D["p_b"]["Vb"]; E[2, 0] = D["H"]["Vb"]; Am[2, 3] = 1
        Am[2, 0] -= D["H"]["Q"]; Am[2, 2] -= D["p_b"]["Q"]
        E[3, 3] = Lf; Am[3, 4] = 1; Am[3, 3] = s_port; Am[3, 2] = -1
        E[4, 4] = tau_f; Am[4, 3] = s_fan; Am[4, 4] = -1
        C = {}
        for k in ("h_min", "h_h", "h0", "F_c"):
            row = np.zeros(n)
            row[0], row[2] = D["H"][k], D["p_b"][k]
            C[k] = row
        states = ["z", "w", "p_b", "Q_f", "p_g"]
    return dict(E=E, A=Am, B=B, C=C, states=states, info=info)


def modes(M):
    lam, V = eig(M["A"], M["E"])
    ok = np.isfinite(lam)
    lam, V = lam[ok], V[:, ok]
    out = []
    for i in np.argsort(np.abs(lam)):
        l = lam[i]
        if l.imag < -1e-9:
            continue
        v = V[:, i]
        v = v / (np.abs(v).max() + 1e-300)
        wn = abs(l)
        out.append(dict(re=float(l.real), im=float(l.imag), f_Hz=float(wn / 2 / math.pi) if l.imag > 1e-9 else 0.0,
                        fn_Hz=float(wn / 2 / math.pi), zeta=float(-l.real / wn) if wn > 0 else 1.0,
                        osc=bool(l.imag > 1e-9), z_part=float(abs(v[0]))))
    return out


def heave_mode(ms):
    osc = [m for m in ms if m["osc"]]
    if not osc:
        return None
    # the heave mode: the oscillatory mode with the largest deck participation, else the slowest
    return max(osc, key=lambda m: (m["z_part"] > 1e-3, -m["fn_Hz"]))


def static_gain(M):
    x = lsolve(M["A"], -M["B"])
    return x


def simulate(M, x0, u_fn, T=2.0, dt=2e-4):
    n = len(M["B"])
    Ei = np.linalg.inv(M["E"])
    Ac, Bc = Ei @ M["A"], Ei @ M["B"]
    big = np.zeros((n + 1, n + 1))
    big[:n, :n], big[:n, n] = Ac * dt, Bc * dt
    Phi = expm(big)
    F, Gm = Phi[:n, :n], Phi[:n, n]
    N = int(T / dt)
    X = np.zeros((N + 1, n))
    X[0] = x0
    t = np.arange(N + 1) * dt
    for k in range(N):
        X[k + 1] = F @ X[k] + Gm * u_fn(t[k])
    return t, X


# ================================================================ analyses
def membrane_waves(d):
    """Tension-wave frequencies of the free spans (string model with air added mass, both sides)."""
    b = d["base"]
    P = make_P(d["cfg_full"])
    rho_s = P["t_film"] * P["rho_film"]
    T = b["p_b"] * 0.03 if d["kind"] != "sealed" else b["p_b"] * 0.03   # hoop-ish tension: p_b x bulge radius ~30 mm
    op = d["op"]
    T0 = op.get("T0") or T
    out = {}
    # spans: (length, air gap under it or None for unconfined air on both sides)
    spans = {"bulge arc (~60 mm, open air)": (0.06, None),
             "hole-to-land film (over the plenum taper)": (max(0.03, b["r_hmin"] - P["r_h"]),
                                                            max(0.5 * (b["h_h"] + b["h_min"]), 1e-4)),
             "land strip (b_land, over the film)": (max(b["b_land"], 3e-3), max(b["h_min"], 2e-5)),
             "hole rim (d, open)": (P["d_h"], None)}
    for nm, (ell, gap) in spans.items():
        if gap is None:
            m_a = 2 * RHO * 2 * ell / math.pi / 2     # both sides, wavelength 2 ell: rho*lambda/(2 pi) each side
        else:
            m_a = RHO * (ell / math.pi) ** 2 / gap + RHO * 2 * ell / math.pi / 2   # squeezed layer below + open above
        fs = [1 / (2 * ell) * math.sqrt(Tn / (rho_s + m_a)) for Tn in (0.5 * T, T, 2 * T)]
        out[nm] = dict(span_mm=ell * 1e3, gap_mm=None if gap is None else gap * 1e3, T_N_per_m=T,
                       m_air_kg_m2=m_a, f_Hz=fs[1], f_range_Hz=[fs[0], fs[2]], c_wave=math.sqrt(T / rho_s))
    return out


def analyze_case(d, mp):
    res = dict(name=d["name"], kind=d["kind"], V=d["V"], W_g=d["W_g"])
    b, D, op = d["base"], d["der"], d["op"]
    M = heave_model(d)
    res["model_info"] = M["info"]
    ms = modes(M)
    res["modes"] = ms
    hm = heave_mode(ms)
    res["heave"] = hm
    res["zeta_min"] = min((m["zeta"] for m in ms if m["osc"]), default=None)
    res["re_max"] = max(m["re"] for m in ms)
    res["stable"] = bool(res["re_max"] < 0)
    # static stiffness from the linear model (compare axisym2 k_eq)
    xs = static_gain(M)
    res["k_eq_lin_N_per_mm"] = 1e-3 / xs[0] if xs[0] != 0 else None
    res["k_frozen_N_per_mm"] = -D["H"]["F"] * 1e-3
    st = d.get("stiff_axisym2") or {}
    res["k_eq_axisym2"] = st.get("k_eq_N_per_mm")
    res["k_frozen_axisym2"] = st.get("k_frozen_N_per_mm")
    # sweeps
    sw = []
    for tf in TAU_SWEEP:
        for lm in LF_SWEEP:
            h = heave_mode(modes(heave_model(d, tau_f=tf, lf_mult=lm)))
            mm = modes(heave_model(d, tau_f=tf, lf_mult=lm))
            sw.append(dict(tau_f_ms=tf * 1e3, Lf_mult=lm, heave_f=h["f_Hz"] if h else None,
                           heave_zeta=h["zeta"] if h else None, re_max=max(x["re"] for x in mm),
                           zeta_min=min((x["zeta"] for x in mm if x["osc"]), default=None)))
    res["sweep_fan"] = sw

    def remax(tf):
        return max(x["re"] for x in modes(heave_model(d, tau_f=tf)))
    tc = None
    grid = [0.0, 2e-3, 5e-3, 10e-3, 20e-3, 40e-3, 80e-3, 160e-3, 320e-3, 640e-3, 1.28, 2.56]
    for a0, a1 in zip(grid[:-1], grid[1:]):
        if remax(a0) < 0 <= remax(a1):
            from scipy.optimize import brentq
            tc = brentq(remax, a0, a1, xtol=1e-4)
            break
    res["tau_f_crit_ms"] = tc * 1e3 if tc is not None else None
    if d["kind"] == "donut":
        rs = []
        for rm in RH_SWEEP:
            mm = modes(heave_model(d, rh_mult=rm))
            h = heave_mode(mm)
            rs.append(dict(Rh_mult=rm, heave_f=h["f_Hz"] if h else None, heave_zeta=h["zeta"] if h else None,
                           re_max=max(x["re"] for x in mm)))
        res["sweep_hole_R"] = rs
    # time sims: 5 mm drop (released 5 mm above equilibrium), 1 N push held 1 s then released
    n = len(M["B"])
    x0 = np.zeros(n)
    x0[0] = 5e-3
    t, X = simulate(M, x0, lambda t: 0.0, T=1.5)
    Ch = M["C"]
    ysim = {k: X @ Ch[k] for k in Ch}
    res["drop"] = dict(z_min_mm=float(X[:, 0].min() * 1e3), overshoot_mm=float(-X[:, 0].min() * 1e3),
                       h_min_min_mm=float((b["h_min"] + ysim["h_min"]).min() * 1e3),
                       h_min_max_mm=float((b["h_min"] + ysim["h_min"]).max() * 1e3),
                       h_h_min_mm=float((b["h_h"] + ysim["h_h"]).min() * 1e3),
                       centre_min_mm=float((b["h0"] + ysim["h0"]).min() * 1e3),
                       t_settle_s=_settle(t, X[:, 0], 0.25e-3),
                       p_b_peak=float(np.abs(X[:, 2]).max()))
    t2, X2 = simulate(M, np.zeros(n), lambda t: -1.0 if t < 1.0 else 0.0, T=2.0)
    i1 = int(1.0 / 2e-4)
    res["push1N"] = dict(sink_static_mm=float(xs[0] * 1e3), sink_peak_mm=float(-X2[:i1, 0].min() * 1e3),
                         sink_at_1s_mm=float(-X2[i1, 0] * 1e3), rise_overshoot_mm=float(X2[i1:, 0].max() * 1e3),
                         t_rise90_ms=_rise(t2[i1:] - 1.0, X2[i1:, 0], X2[i1, 0]),
                         dh_min_static_mm=float(xs @ Ch["h_min"] * 1e3), dcentre_static_mm=float(xs @ Ch["h0"] * 1e3))
    # push needed to close the land / to touch the centre pad (linear extrapolation)
    gh = xs @ Ch["h_min"]
    g0 = xs @ Ch["h0"]
    res["push_to_land_touch_N"] = float(b["h_min"] / gh) if gh > 0 and d["kind"] != "sealed" else None
    res["push_to_centre_touch_N"] = float(b["h0"] / g0) if g0 > 0 and b["h0"] > 0 else None
    res["sim"] = dict(t=t[::25].tolist(), drop_z=(X[::25, 0] * 1e3).tolist(),
                      drop_hmin=((b["h_min"] + ysim["h_min"])[::25] * 1e3).tolist(),
                      t2=t2[::25].tolist(), push_z=(X2[::25, 0] * 1e3).tolist())
    # ---------------- pitch / roll
    K = None
    if st.get("K_tilt_Nm_per_rad"):
        K = st["K_tilt_Nm_per_rad"]
        rho = st.get("rho_c_mm", b["r_hmin"] * 1e3) * 1e-3
    else:
        kf = -D["H"]["F"]
        rho = max(b.get("r_c", 0.0), op.get("r_f") or 0.0, b["r_hmin"] if b["Q"] > 0 else 0.0)
        K = 0.5 * kf * A.R_A * rho
    W = d["W_g"] * 1e-3 * G
    zG = Z_G_TOP + A.Z_LIP_BELOW_TOP   # COM above the lip bottom
    Knet = [K - W * (zG + dz) for dz in (-0.015, 0.0, 0.015)]
    tilt = dict(K_tilt=K, K_net=Knet, rho_mm=rho * 1e3)
    for ax, I in (("pitch", mp["I_pitch"]), ("roll", mp["I_roll"])):
        I = I * d["W_g"] / (mp["m"] * 1e3)   # scale to the case mass
        wn = math.sqrt(Knet[1] / I) if Knet[1] > 0 else float("nan")
        c_sq = M["info"]["c_sq"] * A.R_A ** 2 / 2
        tau_l = M["info"].get("tau_l", 0.0)
        z_sq = c_sq / (2 * math.sqrt(Knet[1] * I))
        z_lag = K * tau_l / (2 * math.sqrt(Knet[1] * I))     # bound: all of K lagged by the land inertia
        z_mem = ETA_LDPE / 2 * 0.2                            # 20 % of K elastic (guess) x loss factor
        tilt[ax] = dict(I=I, f_Hz=wn / 2 / math.pi, zeta_sq=z_sq, zeta_lo=z_sq - z_lag, zeta_hi=z_sq + z_mem)
    res["tilt"] = tilt
    # ---------------- trim: COM offsets, thrust, land touchdown
    dhdH = D["H"]["h_min"] if d["kind"] != "sealed" else None
    trim = dict(dhmin_dH=dhdH)
    rows = []
    for nm, e in (("BAL x 3.7", 0.0037), ("BAL y -1.7", -0.0017), ("+10 mm", 0.010), ("-10 mm", -0.010)):
        a = W * e / Knet[1]
        dH_edge = a * A.R_A
        row = dict(case=nm, e_mm=e * 1e3, tilt_deg=math.degrees(a), edge_dH_mm=dH_edge * 1e3)
        if dhdH:
            row["land_dh_low_side_mm"] = -abs(dhdH * dH_edge) * 1e3
            row["h_min_low_side_mm"] = (b["h_min"] - abs(dhdH * dH_edge)) * 1e3
            row["side_force_N"] = 0.5 * D["H"]["M_r"] * A.R_A * abs(a)
        rows.append(row)
    trim["com"] = rows
    if dhdH and dhdH > 0:
        a_t = b["h_min"] / (dhdH * A.R_A)
        trim["e_touch_mm"] = a_t * Knet[1] / W * 1e3
        trim["tilt_touch_deg"] = math.degrees(a_t)
    th = []
    for T in T_THRUST:
        for nm, lever in (("accelerating", Z_FAN_TOP - Z_G_TOP),
                          ("steady, drag at floor", Z_FAN_TOP + A.Z_LIP_BELOW_TOP + b["H"])):
            a = T * lever / Knet[1]
            r = dict(T_N=T, case=nm, lever_mm=lever * 1e3, pitch_deg=math.degrees(a), edge_dH_mm=a * A.R_A * 1e3)
            if dhdH:
                r["h_min_front_mm"] = (b["h_min"] - dhdH * a * A.R_A) * 1e3
            th.append(r)
    trim["thrust"] = th
    trim["side_force_per_mrad_N"] = 0.5 * D["H"]["M_r"] * A.R_A * 1e-3 if b["Q"] > 0 else 0.0
    res["trim"] = trim
    # ---------------- drag
    Fc = max(b.get("F_c", 0.0), 0.0)
    if d["kind"] == "sealed":
        Fc = op["F_c"]
    drag = dict(F_c=Fc, contact_lo=MU_FRIC[0] * Fc, contact_hi=MU_FRIC[1] * Fc)
    U = (0.103, 0.308, 0.5)
    A_land = 2 * math.pi * b["r_hmin"] * max(b["b_land"], 1e-3) if b["Q"] > 0 else 0.0
    drag["couette"] = [MU * u * A_land / max(b["h_min"], 1e-5) for u in U] if b["Q"] > 0 else [0, 0, 0]
    drag["momentum"] = [RHO * b["Q"] * u for u in U]
    drag["aero"] = [0.5 * RHO * u * u * 1.0 * 0.06 for u in U]     # Cd 1.0, frontal 0.06 m^2, ASSUMED
    drag["U_m_s"] = list(U)
    drag["total_float"] = [drag["couette"][i] + drag["momentum"][i] + drag["aero"][i] for i in range(3)]
    drag["slope_equal_margin_mm_per_m"] = MARGIN / W * 1e3
    drag["slope_equal_side_force_BAL_mm_per_m"] = (rows[0]["side_force_N"] / W * 1e3) if dhdH else None
    drag["slope_to_slide_contact"] = MU_FRIC[0] * Fc / W if Fc > 0 else 0.0
    drag["floats"] = bool(op.get("floats"))
    res["drag"] = drag
    # ---------------- bounce / flutter criteria
    fl = dict()
    if d["kind"] == "donut":
        fl["pb_over_pc"] = b["p_b"] / b["p_c"]
        P = make_P(d["cfg_full"])
        fl["h_h_mm"] = b["h_h"] * 1e3
        fl["d_over_4_mm"] = P["d_h"] / 4 * 1e3
        fl["h_h_over_d4"] = b["h_h"] / (P["d_h"] / 4)
        fl["h_h_min_drop_over_d4"] = res["drop"]["h_h_min_mm"] / (P["d_h"] / 4 * 1e3)
    else:
        P = make_P(d["cfg_full"])
        fl["pb_over_pc"] = None
        fl["h_h_mm"] = b["h_h"] * 1e3
        fl["d_over_4_mm"] = P["d_h"] / 4 * 1e3
        fl["h_h_over_d4"] = b["h_h"] / (P["d_h"] / 4)
    fl["fan_slope_Pa_per_Ls"] = (M["info"]["s_fan"] + M["info"]["s_port"]) * 1e-3
    fl["fan_slope_negative"] = bool(M["info"]["s_fan"] + M["info"]["s_port"] < 0)
    fl["p_min_film_Pa"] = b.get("p_min_film")
    fl["membrane"] = membrane_waves(d)
    if d["kind"] == "donut":
        fl["helmholtz_Hz"] = M["info"]["f_helm"]
        Uj = math.sqrt(2 * (b["p_b"] - b["p_c"]) / RHO)
        fl["hole_jet_U"] = Uj
        fl["hole_shedding_Hz"] = [0.2 * Uj / P["d_h"], 0.6 * Uj / P["d_h"]]
    res["flutter"] = fl
    return res


def _settle(t, z, tol):
    big = np.where(np.abs(z) > tol)[0]
    return float(t[big[-1]]) if len(big) else 0.0


def _rise(t, z, z0):
    if z0 == 0:
        return None
    idx = np.where(np.abs(z) < 0.1 * abs(z0))[0]
    return float(t[idx[0]] * 1e3) if len(idx) else None


def run_analyze():
    ders = json.load(open(os.path.join(RES, "derivs.json")))
    mp = mass_props()
    out = dict(mass_props=mp, cases=[])
    for d in ders:
        if "error" in d or "der" not in d or ("H" not in d["der"]) or ("p_b" not in d["der"]):
            out["cases"].append(dict(name=d["name"], error=d.get("error", "missing partials"), warn=d.get("warn")))
            continue
        if d["kind"] == "donut" and "p_c" not in d["der"]:
            out["cases"].append(dict(name=d["name"], error="missing p_c partial"))
            continue
        try:
            r = analyze_case(d, mp)
            r["op"] = d["op"]
            r["base"] = {k: v for k, v in d["base"].items()}
            r["lin_check"] = d.get("lin_check")
            out["cases"].append(r)
        except Exception as e:
            import traceback
            traceback.print_exc()
            out["cases"].append(dict(name=d["name"], error=repr(e)))
    json.dump(out, open(os.path.join(RES, "dynamics.json"), "w"), indent=1, default=float)
    txt = summary_text(out)
    open(os.path.join(RES, "dynamics_summary.txt"), "w").write(txt)
    print(txt)
    try:
        plots(out)
    except Exception as e:
        print("plots failed:", e)


def summary_text(out):
    mp = out["mass_props"]
    L = [f"mass {mp['m']*1e3:.0f} g COM {np.round(mp['com_mm'],1).tolist()} mm  I_pitch {mp['I_pitch']:.4f} "
         f"I_roll {mp['I_roll']:.4f} I_yaw {mp['I_yaw']:.4f} kg m^2"]
    L.append("case                   kind    stable  heave f/zeta      zeta_min  k_eq lin/ax2  k_fr   drop: hmin_min  push1N sink/dh_min  F_land_touch  pitch f/zeta[lo,hi]  roll f   e_touch  Fc  drag_hi")
    for c in out["cases"]:
        if "error" in c:
            L.append(f"{c['name']:22s} ERROR {c['error']}")
            continue
        h = c["heave"] or {}
        tl = c["tilt"]
        L.append(f"{c['name']:22s} {c['kind']:7s} {str(c['stable']):6s} "
                 f"{h.get('f_Hz', float('nan')):5.2f}Hz/{h.get('zeta', float('nan')):6.3f}  "
                 f"{c['zeta_min'] if c['zeta_min'] is not None else float('nan'):7.3f}  "
                 f"{c['k_eq_lin_N_per_mm']:5.2f}/{(c['k_eq_axisym2'] or float('nan')):5.2f}  {c['k_frozen_N_per_mm']:5.2f}  "
                 f"{c['drop']['h_min_min_mm']:7.3f}  {c['push1N']['sink_static_mm']:6.3f}/{c['push1N']['dh_min_static_mm']:6.3f}  "
                 f"{(c['push_to_land_touch_N'] or float('nan')):6.2f}  "
                 f"{tl['pitch']['f_Hz']:4.2f}/{tl['pitch']['zeta_sq']:.4f}[{tl['pitch']['zeta_lo']:.3f},{tl['pitch']['zeta_hi']:.3f}]  "
                 f"{tl['roll']['f_Hz']:4.2f}  {(c['trim'].get('e_touch_mm') or float('nan')):6.1f}  "
                 f"{c['drag']['F_c']:5.2f} {c['drag']['contact_hi']:5.2f}")
    return "\n".join(L) + "\n"


def plots(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sel = [c for c in out["cases"] if "error" not in c and (c["name"].startswith("top") or c["name"].startswith("B1_")
                                                            or c["name"] == "B3_11.0")]
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    for c in sel:
        s = c["sim"]
        ax[0, 0].plot(s["t"], s["drop_z"], label=c["name"], lw=1)
        ax[0, 1].plot(s["t"], s["drop_hmin"], lw=1)
        ax[1, 0].plot(s["t2"], s["push_z"], lw=1)
    ax[0, 0].set(title="5 mm drop: deck height deviation (mm)", xlabel="s")
    ax[0, 1].set(title="5 mm drop: land gap h_min (mm), linear", xlabel="s")
    ax[0, 1].axhline(0, color="k", lw=0.5)
    ax[1, 0].set(title="1 N push for 1 s, then released: deck (mm)", xlabel="s")
    for c in sel:
        sw = [r for r in c["sweep_fan"] if r["Lf_mult"] == 1.0]
        ax[1, 1].plot([r["tau_f_ms"] for r in sw], [r["heave_zeta"] for r in sw], "o-", ms=3, lw=1)
    ax[1, 1].set(title="heave damping ratio vs fan lag tau_f", xlabel="tau_f (ms)", xscale="symlog")
    ax[1, 1].axhline(0, color="k", lw=0.5)
    ax[0, 0].legend(fontsize=6, ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(RES, "dynamics_time.png"), dpi=110)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["ops", "analyze", "all", "mass"])
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--cases", default=None, help="comma list of name prefixes for ops")
    a = ap.parse_args()
    t0 = time.time()
    filt = a.cases.split(",") if a.cases else None
    if a.cmd == "mass":
        print(json.dumps(mass_props(), indent=1))
    if a.cmd in ("ops", "all"):
        run_ops(a.jobs, filt)
    if a.cmd in ("analyze", "all"):
        run_analyze()
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
