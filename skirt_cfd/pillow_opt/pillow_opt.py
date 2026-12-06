"""pillow_opt.py - generalised axisymmetric pillow-skirt model and optimiser (centre NOT tied).

Wraps skirt_cfd/axisym2/axisym2.py (imported, never edited): same membrane (76 um LDPE, tension-field
wrinkling), same Reynolds + inertia film, same fan curve, CFD hole law, plan-size strips.  What is new:

  * any number of hole rings anywhere on the sheet (and through a pad), round or oblong, smeared over a
    radial band; the film carries the cumulative flow Qf(s) and every ring is driven by its own local
    bag-to-film pressure difference at its own local stand-off (the CFD law, inverted in closed form);
  * a dead-end centre at an unknown pressure p0 (instead of axisym2's single hole loss delta);
  * a rigid pad (thin PLA up to 10 mm board) with an optional recess (pocket) and its own feed holes:
    a hydrostatic air-caster bearing fed from the bag, or a soft pad (membrane with extra weight);
  * holes past the bulge cut and "bypass" holes in the bag wall vent straight to ambient;
  * slack, mass, voltage as before.

Unknowns at a fixed fan flow Q: (ln delta0 = ln(p_b - p0), ln T0, xi), residuals r(L) = R_a, p_exit = 0,
vertical balance.  Then the flow balance Q = Qf(cut) + Q_vent is solved along the branch and the
LOWEST-Q root is taken (the state reached inflating from rest), as in axisym2.

xi (same idea as axisym2):
  xi >= 0           floating: rigid pad bottom gap h0 = xi mm, or membrane centre gap = xi mm
  -1 <= xi < 0      rigid pad on the floor, rim slope swept from the free value down to s_low
  xi < -1 (rigid, thin pad only) / xi < 0 (membrane): contact disc out to r_c (tangent lift-off)

Run:  python pillow_opt.py validate | fam1 | fam2 | fam3 | fam4 | fam5 | best | one '<json>'
All runs use at most 4 worker processes (JOBS).
"""
import json
import math
import os
import sys
import time

import numpy as np
from numba import njit
from scipy.optimize import least_squares, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "axisym2"))
import axisym2 as ax  # noqa: E402  (read-only use)

RES = os.path.join(HERE, "results")
os.makedirs(RES, exist_ok=True)
JOBS = 4
RHO, MU, G = ax.RHO, ax.MU, ax.G
FIT = ax.HOLE_FIT
CD_VENT = 0.62          # thin-plate orifice coefficient for holes venting to ambient (textbook, unverified)
PAD_AS_BUILT_G = 9.15   # PRINT_SETTINGS.md: four pads 36.6 g
PLA_RHO = 1240.0


# ----------------------------------------------------------------------------------------------
# design description
def default_design():
    return dict(
        V=9.9, W_g=2730.0, variant="cat", slack=0.0604, R_a=ax.R_A,
        # pad: kind "none" | "rigid" | "soft"; areal mass kg/m^2 (None -> solid PLA t_p*1240)
        pad=dict(kind="rigid", r_p=0.070, t_p=0.48e-3, areal=None, r_r=0.0, e=0.0),
        # rings: list of dict(s=m (flat-sheet radius), N, d=m) or dict(s, N, l, w) (oblong, l radial)
        rings=[dict(s=0.100, N=2, d=0.024)],
        bypass=dict(N=0, d=0.005),            # bag-wall holes off the floor, vent to ambient
        t_film=76e-6, rho_film=920.0, E_film=180e6, nu_film=0.45,
        eta=0.5, accel=True, z_cut=0.015, phi_cut=1.2,
        rtol=1e-6, max_step=2e-3,
    )


def pad_mass_g(pad):
    if pad["kind"] == "none":
        return 0.0
    ar = pad_areal(pad)
    return ar * math.pi * pad["r_p"] ** 2 * 1e3


def pad_areal(pad):
    if pad["kind"] == "none":
        return 0.0
    if pad.get("areal") is not None:
        return pad["areal"]
    return pad["t_p"] * PLA_RHO


