#!/usr/bin/env python3
"""
axisym2.py -- axisymmetric skirt model v2 (pillow AND donut) for the blower hover racer.

Run from the repo root:
    python skirt_cfd/axisym2/axisym2.py --help
    python skirt_cfd/axisym2/axisym2.py fit                 # refit the CFD hole law  (~5 s)
    python skirt_cfd/axisym2/axisym2.py validate            # v2 vs the original model (~2-4 min)
    python skirt_cfd/axisym2/axisym2.py bench [-j 4]        # benchmarks B1-B5 x 3 V (~3-6 min)
    python skirt_cfd/axisym2/axisym2.py maps  [-j 6]        # design maps 11.0 / 9.9 V (~20-40 min)
    python skirt_cfd/axisym2/axisym2.py stiff               # heave / pitch stiffness of the top 3
    python skirt_cfd/axisym2/axisym2.py one --mode donut --V 9.9 --W 2730 --N 6 --d 16 --rh 80 --rt 49.5 --Lt 25

Optimiser entry point:  solve(config) -> dict   (see default_config() for the keys).

Started from research/first_principles_model.py (copied here as first_principles_model_orig.py;
the membrane ODE, tension-field wrinkling, Reynolds film and the shooting idea are the same).
New in v2:
 (a) real concave Delta BFB1212GH-A curve + port/guard loss k Q^2, 5000 rpm variant, fan current
 (b) CFD-fitted hole law (OpenFOAM sweep) with the discrete-hole spreading term
 (c) DONUT mode: tie ring at r_t, cord length L_t, plenum p_c < p_b, holes on the inner flank
 (d) thick pad option (thickness t_p, rigid, areal mass)
 (e) free sheet length per side ("slack") as a variable + floating plan size vs rule 3a
 (f) contact force -> drag with mu, vs the thrust margin
 (g) square-vs-circle equivalence (sector/strip comparison, see square_check())

Frame: z up from the FLOOR (z = 0); r from the craft axis; s = material arc length of the
film measured from the centre in the flat sheet.  SI units inside, mm/g/Pa/L/s in outputs.
"""
import argparse
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
RHO = 1.20      # kg/m^3 room air
MU = 1.81e-5    # Pa s
G = 9.81

# ----------------------------------------------------------------------------------------------
# geometry (research/geometry_spec.json): bowed 330 x 320 deck, edge area 103 459 mm^2
A_DECK = 0.103459
R_A = math.sqrt(A_DECK / math.pi)          # 0.18147 m equal-area circle (lip bottom / ridge line)
HALF_X, HALF_Y = 0.165, 0.160              # mid-side half widths of the deck edge
RIDGE = 0.0016                             # ridge sticks out 1.6 mm past the edge
Z_LIP_BELOW_TOP = 0.01084                  # lip bottom is 10.84 mm below the top face
ZG_ABOVE_LIP = 0.031                       # COM ~20 mm above top face (estimate, +-15 mm)
COM_OFFSET = (0.0037, -0.0017)             # m, BAL line (3.7, -1.7)
THRUST_MARGIN = 0.025                      # N, thrust margin quoted by the orchestrator

# ----------------------------------------------------------------------------------------------
# (a) fan: Delta BFB1212GH-A, catalogue curve (research/blower_curve.md section 3 fit)
FAN_P0, FAN_Q0, FAN_V0 = 1020.0, 28.5e-3, 12.0
FAN_I0 = 3.30                     # A at 12 V free air (catalogue, = max-power point)
I_SHUTOFF_FRAC = 0.55             # ASSUMED I(shut-off)/I(free air) at fixed V (0.45-0.65 band, unverified)
K_PORT = 9.0 / 0.013 ** 2         # port + guard plates: ~9 Pa at 13 L/s (blower_curve.md / geometry_spec #7)
VARIANTS = {                      # speed ratio vs 4400 rpm, rated current
    "cat": (1.0, 3.30),
    "5000": (5000.0 / 4400.0, 3.96),   # 4-wire reseller unit (unverified): p x1.29, Q x1.14
    "line": (1.0, 3.30),               # legacy straight line (validation only)
}


def fan_pb(Q, V, variant="cat", k_port=K_PORT):
    """Bag pressure (Pa) available below the port for flow Q (m^3/s)."""
    k, _ = VARIANTS[variant]
    s = V / FAN_V0 * k
    pmax, qmax = FAN_P0 * s * s, FAN_Q0 * s
    x = max(Q, 0.0) / qmax
    if variant == "line":
        f = 1 - x
    else:
        f = 1 - 0.7567 * x - 0.2514 * x ** 3.736 if x <= 1 else -(x - 1) * 5
    return pmax * f - k_port * Q * Q


def fan_current(Q, V, variant="cat"):
    """Supply current (A).  Assumption (stated in axisym2.md): at fixed V the input power grows
    linearly with Q/Qmax from I_SHUTOFF_FRAC x (free-air power) to the free-air power, and the
    free-air current scales as (V/12)^2 (P ~ N^3, N ~ V).  Delta publishes no power-flow curve."""
    k, i0 = VARIANTS[variant]
    s = V / FAN_V0
    qmax = FAN_Q0 * s * k
    x = min(max(Q / qmax, 0.0), 1.0)
    return i0 * s * s * (I_SHUTOFF_FRAC + (1 - I_SHUTOFF_FRAC) * x)


# ----------------------------------------------------------------------------------------------
# (b) hole law fitted to the OpenFOAM sweep (fit with `axisym2.py fit`; results/hole_fit.json)
#   dp = rho/2 Q1^2 / A_eff^2 + K_v 6 mu Q1 ln(R_out/a) / (pi h^3)
#   A_eff = ((C_o pi d^2/4)^-n + (C_c pi d h)^-n)^(-1/n)
# Q1 = flow per hole, h = stand-off of the sheet's floor face, a = d/2.
# In the CFD case R_out = a + 24 mm; in the skirt the viscous spreading runs out to the
# discrete-hole spreading radius R_s = max(1.5 a, 2 pi r_h / (4 N)) (the v1 "full" law term).
HOLE_FIT_DEFAULT = dict(C_o=0.787, C_c=1.436, n=0.803, K_v=1.46, lgap=0.024)


def load_hole_fit():
    try:
        with open(os.path.join(RES, "hole_fit.json")) as f:
            return json.load(f)["params"]
    except Exception:
        return dict(HOLE_FIT_DEFAULT)


HOLE_FIT = load_hole_fit()


def hole_dp1(Q1, d, h, R_out=None, fit=None):
    """Loss (Pa) of ONE hole of diameter d at stand-off h passing Q1 (CFD law)."""
    f = fit or HOLE_FIT
    h = max(h, 1e-6)
    a = d / 2
    Ao = f["C_o"] * math.pi * d * d / 4
    Ac = f["C_c"] * math.pi * d * h
    n = f["n"]
    Aeff = (Ao ** -n + Ac ** -n) ** (-1 / n)
    if R_out is None:
        R_out = a + f["lgap"]
    lnr = math.log(max(R_out, 1.05 * a) / a)
    return 0.5 * RHO * (Q1 / Aeff) ** 2 + f["K_v"] * 6 * MU * Q1 * lnr / (math.pi * h ** 3)


def hole_dp(Q, h_h, P):
    """Bag -> ring-average gap/plenum loss for total flow Q through the N holes."""
    law = P["hole_law"]
    N, d, r_h = P["N_h"], P["d_h"], P["r_h"]
    a = d / 2
    R_s = max(1.5 * a, 2 * math.pi * r_h / N / 4)
    if law == "cfd":
        # spreading only matters while the holes sit in a thin film; in a plenum (big h) it is ~0
        return hole_dp1(Q / N, d, h_h, R_out=R_s)
    # legacy laws of first_principles_model.py (validation)
    A_h = N * math.pi * d * d / 4
    inv2 = 1 / A_h ** 2
    if law == "ring":
        inv2 += 1 / (2 * math.pi * r_h * max(h_h, 1e-7)) ** 2
    if law in ("curtain", "full"):
        inv2 += 1 / (N * math.pi * d * max(h_h, 1e-7)) ** 2
    dp = 0.5 * RHO * (Q / P["Cd"]) ** 2 * inv2
    if law == "full":
        dp += 6 * MU * (Q / N) * math.log(R_s / a) / (math.pi * max(h_h, 1e-7) ** 3)
    return dp


