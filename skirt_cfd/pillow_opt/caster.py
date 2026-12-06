"""caster.py - reduced (lumped) model of the pocket pad: a rigid recessed disc under the pillow, fed from
the bag through holes in its floor, floating on its land like a hydrostatic air-caster bearing.

Used to screen the pocket-pad design space fast; the chosen designs are then re-solved in the full
membrane model (pillow_opt.py), which is the number of record.

Physics (all lumped, steady):
  load      W = p_r * pi r_r^2 + p_li * A_le        pocket at p_r, land pressure log-profile from p_li to 0
            A_le = 2 pi / ln(r_p/r_r) * [ (r_p^2 - r_r^2)/4 - r_r^2/2 * ln(r_p/r_r) ]
  land      Q = pi h^3 p_li / (6 mu ln(r_p/r_r))    (viscous radial flow, the land is the restrictor)
  entrance  p_r - p_li = 0.5 rho U_in^2, U_in = Q / (2 pi r_r h)     (K = 1, no recovery: conservative)
  feed      Q = sum over feed holes of the CFD hole law at stand-off e + h, driven by p_b - p_r
  fan       p_b = fan_pb(Q, V)  (axisym2, with its port loss)
The floor under the sheet outside the pad (stand-off >= t_p) is taken at ambient: its film carries
almost no load (dp/dr ~ 6 mu Q / (pi r h^3) ~ 15 Pa/m at 3 mm).

Lift-off from rest: with the land on the floor and no flow the pocket sits at the fan's shut-off
pressure p_so = fan_pb(0, V).  The pad lifts only if p_so * A_eff > W, A_eff = pi r_r^2 + A_lin,
A_lin the land under a linear profile (the convention of pillow_opt._pad_contact).
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pillow_opt as po  # noqa: E402

ax = po.ax
RHO, MU = po.RHO, po.MU


def A_land_log(r_p, r_r):
    L = math.log(r_p / r_r)
    return 2 * math.pi / L * ((r_p ** 2 - r_r ** 2) / 4 - r_r ** 2 / 2 * L)


def A_land_lin(r_p, r_r):
    # integral of (r_p - r)/(r_p - r_r) 2 pi r dr
    w = r_p - r_r
    return 2 * math.pi / w * (r_p * (r_p ** 2 - r_r ** 2) / 2 - (r_p ** 3 - r_r ** 3) / 3)


def feed_q(dp, h, rings):
    R = po.ring_rows(rings)
    q = 0.0
    for k in range(R.shape[0]):
        if R[k, 2] <= 0:
            continue
        q += R[k, 2] * po._q1(dp, h, R[k, 3], R[k, 4], R[k, 5], R[k, 6], po.FIT["K_v"], po.FIT["n"])
    return q


def feed_dp(Q, h, rings, dpmax=5e3):
    if feed_q(dpmax, h, rings) < Q:
        return float("inf")
    return brentq(lambda dp: feed_q(dp, h, rings) - Q, 0.0, dpmax, xtol=1e-6)


def land_state(Q, W, r_p, r_r):
    """h (m), p_r, p_li for flow Q carrying W."""
    A_le = A_land_log(r_p, r_r)
    lnr = math.log(r_p / r_r)
    h = 2e-4
    for _ in range(200):
        U = Q / (2 * math.pi * r_r * h)
        k = 0.5 * RHO * U * U
        p_r = (W + k * A_le) / (math.pi * r_r ** 2 + A_le)
        p_li = p_r - k
        if p_li <= 0:
            h *= 1.5
            continue
        h_new = (6 * MU * Q * lnr / (math.pi * p_li)) ** (1 / 3)
        if abs(h_new - h) < 1e-12:
            h = h_new
            break
        h = 0.5 * (h + h_new)
    return h, p_r, p_li


def solve(V=9.9, W_g=2730.0, r_p=0.125, land=0.005, e=2e-3, t=3e-3, areal=None, rings=None, variant="cat"):
    rings = rings if rings is not None else [dict(s=0.100, N=2, d=0.024)]
    r_r = r_p - land
    pad = dict(kind="rigid", r_p=r_p, t_p=t, areal=po.families_sandwich(t) if areal is None else areal, r_r=r_r, e=e)
    W_tot_g = W_g + po.pad_mass_g(pad) - po.PAD_AS_BUILT_G
    W = W_tot_g * 1e-3 * po.G
    p_so = ax.fan_pb(1e-9, V, variant)
    A_eff_rest = math.pi * r_r ** 2 + A_land_lin(r_p, r_r)
    out = dict(V=V, W_g=W_g, W_tot_g=W_tot_g, r_p=r_p, land=land, e=e, t=t, p_so=p_so,
               liftoff_margin=p_so * A_eff_rest / W, p_need_rest=W / A_eff_rest)
    if p_so * A_eff_rest <= W:
        out.update(state="on floor", F_c=W - p_so * A_eff_rest, h=0.0, Q=0.0, p_b=p_so, p_r=p_so,
                   I=ax.fan_current(1e-9, V, variant))
        return out
    Qmax = ax.FAN_Q0 * V / ax.FAN_V0 * ax.VARIANTS[variant][0]

    def g(Q):
        h, p_r, p_li = land_state(Q, W, r_p, r_r)
        dpf = feed_dp(Q, e + h, rings)
        return ax.fan_pb(Q, V, variant) - dpf - p_r

    Qs = np.geomspace(1e-6, 0.95 * Qmax, 80)
    gs = [g(Q) for Q in Qs]
    root = None
    for i in range(len(Qs) - 1):
        if gs[i] > 0 and gs[i + 1] <= 0:
            root = brentq(g, Qs[i], Qs[i + 1], xtol=1e-10)
            break
    if root is None:
        out.update(state="no root", F_c=float("nan"), h=0.0, Q=0.0)
        return out
    h, p_r, p_li = land_state(root, W, r_p, r_r)
    p_b = ax.fan_pb(root, V, variant)
    out.update(state="floats" if h > 0.2e-3 else "airborne_low", F_c=0.0, h=h, Q=root, p_b=p_b, p_r=p_r,
               p_li=p_li, dp_feed=p_b - p_r, U_in=root / (2 * math.pi * r_r * h),
               I=ax.fan_current(root, V, variant))
    return out


def fmt(o):
    return (f"r_p={o['r_p']*1e3:5.1f} land={o['land']*1e3:4.1f} e={o['e']*1e3:3.1f} V={o['V']:4.1f} W={o['W_g']:5.0f} "
            f"(tot {o['W_tot_g']:5.0f}) {o['state']:12s} h={o['h']*1e3:5.3f} mm Q={o['Q']*1e3:5.2f} L/s "
            f"p_b={o.get('p_b', 0):4.0f} p_r={o.get('p_r', 0):4.0f} F_c={o['F_c']:5.2f} I={o.get('I', 0):.2f} "
            f"liftoff x{o['liftoff_margin']:.3f}")


# sandwich areal mass lives in families.py; avoid the import cycle
po.families_sandwich = lambda t: (1.2e-3 + 0.15 * (t - 1.2e-3)) * 1240.0

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "vw":
    import json
    rows = []
    for nm, rings in (("A 4xD24@75", [dict(s=0.075, N=4, d=0.024)]), ("B 2xD24@100", [dict(s=0.100, N=2, d=0.024)])):
        for V in (12.2, 11.0, 9.9):
            for W in (1700.0, 2641.0, 2730.0, 3000.0):
                o = solve(V=V, W_g=W, r_p=0.125, land=0.010, e=3e-3, rings=rings)
                o["feed"] = nm
                rows.append(o)
                print(nm, fmt(o))
        # load stiffness at 9.9 V: gap at +-5 % weight
        hs = [solve(V=9.9, W_g=w, r_p=0.125, land=0.010, e=3e-3, rings=rings)["h"] for w in (2593.5, 2866.5)]
        print(nm, f"9.9 V: dh/dW = {(hs[1]-hs[0])*1e3/(0.1*2730*9.81e-3):.4f} mm/N")
    with open(os.path.join(po.RES, "caster_vw.json"), "w") as fh:
        json.dump(po.jsonable(rows), fh, indent=1)
elif __name__ == "__main__":
    import json
    rows = []
    feeds = {"2xD24@100": lambda rp, rr: [dict(s=min(0.100, rr - 0.015), N=2, d=0.024)],
             "4xD24@0.6": lambda rp, rr: [dict(s=0.6 * rp, N=4, d=0.024)],
             "8xD12@0.6": lambda rp, rr: [dict(s=0.6 * rp, N=8, d=0.012)],
             "8xD6@0.5": lambda rp, rr: [dict(s=0.5 * rp, N=8, d=0.006)],
             "6xD4@0.4": lambda rp, rr: [dict(s=0.4 * rp, N=6, d=0.004)]}
    for r_p in (0.110, 0.115, 0.120, 0.125):
        for land in (0.002, 0.003, 0.005, 0.008, 0.010, 0.015):
            for e in (1e-3, 2e-3, 3e-3):
                for fn, f in feeds.items():
                    o = solve(r_p=r_p, land=land, e=e, rings=f(r_p, r_p - land))
                    o["feed"] = fn
                    rows.append(o)
    rows.sort(key=lambda o: -o["h"])
    for o in rows[:25]:
        print(o["feed"], fmt(o))
    print("...")
    for o in rows:
        if o["r_p"] == 0.125 and o["e"] == 2e-3 and o["feed"] == "2xD24@100":
            print(o["feed"], fmt(o))
    with open(os.path.join(po.RES, "caster_screen.json"), "w") as fh:
        json.dump(po.jsonable(rows), fh, indent=1)
