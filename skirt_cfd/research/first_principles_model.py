#!/usr/bin/env python3
"""
first_principles_model.py -- axisymmetric (r-only) quasi-static model of the
taped PILLOW skirt floating on a flat floor.

Written from first principles, independently of tools/cushion_sim.py.
Derivation and results: first_principles.md (same folder).

    python first_principles_model.py            # base design, 3 voltages, 3 hole laws
    python first_principles_model.py --sweep    # + hole-ring radius / hole-count sweep
    python first_principles_model.py --json out.json

Physics coupled here
--------------------
* Membrane (film): inextensible, zero bending stiffness, axisymmetric meridian
  r(s), z(s), tangent angle phi(s), s = arc length = radius in the flat sheet.
    T_m phi'  = p_b - p_out + w_film cos(phi) - T_h sin(phi)/r     (normal)
    (r T_m)'  = T_h cos(phi)                                      (tangential)
  T_h (hoop tension) = T_f while the film is near-flat (biaxial, isotropic),
  falling linearly to 0 (tension-field theory: the sheet wrinkles) as the
  geometric hoop shortening g = (s - r)/s reaches g_sw = T_f (1 - nu^2)/(E t).
  T_f (tension in the flat footprint) is unknown; it is fixed by the film's
  length (the meridian must end on the deck edge, r(L) = R_a).
* Pad: rigid flat disc r < r_p; its rim slope comes from its own equilibrium
      2 pi r_p T_f sin(phi_p) = (p_b - p_c + w_pad + w_film) pi r_p^2 - F_c.
  If it cannot be held off the floor (F_c > 0), it rests on the floor (and, if
  needed, the film around it too, out to r_c, lifting off tangentially).
* Film-floor gap: inside the hole ring (r < r_h) there is no net radial flow
  (axisymmetric dead end) so p = p_c; outside, viscous thin-film (Reynolds)
  radial flow  dp/dr = -6 mu Q / (pi r h^3)  [+ optional averaged inertia],
  exiting to atmosphere where the gap opens up (p -> 0).
* Holes: N_h holes of diameter d at r_h, smeared as a ring source.  Loss
  from bag to the ring-average gap pressure p_c ("hole law"), selectable:
     orifice : rho/2 (Q / Cd A_h)^2   (lumped-model style; ignores the turn
               into the gap -- unphysical once the gap is < d/4, kept only
               to show what it predicts)
     ring    : + rho/2 (Q / Cd 2 pi r_h h(r_h))^2  (optimistic: as if the
               holes were spread evenly round the ring)
     curtain : + rho/2 (Q / Cd A_c)^2,  A_c = N_h pi d h(r_h)  (nozzle-flapper)
     full    : + 2-D spreading from each hole into the ring,
               6 mu (Q/N_h) ln(R_s/a) / (pi h(r_h)^3),  R_s = (2 pi r_h / N_h)/4
* Fan: straight line 1020 Pa shut-off, 28.5 L/s free at 12 V, p ~ V^2,
  Q ~ V, minus a guarded-path loss k Q^2 (8 Pa at 13 L/s).
* Global balance: W = integral(p_f dA) + F_c (exact for the whole craft:
  the only external vertical forces are weight, the gauge pressure under the
  film, and floor contact).  The deck balance
      p_b pi R_a^2 - 2 pi R_a T_m(L) sin(phi_L) = W
  is printed as an independent check of the integration.

Equivalent circle: the bowed 330 x 320 deck (corners 5 mm in, R10) has
plan area 0.1033 m^2 -> R_a = 0.1814 m (equal area, so p x area is right).
The sheet's free length below the ridge (6.5 cm per side) is kept as the
meridian excess: L = R_a + 0.065.

Unknowns (Newton / least squares): Q, delta = p_b - p_c, T_f, xi
   xi > 0      : floating, centre (pad) gap = xi mm
   -1 <= xi < 0: pad on the floor carrying fraction -xi of its net load
   xi < -1     : pad + film on the floor out to r_c = r_p + (-xi - 1) * 10 mm
Residuals: r(L) = R_a, p(exit) = 0, weight, hole law.
"""
import argparse
import json
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