def fit_hole_law(path=None, verbose=True):
    """Least-squares fit of (C_o, C_c, n, K_v) to the CFD points (kOmegaSST), residual ln(Q)."""
    path = path or os.path.join(RES, "cfd_hole_points.json")
    pts = [r for r in json.load(open(path)) if r.get("model") == "kOmegaSST"]
    lam = [r for r in json.load(open(path)) if r.get("model") == "laminar"]

    def qpred(r, p):
        fit = dict(C_o=p[0], C_c=p[1], n=p[2], K_v=p[3], lgap=r["lgap_mm"] / 1e3)
        d, h, dp = r["d_mm"] / 1e3, r["h_mm"] / 1e3, r["dp_Pa"]
        return brentq(lambda Q: hole_dp1(Q, d, h, fit=fit) - dp, 1e-10, 1.0)

    def res(p):
        return np.array([math.log(qpred(r, p) / (r["Q_Ls"] / 1e3)) for r in pts])
    s = least_squares(res, [0.7, 1.0, 1.5, 1.2], bounds=([0.3, 0.3, 0.4, 0.1], [1.2, 3.0, 8.0, 5.0]))
    p = s.x
    # parameter uncertainty from the Jacobian (residual rms as sigma)
    J = s.jac
    rms = float(np.sqrt(np.mean(s.fun ** 2)))
    try:
        cov = np.linalg.inv(J.T @ J) * rms ** 2
        sig = np.sqrt(np.diag(cov)).tolist()
    except np.linalg.LinAlgError:
        sig = [float("nan")] * 4
    rows = []
    for r, e in zip(pts, s.fun):
        rows.append(dict(case=r["case"], d=r["d_mm"], h=r["h_mm"], dp=r["dp_Pa"], Q_cfd=r["Q_Ls"],
                         Cd_curtain=r["Cd_curtain"], resid_pct=100 * float(e)))
    lam_rows = []
    for r in lam:
        q = qpred(r, p)
        lam_rows.append(dict(case=r["case"], Q_cfd=r["Q_Ls"], Q_fit=q * 1e3, diff_pct=100 * (q * 1e3 / r["Q_Ls"] - 1)))
    out = dict(params=dict(C_o=p[0], C_c=p[1], n=p[2], K_v=p[3], lgap=0.024), sigma=sig,
               rms_lnQ=rms, max_abs_lnQ=float(np.max(np.abs(s.fun))), n_points=len(pts),
               form="dp = rho/2 (Q1/A_eff)^2 + K_v*6 mu Q1 ln(R_out/a)/(pi h^3); "
                    "A_eff = ((C_o pi d^2/4)^-n + (C_c pi d h)^-n)^(-1/n)",
               residuals=rows, laminar_check=lam_rows,
               when=time.strftime("%Y-%m-%d %H:%M"))
    with open(os.path.join(RES, "hole_fit.json"), "w") as f:
        json.dump(out, f, indent=1)
    if verbose:
        print(f"hole fit on {len(pts)} kOmegaSST points: C_o={p[0]:.3f} C_c={p[1]:.3f} n={p[2]:.3f} K_v={p[3]:.3f}"
              f"  sigma={['%.3f' % x for x in sig]}  rms(lnQ)={rms*100:.1f}%  max={out['max_abs_lnQ']*100:.1f}%")
        for r in rows:
            print(f"   {r['case']:34s} Cd_cur={r['Cd_curtain']:.3f} resid={r['resid_pct']:+5.1f}%")
        for r in lam_rows:
            print(f"   laminar {r['case']:30s} Q_cfd={r['Q_cfd']:.3f} fit={r['Q_fit']:.3f} ({r['diff_pct']:+.1f}%)")
    global HOLE_FIT
    HOLE_FIT = out["params"]
    return out


# ----------------------------------------------------------------------------------------------
# configuration
def default_config():
    """Every key an optimiser may set.  Lengths m, mass g, V volts."""
    return dict(
        mode="pillow",          # "pillow" (no tie) | "donut" (centre tie ring)
        W_g=2641.0,             # craft mass, g
        V=11.0, variant="cat",  # fan voltage, "cat" | "5000" | "line" (legacy straight line)
        k_port=K_PORT,
        R_a=R_A,                # equal-area radius of the lip/ridge line
        slack=0.0604,           # free sheet below the ridge, per side (geometry_spec: 60.4 mm)
        r_p=0.070, t_p=0.48e-3, pad_areal=0.48e-3 * 1240.0,   # pad radius, thickness, kg/m^2
        pad_Et=3.5e9 * 0.48e-3,  # in-plane stiffness of the pad (PLA), N/m; inf for a rigid board
        t_film=76e-6, rho_film=920.0, E_film=180e6, nu_film=0.45,
        N_h=2, d_h=0.024, r_h=0.100,
        hole_law="cfd", Cd=0.62,  # Cd only for the legacy laws
        r_t=0.0495, L_t=0.025,    # donut: tie ring radius (sheet) and cord length (rib bottom -> sheet)
        eta=0.5,                  # pressure recovery fraction in a widening film (acceleration loss always on)
        accel=True,               # include the averaged inertia (1.2 rho U^2) term at all
        z_cut=0.015, phi_cut=1.2,
        mu_fric=(0.2, 0.4),
    )


def derived(P):
    P = dict(P)
    P["W"] = P["W_g"] * 1e-3 * G
    P["L"] = P["R_a"] + P["slack"]
    P["w_pad"] = P["pad_areal"] * G
    P["w_film"] = P["t_film"] * P["rho_film"] * G
    P["Et_film"] = P["E_film"] * P["t_film"]
    P["A_h"] = P["N_h"] * math.pi * P["d_h"] ** 2 / 4
    if P["mode"] == "donut":
        # a rigid (thick) pad holds the sheet flat out to its rim; a 0.48 mm PLA pad does not
        # (a 20-40 mm overhang past the cords bends 3-30 mm under ~40 N/m of rim pull), so the
        # free meridian starts at the cords and the pad beyond them is lumped in as film.
        P["s0"] = max(P["r_t"], P["r_p"]) if P["pad_Et"] == float("inf") else P["r_t"]
    else:
        P["s0"] = P["r_p"]
    return P


# ----------------------------------------------------------------------------------------------
# membrane + film shooting
#   pillow  x = [lnQ(L/s), ln delta, ln T0, xi]
#       xi >= 0      : pad floats, pad bottom gap h0 = xi mm
#       -1 <= xi < 0 : pad on the floor, contact F_c = -xi * F_lim (rim slope from free value down to
#                      0, or down to -30 deg for a thick pad)
#       xi < -1      : pad + film on the floor out to r_c = r_p + (-xi - 1) * 10 mm (tangent lift-off)
#   donut   x = [lnQ, ln delta, ln T0, phi0, z0(mm)]   (film leaves the tie/pad rim s0 at height z0)
def unpack(x, P):
    Q = math.exp(x[0]) * 1e-3
    delta = math.exp(x[1])
    T0 = math.exp(x[2])
    return Q, delta, T0


def hencky_sag(q, a, Et):
    """Centre deflection of a clamped circular membrane (Hencky, nu ~ 0.3)."""
    if Et == float("inf") or q <= 0:
        return 0.0
    return 0.662 * a * (q * a / Et) ** (1 / 3)


