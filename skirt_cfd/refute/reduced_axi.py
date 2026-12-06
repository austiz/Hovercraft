"""Independent reduced model (refute/, written from scratch, shares no code with Phase 2).

Axisymmetric footprint of an UNTIED pillow fed by a CONTINUOUS ring slot (the limit of a dense
ring of holes) at r_h.  Small-slope membrane with isotropic tension T (swept, since the true T is
set by the slack geometry: Phase 2 estimates 60-115 N/m, the air-caster note 5-10 N/m):

    T (1/r) d/dr (r dh/dr) = p_b + w(r) - p_f(r)            h = sheet gap above the floor

    r < r_h          p_f = p_c   (dead-end interior: no flow, uniform pressure)
    r = r_h          slot: bag -> slot cavity orifice loss  p_b - p_s = rho/2 (Q / (Co A_h))^2
                     then the curtain into the land          p_s - p_1 = rho/2 (Q / (Cc 2 pi r_h h_h))^2
    r > r_h          Reynolds land  dp/dr = -6 mu Q / (pi r h^3), p -> 0 far out

Two hole laws for the interior pressure, to isolate the Phase-2 modelling choice:
    "deadend":  p_c = p_s  (interior sits behind the slot cavity, sees no curtain loss)
    "series":   p_c = p_1  (interior after the curtain, as axisym2 / first_principles put it)

Closure: p(far) = 0 fixes Q for a given centre gap h0; the weight W = int p_f dA fixes h0;
the fan curve (BFB1212GH digitised, as Phase 2) fixes p_b.  A solution with h0 > 0 FLOATS (the
centre is the minimum gap, since p_f <= p_b makes h subharmonic).  If no h0 > 0 carries W, the
sheet touches: we report the largest weight it can carry airborne (W_float_max) at that p_b.

    python reduced_axi.py           -> results/reduced_axi.json
"""
import math, json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

RHO, MU, G = 1.2, 1.81e-5, 9.81
W_F, W_P, R_P = 0.69, 5.84, 0.070          # film and pad weight per area (Pa), pad radius (m)
CO, CC = 0.62, 0.70                          # orifice and curtain discharge coefficients (textbook-ish, UNVERIFIED)
HERE = os.path.dirname(os.path.abspath(__file__))


def fan_p(Q, V):
    """BFB1212GH curve as used in Phase 2 (digitised; port loss 9 Pa at 13 L/s)."""
    s = V / 12.0
    x = Q / (0.0285 * s)
    return max(0.0, 1020 * s * s * (1 - 0.757 * x - 0.251 * x ** 3.74)) - 9.0 * (Q / 0.013) ** 2


def shoot(h0, Q, p_b, T, r_h, A_h, law, R_max=0.30):
    """integrate the membrane + film from the centre; returns (p_far, F_film, h_h, p_c)."""
    dp_or = 0.5 * RHO * (Q / (CO * A_h)) ** 2
    p_s = p_b - dp_or
    w = lambda r: W_F + (W_P if r < R_P else 0.0)
    # zone I: uniform p_c.  For "deadend" p_c = p_s is known.  For "series" p_c = p_1 depends on h_h,
    # which depends on p_c: fixed-point (converges in a few passes, p_c moves h_h only weakly).
    p_c = p_s
    for _ in range(30 if law == "series" else 1):
        def f1(r, y):
            h, hp = y
            rr = max(r, 1e-9)
            return [hp, (p_b + w(rr) - p_c) / T - hp / rr]
        r0 = 1e-5
        y0 = [h0 + (p_b + w(0) - p_c) / T * r0 ** 2 / 4, (p_b + w(0) - p_c) / T * r0 / 2]
        s1 = solve_ivp(f1, (r0, r_h), y0, rtol=1e-9, atol=1e-12, max_step=2e-3)
        h_h, hp_h = s1.y[0, -1], s1.y[1, -1]
        if h_h <= 0:
            return None
        dp_cur = 0.5 * RHO * (Q / (CC * 2 * math.pi * r_h * h_h)) ** 2
        p_1 = p_s - dp_cur
        if law != "series":
            break
        if abs(p_1 - p_c) < 1e-3:
            break
        p_c = 0.5 * p_c + 0.5 * p_1
    # interior force (r < r_h), exact for uniform p_c
    F_in = p_c * math.pi * r_h ** 2

    def f2(r, y):
        h, hp, p, F = y
        hh = max(h, 1e-6)
        dp = -6 * MU * Q / (math.pi * r * hh ** 3)
        pf = max(p, 0.0)
        return [hp, (p_b + w(r) - pf) / T - hp / r, dp, 2 * math.pi * r * pf]
    s2 = solve_ivp(f2, (r_h, R_max), [h_h, hp_h, p_1, 0.0], rtol=1e-8, atol=1e-11, max_step=1e-3)
    h = s2.y[0]
    if np.any(h <= 0):
        return None
    return s2.y[2, -1], F_in + s2.y[3, -1], h_h, p_c