RHO = 1.20      # kg/m^3, room air
MU = 1.81e-5    # Pa s
G = 9.81


def default_params():
    A_deck = 0.330 * 0.320 - 5e-3 * (2 * 0.330 + 2 * 0.320) / 3 - (4 - math.pi) * 0.010 ** 2
    R_a = math.sqrt(A_deck / math.pi)
    return dict(
        W=26.8,                  # N, loaded craft
        A_deck=A_deck,
        R_a=R_a,                 # m, equal-area circle
        excess=0.065,            # m, free sheet below the ridge, per side
        r_p=0.070,               # m, wear pad radius
        t_pad=0.48e-3, rho_pad=1240.0,
        t_film=76e-6, rho_film=920.0,
        E_film=180e6, nu_film=0.45,   # LDPE film, 2 % secant modulus (Dow 310E datasheet ~175-185 MPa)
        r_h=0.100,               # m, hole ring radius
        N_h=2, d_h=0.024,        # hole count, diameter
        Cd=0.62,
        hole_law="full",         # orifice | curtain | full
        eta=0.0,                 # inertial pressure recovery in the gap (0 none, 1 full)
        fan_p0=1020.0, fan_q0=28.5e-3, fan_v0=12.0,
        k_loss=8.0 / 0.013 ** 2,
        V=11.0,
        z_cut=0.015,             # m: above this gap the Reynolds resistance is negligible
        phi_cut=1.2,             # rad
    )


def derived(P):
    P = dict(P)
    P["L"] = P["R_a"] + P["excess"]
    P["w_pad"] = P["t_pad"] * P["rho_pad"] * G      # Pa, pad weight per area
    P["w_film"] = P["t_film"] * P["rho_film"] * G   # Pa
    P["A_h"] = P["N_h"] * math.pi * P["d_h"] ** 2 / 4
    P["R_s"] = max(P["d_h"] / 2 * 1.5, 2 * math.pi * P["r_h"] / P["N_h"] / 4)
    return P


def fan_pb(Q, P):
    s = P["V"] / P["fan_v0"]
    return P["fan_p0"] * s * s * (1 - Q / (P["fan_q0"] * s)) - P["k_loss"] * Q * Q


def hole_dp(Q, h_h, P):
    """bag -> ring-average gap pressure loss for flow Q, local gap h_h."""
    law = P["hole_law"]
    inv2 = 1 / P["A_h"] ** 2
    if law == "ring":       # holes spread evenly round the ring: curtain = whole ring
        A_c = 2 * math.pi * P["r_h"] * max(h_h, 1e-7)
        inv2 += 1 / A_c ** 2
    if law in ("curtain", "full"):
        A_c = P["N_h"] * math.pi * P["d_h"] * max(h_h, 1e-7)
        inv2 += 1 / A_c ** 2
    dp = 0.5 * RHO * (Q / P["Cd"]) ** 2 * inv2
    if law == "full":
        a = P["d_h"] / 2
        dp += 6 * MU * (Q / P["N_h"]) * math.log(P["R_s"] / a) / (math.pi * max(h_h, 1e-7) ** 3)
    return dp


def unpack(x, P):
    Q = math.exp(x[0]) * 1e-3
    delta = math.exp(x[1])
    T_f = math.exp(x[2])
    xi = x[3]
    return Q, delta, T_f, xi