def shoot(x, P, want_profile=False):
    Q, delta, T0 = unpack(x, P)
    p_b = P["pb_frozen"] if P.get("pb_frozen") else fan_pb(Q, P["V"], P["variant"], P["k_port"])
    p_c = p_b - delta
    r_p, r_h, L, s0 = P["r_p"], P["r_h"], P["L"], P["s0"]
    w_f, w_p = P["w_film"], P["w_pad"]
    g_sw = T0 * (1 - P["nu_film"] ** 2) / P["Et_film"]
    info = dict(Q=Q, p_b=p_b, p_c=p_c, delta=delta, T0=T0, F_c=0.0, F_tie=0.0)
    load_pad = (delta + w_p + w_f) * math.pi * r_p ** 2
    thick = P["t_p"] > 0.2e-3

    if P["mode"] == "pillow":
        xi = x[3]
        info["xi"] = xi
        sfree = load_pad / (2 * math.pi * r_p * T0)
        if xi >= 0:
            s_start, z0, sphi = r_p, xi * 1e-3 + P["t_p"], sfree
            info["h0"] = xi * 1e-3
        elif xi >= -1:
            s_low = -0.5 if thick else 0.0
            sphi = sfree + xi * (sfree - s_low)
            info["F_c"] = load_pad - 2 * math.pi * r_p * T0 * sphi
            s_start, z0 = r_p, P["t_p"]
            info["h0"] = 0.0
        else:
            r_c = min(r_p + (-xi - 1) * 0.010, P.get("rc_cap", r_h - 0.002))
            s_start, z0, sphi = r_c, 0.0, 0.0
            info["F_c"] = load_pad + (delta + w_f) * math.pi * (r_c ** 2 - r_p ** 2)
            info["h0"] = 0.0
            info["r_c"] = r_c
        if xi < 0:
            info.setdefault("r_c", r_p)
        if abs(sphi) >= 1:
            return None, dict(fail="pad slope > 90 deg")
        phi0 = math.asin(sphi)
    else:
        phi0, z0 = x[3], x[4] * 1e-3
        s_start = s0
        # vertical balance of the centre disc (drum + pad) -> cord tension
        info["F_tie"] = (delta + w_f) * math.pi * s0 ** 2 + w_p * math.pi * r_p ** 2 \
            - 2 * math.pi * s0 * T0 * math.sin(phi0)
        q = delta + w_f + (w_p if r_p >= P["r_t"] else 0.0)
        Et = P["pad_Et"] + P["Et_film"] if r_p >= P["r_t"] else P["Et_film"]
        sag = min(hencky_sag(q, P["r_t"], Et), q * P["r_t"] ** 2 / (4 * max(T0 * math.cos(phi0), 1e-6)))
        info["sag"] = sag
        info["h0"] = z0 - sag - P["t_p"]          # pad bottom clearance at the centre
        if z0 <= 0:
            return None, dict(fail="tie rim below floor")
    y0 = [s_start, z0, phi0, p_c, s_start * T0, p_c * math.pi * s_start ** 2]
    info["phi0"] = phi0
    state = {"zone": "I" if s_start < r_h else "F"}
    h_h = None if s_start < r_h else z0
    eta, accel = P["eta"], P["accel"]

    def rhs(s, y):
        r, z, phi, p, N, Iw = y
        zone = state["zone"]
        p_out = 0.0 if zone == "B" else p
        g = max(0.0, (s - r) / s)
        T_h = T0 * max(0.0, 1 - g / g_sw)
        T_m = N / r
        c, sn = math.cos(phi), math.sin(phi)
        dphi = (p_b - p_out + w_f * c - T_h * sn / r) / T_m
        if zone == "F":
            zz = max(z, 1e-7)
            dpdr = -6 * MU * Q / (math.pi * r * zz ** 3)
            if accel:
                U = Q / (2 * math.pi * r * zz)
                rec = 1.2 * RHO * U * U * (1 / r + math.tan(phi) / zz)
                dpdr += eta * rec if rec > 0 else rec
            dp = c * dpdr
        else:
            dp = 0.0
        dIw = p_out * 2 * math.pi * r * c if zone != "B" else 0.0
        return [c, sn, dphi, dp, T_h * c, dIw]

    def ev_rh(s, y):
        return y[0] - r_h
    ev_rh.terminal, ev_rh.direction = True, 1

    def ev_cutz(s, y):
        return y[1] - P["z_cut"] if y[2] > 0 else -1.0
    ev_cutz.terminal, ev_cutz.direction = True, 1

    def ev_cutphi(s, y):
        return y[2] - P["phi_cut"]
    ev_cutphi.terminal, ev_cutphi.direction = True, 1

    def ev_floor(s, y):
        return y[1] - 2e-6
    ev_floor.terminal, ev_floor.direction = True, -1

    def ev_pneg(s, y):
        return y[3] + 5 * p_b
    ev_pneg.terminal, ev_pneg.direction = True, -1

    s, y = s_start, np.array(y0, float)
    segs = []
    p_exit, r_cut, touch = None, None, None
    guard = 0
    while s < L - 1e-12 and guard < 8:
        guard += 1
        zone = state["zone"]
        if zone == "I":
            evs = [ev_rh, ev_floor, ev_cutphi]
        elif zone == "F":
            evs = [ev_cutz, ev_cutphi, ev_floor, ev_pneg]
        else:
            evs = [ev_floor]
        sol = solve_ivp(rhs, (s, L), y, method="LSODA", events=evs,
                        rtol=P.get("rtol", 1e-8), atol=[1e-10, 1e-11, 1e-10, 1e-5, 1e-8, 1e-8],
                        max_step=P.get("max_step", 2e-3))
        segs.append((zone, sol.t, sol.y))
        s, y = sol.t[-1], sol.y[:, -1].copy()
        if sol.status == 1:
            fired = [i for i, te in enumerate(sol.t_events) if len(te)]
            first = min(fired, key=lambda i: sol.t_events[i][0])
            ev = evs[first]
            if ev is ev_floor:
                touch = dict(r=float(y[0]), zone=zone)
                break
            if zone == "I":
                if ev is ev_rh:
                    h_h = y[1]
                    state["zone"] = "F"
                else:                       # rose into the bulge before the holes: holes vent freely
                    h_h = y[1]
                    p_exit, r_cut = y[3], y[0]
                    state["zone"] = "B"
                    info["holes_in_bulge"] = True
            elif zone == "F":
                p_exit, r_cut = y[3], y[0]
                if ev is ev_pneg:
                    info["pneg"] = True
                state["zone"] = "B"
        elif sol.status < 0:
            return None, dict(fail="ivp: " + sol.message)
        else:
            break
    if touch is not None:
        info.update(fail="film touches floor", touch=touch, s_end=s)
        info["segs"] = segs
        return None, info
    if p_exit is None:
        p_exit, r_cut = y[3], y[0]
        info["no_bulge"] = True
    if h_h is None:
        h_h = P["z_cut"]
    Iw = None
    for zone, t, Y in segs:
        if zone != "B":
            Iw = Y[5, -1]
    r_L, z_L, phi_L, _, N_L, _ = y
    info.update(h_h=h_h, p_exit=p_exit, r_cut=r_cut, r_L=r_L, H=z_L, phi_L=phi_L, T_L=N_L / r_L,
                Iw=Iw, s_end=s)
    if want_profile:
        info["segs"] = segs
    return y, info


def residuals(x, P, hole=True):
    y, info = shoot(x, P)
    n = 5 if P["mode"] == "donut" else 4
    if y is None:
        pen = np.ones(n) * 10
        if info.get("touch"):   # graded penalty: how far along the meridian it got
            pen *= 1 + (P["L"] - info.get("s_end", 0)) / P["L"]
        return pen
    p_b = max(info["p_b"], 1.0)
    r = [(info["r_L"] - P["R_a"]) / P["R_a"] * 10,
         info["p_exit"] / p_b,
         (info["Iw"] + info["F_c"] - P["W"]) / P["W"]]
    if P["mode"] == "donut":
        r.append((info["H"] - x[4] * 1e-3 - P["L_t"]) / 0.01)
    if hole:
        r.append((info["delta"] - hole_dp(info["Q"], info["h_h"], P)) / p_b)
    else:
        r.append(0.0)
    return np.array(r)


# ----------------------------------------------------------------------------------------------
# branch solving: for each flow Q solve the skirt alone (all residuals but the hole law),
# then find where the hole law is met.
TOL = 1e-12


def _bounds(P):
    if P["mode"] == "pillow":
        rcmax = P.get("rc_cap", P["r_h"] - 0.002)
        lb = np.array([math.log(0.05), math.log(2.0), -1 - (rcmax - P["r_p"]) / 0.010])
        ub = np.array([math.log(3000.0), math.log(3000.0), 25.0])
    else:
        lb = np.array([math.log(0.05), math.log(0.5), -1.4, 0.3])
        ub = np.array([math.log(3000.0), math.log(3000.0), 1.4, 300.0])
    return lb, ub


def _seeds(P):
    if P["mode"] == "pillow":
        return [np.array([math.log(30.0), math.log(70.0), 0.3]),
                np.array([math.log(300.0), math.log(90.0), -3.0]),
                np.array([math.log(3.0), math.log(60.0), 1.0]),
                np.array([math.log(100.0), math.log(80.0), -0.5])]
    s = []
    for dl in (100.0, 300.0, 30.0):
        for T in (30.0, 60.0, 12.0):
            for zt in (25.0, 45.0, 12.0):
                s.append(np.array([math.log(dl), math.log(T), -0.4, zt]))
    return s


def skirt_at_Q(P, Q, z0=None, max_seeds=None):
    lb, ub = _bounds(P)
    lq = math.log(Q * 1e3)
    m = 4 if P["mode"] == "donut" else 3

    def f(z):
        return residuals(np.r_[lq, z], P, hole=False)[:m]
    seeds = ([] if z0 is None else [z0]) + _seeds(P)
    if max_seeds:
        seeds = seeds[:max_seeds]
    best = None
    xs = [0.5, 0.3, 0.3] if m == 3 else [0.5, 0.3, 0.2, 5.0]
    for zz in seeds:
        try:
            r = least_squares(f, np.clip(zz, lb + 1e-6, ub - 1e-6), bounds=(lb, ub), method="trf",
                              x_scale=xs, max_nfev=60 if m == 3 else 80, xtol=1e-13, ftol=1e-13, gtol=1e-13)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
        if r.cost < TOL:
            break
    if best is None:
        return False, None, 1e9
    return best.cost < TOL, best.x, best.cost


def scan(P, n=18, qlo=0.3e-3, verbose=False):
    k, _ = VARIANTS[P["variant"]]
    Qmax = FAN_Q0 * P["V"] / FAN_V0 * k
    out, z, fails = [], None, 0
    for Q in np.geomspace(qlo, 0.85 * Qmax, n):
        ok, z1, cost = skirt_at_Q(P, Q, z, max_seeds=(None if z is None else 6))
        out.append((Q, z1, ok, cost))
        if verbose:
            print(f"   scan Q={Q*1e3:.2f} ok={ok} cost={cost:.1e}", flush=True)
        if ok:
            z, fails = z1, 0
        else:
            fails += 1
            if fails >= 2 and any(o[2] for o in out):
                break
    return out


def hole_resid(P, Q, z):
    return residuals(np.r_[math.log(Q * 1e3), z], P)[-1]


def roots_on_branch(P, sc):
    sols = []
    pts = [(Q, z, hole_resid(P, Q, z)) for Q, z, ok, c in sc if ok]
    for (Qa, za, fa), (Qb, zb, fb) in zip(pts[:-1], pts[1:]):
        if fa == 0 or fa * fb < 0:
            cache = {"z": za}

            def g(lq):
                ok, z, c = skirt_at_Q(P, math.exp(lq), cache["z"], max_seeds=4)
                if z is not None:
                    cache["z"] = z
                return hole_resid(P, math.exp(lq), cache["z"])
            try:
                lq = brentq(g, math.log(Qa), math.log(Qb), xtol=2e-4)
            except Exception:
                continue
            ok, z, c = skirt_at_Q(P, math.exp(lq), cache["z"], max_seeds=4)
            if not ok:
                continue
            x = np.r_[math.log(math.exp(lq) * 1e3), z]
            sols.append(finish(x, P, c))
    return sols, pts