def ring_rows(rings):
    """(k, 8): s_c, band, N, Ao (C_o*area), Pc (C_c*perimeter), a_eq, R_s, A_geo"""
    rows = []
    for rg in rings:
        if rg.get("N", 0) <= 0:
            continue
        if "d" in rg:
            d = rg["d"]
            A = math.pi * d * d / 4
            Pm = math.pi * d
            band = d
        else:
            l, w = rg["l"], rg["w"]
            A = (l - w) * w + math.pi * w * w / 4
            Pm = 2 * (l - w) + math.pi * w
            band = l if rg.get("radial", True) else w
        a = Pm / (2 * math.pi)
        R_s = max(1.5 * a, 2 * math.pi * rg["s"] / rg["N"] / 4)
        rows.append([rg["s"], max(band, 2e-3), rg["N"], FIT["C_o"] * A, FIT["C_c"] * Pm, a, R_s, A])
    if not rows:
        rows = [[10.0, 1e-3, 0, 1e-9, 1e-9, 1e-3, 2e-3, 0.0]]   # dummy far away
    return np.array(rows, float)


def derived(D):
    P = dict(default_design())
    P.update(D)
    P["pad"] = dict(default_design()["pad"], **D.get("pad", {}))
    pad = P["pad"]
    P["pad_g"] = pad_mass_g(pad)
    P["W_tot_g"] = P["W_g"] + P["pad_g"] - PAD_AS_BUILT_G
    P["W"] = P["W_tot_g"] * 1e-3 * G
    P["L"] = P["R_a"] + P["slack"]
    P["w_f"] = P["t_film"] * P["rho_film"] * G
    P["w_p"] = pad_areal(pad) * G
    P["Et"] = P["E_film"] * P["t_film"]
    P["R"] = ring_rows(P["rings"])
    k, _ = ax.VARIANTS[P["variant"]]
    P["Qmax"] = ax.FAN_Q0 * P["V"] / ax.FAN_V0 * k
    P["kind"] = pad["kind"]
    P["thick"] = pad["t_p"] > 1.0e-3
    return P


# ----------------------------------------------------------------------------------------------
# numba core
@njit(cache=True)
def _open_frac(s, R):
    f = 0.0
    for k in range(R.shape[0]):
        sc, b = R[k, 0], R[k, 1]
        if abs(s - sc) <= 0.5 * b:
            f += R[k, 2] * R[k, 7] / (2 * math.pi * max(s, 1e-4) * b)
    return min(f, 0.9)


@njit(cache=True)
def _q1(dp, h, Ao, Pc, a, Rs, Kv, n):
    if dp <= 0.0:
        return 0.0
    h = max(h, 1e-7)
    Ac = Pc * h
    Aeff = (Ao ** -n + Ac ** -n) ** (-1.0 / n)
    A = 0.5 * 1.20 / (Aeff * Aeff)
    lnr = math.log(max(Rs, 1.05 * a) / a)
    B = Kv * 6 * 1.81e-5 * lnr / (math.pi * h ** 3)
    return 2 * dp / (B + math.sqrt(B * B + 4 * A * dp))


@njit(cache=True)
def _rhs(s, y, phase, prm, R, dy):
    p_b, T0, w_f, w_p, g_sw = prm[0], prm[1], prm[2], prm[3], prm[4]
    eta, accel, r_p, t_p, soft = prm[8], prm[9], prm[10], prm[11], prm[12]
    h0, r_r, e, s_block, Kv, n = prm[13], prm[14], prm[15], prm[16], prm[19], prm[20]
    r, z, phi, p, N, Qf = y[0], y[1], y[2], y[3], y[4], y[6]
    if phase == 0:
        c, sn = 1.0, 0.0
        gap = h0 + (e if s < r_r else 0.0)
    else:
        c, sn = math.cos(phi), math.sin(phi)
        gap = z - (t_p if (soft > 0.5 and s < r_p) else 0.0)
    f = _open_frac(s, R)
    for i in range(8):
        dy[i] = 0.0
    if phase == 2:
        load = (1 - f) * p_b + w_f * c
        g = max(0.0, (s - r) / s)
        T_h = T0 * max(0.0, 1 - g / g_sw)
        dy[0], dy[1] = c, sn
        dy[2] = (load - T_h * sn / r) / (N / r)
        dy[4] = T_h * c
        return
    # film
    gg = max(gap, 1e-7)
    dpdr = -6 * 1.81e-5 * Qf / (math.pi * r * gg ** 3)
    if accel > 0.5 and Qf > 0:
        U = Qf / (2 * math.pi * r * gg)
        rec = 1.2 * 1.20 * U * U * (1 / r + math.tan(phi) / gg)
        dpdr += eta * rec if rec > 0 else rec
    dy[3] = c * dpdr
    dq = 0.0
    if s >= s_block:
        for k in range(R.shape[0]):
            sc, b = R[k, 0], R[k, 1]
            if abs(s - sc) <= 0.5 * b and R[k, 2] > 0:
                dq += R[k, 2] * _q1(p_b - p, gap, R[k, 3], R[k, 4], R[k, 5], R[k, 6], Kv, n) / b
    dy[6] = dq
    dy[5] = (f * p_b + (1 - f) * p) * 2 * math.pi * r * c
    if phase == 0:
        dy[0] = 1.0
        dy[7] = ((1 - f) * (p_b - p) + w_p + w_f) * 2 * math.pi * r
        return
    wtot = w_f + (w_p if (soft > 0.5 and s < r_p) else 0.0)
    load = (1 - f) * (p_b - p) + wtot * c
    g = max(0.0, (s - r) / s)
    T_h = T0 * max(0.0, 1 - g / g_sw)
    dy[0], dy[1] = c, sn
    dy[2] = (load - T_h * sn / r) / (N / r)
    dy[4] = T_h * c