def shoot(x, P, want_profile=False):
    """Integrate the meridian from the pad rim to the deck edge."""
    Q, delta, T_f, xi = unpack(x, P)
    p_b = fan_pb(Q, P)
    p_c = p_b - delta
    r_p, r_h, L = P["r_p"], P["r_h"], P["L"]
    w_f, w_p = P["w_film"], P["w_pad"]
    load_pad = (delta + w_p + w_f) * math.pi * r_p ** 2
    g_sw = T_f * (1 - P["nu_film"] ** 2) / (P["E_film"] * P["t_film"])

    if xi >= 0:
        s0, z0, F_c = r_p, xi * 1e-3, 0.0
        sphi = load_pad / (2 * math.pi * r_p * T_f)
    elif xi >= -1:
        s0, z0 = r_p, 0.0
        F_c = -xi * load_pad
        sphi = (1 + xi) * load_pad / (2 * math.pi * r_p * T_f)
    else:
        r_c = min(r_p + (-xi - 1) * 0.010, P.get("rc_cap", r_h - 0.002))
        s0, z0 = r_c, 0.0
        F_c = load_pad + (delta + w_f) * math.pi * (r_c ** 2 - r_p ** 2)
        sphi = 0.0
    if sphi >= 1:
        return None, dict(fail="pad slope > 90 deg")
    phi0 = math.asin(sphi)
    y0 = [s0, z0, phi0, p_c, s0 * T_f, p_c * math.pi * s0 ** 2]

    state = {"zone": "inner" if s0 < r_h else "reyn"}
    eta = P["eta"]

    def rhs(s, y):
        r, z, phi, p, N, Iw = y
        zone = state["zone"]
        p_out = 0.0 if zone == "bulge" else p
        g = max(0.0, (s - r) / s)
        T_h = T_f * max(0.0, 1 - g / g_sw)
        T_m = N / r
        c, sn = math.cos(phi), math.sin(phi)
        dphi = (p_b - p_out + w_f * c - T_h * sn / r) / T_m
        if zone == "reyn":
            zz = max(z, 1e-7)
            dpdr = -6 * MU * P.get("mu_scale", 1.0) * Q / (math.pi * r * zz ** 3)
            if eta > 0:
                U = Q / (2 * math.pi * r * zz)
                rec = 1.2 * RHO * U * U * (1 / r + math.tan(phi) / zz)  # = -(6/5) rho U dU/dr
                dpdr += eta * rec if rec > 0 else rec
            dp = c * dpdr
        else:
            dp = 0.0
        dIw = p_out * 2 * math.pi * r * c if zone != "bulge" else 0.0
        return [c, sn, dphi, dp, T_h * c, dIw]

    def ev_rh(s, y):
        return y[0] - r_h
    ev_rh.terminal, ev_rh.direction = True, 1

    def ev_cut(s, y):
        return min(P["z_cut"] - y[1], P["phi_cut"] - y[2])
    ev_cut.terminal, ev_cut.direction = True, -1

    def ev_pneg(s, y):
        return y[3] + 5 * p_b
    ev_pneg.terminal, ev_pneg.direction = True, -1

    s, y = s0, np.array(y0, float)
    segs = []
    info = dict(Q=Q, p_b=p_b, p_c=p_c, delta=delta, T_f=T_f, xi=xi, F_c=F_c,
                phi_pad=phi0, h0=(z0 if xi >= 0 else 0.0), g_sw=g_sw)
    h_h = None
    p_exit = None
    r_cut = None
    guard = 0
    while s < L - 1e-12 and guard < 6:
        guard += 1
        zone = state["zone"]
        evs = []
        if zone == "inner":
            evs = [ev_rh, ev_cut]
        elif zone == "reyn":
            evs = [ev_cut, ev_pneg]
        sol = solve_ivp(rhs, (s, L), y, method="LSODA", events=evs or None,
                        rtol=1e-9, atol=[1e-10, 1e-11, 1e-10, 1e-5, 1e-8, 1e-8],
                        dense_output=False, max_step=2e-3)
        segs.append((zone, sol.t, sol.y))
        s, y = sol.t[-1], sol.y[:, -1].copy()
        if sol.status == 1:  # an event
            if zone == "inner":
                if len(sol.t_events[0]) and (not len(sol.t_events[1]) or sol.t_events[0][0] <= sol.t_events[1][0]):
                    h_h = y[1]
                    state["zone"] = "reyn"
                else:  # lifted off before reaching the holes: holes vent freely
                    h_h = None
                    p_exit = y[3]
                    r_cut = y[0]
                    state["zone"] = "bulge"
            elif zone == "reyn":
                if len(sol.t_events[1]):  # p blew up negative
                    p_exit = y[3]
                    r_cut = y[0]
                    info["fail"] = "p << 0 in gap"
                    state["zone"] = "bulge"
                else:
                    p_exit = y[3]
                    r_cut = y[0]
                    state["zone"] = "bulge"
        elif sol.status < 0:
            return None, dict(fail="ivp: " + sol.message)
        else:
            break
    if p_exit is None:  # never left the Reynolds zone (shouldn't happen)
        p_exit = y[3]
        r_cut = y[0]
    if h_h is None:
        h_h = P["z_cut"]
    r_L, z_L, phi_L, _, N_L, _ = y
    Iw = None
    for zone, t, Y in segs:
        if zone != "bulge":
            Iw = Y[5, -1]
    info.update(h_h=h_h, p_exit=p_exit, r_cut=r_cut, r_L=r_L, H_a=z_L, phi_L=phi_L,
                T_L=N_L / r_L, Iw=Iw)
    if want_profile:
        info["segs"] = segs
    return y, info