def finish(x, P, cost=0.0):
    y, info = shoot(x, P, want_profile=True)
    info["x"] = [float(v) for v in x]
    info["cost"] = cost
    info["resid"] = residuals(x, P).tolist()
    post(info, P)
    return info


# ----------------------------------------------------------------------------------------------
def post(info, P):
    segs = info.pop("segs")
    near = [(t, Y) for zone, t, Y in segs if zone != "B"]
    r = np.concatenate([Y[0] for t, Y in near])
    z = np.concatenate([Y[1] for t, Y in near])
    p = np.concatenate([Y[3] for t, Y in near])
    phi = np.concatenate([Y[2] for t, Y in near])
    s_ = np.concatenate([t for t, Y in near])
    allr = np.concatenate([Y[0] for zone, t, Y in segs])
    allz = np.concatenate([Y[1] for zone, t, Y in segs])
    W, p_b, p_c = P["W"], info["p_b"], info["p_c"]
    # land / seal: the minimum gap outside the centre disc (and outside the hole ring)
    mask = r >= P["r_h"] - 1e-9
    if not mask.any():
        mask = np.ones_like(r, bool)
    i_min = int(np.argmin(np.where(mask, z, 1e9)))
    info["h_min"] = float(z[i_min])
    info["r_hmin"] = float(r[i_min])
    info["g_land"] = float(max(0.0, (s_[i_min] - r[i_min]) / s_[i_min]))   # hoop excess at the land
    i_all = int(np.argmin(z))
    info["h_min_all"] = float(z[i_all])
    info["r_hmin_all"] = float(r[i_all])
    # footprint: where the film pressure falls to half p_c (pillow) or to half p_c past the land (donut)
    pm = np.where(r >= info["r_hmin"] - 0.03, p, p_c)
    j = int(np.argmax(pm < 0.5 * p_c)) if np.any(pm < 0.5 * p_c) else len(p) - 1
    info["r_half"] = float(r[j])
    info["r_eq"] = math.sqrt(W / (math.pi * max(p_b, 1)))
    info["p_min"] = float(p.min())
    info["r_max"] = float(allr.max())
    info["z_at_rmax"] = float(allz[int(np.argmax(allr))])
    info["bulge_out"] = info["r_max"] - P["R_a"]
    info["current_A"] = fan_current(info["Q"], P["V"], P["variant"])
    # contact and drag
    Fc = max(info["F_c"], 0.0)
    info["drag_lo"], info["drag_hi"] = P["mu_fric"][0] * Fc, P["mu_fric"][1] * Fc
    info["floats"] = bool(Fc <= 1e-9 and info["h_min"] > 0 and info.get("h0", 1) > 0)
    info["centre_clear"] = info.get("h0", 0.0)
    # profile samples (r mm : gap mm, p Pa)
    order = np.argsort(r)
    info["profile"] = [(float(a * 1e3), float(np.interp(a, r[order], z[order]) * 1e3),
                        float(np.interp(a, r[order], p[order])))
                       for a in np.arange(max(0.0, r.min()), r.max(), 0.005)]
    # plan size (rule 3a) from plane-strain strips at the two mid-sides with the solved H.
    # the floor tangent point: last near-floor point with gap < 2 mm (pillow) / the land (donut)
    low = np.where(z < 0.002)[0]
    k = int(low.max()) if len(low) else i_min
    info["r_f"] = float(r[k])
    info["excess"] = float(s_[k] - r[k])
    info["plan"] = plan_size(P, info["H"], info["excess"], p_b)
    info["square"] = square_check(P, info["H"], info["excess"], p_b, info["r_f"],
                                  info["r_hmin"] if P["mode"] == "donut" else None)


def strip_side(R_side, free, H, p_b):
    """Plane-strain strip at one side, uniform p_b inside, film leaving the floor tangentially at r_f
    and meeting the ridge at (R_side, H).  free = sheet length beyond the ridge's radius that is not
    already used up by the inner part (slack - (s_f - r_f) of the axisymmetric solution).
    Circular arc: r_f + R sin th = R_side, R (1 - cos th) = H, R th = R_side - r_f + free
      ->  (th - sin th)/(1 - cos th) = free/H   (monotonic in th, unique).
    Protrusion past the ridge = R (1 - sin th) when th > pi/2."""
    if H <= 0 or free <= 0:
        return None
    k = free / H

    def g(th):
        return (th - math.sin(th)) / (1 - math.cos(th)) - k
    hi = math.pi
    while g(hi) < 0 and hi < 1.95 * math.pi:
        hi += 0.2
    if g(hi) < 0:
        return None
    th = brentq(g, 1e-6, hi)
    R = H / (1 - math.cos(th))
    r_f = R_side - R * math.sin(th)
    prot = R * (1 - math.sin(th)) if th > math.pi / 2 else 0.0
    return dict(r_f=r_f, R_c=R, theta=th, protrusion=prot, T=p_b * R)


def plan_size(P, H, excess, p_b):
    """Floating plan size for rule 3a from the two mid-side strips (x: width, y: length)."""
    out = {}
    free = P["slack"] - excess
    for nm, half in (("x", HALF_X), ("y", HALF_Y)):
        out[nm] = strip_side(half + RIDGE, free, H, p_b)
    if out["x"] and out["y"]:
        out["width_mm"] = 1e3 * 2 * (HALF_X + RIDGE + out["x"]["protrusion"])
        out["length_mm"] = 1e3 * 2 * (HALF_Y + RIDGE + out["y"]["protrusion"])
        out["rule3a_ok"] = bool(out["width_mm"] <= 400 and out["length_mm"] <= 400)
    out["free_mm"] = free * 1e3
    return out


def deck_polyline():
    with open(os.path.join(os.path.dirname(HERE), "research", "geometry_spec.json")) as f:
        pts = np.array(json.load(f)["deck"]["edge_polyline"]["points"]) / 1e3
    return pts


def square_check(P, H, excess, p_b, r_f_axi, r_land_axi=None):
    """(g) square-vs-circle equivalence: run the strip at every azimuth of the real deck edge
    (sector model, same H and same inner excess) and compare with the equal-area circle.
    Returns the footprint-area ratio sector/axisym, the land-area ratio (donut) and the worst corner
    protrusion.  The sector model ignores hoop stress (plane strain), the axisymmetric model keeps it;
    the difference of the two at R_a ('strip_vs_axi') is the part of the error due to that alone."""
    pts = deck_polyline()
    th = np.arctan2(pts[:, 1], pts[:, 0])
    Rr = np.hypot(pts[:, 0], pts[:, 1]) + RIDGE
    free = P["slack"] - excess
    rf, prot = [], []
    for R in Rr:
        st = strip_side(R, free, H, p_b)
        if st is None:
            return None
        rf.append(st["r_f"])
        prot.append(st["protrusion"])
    rf = np.array(rf)
    order = np.argsort(th)
    thc = np.r_[th[order], th[order][0] + 2 * math.pi]
    rfc = np.r_[rf[order], rf[order][0]]
    A_sec = 0.5 * np.trapz(rfc ** 2, thc)
    st_a = strip_side(P["R_a"] + RIDGE, free, H, p_b)
    out = dict(A_foot_sector_cm2=A_sec * 1e4, A_foot_axi_cm2=math.pi * r_f_axi ** 2 * 1e4,
               ratio_sector_over_axi=A_sec / (math.pi * r_f_axi ** 2),
               rf_strip_at_Ra_mm=st_a["r_f"] * 1e3 if st_a else None, rf_axi_mm=r_f_axi * 1e3,
               rf_min_mm=float(rf.min() * 1e3), rf_max_mm=float(rf.max() * 1e3),
               protrusion_max_mm=float(max(prot) * 1e3), protrusion_min_mm=float(min(prot) * 1e3))
    if r_land_axi is not None:
        # land ring follows the edge at the same set-back as on the circle
        rl = Rr - (P["R_a"] + RIDGE - r_land_axi)
        rlc = np.r_[rl[order], rl[order][0]]
        A_l = 0.5 * np.trapz(rlc ** 2, thc)
        out["land_area_ratio"] = A_l / (math.pi * r_land_axi ** 2)
    return out