DP_A = np.array([[0, 0, 0, 0, 0, 0],
                 [1 / 5, 0, 0, 0, 0, 0],
                 [3 / 40, 9 / 40, 0, 0, 0, 0],
                 [44 / 45, -56 / 15, 32 / 9, 0, 0, 0],
                 [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729, 0, 0],
                 [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656, 0]], dtype=np.float64)
DP_C = np.array([0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1.0])
DP_B = np.array([35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84, 0], dtype=np.float64)
DP_E = np.array([71 / 57600, 0, -71 / 16695, 71 / 1920, -17253 / 339200, 22 / 525, -1 / 40], dtype=np.float64)


@njit(cache=True)
def _integrate(s0, y0, s1, phase, prm, R, rec, nrec0):
    """DOPRI5 from s0 to s1 in one phase.  phase 1 stops at a floor touch (status 1), the bulge cut
    (status 2, state interpolated to the cut) or strong suction (status 3).  Returns
    (status, s, y, h_min, r_hmin, s_hmin, nrec)."""
    p_b, z_cut, phi_cut, max_step, rtol = prm[0], prm[6], prm[7], prm[22], prm[23]
    t_p, r_p, soft = prm[11], prm[10], prm[12]
    a, cc, b5, er = DP_A, DP_C, DP_B, DP_E
    atol = np.array([1e-9, 1e-9, 1e-8, 1e-5 * max(p_b, 1.0), 1e-7, 1e-6, 1e-10, 1e-6])
    K = np.zeros((7, 8))
    y = y0.copy()
    s = s0
    h = min(2e-4, max_step)
    dy = np.zeros(8)
    yt = np.zeros(8)
    hmin, rhmin, shmin = 1e9, 0.0, 0.0
    nrec = nrec0
    nmax = rec.shape[0]
    status = 0
    it = 0
    while s < s1 - 1e-12 and it < 200000:
        it += 1
        h = min(h, s1 - s, max_step)
        _rhs(s, y, phase, prm, R, dy)
        K[0, :] = dy
        for st in range(1, 6):
            for i in range(8):
                acc = 0.0
                for j in range(st):
                    acc += a[st, j] * K[j, i]
                yt[i] = y[i] + h * acc
            _rhs(s + cc[st] * h, yt, phase, prm, R, dy)
            K[st, :] = dy
        ynew = np.zeros(8)
        for i in range(8):
            acc = 0.0
            for j in range(6):
                acc += b5[j] * K[j, i]
            ynew[i] = y[i] + h * acc
        _rhs(s + h, ynew, phase, prm, R, dy)
        K[6, :] = dy
        err = 0.0
        for i in range(8):
            e_ = 0.0
            for j in range(7):
                e_ += er[j] * K[j, i]
            sc = atol[i] + rtol * max(abs(y[i]), abs(ynew[i]))
            err = max(err, abs(h * e_) / sc)
        if not np.isfinite(err):
            h *= 0.2
            if h < 1e-12:
                return -1, s, y, hmin, rhmin, shmin, nrec
            continue
        if err > 1.0:
            h *= max(0.2, 0.9 * err ** -0.2)
            if h < 1e-12:
                return -1, s, y, hmin, rhmin, shmin, nrec
            continue
        snew = s + h
        if phase == 1:
            gap = ynew[1] - (t_p if (soft > 0.5 and snew < r_p) else 0.0)
            if gap < 2e-6 and ynew[2] < 0:
                return 1, snew, ynew, hmin, rhmin, shmin, nrec
            th = -1.0
            if ynew[1] >= z_cut and ynew[2] > 0 and y[1] < z_cut:
                th = (z_cut - y[1]) / (ynew[1] - y[1])
            if ynew[2] >= phi_cut:
                t2 = (phi_cut - y[2]) / (ynew[2] - y[2]) if ynew[2] != y[2] else 1.0
                th = t2 if th < 0 else min(th, t2)
            if ynew[3] < -5 * p_b:
                return 3, snew, ynew, hmin, rhmin, shmin, nrec
            if th >= 0:
                yc = y + th * (ynew - y)
                if nrec < nmax:
                    rec[nrec, 0] = s + th * h
                    rec[nrec, 1:] = yc[:7]
                    nrec += 1
                return 2, s + th * h, yc, hmin, rhmin, shmin, nrec
            if gap < hmin:
                hmin, rhmin, shmin = gap, ynew[0], snew
        elif phase == 0:
            gap = prm[13] + (prm[15] if snew < prm[14] else 0.0)
            if gap < hmin:
                hmin, rhmin, shmin = gap, ynew[0], snew
        y = ynew
        s = snew
        if nrec < nmax:
            rec[nrec, 0] = s
            rec[nrec, 1:] = y[:7]
            nrec += 1
        h *= min(5.0, 0.9 * max(err, 1e-10) ** -0.2)
    return status, s, y, hmin, rhmin, shmin, nrec