def residuals(x, P):
    y, info = shoot(x, P)
    if y is None:
        return np.array([1.0, 1.0, 1.0, 1.0]) * 10
    Q, p_b, p_c = info["Q"], info["p_b"], info["p_c"]
    r1 = (info["r_L"] - P["R_a"]) / P["R_a"] * 10
    r2 = info["p_exit"] / max(p_b, 1.0)
    r3 = (info["Iw"] + info["F_c"] - P["W"]) / P["W"]
    r4 = (info["delta"] - hole_dp(Q, info["h_h"], P)) / max(p_b, 1.0)
    return np.array([r1, r2, r3, r4])


TOL = 1e-14   # least-squares cost accepted as converged (residuals ~1e-7 relative)


def _bounds3(P):
    lb = np.array([math.log(1e-3), math.log(2.0), -1 - (P["r_h"] - P["r_p"] - 0.002) / 0.010])
    ub = np.array([math.log(3000.0), math.log(3000.0), 20.0])
    return lb, ub


def skirt_branch(P, Q, z0=None):
    """For a GIVEN flow Q (so p_b from the fan line), solve the skirt alone:
    unknowns (delta, T_f, xi), residuals r(L)=R_a, p(exit)=0, weight.
    Returns (ok, z, cost).  delta here is the hole loss the skirt REQUIRES."""
    lb, ub = _bounds3(P)
    lq = math.log(Q * 1e3)

    def f(z):
        return residuals(np.r_[lq, z], P)[:3]

    seeds = [] if z0 is None else [z0]
    seeds += [np.array([math.log(30.0), math.log(70.0), 0.3]),
              np.array([math.log(300.0), math.log(90.0), -3.0]),
              np.array([math.log(3.0), math.log(60.0), 1.0]),
              np.array([math.log(100.0), math.log(80.0), -0.5])]
    best = None
    for zz in seeds:
        r = least_squares(f, np.clip(zz, lb + 1e-6, ub - 1e-6), bounds=(lb, ub), method="trf",
                          x_scale=[0.5, 0.3, 0.3], max_nfev=80, xtol=1e-13, ftol=1e-13, gtol=1e-13)
        if best is None or r.cost < best.cost:
            best = r
        if r.cost < TOL:
            break
    return best.cost < TOL, best.x, best.cost


def scan(P, n=22, verbose=False):
    """Skirt branch over a grid of Q (independent of the hole law)."""
    Qmax = P["fan_q0"] * P["V"] / P["fan_v0"]
    out, z, fails = [], None, 0
    for Q in np.geomspace(0.15e-3, 0.9 * Qmax, n):
        ok, z1, cost = skirt_branch(P, Q, z)
        out.append((Q, z1, ok, cost))
        if verbose:
            print(f"   scan Q={Q*1e3:.2f} ok={ok} cost={cost:.1e}", flush=True)
        if ok:
            z, fails = z1, 0
        else:
            fails += 1
            if fails >= 2 and any(o[2] for o in out):
                break   # past the largest flow the skirt can pass
    return out


def r4_of(P, Q, z):
    x = np.r_[math.log(Q * 1e3), z]
    return residuals(x, P)[3]