# ----------------------------------------------------------------------------------------------
def sealed_state(P):
    """Pillow at rest with the holes pressed shut (v1 sealed_state, generalised fan)."""
    Ps = dict(P, rc_cap=P["L"] - 0.03, mode="pillow")
    Ps["s0"] = Ps["r_p"]
    lq = math.log(1e-6)
    p_b = fan_pb(1e-9, P["V"], P["variant"], P["k_port"])
    ld = math.log(max(p_b - 0.01, 1.0))
    lb = np.array([math.log(2.0), -1.0001])
    ub = np.array([math.log(3000.0), -1 - (Ps["rc_cap"] - P["r_p"]) / 0.010])

    def f(z):
        x = np.r_[lq, ld, z]
        y, info = shoot(x, dict(Ps, eta=0, accel=False))
        if y is None:
            return np.array([10.0, 10.0])
        return np.array([(info["r_L"] - P["R_a"]) / P["R_a"] * 10, (info["Iw"] + info["F_c"] - P["W"]) / P["W"]])
    best = None
    for z0 in ([math.log(90.0), -3.5], [math.log(60.0), -4.0], [math.log(120.0), -3.0], [math.log(80.0), -2.5]):
        r = least_squares(f, z0, bounds=(np.minimum(lb, ub), np.maximum(lb, ub)), method="trf",
                          x_scale=[0.3, 0.3], max_nfev=200, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if best is None or r.cost < best.cost:
            best = r
    x = np.r_[lq, ld, best.x]
    y, info = shoot(x, dict(Ps, eta=0, accel=False))
    xi = best.x[1]
    r_c = min(P["r_p"] + (-xi - 1) * 0.010, Ps["rc_cap"])
    return dict(kind="sealed", p_b=p_b, r_c=r_c, T0=info.get("T0"), H=info.get("H"), F_c=info.get("F_c"),
                cost=best.cost, r_eq=math.sqrt(P["W"] / (math.pi * p_b)),
                holes_covered=bool(r_c > P["r_h"] + P["d_h"] / 2),
                holes_partly=bool(P["r_h"] - P["d_h"] / 2 < r_c <= P["r_h"] + P["d_h"] / 2))


# ----------------------------------------------------------------------------------------------
def summarize(info, P):
    keys = ["Q", "p_b", "p_c", "delta", "T0", "F_c", "F_tie", "h_h", "h_min", "r_hmin", "g_land", "h_min_all",
            "r_hmin_all", "r_half", "r_eq", "p_min", "H", "r_max", "bulge_out", "current_A", "drag_lo", "drag_hi",
            "floats", "centre_clear", "phi0", "sag", "xi", "cost", "r_c", "r_f"]
    d = {k: info.get(k) for k in keys if k in info}
    for k in ("Q",):
        d["Q_Ls"] = info["Q"] * 1e3
    d["contact_area_cm2"] = math.pi * info["r_c"] ** 2 * 1e4 if info.get("F_c", 0) > 0 and "r_c" in info else 0.0
    d["footprint_cm2"] = math.pi * info.get("r_half", 0) ** 2 * 1e4
    for k in ("h_h", "h_min", "r_hmin", "h_min_all", "r_hmin_all", "r_half", "r_eq", "H", "r_max", "bulge_out",
              "centre_clear", "sag", "r_c", "r_f"):
        if k in d and d[k] is not None:
            d[k + "_mm"] = d.pop(k) * 1e3
    d["deck_top_mm"] = d.get("H_mm", float("nan")) + Z_LIP_BELOW_TOP * 1e3
    d["plan"] = {k: v for k, v in info.get("plan", {}).items()}
    d["square"] = info.get("square")
    d["r_f_mm"] = info.get("r_f", float("nan")) * 1e3
    d["excess_mm"] = info.get("excess", float("nan")) * 1e3
    d["max_resid"] = max(abs(v) for v in info["resid"]) if "resid" in info else None
    d["profile"] = info.get("profile")
    d["holes_in_bulge"] = info.get("holes_in_bulge", False)
    d["pneg"] = info.get("pneg", False)
    # float margins (also defined when sitting)
    d["drag_vs_margin"] = (d.get("drag_lo", 0) or 0) / THRUST_MARGIN
    return d


def solve(config, verbose=False, n_scan=18, keep_all=False):
    """Solve one configuration.  Returns a dict:
       status: 'float' | 'contact' | 'sealed' | 'none'
       best:   the physically selected equilibrium (lowest-Q root of the hole law, i.e. the state the
               craft reaches when it inflates from rest), summarised
       roots:  all roots (if keep_all), branch: skirt-branch table (Q, required hole loss, F_c, h_h)."""
    P = derived(dict(default_config(), **config))
    t0 = time.time()
    sc = scan(P, n=n_scan, verbose=verbose)
    sols, pts = roots_on_branch(P, sc)
    branch = []
    for Q, z, ok, c in sc:
        if ok:
            y, inf = shoot(np.r_[math.log(Q * 1e3), z], P)
            if y is not None:
                branch.append(dict(Q_Ls=Q * 1e3, p_b=inf["p_b"], delta_req=inf["delta"],
                                   delta_hole=hole_dp(Q, inf["h_h"], P), F_c=inf["F_c"], F_tie=inf["F_tie"],
                                   h_h_mm=inf["h_h"] * 1e3, H_mm=inf["H"] * 1e3, T0=inf["T0"],
                                   centre_mm=inf.get("h0", 0) * 1e3))
    out = dict(config={k: v for k, v in P.items() if isinstance(v, (int, float, str, bool, tuple, list))},
               branch=branch, n_roots=len(sols), runtime_s=None)
    if sols:
        sols.sort(key=lambda i: i["Q"])
        best = sols[0]
        out["best"] = summarize(best, P)
        out["best_x"] = best["x"]
        out["status"] = "float" if best["floats"] else "contact"
        if keep_all:
            out["roots"] = [summarize(s, P) for s in sols]
        if P["mode"] == "donut" and best["F_tie"] < 0:
            out["status"] = "slack_ties"
    else:
        if P["mode"] == "pillow":
            ss = sealed_state(P)
            out["sealed"] = ss
            out["status"] = "sealed"
        else:
            out["status"] = "none"
        # the branch end tells whether the hole law is above (too lossy) or below
        if branch:
            out["hole_vs_required"] = [(b["Q_Ls"], b["delta_hole"] - b["delta_req"]) for b in branch]
    out["runtime_s"] = time.time() - t0
    return out


# ----------------------------------------------------------------------------------------------
# convenience printing
def line(o):
    c = o["config"]
    hdr = (f"{c['mode']:6s} V={c['V']:.1f} {c['variant']} W={c['W_g']:.0f}g N={c['N_h']} d={c['d_h']*1e3:.0f} "
           f"r_h={c['r_h']*1e3:.0f}" + (f" r_t={c['r_t']*1e3:.1f} L_t={c['L_t']*1e3:.0f}" if c['mode'] == 'donut' else "")
           + f" t_p={c['t_p']*1e3:.2f} slack={c['slack']*1e3:.0f}")
    if "best" in o:
        b = o["best"]
        return (hdr + f"\n   -> {o['status']}: Q={b['Q_Ls']:.2f} L/s p_b={b['p_b']:.0f} p_c={b['p_c']:.0f} I={b['current_A']:.2f} A "
                f"H={b['H_mm']:.1f} h_min={b['h_min_mm']:.3f}@{b['r_hmin_mm']:.0f} h_h={b['h_h_mm']:.2f} "
                f"centre={b['centre_clear_mm']:.2f} F_c={b['F_c']:.2f} N tie={b.get('F_tie', 0):.2f} N "
                f"g_land={b.get('g_land', 0)*100:.1f}% plan={b['plan'].get('width_mm', float('nan')):.0f}x"
                f"{b['plan'].get('length_mm', float('nan')):.0f} resid={b['max_resid']:.1e} ({o['runtime_s']:.0f}s)")
    if o["status"] == "sealed":
        s = o["sealed"]
        return hdr + (f"\n   -> SEALED: p_b={s['p_b']:.0f} contact r_c={s['r_c']*1e3:.1f} mm (W/pi p_b)^.5={s['r_eq']*1e3:.1f} "
                      f"holes covered={s['holes_covered']} partly={s['holes_partly']} F_c={s['F_c']:.1f} N ({o['runtime_s']:.0f}s)")
    return hdr + f"\n   -> {o['status']} ({o['runtime_s']:.0f}s)"


# ----------------------------------------------------------------------------------------------
# frozen-pressure response (for stiffness): bag and plenum pressures held, local flow free
def frozen_F(P, best_x, H_target, p_b, delta):
    """Lift F(H) of the axisymmetric skirt with p_b and p_c = p_b - delta frozen (the sector's own
    leak flow is free).  Used for pitch/roll: each sector of a tilted craft sees its own H."""
    P2 = dict(P, pb_frozen=p_b)
    ld = math.log(delta)
    don = P["mode"] == "donut"
    lb, ub = _bounds(P)
    lbq, ubq = math.log(0.01), math.log(3000.0)
    z0 = np.r_[best_x[0], best_x[2:]]

    def f(z):
        x = np.r_[z[0], ld, z[1:]]
        y, info = shoot(x, P2)
        if y is None:
            return np.ones(5 if don else 4) * 10
        r = [(info["r_L"] - P["R_a"]) / P["R_a"] * 10, info["p_exit"] / p_b, (info["H"] - H_target) / 0.01]
        if don:
            r.append((info["H"] - x[4] * 1e-3 - P["L_t"]) / 0.01)
        return np.array(r)
    lo = np.r_[lbq, lb[1:]]
    hi = np.r_[ubq, ub[1:]]
    r = least_squares(f, np.clip(z0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi), method="trf", max_nfev=200,
                      xtol=1e-13, ftol=1e-13, gtol=1e-13)
    x = np.r_[r.x[0], ld, r.x[1:]]
    y, info = shoot(x, P2)
    if y is None or r.cost > 1e-8:
        return None
    return info["Iw"] + info["F_c"]


def stiffness(config, res=None, dW=0.03, dH=0.5e-3):
    """Heave and pitch/roll stiffness at the solved state.
    k_eq     = -dW/dH with the fan curve and hole law live (quasi-static, what a slow push feels)
    k_frozen = -dF/dH at frozen bag/plenum pressure (fast push, and the sector stiffness for tilt)
    K_tilt   = 1/2 k_frozen R_a rho_c (sector model: dH = R_a a cos(psi), lift change acting at rho_c =
               the land radius (donut) or footprint/contact radius (pillow)), N m/rad
    K_net    = K_tilt - W z_G (COM 31 +- 15 mm above the lip bottom; ASSUMED)
    tilt     = W e / K_net for the BAL offset e = (3.7, -1.7) mm."""
    P = derived(dict(default_config(), **config))
    if res is None:
        res = solve(config)
    if "best" not in res:
        return dict(status=res["status"])
    b = res["best"]
    out = dict(status=res["status"], H_mm=b["H_mm"])
    Hs = []
    for sgn in (-1, 1):
        c2 = dict(config, W_g=P["W_g"] * (1 + sgn * dW))
        r2 = solve(c2, n_scan=12)
        Hs.append(r2["best"]["H_mm"] if "best" in r2 else float("nan"))
    out["k_eq_N_per_mm"] = -(2 * dW * P["W"]) / (Hs[1] - Hs[0])
    x = np.array(res["best_x"])
    Fp = frozen_F(P, x, b["H_mm"] * 1e-3 + dH, b["p_b"], b["delta"])
    Fm = frozen_F(P, x, b["H_mm"] * 1e-3 - dH, b["p_b"], b["delta"])
    if Fp is None or Fm is None:
        out["k_frozen_N_per_mm"] = None
        return out
    kf = -(Fp - Fm) / (2 * dH)
    out["k_frozen_N_per_mm"] = kf * 1e-3
    rho = b["r_hmin_mm"] * 1e-3 if P["mode"] == "donut" else max(b.get("r_c_mm", 0) or 0, b["r_f_mm"]) * 1e-3
    K = 0.5 * kf * P["R_a"] * rho
    out["rho_c_mm"] = rho * 1e3
    out["K_tilt_Nm_per_rad"] = K
    zg = [ZG_ABOVE_LIP - 0.015, ZG_ABOVE_LIP, ZG_ABOVE_LIP + 0.015]
    out["K_net_Nm_per_rad"] = [K - P["W"] * z for z in zg]
    Kn = K - P["W"] * ZG_ABOVE_LIP
    out["GM_mm"] = Kn / P["W"] * 1e3
    if Kn > 0:
        out["roll_deg"] = math.degrees(P["W"] * COM_OFFSET[0] / Kn)
        out["pitch_deg"] = math.degrees(P["W"] * COM_OFFSET[1] / Kn)
        # edge height change from that tilt
        out["edge_dH_mm"] = math.radians(math.hypot(out["roll_deg"], out["pitch_deg"])) * P["R_a"] * 1e3
    else:
        out["roll_deg"] = out["pitch_deg"] = None
    return out


# ----------------------------------------------------------------------------------------------
# fast branch tables for the maps: the skirt branch does not depend on N, d (only on r_h), so one
# scan per geometry gives the operating point for every hole size by interpolating the hole residual.
MAP_KEYS = ["Q_Ls", "p_b", "p_c", "delta", "h_h_mm", "h_min_mm", "h_min_all_mm", "r_hmin_mm", "H_mm", "F_c", "F_tie",
            "centre_clear_mm", "current_A", "g_land", "bulge_out_mm"]


def branch_table(config, n=16):
    P = derived(dict(default_config(), **config))
    sc = scan(P, n=n)
    rows = []
    for Q, z, ok, c in sc:
        if not ok:
            continue
        info = finish(np.r_[math.log(Q * 1e3), z], P, c)
        s = summarize(info, P)
        row = {k: s.get(k) for k in MAP_KEYS}
        row["w_mm"] = s["plan"].get("width_mm")
        row["l_mm"] = s["plan"].get("length_mm")
        rows.append(row)
    return dict(config={k: v for k, v in P.items() if isinstance(v, (int, float, str))}, rows=rows)


def op_from_table(tab, N, d, sealed=None):
    """Operating point for N holes of diameter d from a branch table (lowest-Q root)."""
    c = dict(tab["config"])
    cfg = dict(default_config())
    cfg.update({k: v for k, v in c.items() if k in cfg})
    cfg.update(N_h=N, d_h=d)
    P = derived(cfg)
    rows = tab["rows"]
    if len(rows) < 2:
        return None
    lq = np.log([r["Q_Ls"] for r in rows])
    f = np.array([r["delta"] - hole_dp(r["Q_Ls"] * 1e-3, r["h_h_mm"] * 1e-3, P) for r in rows])
    for i in range(len(rows) - 1):
        if f[i] == 0 or f[i] * f[i + 1] < 0:
            t = f[i] / (f[i] - f[i + 1])
            out = {}
            for k in MAP_KEYS + ["w_mm", "l_mm"]:
                a, b = rows[i][k], rows[i + 1][k]
                if a is None or b is None:
                    out[k] = None
                elif isinstance(a, bool):
                    out[k] = a
                else:
                    out[k] = a + t * (b - a)
            out["Q_Ls"] = math.exp(lq[i] + t * (lq[i + 1] - lq[i]))
            out["floats"] = bool(out["F_c"] <= 1e-6 and out["h_min_mm"] > 0 and
                                 (out["centre_clear_mm"] is None or out["centre_clear_mm"] > 0))
            if c["mode"] == "donut" and out["F_tie"] < 0:
                out["floats"] = False
                out["slack_ties"] = True
            out["drag_lo"] = 0.2 * max(out["F_c"], 0)
            # clearance metric: the smaller of land gap and centre clearance; contact -> -F_c (N)
            out["margin"] = (min(out["h_min_all_mm"], out["centre_clear_mm"] if c["mode"] == "donut"
                                 else out["h_min_all_mm"]) if out["floats"] else -out["F_c"])
            return out
    if f[0] < 0:     # hole loss exceeds the requirement even at the smallest flow: holes choke, it sits
        return dict(sealed=True, floats=False, margin=-P["W"])
    last = rows[-1]
    if last["F_c"] > 0:   # branch ends (film reaches the floor) while still sitting: contact at least this
        return dict(beyond=True, floats=False, margin=-last["F_c"], F_c=last["F_c"], Q_Ls=last["Q_Ls"],
                    p_b=last["p_b"], current_A=last["current_A"], H_mm=last["H_mm"], w_mm=last["w_mm"])
    return dict(beyond=True, floats=False, margin=float("nan"))   # needs more flow than the scan covers


def _bt(args):
    cfg, n = args
    t = time.time()
    tab = branch_table(cfg, n)
    tab["runtime_s"] = time.time() - t
    return tab


def pmap(fn, items, jobs):
    if jobs <= 1:
        return [fn(i) for i in items]
    from multiprocessing import Pool
    with Pool(jobs) as pool:
        return pool.map(fn, items, chunksize=1)


# ----------------------------------------------------------------------------------------------
# benchmarks
PAD = dict(r_p=0.070, t_p=0.48e-3, pad_areal=0.48e-3 * 1240.0, pad_Et=3.5e9 * 0.48e-3)
BENCH = {
    "B1": dict(mode="pillow", N_h=2, d_h=0.024, r_h=0.100, **PAD),
    "B2": dict(mode="pillow", N_h=6, d_h=0.016, r_h=0.100, **PAD),
    "B3": dict(mode="donut", N_h=6, d_h=0.016, r_h=0.080, r_t=0.0495, L_t=0.025, **PAD),
    "B4": dict(mode="pillow", N_h=2, d_h=0.024, r_h=0.100, W_g=2730.0, **PAD),
    "B5": dict(mode="donut", N_h=6, d_h=0.016, r_h=0.080, r_t=0.0495, L_t=0.025, W_g=1700.0, **PAD),
}
# thick pads (d): 5 mm foam board (~0.20 kg/m^2 incl. paper faces, ASSUMED) and 4 mm corrugated PP (~0.55 kg/m^2)
THICK = dict(t_p=5e-3, pad_areal=0.20, pad_Et=float("inf"))
CORR = dict(t_p=4e-3, pad_areal=0.55, pad_Et=float("inf"))
EXTRA = {
    "B1_5000rpm": dict(BENCH["B1"], variant="5000"),
    "B3_5000rpm": dict(BENCH["B3"], variant="5000"),
    "B1_foam5": dict(BENCH["B1"], **THICK),
    "B3_foam5": dict(BENCH["B3"], **THICK),
    "B3_corr4_W2730": dict(BENCH["B3"], W_g=2730.0, **CORR),
}


def _solve_job(args):
    name, cfg = args
    t = time.time()
    try:
        r = solve(cfg)
        if "best" in r:
            r["stiff"] = stiffness(cfg, r) if cfg.get("_stiff") else None
    except Exception as e:  # keep the batch alive; report why
        r = dict(status="error", error=repr(e))
    r["name"] = name
    r["runtime_s"] = time.time() - t
    return r


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, float) and (math.isinf(o) or math.isnan(o)):
        return str(o)
    return o