# ----------------------------------------------------------------------------------------------
def _pad_contact(P, p_b, p0, r_c):
    """Floor pressure and load of a disc 0..r_c on the floor (pad on the floor, maybe more sheet).
    Holes in contact pass nothing; their own area sees p_b.  A fed pocket (recess with holes in it)
    sits at p_b with the land falling linearly to p0."""
    pad = P["pad"]
    R = P["R"]
    s = np.linspace(1e-5, r_c, 400)
    f = np.array([_open_frac(v, R) for v in s])
    p_solid = np.full_like(s, p0)
    fed = pad["kind"] == "rigid" and pad["e"] > 0 and pad["r_r"] > 0 and \
        any(R[k, 2] > 0 and R[k, 0] < pad["r_r"] for k in range(R.shape[0]))
    if fed:
        rr, rp = pad["r_r"], pad["r_p"]
        p_solid = np.where(s < rr, p_b, np.where(s < rp, p_b + (p0 - p_b) * (s - rr) / max(rp - rr, 1e-6), p0))
    if P.get("vent_contact"):
        # covered holes pressurise the dead-end interface inside them (steady state of any leak path
        # through the floor roughness); the pressure then falls linearly across the contact annulus
        # between the outermost covered hole and the lift-off line r_c.
        cov = [min(R[k, 0] + 0.5 * R[k, 1], r_c) for k in range(R.shape[0])
               if R[k, 2] > 0 and R[k, 0] - 0.5 * R[k, 1] < r_c]
        if cov:
            s_h = max(cov)
            ramp = np.where(s < s_h, p_b, p_b + (p0 - p_b) * (s - s_h) / max(r_c - s_h, 1e-6))
            p_solid = np.maximum(p_solid, ramp)
    w = P["w_f"] + np.where(s < pad["r_p"], P["w_p"], 0.0)
    ring = 2 * math.pi * s
    Iw = np.trapz((f * p_b + (1 - f) * p_solid) * ring, s)
    load = np.trapz(((1 - f) * (p_b - p_solid) + w) * ring, s)
    return Iw, load


def _prm(P, p_b, T0):
    pad = P["pad"]
    prm = np.zeros(24)
    prm[0], prm[1], prm[2], prm[3] = p_b, T0, P["w_f"], P["w_p"]
    prm[4] = T0 * (1 - P["nu_film"] ** 2) / P["Et"]
    prm[5], prm[6], prm[7], prm[8], prm[9] = P["L"], P["z_cut"], P["phi_cut"], P["eta"], 1.0 if P["accel"] else 0.0
    prm[10], prm[11] = pad["r_p"] if pad["kind"] != "none" else 0.0, pad["t_p"] if pad["kind"] != "none" else 0.0
    prm[12] = 1.0 if pad["kind"] == "soft" else 0.0
    prm[13], prm[14], prm[15] = 0.0, pad["r_r"], pad["e"]
    prm[16] = 0.0
    prm[17], prm[18], prm[19], prm[20] = RHO, MU, FIT["K_v"], FIT["n"]
    prm[22], prm[23] = P["max_step"], P["rtol"]
    return prm