def solve_law(P, sc):
    """Roots of (required hole loss - hole-law loss) along the skirt branch."""
    from scipy.optimize import brentq
    pts = [(Q, z, r4_of(P, Q, z)) for Q, z, ok, c in sc if ok]
    sols = []
    for (Qa, za, fa), (Qb, zb, fb) in zip(pts[:-1], pts[1:]):
        if fa == 0 or fa * fb < 0:
            cache = {"z": za}

            def g(lq):
                ok, z, c = skirt_branch(P, math.exp(lq), cache["z"])
                cache["z"] = z
                return r4_of(P, math.exp(lq), z)
            lq = brentq(g, math.log(Qa), math.log(Qb), xtol=1e-6)
            ok, z, c = skirt_branch(P, math.exp(lq), cache["z"])
            x = np.r_[math.log(math.exp(lq) * 1e3), z]
            y, info = shoot(x, P, want_profile=True)
            info["cost"] = c
            info["resid"] = residuals(x, P).tolist()
            info["x"] = x.tolist()
            info["P"] = P
            post(info, P)
            sols.append(info)
    return sols, pts


def sealed_state(P):
    """Craft at rest on the floor with the holes pressed shut: Q ~ 0, so
    p_b = fan shut-off, nothing reaches the inner region (p_c ~ 0), and the
    film lies on the floor out to r_c, which may now pass the hole ring.
    Unknowns (T_f, r_c); residuals: deck-edge radius and weight.
    If r_c > r_h + d_h/2 the holes sit wholly inside the contact patch: the
    floor closes them, the self-consistent state is 'sealed, sitting'."""
    Ps = dict(P, mu_scale=0.0, rc_cap=P["L"] - 0.03)
    lq = math.log(1e-6)                        # Q = 1e-9 m^3/s (only sets p_b)
    p_b = fan_pb(1e-9, Ps)
    p_c0 = 0.01
    ld = math.log(p_b - p_c0)
    lb = np.array([math.log(2.0), -1.0001])
    ub = np.array([math.log(3000.0), -1 - (Ps["rc_cap"] - P["r_p"]) / 0.010])

    def f(z):
        return residuals(np.r_[lq, ld, z], Ps)[[0, 2]]
    best = None
    for z0 in ([math.log(90.0), -3.5], [math.log(60.0), -4.0], [math.log(120.0), -3.0], [math.log(80.0), -2.5]):
        r = least_squares(f, z0, bounds=(np.minimum(lb, ub), np.maximum(lb, ub)), method="trf",
                          x_scale=[0.3, 0.3], max_nfev=200, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if best is None or r.cost < best.cost:
            best = r
    x = np.r_[lq, ld, best.x]
    y, info = shoot(x, Ps)
    xi = best.x[1]
    r_c = min(P["r_p"] + (-xi - 1) * 0.010, Ps["rc_cap"])
    info.update(r_c=r_c, cost=best.cost, r_eq=math.sqrt(P["W"] / (math.pi * p_b)),
                hole_in=P["r_h"] - P["d_h"] / 2, hole_out=P["r_h"] + P["d_h"] / 2,
                strip=strip_stability(P, r_c), V=P["V"])
    return info


def run_sealed(outs):
    print("  SEALED (start-from-rest) states, Q ~ 0, p_b = shut-off:")
    for V in (12.2, 11.0, 9.9):
        P = derived(dict(default_params(), V=V))
        i = sealed_state(P)
        cover = ("holes OPEN (patch inside hole ring)" if i["r_c"] < i["hole_in"] else
                 "holes PARTLY covered (3-D question)" if i["r_c"] < i["hole_out"] else
                 "holes FULLY covered: floor closes them -> stays sitting")
        print(f"    V={V:4.1f} p_b(shut-off)={i['p_b']:5.0f} Pa  contact r_c={i['r_c']*1e3:6.1f} mm  "
              f"sqrt(W/pi p_b)={i['r_eq']*1e3:6.1f} mm  hole spans {i['hole_in']*1e3:.0f}-{i['hole_out']*1e3:.0f} mm  "
              f"T_f={i['T_f']:.1f} N/m  H_a={i['H_a']*1e3:.1f} mm  F_c={i['F_c']:.2f} N  cost={i['cost']:.1e}  -> {cover}", flush=True)
        outs.append(dict(kind="sealed", V=V, p_b=i["p_b"], r_c=i["r_c"], r_eq=i["r_eq"], T_f=i["T_f"],
                         H_a=i["H_a"], F_c=i["F_c"], cost=i["cost"], verdict=cover))


def solve(P, verbose=False):
    """Convenience: all equilibria for one parameter set."""
    P = derived(P)
    sc = scan(P, verbose=verbose)
    return solve_law(P, sc)[0]


def post(info, P):
    """Derived outputs: footprint, gaps, checks, stability, profile table."""
    segs = info.pop("segs")
    near = [(t, Y) for zone, t, Y in segs if zone != "bulge"]
    r = np.concatenate([Y[0] for t, Y in near])
    z = np.concatenate([Y[1] for t, Y in near])
    p = np.concatenate([Y[3] for t, Y in near])
    allr = np.concatenate([Y[0] for zone, t, Y in segs])
    allz = np.concatenate([Y[1] for zone, t, Y in segs])
    p_c, p_b, W = info["p_c"], info["p_b"], P["W"]
    # pressure footprint edge: p falls to half of p_c
    i = np.argmax(p < 0.5 * p_c) if np.any(p < 0.5 * p_c) else len(p) - 1
    info["r_half"] = float(r[i])
    info["h_half"] = float(z[i])
    j = np.argmax(z > 1e-3) if np.any(z > 1e-3) else len(z) - 1
    info["r_1mm"] = float(r[j])
    info["r_eq"] = math.sqrt(W / (math.pi * p_b))
    info["r_eq_c"] = math.sqrt(max(W - info["F_c"], 1e-9) / (math.pi * max(p_c, 1e-9)))
    info["h_min"] = float(z.min())
    info["p_min"] = float(p.min())
    info["r_max"] = float(allr.max())        # bulge outer radius
    info["z_top_bulge"] = float(allz[np.argmax(allr)])
    # deck balance check
    info["deck_balance"] = p_b * math.pi * P["R_a"] ** 2 - 2 * math.pi * P["R_a"] * info["T_L"] * math.sin(info["phi_L"])
    # Re in the gap at the hole ring (independent of h)
    info["Re_h_ring"] = RHO * info["Q"] / (2 * math.pi * P["r_h"] * MU)
    info["U_ring"] = info["Q"] / (2 * math.pi * P["r_h"] * max(info["h_h"], 1e-7))
    info["U_curtain"] = info["Q"] / (P["N_h"] * math.pi * P["d_h"] * max(info["h_h"], 1e-7))
    info["I_A"] = P["fan_v0"]  # placeholder (current not modelled)
    # float tolerance: largest inner load the film bowl can carry with the pad just touching
    # h_h - h0 ~ (delta) (r_h^2 - r_p^2) / (4 T_f) + pad slope term
    info["bowl_depth_mm"] = (info["h_h"] - info["h0"]) * 1e3
    # profile samples
    rs = [0.0, 0.035, 0.07, 0.085, 0.095, 0.10, 0.102, 0.105, 0.11, 0.115, 0.12, 0.13, 0.14, 0.15]
    prof = []
    rmono = r[: np.argmax(r) + 1]
    for rr in rs:
        if rr <= r[0]:
            prof.append((rr, float(z[0]), float(p[0]) if rr >= r[0] - 1e-9 or True else None))
        elif rr <= rmono[-1]:
            k = np.searchsorted(rmono, rr)
            prof.append((rr, float(np.interp(rr, rmono, z[:len(rmono)])), float(np.interp(rr, rmono, p[:len(rmono)]))))
    info["profile"] = prof
    # pitch/roll: plane-strain strip estimate of d r_f / d H at fixed p_b
    info["strip"] = strip_stability(P, info["r_eq"])


def strip_stability(P, r_f):
    """Circular-arc bulge (plane strain, uniform p_b) from lift-off r_f to the
    deck edge (R_a, H) with free length L - r_f.  Returns H, R_c and
    dr_f/dH, and the metacentric height above the attachment plane
    GM_ring = R_a |dr_f/dH| (derivation in first_principles.md section 6)."""
    R_a, L = P["R_a"], P["L"]

    def geom(rf):
        s = L - rf
        c = R_a - rf
        # sin(th)/th = c/s, th in (0, pi)
        lo, hi = 1e-6, math.pi - 1e-9
        f = lambda th: math.sin(th) / th - c / s
        if f(lo) * f(hi) > 0:
            return None
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        th = 0.5 * (lo + hi)
        Rc = s / th
        return Rc * (1 - math.cos(th)), Rc, th

    g0 = geom(r_f)
    if g0 is None:
        return None
    dr = 1e-4
    gp, gm = geom(r_f + dr), geom(r_f - dr)
    dH = (gp[0] - gm[0]) / (2 * dr)
    drdH = 1 / dH
    return dict(H=g0[0], R_c=g0[1], theta=g0[2], drf_dH=drdH, GM_ring=P["R_a"] * abs(drdH))


def fmt(info):
    P = info["P"]
    s = []
    mode = "FLOATS" if info["xi"] >= 0 else ("PAD ON FLOOR" if info["xi"] >= -1 else "PAD+FILM ON FLOOR")
    s.append(f"  V={P['V']:.1f} hole_law={P['hole_law']} N_h={P['N_h']} r_h={P['r_h']*1e3:.0f}mm eta={P['eta']}  -> {mode}"
             f"   (resid {max(abs(v) for v in info['resid']):.1e})")
    s.append(f"    p_b={info['p_b']:.0f} Pa  p_c={info['p_c']:.0f} Pa  hole loss={info['delta']:.1f} Pa  Q={info['Q']*1e3:.2f} L/s  T_f={info['T_f']:.1f} N/m")
    s.append(f"    centre gap h0={info['h0']*1e3:.3f} mm  gap at hole ring={info['h_h']*1e3:.3f} mm  gap where p=p_c/2: {info['h_half']*1e3:.3f} mm @ r={info['r_half']*1e3:.1f} mm")
    s.append(f"    contact force F_c={info['F_c']:.2f} N  (x mu 0.3 = {0.3*info['F_c']:.3f} N drag)  p_min under film={info['p_min']:.0f} Pa")
    s.append(f"    footprint: r(p=p_c/2)={info['r_half']*1e3:.1f} mm, r(z=1mm)={info['r_1mm']*1e3:.1f} mm, sqrt(W/pi p_b)={info['r_eq']*1e3:.1f} mm")
    s.append(f"    deck edge height H_a={info['H_a']*1e3:.1f} mm, bulge max r={info['r_max']*1e3:.1f} mm (R_a {P['R_a']*1e3:.1f}), "
             f"deck balance {info['deck_balance']:.2f} N vs W {P['W']} N")
    s.append(f"    Re_h(ring)={info['Re_h_ring']:.0f}  U_ring={info['U_ring']:.1f} m/s  U_curtain={info['U_curtain']:.1f} m/s")
    st = info.get("strip")
    if st:
        s.append(f"    strip: H={st['H']*1e3:.0f} mm R_c={st['R_c']*1e3:.0f} mm dr_f/dH={st['drf_dH']:.2f} GM above lip={st['GM_ring']*1e3:.0f} mm")
    return "\n".join(s)


def branch_table(P, sc):
    """Print the skirt branch: what the skirt needs at each flow."""
    rows = []
    print(f"  skirt branch at {P['V']:.1f} V (r_h={P['r_h']*1e3:.0f} mm): Q[L/s] p_b p_c(req) dp_req F_c[N] h_ring[mm] T_f H_a[mm]")
    for Q, z, ok, c in sc:
        if not ok:
            print(f"    Q={Q*1e3:6.2f}  no skirt equilibrium (cost {c:.1e})")
            continue
        y, info = shoot(np.r_[math.log(Q * 1e3), z], P)
        rows.append((Q, info))
        print(f"    Q={Q*1e3:6.2f} p_b={info['p_b']:5.0f} p_c={info['p_c']:5.0f} dp_req={info['delta']:7.1f} "
              f"F_c={info['F_c']:6.2f} h_ring={info['h_h']*1e3:.3f} T={info['T_f']:5.1f} H_a={info['H_a']*1e3:5.1f}")
    fl = [(Q, i) for Q, i in rows if i["F_c"] <= 1e-9]
    if fl:
        Q, i = fl[0]
        print(f"    -> lowest flow with NO contact: Q={Q*1e3:.2f} L/s, allowed hole loss {i['delta']:.1f} Pa, ring gap {i['h_h']*1e3:.3f} mm")
    else:
        print("    -> no contact-free state on this branch")
    return rows


LAWS = ("orifice", "ring", "curtain", "full")


def run_base(outs):
    P0 = default_params()
    for V in (12.2, 11.0, 9.9):
        P = derived(dict(P0, V=V))
        sc = scan(P)
        branch_table(P, sc)
        for law in LAWS:
            PL = dict(P, hole_law=law)
            sols, _ = solve_law(PL, sc)
            if not sols:
                print(f"  V={V} law={law}: no equilibrium on the branch")
            for info in sols:
                print(fmt(info))
                print("    profile r[mm]: gap[mm], p[Pa]: " + "; ".join(f"{a*1e3:.0f}:{b*1e3:.3f},{c:.0f}" for a, b, c in info["profile"]))
                outs.append(info)


def run_eta(outs, eta):
    P = derived(dict(default_params(), V=11.0, eta=eta))
    sc = scan(P)
    branch_table(P, sc)
    for law in ("orifice", "full"):
        for info in solve_law(dict(P, hole_law=law), sc)[0]:
            print(fmt(info))
            outs.append(info)


def run_sweep(outs):
    P0 = default_params()
    for r_h in (0.08, 0.10, 0.12, 0.14):
        P = derived(dict(P0, V=11.0, r_h=r_h))
        sc = scan(P)
        branch_table(P, sc)
        for N_h in (2, 4, 8):
            for d_h in (0.024, 0.030):
                for law in ("orifice", "full"):
                    PL = derived(dict(P0, V=11.0, r_h=r_h, N_h=N_h, d_h=d_h, hole_law=law))
                    sols, _ = solve_law(PL, sc)
                    for info in sols:
                        print(f"   r_h={r_h*1e3:.0f} N_h={N_h} d={d_h*1e3:.0f} {law:8s}: Q={info['Q']*1e3:5.2f} p_b={info['p_b']:4.0f} "
                              f"p_c={info['p_c']:4.0f} F_c={info['F_c']:6.2f} N h_ring={info['h_h']*1e3:.3f} h0={info['h0']*1e3:.3f}", flush=True)
                        outs.append(info)
                    if not sols:
                        print(f"   r_h={r_h*1e3:.0f} N_h={N_h} d={d_h*1e3:.0f} {law}: none")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--eta", type=float, default=None)
    ap.add_argument("--json")
    ap.add_argument("--sealed-only", action="store_true")
    a = ap.parse_args()
    P0 = derived(default_params())
    print(f"R_a={P0['R_a']*1e3:.1f} mm  L={P0['L']*1e3:.1f} mm  w_pad={P0['w_pad']:.2f} Pa  w_film={P0['w_film']:.2f} Pa  "
          f"A_h={P0['A_h']*1e6:.0f} mm^2  R_s={P0['R_s']*1e3:.0f} mm", flush=True)
    outs = []
    run_sealed(outs)
    if not a.sealed_only:
        run_base(outs)
    if a.eta is not None:
        run_eta(outs, a.eta)
    if a.sweep:
        run_sweep(outs)
    if a.json:
        def clean(d):
            if "P" not in d:
                return d
            return {k: v for k, v in d.items() if k != "P"} | {"V": d["P"]["V"], "hole_law": d["P"]["hole_law"],
                                                               "N_h": d["P"]["N_h"], "r_h": d["P"]["r_h"], "eta": d["P"]["eta"]}
        with open(a.json, "w") as f:
            json.dump([clean(o) for o in outs], f, indent=1, default=float)


if __name__ == "__main__":
    main()