def run_bench(jobs, volts=(12.2, 11.0, 9.9), stiff=True):
    items = []
    for nm, cfg in BENCH.items():
        for V in volts:
            items.append((f"{nm}_{V}", dict(cfg, V=V, _stiff=stiff and V == 11.0)))
    for nm, cfg in EXTRA.items():
        items.append((f"{nm}_12.2" if "5000" in nm else f"{nm}_11.0", dict(cfg, V=12.2 if "5000" in nm else 11.0,
                                                                         _stiff=False)))
    t = time.time()
    res = pmap(_solve_job, items, jobs)
    out = {r["name"]: r for r in res}
    with open(os.path.join(RES, "bench.json"), "w") as f:
        json.dump(clean(out), f, indent=1)
    for r in res:
        print(r["name"], line(r) if "config" in r else r)
        if r.get("stiff"):
            print("    stiff", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r["stiff"].items()})
    print(f"bench: {time.time()-t:.0f} s")


def run_validate(jobs):
    """v2 in legacy mode vs first_principles.md (original numbers)."""
    W_g = 26.8 / G * 1e3
    A = 0.330 * 0.320 - 5e-3 * (2 * 0.330 + 2 * 0.320) / 3 - (4 - math.pi) * 0.010 ** 2
    legacy = dict(mode="pillow", W_g=W_g, R_a=math.sqrt(A / math.pi), slack=0.065, variant="line",
                  k_port=8.0 / 0.013 ** 2, t_p=0.0, eta=0.0, accel=False, Cd=0.62, N_h=2, d_h=0.024, r_h=0.100)
    targets = {"orifice": (6.0, 834, 766, 1.4), "ring": (2.80, 952, 168, 21.3),
               "curtain": (1.23, 1009, 21, 26.1), "full": (0.88, 1022, 11, 26.4)}
    items = [(f"legacy_{law}", dict(legacy, V=12.2, hole_law=law)) for law in targets]
    # step-by-step from legacy to v2 (full law, 12.2 V)
    steps = [("+catalogue fan curve", dict(variant="cat")),
             ("+port loss 9 Pa@13", dict(k_port=K_PORT)),
             ("+CFD hole law", dict(hole_law="cfd")),
             ("+acceleration loss, eta 0.5", dict(eta=0.5, accel=True)),
             ("+slack 60.4, R_a true, W 2641, t_p 0.48", dict(slack=0.0604, R_a=R_A, W_g=2641.0, t_p=0.48e-3))]
    cfg = dict(legacy, V=12.2, hole_law="full")
    for nm, ch in steps:
        cfg = dict(cfg, **ch)
        items.append((nm, dict(cfg)))
    res = pmap(_solve_job, items, jobs)
    sealed = []
    for V, rc in ((12.2, 89.8), (11.0, 99.6), (9.9, 110.6)):
        P = derived(dict(default_config(), **legacy, V=V))
        s = sealed_state(P)
        sealed.append(dict(V=V, r_c_v2_mm=s["r_c"] * 1e3, r_c_orig_mm=rc, p_b=s["p_b"], H_mm=(s["H"] or 0) * 1e3))
        # and with the v2 fan + geometry
        P2 = derived(dict(default_config(), V=V))
        s2 = sealed_state(P2)
        sealed[-1].update(r_c_v2full_mm=s2["r_c"] * 1e3, p_b_v2full=s2["p_b"], H_v2full_mm=(s2["H"] or 0) * 1e3)
    rows = []
    for r in res:
        b = r.get("best", {})
        t = targets.get(r["name"].replace("legacy_", ""))
        rows.append(dict(name=r["name"], status=r["status"], Q=b.get("Q_Ls"), p_b=b.get("p_b"), p_c=b.get("p_c"),
                         F_c=b.get("F_c"), H=b.get("H_mm"), h_h=b.get("h_h_mm"),
                         orig=dict(zip(["Q", "p_b", "p_c", "F_c"], t)) if t else None))
    out = dict(laws_and_steps=rows, sealed=sealed)
    with open(os.path.join(RES, "validate.json"), "w") as f:
        json.dump(clean(out), f, indent=1)
    for r in rows:
        print(r)
    for s in sealed:
        print(s)