def shoot(x, P, Q, want=False):
    """x = [ln delta0, ln T0, xi] at fan flow Q (m^3/s)."""
    p_b = ax.fan_pb(Q, P["V"], P["variant"])
    delta0, T0, xi = math.exp(x[0]), math.exp(x[1]), x[2]
    p0 = p_b - delta0
    prm = _prm(P, p_b, T0)
    pad = P["pad"]
    R = P["R"]
    rec = np.zeros((6000 if want else 1, 8))
    nrec = 0
    info = dict(Q=Q, p_b=p_b, p0=p0, delta0=delta0, T0=T0, xi=xi, F_c=0.0, h0=None, r_c=0.0)
    y = np.zeros(8)
    hmin0, rh0 = 1e9, 0.0
    if pad["kind"] == "rigid":
        r_p, t_p = pad["r_p"], pad["t_p"]
        if xi >= 0:
            h0 = xi * 1e-3
            prm[13] = h0
            y[0], y[3] = 1e-4, p0
            st, s, y, hmin0, rh0, _, nrec = _integrate(1e-4, y, r_p, 0, prm, R, rec, nrec)
            if st < 0:
                return None, dict(fail="pad ivp")
            F_pad = y[7] + (P["w_p"] + P["w_f"] + (1 - _open_frac(1e-4, R)) * (p_b - p0)) * math.pi * 1e-8
            sphi = F_pad / (2 * math.pi * r_p * T0)
            info["h0"] = h0
            z0 = h0 + t_p
            s_start = r_p
        elif xi >= -1:
            Iw, load = _pad_contact(P, p_b, p0, r_p)
            sfree = load / (2 * math.pi * r_p * T0)
            s_low = -0.5 if P["thick"] else 0.0
            sphi = sfree + xi * (sfree - s_low)
            info["F_c"] = load - 2 * math.pi * r_p * T0 * sphi
            info["h0"], info["r_c"] = 0.0, r_p
            y[5] = Iw
            z0, s_start = t_p, r_p
            prm[16] = r_p
        else:
            r_c = min(r_p + (-xi - 1) * 0.010, P["L"] - 0.03)
            Iw, load = _pad_contact(P, p_b, p0, r_c)
            info["F_c"] = load
            info["h0"], info["r_c"] = 0.0, r_c
            y[5] = Iw
            z0, s_start, sphi = 0.0, r_c, 0.0
            prm[16] = r_c
        if abs(sphi) >= 1:
            return None, dict(fail="pad slope > 90 deg")
        phi0 = math.asin(sphi)
    else:
        if xi >= 0:
            s_start = 1e-3
            f0 = _open_frac(s_start, R)
            wtot = P["w_f"] + (P["w_p"] if pad["kind"] == "soft" else 0.0)
            ld = (1 - f0) * (p_b - p0) + wtot
            sphi = ld * s_start / (2 * T0)
            z0 = xi * 1e-3 + (pad["t_p"] if pad["kind"] == "soft" else 0.0)
            y[5] = (f0 * p_b + (1 - f0) * p0) * math.pi * s_start ** 2
            info["h0"] = xi * 1e-3
            hmin0 = xi * 1e-3
            phi0 = math.asin(min(sphi, 0.99))
        else:
            r_c = min(1e-3 + (-xi) * 0.010, P["L"] - 0.03)
            Iw, load = _pad_contact(P, p_b, p0, r_c)
            info["F_c"] = load
            info["h0"], info["r_c"] = 0.0, r_c
            y[5] = Iw
            s_start, phi0 = r_c, 0.0
            z0 = pad["t_p"] if (pad["kind"] == "soft" and r_c < pad["r_p"]) else 0.0
            prm[16] = r_c
    p_start = y[3] if (pad["kind"] == "rigid" and xi >= 0) else p0
    y[0], y[1], y[2], y[3], y[4], y[6], y[7] = s_start, z0, phi0, p_start, s_start * T0, y[6], 0.0
    info["phi0"] = phi0
    st, s, y, hmin1, rh1, sh1, nrec = _integrate(s_start, y, P["L"], 1, prm, R, rec, nrec)
    if st == 1:
        info.update(fail="touch", s_end=s)
        return None, info
    if st < 0:
        info.update(fail="ivp", s_end=s)
        return None, info
    p_exit, Qf, Iw, r_cut, s_cut, z_cut_ = y[3], y[6], y[5], y[0], s, y[1]
    if st == 3:
        info["pneg"] = True
    if st == 0:
        info["no_cut"] = True
    else:
        st2, s, y, _, _, _, nrec = _integrate(s, y, P["L"], 2, prm, R, rec, nrec)
        if st2 < 0:
            info.update(fail="bulge ivp", s_end=s)
            return None, info
    # venting: rings past the cut and bypass holes
    Qv = 0.0
    for k in range(R.shape[0]):
        sc, b, Nk, A = R[k, 0], R[k, 1], R[k, 2], R[k, 7]
        if Nk <= 0:
            continue
        frac = min(1.0, max(0.0, (sc + 0.5 * b - s_cut) / b))
        Qv += frac * Nk * CD_VENT * A * math.sqrt(2 * max(p_b, 0) / RHO)
    byp = P["bypass"]
    if byp["N"] > 0:
        Qv += byp["N"] * CD_VENT * math.pi * byp["d"] ** 2 / 4 * math.sqrt(2 * max(p_b, 0) / RHO)
    hmin, rh = (hmin0, rh0) if hmin0 < hmin1 else (hmin1, rh1)
    info.update(p_exit=p_exit, Qf=Qf, Qv=Qv, Iw=Iw, r_cut=r_cut, s_cut=s_cut, r_L=y[0], H=y[1], phi_L=y[2],
                h_min=hmin, r_hmin=rh, s_end=s, T_L=y[4] / y[0])
    if want:
        info["rec"] = rec[:nrec].copy()
    return y, info