def q_for(h0, p_b, T, r_h, A_h, law):
    """Q at which the land pressure decays to 0 far out."""
    def g(Q):
        o = shoot(h0, Q, p_b, T, r_h, A_h, law)
        return -1e9 if o is None else o[0]
    lo, hi = 1e-7, 0.05
    glo, ghi = g(lo), g(hi)
    if glo < 0 or ghi > 0:
        return None
    return brentq(g, lo, hi, xtol=1e-9)


def state(h0, p_b, T, r_h, A_h, law):
    Q = q_for(h0, p_b, T, r_h, A_h, law)
    if Q is None:
        return None
    _, F, h_h, p_c = shoot(h0, Q, p_b, T, r_h, A_h, law)
    return dict(h0_mm=h0 * 1e3, Q_Ls=Q * 1e3, F_film_N=F, h_h_mm=h_h * 1e3, p_c=p_c, p_b=p_b,
                delta=p_b - p_c)


def solve_case(V, W_g, T, r_h, A_h, law):
    """find the airborne state: p_b on the fan curve, h0 > 0, W carried by the film."""
    W = W_g * 1e-3 * G
    h0s = np.geomspace(1e-5, 2e-3, 20)

    def best_at(p_b):
        # film force vs h0 at this p_b; the weight root (largest h0 carrying W; F falls as h0 rises)
        rows = []
        for h0 in h0s:
            s = state(h0, p_b, T, r_h, A_h, law)
            if s is not None:
                rows.append(s)
        return rows
    # scan p_b; for each, the h0 at which F_film = W and the fan mismatch there
    out = []
    for p_b in np.linspace(300, fan_p(1e-6, V) - 1, 16):
        rows = best_at(p_b)
        if not rows:
            continue
        Fmax = max(r["F_film_N"] for r in rows)
        hit = None
        for a, b in zip(rows[:-1], rows[1:]):
            if (a["F_film_N"] - W) * (b["F_film_N"] - W) <= 0:
                hit = (a, b)
        rec = dict(p_b=p_b, F_film_max_N=Fmax, n=len(rows))
        if hit:
            a, b = hit
            t = (W - a["F_film_N"]) / (b["F_film_N"] - a["F_film_N"])
            rec.update({k: a[k] + t * (b[k] - a[k]) for k in ("h0_mm", "Q_Ls", "h_h_mm", "p_c", "delta")})
            rec["fan_mismatch"] = fan_p(rec["Q_Ls"] * 1e-3, V) - p_b
        out.append(rec)
    # operating point: sign change of fan mismatch among airborne records
    air = [r for r in out if "fan_mismatch" in r]
    op = None
    for a, b in zip(air[:-1], air[1:]):
        if a["fan_mismatch"] * b["fan_mismatch"] <= 0:
            t = a["fan_mismatch"] / (a["fan_mismatch"] - b["fan_mismatch"])
            op = {k: a[k] + t * (b[k] - a[k]) for k in a if isinstance(a[k], float)}
            break
    return dict(V=V, W_g=W_g, T=T, r_h_mm=r_h * 1e3, A_h_mm2=A_h * 1e6, law=law,
                floats=op is not None, op=op, scan=out)


if __name__ == "__main__":
    import itertools, sys
    res = []
    grid = list(itertools.product((11.0,), (20.0, 60.0, 100.0), (0.100,), (2.7e-3,), ("deadend", "series")))
    if len(sys.argv) > 1 and sys.argv[1] == "volts":
        grid = list(itertools.product((12.2, 11.0, 9.9), (30.0, 60.0, 100.0), (0.100,), (2.7e-3,), ("deadend",)))
    for V, T, r_h, A_h, law in grid:
        r = solve_case(V, 2730.0, T, r_h, A_h, law)
        op = r["op"]
        print(f"V {V:4.1f} T {T:5.0f} r_h {r_h*1e3:4.0f} A {A_h*1e6:5.0f} {law:8s} floats={r['floats']}" +
              (f"  p_b {op['p_b']:.0f} Q {op['Q_Ls']:.2f} h0 {op['h0_mm']:.3f} h_h {op['h_h_mm']:.3f} delta {op['delta']:.1f}" if op else
               f"  maxF {max([s['F_film_max_N'] for s in r['scan']] or [0]):.1f} N"), flush=True)
        res.append(r)
    name = "reduced_axi_volts.json" if len(sys.argv) > 1 else "reduced_axi.json"
    json.dump(res, open(os.path.join(HERE, "results", name), "w"), indent=1)