# ----------------------------------------------------------------------------------------------
# design maps
AREAS_MM2 = np.array([150, 250, 400, 600, 900, 1300, 1900, 2700])   # total hole area N pi d^2/4
N_MAP = 6


CORNERS = ((11.0, 2641.0), (9.9, 2641.0), (9.9, 2730.0), (12.2, 1700.0))
# robust = floats at the nominal point and at both extreme corners: heaviest + weakest fan (9.9 V, 2730 g),
# lightest + strongest fan (12.2 V, 1700 g; most flow, ties most likely to go slack)
ROBUST_SET = ((11.0, 2641.0), (9.9, 2730.0), (12.2, 1700.0))


def map_configs(V, W):
    cfgs = []
    for rh in (0.070, 0.100, 0.130):
        cfgs.append(("pillow_rh", dict(mode="pillow", V=V, W_g=W, r_h=rh, **PAD)))
    for rh in (0.060, 0.070, 0.080, 0.095, 0.110):
        cfgs.append(("donut_rh", dict(mode="donut", V=V, W_g=W, r_h=rh, r_t=0.0495, L_t=0.025, **PAD)))
    for rt in (0.030, 0.0495, 0.065):
        for Lt in (0.012, 0.025, 0.040, 0.055):
            if abs(rt - 0.0495) < 1e-6 and abs(Lt - 0.025) < 1e-6:
                continue   # same as donut_rh at r_h 80
            cfgs.append(("donut_tie", dict(mode="donut", V=V, W_g=W, r_h=max(0.080, rt + 0.025), r_t=rt, L_t=Lt,
                                           **PAD)))
    return cfgs


def run_maps(jobs, n=11):
    t = time.time()
    items, keys = [], []
    for V, W in CORNERS:
        for kind, cfg in map_configs(V, W):
            items.append((cfg, n))
            keys.append((kind, V, W))
    tabs = pmap(_bt, items, jobs)
    allt = []
    for (kind, V, W), tab in zip(keys, tabs):
        tab["kind"], tab["V"], tab["W"] = kind, V, W
        allt.append(tab)
    # the tie map also needs the r_t 49.5 / L_t 25 point: copy it from donut_rh at r_h 80
    for tab in list(allt):
        c = tab["config"]
        if tab["kind"] == "donut_rh" and abs(c["r_h"] - 0.080) < 1e-6:
            allt.append(dict(tab, kind="donut_tie"))
    with open(os.path.join(RES, "map_branches.json"), "w") as f:
        json.dump(clean(allt), f)
    print(f"maps: {len(items)} branch scans in {time.time()-t:.0f} s")
    return allt


def ops_grid(allt):
    """Operating points for every (branch, hole area) with N = N_MAP holes."""
    grid = []
    for tab in allt:
        for A in AREAS_MM2:
            d = math.sqrt(4 * A * 1e-6 / (N_MAP * math.pi))
            op = op_from_table(tab, N_MAP, d)
            c = tab["config"]
            grid.append(dict(kind=tab["kind"], V=tab["V"], W=tab["W"], mode=c["mode"], r_h=c["r_h"] * 1e3,
                             r_t=c["r_t"] * 1e3, L_t=c["L_t"] * 1e3, A_mm2=float(A), d_mm=d * 1e3, N=N_MAP,
                             op=op))
    return grid


def robust(grid):
    """A design is robust if it floats at every W in 1.7-2.73 kg and V in 9.9-12.2 V (the 3x3 corners)."""
    by = {}
    for g in grid:
        key = (g["kind"], g["mode"], g["r_h"], g["r_t"], g["L_t"], g["A_mm2"])
        by.setdefault(key, []).append(g)
    out = []
    for key, gs in by.items():
        gs = [g for g in gs if (g["V"], g["W"]) in ROBUST_SET]
        if len(gs) < len(ROBUST_SET):
            continue
        ok = all(g["op"] and g["op"].get("floats") for g in gs)
        margins = [g["op"].get("margin") if g["op"] else float("nan") for g in gs]
        worst = min((m for m in margins if m is not None and not (isinstance(m, float) and math.isnan(m))),
                    default=float("nan"))
        cur = max((g["op"].get("current_A") or 0) for g in gs if g["op"] and g["op"].get("current_A"))\
            if any(g["op"] and g["op"].get("current_A") for g in gs) else None
        size = max(((g["op"].get("w_mm") or 0) for g in gs if g["op"]), default=None)
        sizel = max(((g["op"].get("l_mm") or 0) for g in gs if g["op"]), default=None)
        out.append(dict(kind=key[0], mode=key[1], r_h=key[2], r_t=key[3], L_t=key[4], A_mm2=key[5], robust=ok,
                        worst_margin=worst, max_current=cur, max_w=size, max_l=sizel,
                        cases={f"{g['V']}V_{g['W']:.0f}g": g["op"] for g in gs}))
    out.sort(key=lambda o: (not o["robust"], -(o["worst_margin"] if o["worst_margin"] == o["worst_margin"] else -1e9)))
    return out