def resid3(x, P, Q):
    y, info = shoot(x, P, Q)
    if y is None:
        pen = np.ones(3) * 10
        if info.get("s_end"):
            pen *= 1 + (P["L"] - info["s_end"]) / P["L"]
        return pen
    p_b = max(info["p_b"], 1.0)
    return np.array([(info["r_L"] - P["R_a"]) / P["R_a"] * 10, info["p_exit"] / p_b,
                     (info["Iw"] + info["F_c"] - P["W"]) / P["W"]])


def flow_resid(x, P, Q):
    y, info = shoot(x, P, Q)
    if y is None:
        return float("nan")
    return (Q - info["Qf"] - info["Qv"]) / Q


# ----------------------------------------------------------------------------------------------
TOL_LOOSE = 1e-4
TOL = 1e-10   # cost = 0.5*|r|^2: residuals ~1e-5 relative


def _bounds(P, p_b):
    pad = P["pad"]
    rcmax = P["L"] - 0.03
    if pad["kind"] == "rigid":
        # thick pads too may press the sheet onto the floor past their rim; the drape off the rim
        # (~sqrt(2 t T / dp), 15-40 mm for 2-10 mm pads) is ignored, so the contact load is a slight overestimate
        xlo = -1 - (rcmax - pad["r_p"]) / 0.010
    else:
        xlo = -(rcmax - 1e-3) / 0.010
    lb = np.array([math.log(1e-3), math.log(0.5), xlo])
    ub = np.array([math.log(2.0 * max(p_b, 5.0)), math.log(3000.0), 25.0])
    return lb, ub


def _seeds(P, p_b):
    out = []
    for fr in (0.5, 0.98, 0.1, 0.02):
        for T, xi in ((40.0, -0.5), (60.0, -4.0), (30.0, 0.5), (80.0, -8.0), (20.0, 2.0)):
            out.append(np.array([math.log(max(fr * p_b, 2e-3)), math.log(T), xi]))
    for fr in (0.2, 0.05, 0.4):              # floating seeds (thin film, centre near p_b)
        for T in (30.0, 60.0, 15.0):
            for xi in (0.15, 0.4):
                out.append(np.array([math.log(max(fr * p_b, 2e-3)), math.log(T), xi]))
    return out


def skirt_at_Q(P, Q, z0=None, max_seeds=None):
    p_b = ax.fan_pb(Q, P["V"], P["variant"])
    lb, ub = _bounds(P, p_b)
    seeds = ([] if z0 is None else [z0]) + _seeds(P, p_b)
    if max_seeds:
        seeds = seeds[:max_seeds]
    best = None
    for zz in seeds:
        try:
            r = least_squares(resid3, np.clip(zz, lb + 1e-6, ub - 1e-6), args=(P, Q), bounds=(lb, ub),
                              method="trf", x_scale=[0.3, 0.3, 0.3], max_nfev=150,
                              xtol=1e-13, ftol=1e-13, gtol=1e-13)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
        if r.cost < TOL:
            break
    if best is None:
        return False, None, 1e9
    # a rigid pad floating on its land film is stiff (dp/dr ~ 1/h^3) and the shot carries ~1e-3 noise from
    # the cut interpolation, so least squares stalls near cost 1e-5; accept those (|r| < ~1.4e-2) as 'loose'
    loose = P["pad"]["kind"] == "rigid" and best.x[2] >= 0 and best.cost < TOL_LOOSE
    return best.cost < TOL or loose, best.x, best.cost