def plot_maps(grid):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    files = []
    W = 2641.0
    for V in (11.0, 9.9):
        for kind, xlab, xkey in (("pillow_rh", "hole ring radius r_h (mm)", "r_h"),
                                 ("donut_rh", "hole ring radius r_h (mm)", "r_h")):
            gs = [g for g in grid if g["kind"] == kind and g["V"] == V and g["W"] == W]
            if not gs:
                continue
            xs = sorted(set(g[xkey] for g in gs))
            fig, axs = plt.subplots(2, 3, figsize=(13, 7.2), constrained_layout=True)
            fields = [("margin", "float margin: min clearance (mm) if floating,\n-contact force (N) if not", "RdBu"),
                      ("p_b", "bag pressure p_b (Pa)", "Blues"), ("Q_Ls", "flow Q (L/s)", "Blues"),
                      ("current_A", "fan current (A), estimated", "Blues"),
                      ("w_mm", "floating width (mm), rule 3a <= 400", "Blues"),
                      ("H_mm", "lip-bottom height above floor (mm)", "Blues")]
            for ax, (fk, title, cmap) in zip(axs.flat, fields):
                Z = np.full((len(AREAS_MM2), len(xs)), np.nan)
                for g in gs:
                    i = list(AREAS_MM2).index(g["A_mm2"])
                    j = xs.index(g[xkey])
                    op = g["op"] or {}
                    v = op.get(fk)
                    if fk == "margin" and op.get("sealed"):
                        v = -W * G * 1e-3
                    Z[i, j] = v if isinstance(v, (int, float)) and v is not None else np.nan
                if fk == "margin":
                    lim = np.nanmax(np.abs(Z)) if np.isfinite(Z).any() else 1
                    m = ax.pcolormesh(xs, AREAS_MM2, Z, cmap=cmap, shading="nearest",
                                      vmin=-min(lim, 30), vmax=min(lim, 30) if lim > 0 else 1)
                else:
                    m = ax.pcolormesh(xs, AREAS_MM2, Z, cmap=cmap, shading="nearest")
                for i in range(Z.shape[0]):
                    for j in range(Z.shape[1]):
                        if np.isfinite(Z[i, j]):
                            ax.text(xs[j], AREAS_MM2[i], f"{Z[i,j]:.2g}" if abs(Z[i, j]) < 10 else f"{Z[i,j]:.0f}",
                                    ha="center", va="center", fontsize=7, color="k",
                                    bbox=dict(fc="white", ec="none", alpha=0.6, pad=0.5))
                ax.set_yscale("log")
                ax.set_yticks(AREAS_MM2)
                ax.set_yticklabels([str(a) for a in AREAS_MM2])
                ax.set_xlabel(xlab)
                ax.set_ylabel(f"total hole area N d^2 pi/4 (mm^2), N={N_MAP}")
                ax.set_title(title, fontsize=9)
                fig.colorbar(m, ax=ax, shrink=0.8)
            fig.suptitle(f"{kind.split('_')[0]}: {V} V, {W:.0f} g, pad 140 x 0.48 PLA" +
                         (", ties r_t 49.5 / L_t 25" if "donut" in kind else ""), fontsize=11)
            fn = os.path.join(HERE, f"map_{kind}_{V:.1f}V.png")
            fig.savefig(fn, dpi=110)
            plt.close(fig)
            files.append(fn)
        # donut tie map: margin vs (r_t, L_t) at the best hole area for each
        gs = [g for g in grid if g["kind"] == "donut_tie" and g["V"] == V and g["W"] == W]
        if gs:
            rts = sorted(set(g["r_t"] for g in gs))
            lts = sorted(set(g["L_t"] for g in gs))
            fig, axs = plt.subplots(1, 4, figsize=(15, 3.8), constrained_layout=True)
            for ax, (fk, title) in zip(axs, (("margin", "best float margin (mm) / -F_c (N)"),
                                             ("p_b", "p_b (Pa)"), ("A_mm2", "best hole area (mm^2)"),
                                             ("w_mm", "floating width (mm)"))):
                Z = np.full((len(lts), len(rts)), np.nan)
                for rt in rts:
                    for lt in lts:
                        cand = [g for g in gs if g["r_t"] == rt and g["L_t"] == lt and g["op"]]
                        if not cand:
                            continue
                        best = max(cand, key=lambda g: g["op"].get("margin") if g["op"].get("margin") ==
                                   g["op"].get("margin") and g["op"].get("margin") is not None else -1e9)
                        v = best["A_mm2"] if fk == "A_mm2" else best["op"].get(fk)
                        Z[lts.index(lt), rts.index(rt)] = v if v is not None else np.nan
                m = ax.pcolormesh(rts, lts, Z, shading="nearest", cmap="RdBu" if fk == "margin" else "Blues")
                for i in range(Z.shape[0]):
                    for j in range(Z.shape[1]):
                        if np.isfinite(Z[i, j]):
                            ax.text(rts[j], lts[i], f"{Z[i,j]:.2g}" if abs(Z[i, j]) < 10 else f"{Z[i,j]:.0f}",
                                    ha="center", va="center", fontsize=7,
                                    bbox=dict(fc="white", ec="none", alpha=0.6, pad=0.5))
                ax.set_xlabel("tie radius r_t (mm)")
                ax.set_ylabel("tie length L_t (mm), rib bottom -> sheet")
                ax.set_title(title, fontsize=9)
                fig.colorbar(m, ax=ax, shrink=0.8)
            fig.suptitle(f"donut tie map: {V} V, {W:.0f} g, N={N_MAP} holes at r_h = max(80, r_t+25)", fontsize=11)
            fn = os.path.join(HERE, f"map_donut_tie_{V:.1f}V.png")
            fig.savefig(fn, dpi=110)
            plt.close(fig)
            files.append(fn)
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["fit", "one", "validate", "bench", "maps", "replot", "stiff"],
                    help="fit: refit the CFD hole law | one: solve one config | validate: v2 vs original | "
                         "bench: B1-B5 | maps: design maps + robust region | replot: re-plot maps from "
                         "results/map_branches.json | stiff: stiffness of the top 3")
    ap.add_argument("-j", "--jobs", type=int, default=2, help="worker processes (default 2)")
    ap.add_argument("--mode", default="pillow")
    ap.add_argument("--V", type=float, default=11.0)
    ap.add_argument("--W", type=float, default=2641.0, help="mass, g")
    ap.add_argument("--N", type=int, default=2)
    ap.add_argument("--d", type=float, default=24.0, help="hole diameter, mm")
    ap.add_argument("--rh", type=float, default=100.0, help="hole ring radius, mm")
    ap.add_argument("--rt", type=float, default=49.5, help="tie radius, mm")
    ap.add_argument("--Lt", type=float, default=25.0, help="tie cord length, mm")
    ap.add_argument("--tp", type=float, default=0.48, help="pad thickness, mm")
    ap.add_argument("--slack", type=float, default=60.4, help="free sheet per side below the ridge, mm")
    ap.add_argument("--variant", default="cat", help="cat | 5000 | line")
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    if a.cmd == "fit":
        fit_hole_law()
    elif a.cmd == "validate":
        run_validate(a.jobs)
    elif a.cmd == "bench":
        run_bench(a.jobs)
    elif a.cmd in ("maps", "replot"):
        if a.cmd == "maps":
            allt = run_maps(a.jobs)
        else:
            allt = json.load(open(os.path.join(RES, "map_branches.json")))
        grid = ops_grid(allt)
        rob = robust(grid)
        with open(os.path.join(RES, "map_ops.json"), "w") as f:
            json.dump(clean(grid), f)
        with open(os.path.join(RES, "robust.json"), "w") as f:
            json.dump(clean(rob), f, indent=1)
        for r in rob[:12]:
            print({k: r[k] for k in ("kind", "mode", "r_h", "r_t", "L_t", "A_mm2", "robust", "worst_margin",
                                     "max_current", "max_w", "max_l")})
        print(plot_maps(grid))
    elif a.cmd == "stiff":
        run_stiff(a.jobs)
    else:
        cfg = dict(mode=a.mode, V=a.V, W_g=a.W, N_h=a.N, d_h=a.d / 1e3, r_h=a.rh / 1e3, r_t=a.rt / 1e3,
                   L_t=a.Lt / 1e3, t_p=a.tp / 1e3, slack=a.slack / 1e3, variant=a.variant)
        o = solve(cfg, verbose=a.v)
        print(line(o))
        if a.v:
            for b in o["branch"]:
                print("    branch", {k: round(float(v), 3) for k, v in b.items()})


def run_stiff(jobs):
    """Top 3 from results/robust.json (re-solved exactly with brentq) + stiffness at 11.0 V, 2641 g."""
    rob = json.load(open(os.path.join(RES, "robust.json")))
    top = TOP3_OVERRIDE or rob[:3]
    items = []
    for i, r in enumerate(top):
        A = r["A_mm2"]
        N = r.get("N", N_MAP)
        d = math.sqrt(4 * A * 1e-6 / (N * math.pi))
        cfg = dict(mode=r["mode"], N_h=N, d_h=d, r_h=r["r_h"] / 1e3, r_t=r["r_t"] / 1e3, L_t=r["L_t"] / 1e3, **PAD)
        for V, W in ((11.0, 2641.0), (9.9, 2730.0), (12.2, 1700.0)):
            items.append((f"top{i+1}_{V}V_{W:.0f}g", dict(cfg, V=V, W_g=W, _stiff=True)))
    res = pmap(_solve_job, items, jobs)
    out = {r["name"]: dict(summary={k: v for k, v in r.get("best", {}).items() if k != "profile"},
                           status=r["status"], stiffness=r.get("stiff"), config=r.get("config")) for r in res}
    with open(os.path.join(RES, "stiffness.json"), "w") as f:
        json.dump(clean(out), f, indent=1)
    for r in res:
        print(r["name"], line(r) if "config" in r else r)
        print("    stiff", r.get("stiff"))


TOP3_OVERRIDE = None


if __name__ == "__main__":
    main()