def scan(P, n=14, qlo=0.02e-3):
    out, z, fails = [], None, 0
    for Q in np.geomspace(qlo, 0.85 * P["Qmax"], n):
        ok, z1, c = skirt_at_Q(P, Q, z, max_seeds=(None if z is None else 8))
        if not ok and z is not None:
            ok, z1, c = skirt_at_Q(P, Q, z)
        fr = flow_resid(z1, P, Q) if (ok and z1 is not None) else float("nan")
        out.append((Q, z1, ok, c, fr))
        if ok:
            z, fails = z1, 0
        else:
            fails += 1
            if fails >= 3 and any(o[2] for o in out):
                break
    return out


def finish(x, P, Q, cost):
    y, info = shoot(x, P, Q, want=True)
    info["x"] = [float(v) for v in x]
    info["cost"] = float(cost)
    info["resid"] = resid3(x, P, Q).tolist() + [flow_resid(x, P, Q)]
    post(info, P)
    return info


def post(info, P):
    rec = info.pop("rec")
    s, r, z, p = rec[:, 0], rec[:, 1], rec[:, 2], rec[:, 4]
    pad = P["pad"]
    gap = z - np.where((pad["kind"] == "soft") & (s < pad["r_p"]), pad["t_p"], 0.0)
    if pad["kind"] == "rigid" and info.get("h0", 0) and info["h0"] > 0:
        gap = np.where(s < pad["r_p"], info["h0"] + np.where(s < pad["r_r"], pad["e"], 0.0), gap)
    info["current_A"] = ax.fan_current(info["Q"], P["V"], P["variant"])
    Fc = max(info["F_c"], 0.0)
    info["F_c"] = Fc
    for mu in (0.05, 0.2, 0.3):
        info[f"drag_{mu}"] = mu * Fc
    info["floats"] = bool(Fc <= 1e-9 and info["h_min"] > 0.2e-3)
    info["airborne"] = bool(Fc <= 1e-9 and info["h_min"] > 0)
    # footprint: where the floor pressure first falls below half p_b (from the centre out)
    j = np.where(p < 0.5 * info["p_b"])[0]
    info["r_half"] = float(r[j[0]]) if len(j) else float(info["r_cut"])
    info["r_eq"] = math.sqrt(P["W"] / (math.pi * info["p_b"]))
    low = np.where(z < 0.002)[0]
    k = int(low.max()) if len(low) else 0
    info["r_f"] = float(r[k])
    info["excess"] = float(s[k] - r[k])
    Pp = dict(slack=P["slack"], R_a=P["R_a"])
    try:
        info["plan"] = ax.plan_size(Pp, info["H"], info["excess"], info["p_b"])
    except Exception:
        info["plan"] = {}
    # thinned profile
    idx = np.unique(np.linspace(0, len(s) - 1, min(len(s), 160)).astype(int))
    info["profile"] = [(float(s[i] * 1e3), float(r[i] * 1e3), float(gap[i] * 1e3), float(p[i])) for i in idx]


def summarize(info, P):
    keys = ["Q", "p_b", "p0", "delta0", "T0", "F_c", "h0", "h_min", "r_hmin", "r_c", "r_cut", "H", "r_half",
            "r_eq", "r_f", "excess", "current_A", "drag_0.05", "drag_0.2", "drag_0.3", "floats", "airborne",
            "Qf", "Qv", "pneg", "xi", "phi0"]
    d = {k: info.get(k) for k in keys if k in info}
    d["Q_Ls"] = info["Q"] * 1e3
    d["Qv_Ls"] = info.get("Qv", 0) * 1e3
    for k in ("h0", "h_min", "r_hmin", "r_c", "r_cut", "H", "r_half", "r_eq", "r_f", "excess"):
        if d.get(k) is not None:
            d[k + "_mm"] = d.pop(k) * 1e3
    pl = info.get("plan", {})
    d["plan_mm"] = (pl.get("width_mm"), pl.get("length_mm"))
    d["rule3a_ok"] = pl.get("rule3a_ok")
    d["max_resid"] = max(abs(v) for v in info["resid"])
    d["profile"] = info.get("profile")
    return d


def solve(D, n_scan=14, keep_all=False):
    P = derived(D)
    t0 = time.time()
    sc = scan(P, n=n_scan)
    pts = [(Q, z, fr) for Q, z, ok, c, fr in sc if ok and np.isfinite(fr)]
    sols = []
    for (Qa, za, fa), (Qb, zb, fb) in zip(pts[:-1], pts[1:]):
        if fa * fb < 0:
            cache = {"z": za}

            def g(lq):
                ok, z, c = skirt_at_Q(P, math.exp(lq), cache["z"], max_seeds=6)
                if z is not None and ok:
                    cache["z"] = z
                fr = flow_resid(cache["z"], P, math.exp(lq))
                return fr if np.isfinite(fr) else 1.0
            try:
                lq = brentq(g, math.log(Qa), math.log(Qb), xtol=1e-4)
            except Exception:
                continue
            ok, z, c = skirt_at_Q(P, math.exp(lq), cache["z"], max_seeds=6)
            if not ok:
                ok, z, c = skirt_at_Q(P, math.exp(lq), cache["z"])
            if not ok and c < 1e-8:
                ok = True                       # relaxed: residual ~1e-4 relative
            if ok:
                sols.append(finish(z, P, math.exp(lq), c))
            if not keep_all and sols:
                break
    out = dict(design=jsonable(D), W_tot_g=P["W_tot_g"], pad_g=P["pad_g"],
               branch=[dict(Q_Ls=Q * 1e3, ok=bool(ok), flow_resid=fr) for Q, z, ok, c, fr in sc])
    if sols:
        best = sols[0]
        out["best"] = summarize(best, P)
        out["status"] = "float" if best["floats"] else ("airborne_low" if best["airborne"] else "contact")
        if keep_all:
            out["roots"] = [summarize(s, P) for s in sols]
    elif pts and all(fr > 0 for _, _, fr in pts):
        # fan delivers more than the skirt can leak at every Q: sealed (Q -> 0)
        Q, z, fr = pts[0]
        ok, z, c = skirt_at_Q(P, Q, z)
        b = finish(z, P, Q, c)
        out["best"] = summarize(b, P)
        out["status"] = "sealed"
    else:
        out["status"] = "none"
    out["runtime_s"] = time.time() - t0
    return out


def jsonable(o):
    if isinstance(o, dict):
        return {k: jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, float) and not math.isfinite(o):
        return None
    return o


def line(o, tag=""):
    b = o.get("best")
    if not b:
        return f"{tag:44s} {o['status']} ({o['runtime_s']:.0f}s)"
    return (f"{tag:44s} {o['status']:8s} Q={b['Q_Ls']:5.2f} pb={b['p_b']:4.0f} p0={b['p0']:5.0f} "
            f"Fc={b['F_c']:6.2f}N gap={b['h_min_mm']:6.3f}@{b['r_hmin_mm']:4.0f} h0={b.get('h0_mm') or 0:5.2f} "
            f"rc={b.get('r_c_mm') or 0:5.1f} I={b['current_A']:.2f} plan={b['plan_mm'][0] or 0:.0f}x{b['plan_mm'][1] or 0:.0f} "
            f"W={o['W_tot_g']:.0f} res={b['max_resid']:.0e} ({o['runtime_s']:.0f}s)")


def _job(args):
    tag, D = args
    try:
        o = solve(D)
    except Exception as e:  # keep the sweep alive
        o = dict(status="error", error=repr(e), runtime_s=0.0, design=jsonable(D))
    o["tag"] = tag
    print(line(o, tag), flush=True)
    return o


def run(items, name, jobs=JOBS):
    from multiprocessing import Pool
    t0 = time.time()
    if jobs > 1:
        with Pool(jobs) as pool:
            outs = pool.map(_job, items, chunksize=1)
    else:
        outs = [_job(i) for i in items]
    with open(os.path.join(RES, name + ".json"), "w") as f:
        json.dump(jsonable(outs), f, indent=1)
    print(f"{name}: {len(outs)} cases in {time.time()-t0:.0f}s", flush=True)
    return outs


def D_(**kw):
    D = default_design()
    pad = dict(D["pad"])
    pad.update(kw.pop("pad", {}))
    D.update(kw)
    D["pad"] = pad
    return D


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    if cmd == "one":
        D = D_(**json.loads(sys.argv[2]))
        o = solve(D, keep_all=True)
        print(line(o, "one"))
        print(json.dumps(jsonable({k: v for k, v in o.items() if k != "design"}), indent=1)[:4000])
    else:
        import families
        families.main(cmd)
