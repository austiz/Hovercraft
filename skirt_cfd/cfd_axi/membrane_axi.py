#!/usr/bin/env python3
"""
membrane_axi.py -- discrete axisymmetric membrane (tension-field, contact, rigid
wear pad, optional tie ring) coupled to a 1-D reduced flow model of the skirt.
It is the structural half of the CFD/FSI loop in fsi_driver.py: the CFD
supplies pressure corrections (dp_above(s), dp_below(s), dp_deck(r)) and three
scalars (K_in, c_loss), this solver returns the membrane shape in equilibrium
with them.  Written for skirt_cfd/cfd_axi (2026-12-05), independent of
skirt_cfd/research/first_principles_model.py (used only for cross-checks).

    python skirt_cfd/cfd_axi/membrane_axi.py --case B1ring --V 11.0 [--json out.json] [--plot out.png]
    python skirt_cfd/cfd_axi/membrane_axi.py --help

Runs in Windows python or the WSL env (numpy, scipy). ~5-40 s per state.

Frame: r from the axis, z up, floor at z = 0, SI units inside.

STRUCTURE (per radian of circumference)
  Nodes at material radius s (flat-sheet radius), positions (r, z).
  Elements: meridional strain e_m = l/L0 - 1, hoop strain e_h = r/s - 1,
  LDPE 76 um, E = 180 MPa, nu = 0.45 (from first_principles.md, Dow 310E).
  Tension field (wrinkling): T_h = softplus(C (e_h + nu e_m)), T_m = Et e_m + nu T_h
  (biaxial when T_h > 0, uniaxial when wrinkled).  Node forces: tension,
  hoop resultant T_h * l (radially inward), net pressure (bag minus gap) on
  the current area, film weight, frictionless penalty contact with the floor.
  Wear pad: rigid flat disc r < r_p, thickness t_pad, UNDER the sheet (floor
  side), one unknown z_pad (its underside height).  Deck: rigid, horizontal,
  unknown height H of the lip bottom; the sheet ends at (R_a, H).
  Tie ring (donut): cord length L_cord from the rib bottoms (z = H) to the sheet
  at radius r_tie (on the pad here), one-sided (tension only).

REDUCED FLOW (to be corrected by CFD)
  bag: p_above = p_b(Q) + dp_above(s); deck underside p_b + dp_deck(r)
  fan: Delta BFB1212GH-A fit p = 1020 s^2 (1 - 0.757 x - 0.251 x^3.74),
       x = Q/(28.5e-3 s), s = V/12, minus port/guard loss 9 Pa (Q/13 L/s)^2
  slot (ring of the hole area at r_h, width w = A/(2 pi r_h)):
       inner gap/cavity  p_in = p_b - K_in rho/2 (Q/A)^2     (dead end, uniform)
  outward from the slot's outer edge, along r:
       entrance  -c rho/2 U0^2,  U0 = Q/(2 pi r h) at the slot edge
       Reynolds  -c 6 mu Q /(pi r h^3) dr
       inertia   -c 1.2 rho/2 d(U^2) where U rises (no recovery where it falls; eta=0)
  until h > z_cut (15 mm) past the tightest gap: p = 0 there and beyond.  Q from p(cut) = 0.
  Gap used by the flow (and the CFD mesh): h_eff = (z + sqrt(z^2 + 4 h_m^2))/2.
"""
import argparse
import json
import math
import sys

import numpy as np

RHO = 1.20
MU = 1.81e-5
G = 9.81


# --------------------------------------------------------------------------- params
def case_params(case="B1ring", V=11.0, W_g=None):
    A_deck = 103459e-6                       # m^2, deck_edge_2d() area (geometry_spec)
    P = dict(
        case=case, V=V,
        W=(W_g or 2641.0) * 1e-3 * G,        # N, whole craft incl. sheet + pad
        R_a=math.sqrt(A_deck / math.pi),     # 181.5 mm equal-area circle
        excess=0.065,                        # m free sheet below the lip (first_principles.md; spec: 60.4 mid-side)
        lip=0.010,                           # m, lip bottom to skin underside (bag ceiling)
        r_p=0.070, t_pad=0.48e-3, m_pad=9.0e-3,
        t_film=76e-6, rho_film=920.0, E=180e6, nu=0.45,
        r_h=0.100, A_slot=2 * math.pi * 0.012 ** 2,   # 2 x d24 = 905 mm^2
        r_tie=None, L_cord=None,
        r_in=math.sqrt(61e-3 * 29e-3 / math.pi),      # blower port as an equal-area disc, 23.7 mm
        h_m=0.03e-3,                         # m, smallest gap kept open in flow/CFD (contact = h -> h_m)
        h_c=0.04e-3,                         # m, penalty contact starts here
        K_contact=2e5,                       # Pa per h_c of penetration
        z_cut=0.015,
        K_in=1.0, K_c=1.0, c_loss=1.0, eta=0.0,
        k_port=9.0 / 0.013 ** 2,
        fan_scale_p=1.0, fan_scale_q=1.0,    # 5000 rpm variant: 1.29, 1.14
    )
    if case.startswith("B3"):
        P.update(r_h=0.080, A_slot=6 * math.pi * 0.008 ** 2, r_tie=0.0495, L_cord=0.025)
    if case.startswith("B2"):
        P.update(A_slot=6 * math.pi * 0.008 ** 2)
    return P


def fan_pb(Q, P):
    s = P["V"] / 12.0
    x = np.maximum(Q, 0.0) / (28.5e-3 * s * P["fan_scale_q"])
    return (1020.0 * s * s * P["fan_scale_p"] * (1 - 0.757 * x - 0.251 * x ** 3.74) - P["k_port"] * Q * Q
            + P.get("dp_port", 0.0))          # dp_port: CFD bag-minus-inlet static offset (0 in the reduced model)


def fan_dpdQ(Q, P):
    s = P["V"] / 12.0
    q0 = 28.5e-3 * s * P["fan_scale_q"]
    x = max(Q, 1e-12) / q0
    return 1020.0 * s * s * P["fan_scale_p"] * (-0.757 - 0.251 * 3.74 * x ** 2.74) / q0 - 2 * P["k_port"] * Q


def softplus(x, w):
    return w * np.logaddexp(0.0, x / w)


def h_eff(z, h_m):
    return 0.5 * (z + np.sqrt(z * z + 4 * h_m * h_m))


# --------------------------------------------------------------------------- model
class Skirt:
    def __init__(self, P, ds_fine=0.4e-3, ds_coarse=2.0e-3, fine=None):
        self.P = P
        R_a, L = P["R_a"], P["R_a"] + P["excess"]
        self.L = L
        r_p, r_h = P["r_p"], P["r_h"]
        w = P["A_slot"] / (2 * math.pi * r_h)
        self.s1, self.s2 = r_h - w / 2, r_h + w / 2
        if fine is None:
            fine = (r_h - 0.012, r_h + 0.045) if P["r_tie"] is None else (r_h + 0.005, 0.175)
        self.fine = fine
        # pad nodes (rigid, r = s)
        s_pad = list(np.linspace(0.0, r_p, 15))
        brk = sorted(set([r_p, self.s1, self.s2, fine[0], fine[1], L]))
        s = [r_p]
        cur = r_p
        while cur < L - 1e-9:
            ds = ds_fine if fine[0] - 1e-9 <= cur < fine[1] - 1e-9 else ds_coarse
            nxt = min([b for b in brk if b > cur + 1e-9] + [cur + ds])
            if nxt - cur < 0.3 * ds and nxt not in brk:
                nxt = cur + ds
            # slot interval in a few elements
            if self.s1 - 1e-9 <= cur < self.s2 - 1e-9:
                nxt = min(self.s2, cur + (self.s2 - self.s1) / 4)
            s.append(nxt)
            cur = nxt
        self.s = np.array(s_pad[:-1] + s)
        self.ip = len(s_pad) - 1            # index of the pad rim node
        self.N = len(self.s) - 1            # last node = attachment
        self.i1 = int(np.argmin(abs(self.s - self.s1)))
        self.i2 = int(np.argmin(abs(self.s - self.s2)))
        self.L0 = np.diff(self.s)
        self.smid = 0.5 * (self.s[1:] + self.s[:-1])
        self.slot_el = (self.smid > self.s1) & (self.smid < self.s2)
        self.nfree = self.N - self.ip - 1
        self.Et = P["E"] * P["t_film"]
        self.C = self.Et / (1 - P["nu"] ** 2)
        self.w_f = P["t_film"] * P["rho_film"] * G
        self.w_p = P["m_pad"] * G / (math.pi * r_p ** 2)
        m_film = P["t_film"] * P["rho_film"] * math.pi * L ** 2
        self.W_deck = P["W"] - (m_film + P["m_pad"]) * G
        self.corr = dict(s_a=None, dp_a=None, s_b=None, dp_b=None, r_d=None, dp_d=None)

    # ---- unknowns
    def unpack(self, x):
        n = self.nfree
        r = np.empty(self.N + 1)
        z = np.empty(self.N + 1)
        z_pad, H = x[2 * n], x[2 * n + 1]
        r[: self.ip + 1] = self.s[: self.ip + 1]
        z[: self.ip + 1] = z_pad + self.P["t_pad"]
        r[self.ip + 1: self.N] = x[0:n]
        z[self.ip + 1: self.N] = x[n:2 * n]
        r[self.N] = self.P["R_a"]
        z[self.N] = H
        return r, z, z_pad, H

    def pack(self, r, z, z_pad, H):
        return np.r_[r[self.ip + 1: self.N], z[self.ip + 1: self.N], z_pad, H]

    def gaps(self, r, z, z_pad):
        h = z.copy()
        h[: self.ip + 1] = z_pad        # under the pad (the rim node: pad underside)
        return h

    # ---- flow
    def seg_terms(self, r, z, z_pad, ic=None):
        P = self.P
        h = h_eff(self.gaps(r, z, z_pad), P["h_m"])
        i2 = self.i2
        if ic is None:
            # path from the slot's outer edge to the cut
            # (past the tightest gap, so a donut's open inner cavity is not taken for the exit)
            i_lo = i2 + int(np.argmin(h[i2:self.N]))
            cut = np.nonzero((h > P["z_cut"]) & (np.arange(len(h)) > i_lo))[0]
            ic = int(cut[0]) if len(cut) else self.N
        idx = np.arange(i2, ic + 1)
        rr, hh = r[idx], h[idx]
        dr = np.diff(rr)
        rm = 0.5 * (rr[1:] + rr[:-1])
        ha, hb = hh[:-1], hh[1:]
        # exact int dr / h^3 for h linear in r
        Ivis = dr * (ha + hb) / (2 * ha ** 2 * hb ** 2)
        Bseg = P["c_loss"] * 6 * MU / (math.pi * rm) * Ivis * P.get("fR", 1.0)        # x Q
        U2 = (1 / (2 * math.pi * rr * hh)) ** 2                                       # x Q^2
        dU2 = np.diff(U2)
        Aseg = P["c_loss"] * 1.2 * RHO / 2 * np.where(dU2 > 0, dU2, P["eta"] * dU2)   # x Q^2
        A_ent = P["c_loss"] * P["K_c"] * RHO / 2 * U2[0]
        return h, ic, Aseg, Bseg, A_ent

    def flow(self, r, z, z_pad, Q_fixed=None, pb_fixed=None):
        """Reduced flow on the current shape. Returns dict with Q, p_b, p_below(nodes), p_above(nodes)."""
        P = self.P
        i2 = self.i2
        h, ic, Aseg, Bseg, A_ent = self.seg_terms(r, z, z_pad)
        A_in = P["K_in"] * RHO / 2 / P["A_slot"] ** 2
        A_tot = A_in + A_ent + Aseg.sum()
        B_tot = Bseg.sum()

        def resid(Q):
            return fan_pb(Q, P) - A_tot * Q * Q - B_tot * Q

        if Q_fixed is not None:
            Q = Q_fixed
        elif pb_fixed is not None:
            # given bag pressure: A Q^2 + B Q = p_b
            Q = (-B_tot + math.sqrt(B_tot ** 2 + 4 * A_tot * pb_fixed)) / (2 * A_tot)
        else:
            # Newton on a monotone function, bracketed
            lo, hi = 0.0, 28.5e-3 * P["V"] / 12 * P["fan_scale_q"] * 1.2
            while resid(hi) > 0:
                hi *= 1.5
            Q = 0.5 * (lo + hi)
            for _ in range(100):
                f = resid(Q)
                if f > 0:
                    lo = Q
                else:
                    hi = Q
                d = fan_dpdQ(Q, P) - 2 * A_tot * Q - B_tot
                Qn = Q - f / d if d < 0 else 0.5 * (lo + hi)
                if not (lo < Qn < hi):
                    Qn = 0.5 * (lo + hi)
                if abs(Qn - Q) < 1e-15:
                    Q = Qn
                    break
                Q = Qn
        p_b = pb_fixed if pb_fixed is not None else float(fan_pb(Q, P))
        pb = np.zeros(len(h))
        p_in = p_b - A_in * Q * Q
        pb[: i2 + 1] = p_in
        drop = A_ent * Q * Q + np.cumsum(Aseg * Q * Q + Bseg * Q)
        pb[i2 + 1: ic + 1] = p_in - drop
        pb[ic + 1:] = 0.0
        c = self.corr
        dpb_n = None
        U2e = A_ent / (P["c_loss"] * P["K_c"] * RHO / 2)       # (1/(2 pi r h))^2 at the slot's outer edge
        if c["s_b"] is not None:
            dpb = np.interp(self.s, c["s_b"], c["dp_b"])
            if c.get("dyn_b"):
                # outside the slot the CFD correction is stored per unit U_e^2 (U_e = Q/(2 pi r h)
                # at the slot exit): jet suction and stagnation scale with the exit dynamic pressure
                dpb_n = dpb.copy()
                dpb[i2 + 1:] *= U2e * Q * Q
            pb = pb + dpb
        pa = np.full(len(h), p_b)
        if c["s_a"] is not None:
            pa = pa + np.interp(self.s, c["s_a"], c["dp_a"])
        return dict(Q=Q, p_b=p_b, p_in=p_in, p_below=pb, p_above=pa, h=h, i_cut=ic,
                    A_tot=A_tot, B_tot=B_tot, A_in=A_in, A_ent=A_ent, Aseg=Aseg, Bseg=Bseg,
                    U2e=U2e, dpb_n=dpb_n,
                    fixed=(Q_fixed is not None or pb_fixed is not None))

    # ---- semi-analytic Jacobian
    def jac(self, x):
        n = self.nfree
        nx = len(x)
        r, z, z_pad, H = self.unpack(x)
        fl = self.flow(r, z, z_pad)
        R0 = self.residual(x, fl)
        J = np.zeros((nx, nx))
        eps = 1e-8
        # (1) mechanics with frozen pressures: banded, 3-colour grouping
        groups = []
        for g in range(3):
            ks = np.arange(g, n, 3)
            groups.append(("r", ks))
            groups.append(("z", ks))
        for typ, ks in groups:
            dx = np.zeros(nx)
            col = ks if typ == "r" else n + ks
            dx[col] = eps
            dR = (self.residual(x + dx, fl) - R0) / eps
            for k in ks:
                c = k if typ == "r" else n + k
                for kk in (k - 1, k, k + 1):
                    if 0 <= kk < n:
                        J[kk, c] += dR[kk]
                        J[n + kk, c] += dR[n + kk]
                if k == 0:
                    J[2 * n, c] += dR[2 * n]
                if k == n - 1:
                    J[2 * n + 1, c] += dR[2 * n + 1]
        for c in (2 * n, 2 * n + 1):
            dx = np.zeros(nx)
            dx[c] = eps
            J[:, c] += (self.residual(x + dx, fl) - R0) / eps
        if fl.get("fixed"):
            return J
        # (2) d residual / d p_below, d p_above (linear): exact by perturbing each node's pressure (grouped)
        Nn = self.N + 1
        Sb = np.zeros((nx, Nn))
        Sa = np.zeros((nx, Nn))
        for which, S in (("p_below", Sb), ("p_above", Sa)):
            for g in range(3):
                js = np.arange(g, Nn, 3)
                f2 = dict(fl)
                f2[which] = fl[which].copy()
                f2[which][js] += 1.0
                dR = self.residual(x, f2) - R0
                for j in js:
                    for jj in (j - 1, j, j + 1):
                        kk = jj - self.ip - 1
                        if 0 <= kk < n:
                            Sb_rows = (kk, n + kk)
                            for rw in Sb_rows:
                                S[rw, j] = dR[rw]
                # pad and deck rows: pad depends on nodes 0..ip+1, deck on N-1, N
            for j in range(self.ip + 2):
                f2 = dict(fl)
                f2[which] = fl[which].copy()
                f2[which][j] += 1.0
                dR = self.residual(x, f2) - R0
                S[2 * n, j] = dR[2 * n]
            for j in (self.N - 1, self.N):
                f2 = dict(fl)
                f2[which] = fl[which].copy()
                f2[which][j] += 1.0
                dR = self.residual(x, f2) - R0
                S[2 * n + 1, j] = dR[2 * n + 1]
        # (3) flow sensitivities: per-segment derivatives by even/odd node perturbation
        P = self.P
        ic = fl["i_cut"]
        i2 = self.i2
        Q = fl["Q"]
        Aseg0, Bseg0, Aent0 = fl["Aseg"], fl["Bseg"], fl["A_ent"]
        m = len(Aseg0)
        dA = np.zeros((m, nx))
        dB = np.zeros((m, nx))
        dAent = np.zeros(nx)
        epsf = 1e-9
        for typ in ("r", "z"):
            for par in (0, 1):
                nodes = np.arange(i2 + par, ic + 1, 2)
                nodes = nodes[(nodes > self.ip) & (nodes < self.N)]
                if len(nodes) == 0:
                    continue
                r2, z2 = r.copy(), z.copy()
                if typ == "r":
                    r2[nodes] += epsf
                else:
                    z2[nodes] += epsf
                _, _, A2, B2, Ae2 = self.seg_terms(r2, z2, z_pad, ic)
                dAs, dBs = (A2 - Aseg0) / epsf, (B2 - Bseg0) / epsf
                for nd in nodes:
                    c = (nd - self.ip - 1) + (0 if typ == "r" else n)
                    for sg in (nd - i2 - 1, nd - i2):
                        if 0 <= sg < m:
                            dA[sg, c] = dAs[sg]
                            dB[sg, c] = dBs[sg]
                    if nd == i2:
                        dAent[c] = (Ae2 - Aent0) / epsf
        dAtot = dA.sum(0) + dAent
        dBtot = dB.sum(0)
        A_in = fl["A_in"]
        den = fan_dpdQ(Q, P) - 2 * fl["A_tot"] * Q - fl["B_tot"]
        dQ = (dAtot * Q * Q + dBtot * Q) / den
        fp = fan_dpdQ(Q, P)
        Db = np.zeros((Nn, nx))
        Db[: i2 + 1, :] = (fp - 2 * A_in * Q) * dQ
        cumA = Aent0 + np.cumsum(Aseg0)
        cumB = np.cumsum(Bseg0)
        cdA = dAent + np.cumsum(dA, axis=0)
        cdB = np.cumsum(dB, axis=0)
        for jj in range(m):
            j = i2 + 1 + jj
            Db[j, :] = (fp - 2 * A_in * Q - 2 * Q * cumA[jj] - cumB[jj]) * dQ - (cdA[jj] * Q * Q + cdB[jj] * Q)
        if fl.get("dpb_n") is not None:
            # scaled CFD correction outside the slot: d(dpb_n U2e Q^2)
            dU2e = dAent / (P["c_loss"] * P["K_c"] * RHO / 2)
            dfac = dU2e * Q * Q + 2 * fl["U2e"] * Q * dQ
            Db[i2 + 1:, :] += np.outer(fl["dpb_n"][i2 + 1:], dfac)
        Da = np.tile(fp * dQ, (Nn, 1))
        J += Sb @ Db + Sa @ Da
        J[2 * n + 1, :] += P["R_a"] ** 2 / 2 * fp * dQ
        return J

    # ---- mechanics
    def tensions(self, r, z):
        d_r, d_z = np.diff(r), np.diff(z)
        l = np.hypot(d_r, d_z)
        em = l / self.L0 - 1
        rm = 0.5 * (r[1:] + r[:-1])
        eh = rm / np.maximum(self.smid, 1e-9) - 1
        Th = softplus(self.C * (eh + self.P["nu"] * em), 0.2)
        Tm = softplus(self.Et * em + self.P["nu"] * Th, 0.2)
        return Tm, Th, l, d_r / l, d_z / l, rm

    def contact_p(self, h):
        P = self.P
        return P["K_contact"] * softplus(P["h_c"] - h, 0.05 * P["h_c"]) / P["h_c"]

    def residual(self, x, fl=None, want=False):
        P = self.P
        r, z, z_pad, H = self.unpack(x)
        if fl is None:
            fl = self.flow(r, z, z_pad)
        Tm, Th, l, tr, tz, rm = self.tensions(r, z)
        Fr = np.zeros(self.N + 1)
        Fz = np.zeros(self.N + 1)
        # tension
        fr, fz = Tm * rm * tr, Tm * rm * tz
        Fr[:-1] += fr; Fz[:-1] += fz
        Fr[1:] -= fr;  Fz[1:] -= fz
        # hoop
        hoop = 0.5 * Th * l
        Fr[:-1] -= hoop; Fr[1:] -= hoop
        # pressure: n = (-tz, tr) toward the bag; force = -(p_a - p_b) n * rm * l
        pa, pbl = fl["p_above"], fl["p_below"]
        q = 0.5 * (pa[1:] + pa[:-1]) - 0.5 * (pbl[1:] + pbl[:-1])
        q = np.where(self.slot_el, 0.0, q)
        fpr, fpz = q * tz * rm * l, -q * tr * rm * l
        Fr[:-1] += 0.5 * fpr; Fr[1:] += 0.5 * fpr
        Fz[:-1] += 0.5 * fpz; Fz[1:] += 0.5 * fpz
        # film weight (reference area per radian)
        wf = self.w_f * self.smid * self.L0
        Fz[:-1] -= 0.5 * wf; Fz[1:] -= 0.5 * wf
        # contact on free nodes
        h = self.gaps(r, z, z_pad)
        trib = np.zeros(self.N + 1)
        trib[1:] += 0.5 * l * rm
        trib[:-1] += 0.5 * l * rm
        pc = self.contact_p(h)
        Fz[self.ip + 1: self.N] += (pc * trib)[self.ip + 1: self.N]
        # pad equation (vertical), per radian; pressure on the pad disc
        sp = self.s[: self.ip + 1]
        dp_pad = pbl[: self.ip + 1] - pa[: self.ip + 1]
        Fpad = np.trapezoid(dp_pad * sp, sp) - (self.w_p + self.w_f) * P["r_p"] ** 2 / 2
        Fpad += self.contact_p(z_pad) * P["r_p"] ** 2 / 2
        # element ip (pad rim -> first free node) pulls the rim: tension force on node ip
        Fpad += fz[self.ip] + 0.5 * fpz[self.ip] - 0.5 * wf[self.ip]
        Tc = 0.0
        if P["r_tie"] is not None:
            slack = (H - P["L_cord"]) - (z_pad + P["t_pad"])      # > 0: cord stretched
            Tc = 2e4 * softplus(slack, 2e-5)                      # N/rad per m stretch (stiff cord)
            Fpad += Tc
        # deck equation
        pd_int = fl["p_b"] * P["R_a"] ** 2 / 2
        c = self.corr
        if c["r_d"] is not None:
            rr = np.linspace(0, P["R_a"], 400)
            pd_int += np.trapezoid(np.interp(rr, c["r_d"], c["dp_d"]) * rr, rr)
        Fdeck = pd_int - self.W_deck / (2 * math.pi) - fz[-1] + 0.5 * fpz[-1] - 0.5 * wf[-1] - Tc
        # note: the attachment node also receives half of the last element's pressure/weight
        sc = 1.0
        res = np.r_[Fr[self.ip + 1: self.N], Fz[self.ip + 1: self.N], Fpad, Fdeck] * sc
        if want:
            return res, dict(r=r, z=z, z_pad=z_pad, H=H, Tm=Tm, Th=Th, fl=fl, pc=pc, Tc=Tc,
                             Fpad=Fpad, Fdeck=Fdeck, trib=trib)
        return res

    # ---- initial guess: flat footprint + circular arc
    def guess(self, r_f=None, h0=0.3e-3, e0=3e-3):
        """Flat footprint to r_f, then a circular arc to the lip.  The whole sheet is
        pre-stretched by e0 (about T/Et at 700 Pa x 50 mm): an unstrained guess has no
        tension and a singular stiffness, and Newton cannot leave it."""
        P = self.P
        R_a, L = P["R_a"], self.L
        if r_f is None:
            r_f = 0.10
        r_f1 = r_f * (1 + e0)
        c, sarc = R_a - r_f1, (L - r_f) * (1 + e0)
        lo, hi = 1e-4, math.pi - 1e-6
        for _ in range(200):
            th = 0.5 * (lo + hi)
            if math.sin(th) / th > c / sarc:
                lo = th
            else:
                hi = th
        Rc = sarc / th
        r = np.empty(self.N + 1)
        z = np.empty(self.N + 1)
        for i, s in enumerate(self.s):
            if s <= r_f:
                r[i], z[i] = s * (1 + e0), h0 + P["t_pad"]
            else:
                a = (s - r_f) * (1 + e0) / Rc
                r[i], z[i] = r_f1 + Rc * math.sin(a), h0 + P["t_pad"] + Rc * (1 - math.cos(a))
        H = z[-1]
        r[-1] = R_a
        z_pad = h0
        if P["r_tie"] is not None:
            return self.guess_donut(r_f, h0, e0)
        return self.pack(r, z, max(z_pad, 1e-5), H)

    def guess_donut(self, s_f, h0=0.3e-3, e0=3e-3):
        """Donut: pad hung at H - L_cord, a straight flank from the pad rim down to the
        floor at material radius s_f, a short land, then a circular arc to the lip.
        H and the flank's radial reach are found by fixed-point iteration."""
        P = self.P
        R_a, L, r_p, t = P["R_a"], self.L, P["r_p"], P["t_pad"]
        land = 0.005
        Lf = (s_f - r_p) * (1 + e0)
        H = 0.08
        for _ in range(60):
            dz = max(H - P["L_cord"] - t - h0, 0.0)
            r_l = r_p + math.sqrt(max(Lf ** 2 - dz ** 2, (0.2 * Lf) ** 2))
            r_o = r_l + land * (1 + e0)
            c, sarc = R_a - r_o, (L - s_f - land) * (1 + e0)
            lo, hi = 1e-4, math.pi - 1e-6
            for _ in range(200):
                th = 0.5 * (lo + hi)
                if math.sin(th) / th > c / sarc:
                    lo = th
                else:
                    hi = th
            Rc = sarc / th
            Hn = h0 + t + Rc * (1 - math.cos(th))
            if abs(Hn - H) < 1e-7:
                break
            H = 0.5 * (H + Hn)
        z_pad = H - P["L_cord"] - t
        zt = z_pad + t
        r = np.empty(self.N + 1)
        z = np.empty(self.N + 1)
        for i, s in enumerate(self.s):
            if s <= r_p:
                r[i], z[i] = s, zt
            elif s <= s_f:
                f = (s - r_p) / (s_f - r_p)
                r[i], z[i] = r_p + f * (r_l - r_p), zt + f * (h0 + t - zt)
            elif s <= s_f + land:
                r[i], z[i] = r_l + (s - s_f) * (1 + e0), h0 + t
            else:
                a = (s - s_f - land) * (1 + e0) / Rc
                r[i], z[i] = r_o + Rc * math.sin(a), h0 + t + Rc * (1 - math.cos(a))
        r[-1], z[-1] = R_a, H
        return self.pack(r, z, z_pad, H)

    def solve(self, x0, verbose=0, max_it=120, cap=0.5e-3, tol=1e-7):
        """Damped Newton on the square system (semi-analytic Jacobian), steps capped
        at `cap` (m) and backtracked on |R|.  Returns an object with x, cost, success, nit."""
        x = np.array(x0, float)
        R = self.residual(x)
        f = np.linalg.norm(R)
        ok = False
        k = 0
        for k in range(max_it):
            J = self.jac(x)
            try:
                dx = np.linalg.solve(J, -R)
            except np.linalg.LinAlgError:
                dx = np.linalg.lstsq(J, -R, rcond=None)[0]
            m = float(np.abs(dx).max())
            a = min(1.0, cap / m) if m > 0 else 1.0
            xn, Rn, fn = x, R, f
            while a > 1e-9:
                xn = x + a * dx
                Rn = self.residual(xn)
                fn = np.linalg.norm(Rn)
                if fn < f * (1 - 1e-4 * a):
                    break
                a *= 0.5
            if a < 1e-6:
                # Newton direction fails (ill-conditioned: the attachment element is ~1e6 times
                # stiffer than the film): Levenberg-Marquardt steps on the same Jacobian
                JtJ, JtR = J.T @ J, J.T @ R
                dsc = np.maximum(np.diag(JtJ), 1e-30)
                for mu in 10.0 ** np.arange(-8, 3):
                    try:
                        dl = np.linalg.solve(JtJ + mu * np.diag(dsc), -JtR)
                    except np.linalg.LinAlgError:
                        continue
                    ml = float(np.abs(dl).max())
                    if ml > cap:
                        dl *= cap / ml
                    Rl = self.residual(x + dl)
                    fl_ = np.linalg.norm(Rl)
                    if fl_ < f * (1 - 1e-6):
                        xn, Rn, fn, a = x + dl, Rl, fl_, -mu    # a < 0 marks an LM step
                        break
            x, R, f = xn, Rn, fn
            if verbose:
                print(f"  newton {k:3d} |R| {f:.3e} step {a:.2e} |dx| {m:.2e}", flush=True)
            if np.abs(R).max() < tol:
                ok = True
                break
            if 0 <= a < 1e-6:
                break

        class Res:
            pass
        out = Res()
        out.x, out.fun, out.cost, out.success, out.nit = x, R, 0.5 * f * f, ok, k + 1
        return out


# --------------------------------------------------------------------------- reporting
def summarize(sk, x):
    P = sk.P
    res, st = sk.residual(x, want=True)
    r, z, fl = st["r"], st["z"], st["fl"]
    h = sk.gaps(r, z, st["z_pad"])
    pc = st["pc"]
    F_c_film = float(2 * math.pi * np.sum((pc * st["trib"])[sk.ip + 1: sk.N]))
    F_c_pad = float(sk.contact_p(st["z_pad"]) * math.pi * P["r_p"] ** 2)
    # footprint: where the gap pressure exceeds half of p_in
    pbl = fl["p_below"]
    fp = np.nonzero(pbl < 0.5 * fl["p_in"])[0]
    r_half = float(r[fp[0]]) if len(fp) else float("nan")
    near = slice(sk.ip, fl["i_cut"] + 1)
    i_min = sk.ip + int(np.argmin(h[near]))
    out = dict(
        case=P["case"], V=P["V"], W_N=P["W"],
        Q_Ls=fl["Q"] * 1e3, p_b=fl["p_b"], p_in=fl["p_in"], delta_in=fl["p_b"] - fl["p_in"],
        H_lip_mm=st["H"] * 1e3, z_pad_mm=st["z_pad"] * 1e3,
        h_slot_in_mm=float(h[sk.i1] * 1e3), h_slot_out_mm=float(h[sk.i2] * 1e3),
        h_min_mm=float(h[i_min] * 1e3), r_hmin_mm=float(r[i_min] * 1e3),
        F_contact_film_N=F_c_film, F_contact_pad_N=F_c_pad, cord_N=float(st["Tc"] * 2 * math.pi),
        r_half_mm=r_half * 1e3, r_eq_mm=math.sqrt(P["W"] / (math.pi * fl["p_b"])) * 1e3,
        r_bulge_max_mm=float(r.max() * 1e3), T_footprint=float(np.median(st["Tm"][sk.ip:sk.i1 + 1])),
        T_m_attach=float(st["Tm"][-1]),
        p_min_gap=float(pbl[: fl["i_cut"] + 1].min()),
        resid_max=float(np.abs(res).max()),
        K_in=P["K_in"], c_loss=P["c_loss"],
    )
    out["floats"] = bool(out["F_contact_film_N"] + out["F_contact_pad_N"] < 0.01)
    out["plan_size_mm"] = 2 * out["r_bulge_max_mm"]  # equal-area circle; see README for the square
    prof = dict(s=sk.s.tolist(), r=r.tolist(), z=z.tolist(), h=h.tolist(),
                p_below=pbl.tolist(), p_above=fl["p_above"].tolist(), Tm=st["Tm"].tolist(), Th=st["Th"].tolist())
    return out, prof


def run_reduced(P, x0=None, sk=None, verbose=0):
    sk = sk or Skirt(P)
    if x0 is None:
        best = None
        for rf in ((0.105, 0.095, 0.115, 0.085, 0.125) if P["r_tie"] is None
                   else (0.14, 0.13, 0.15, 0.16, 0.12, 0.17)):
            r = sk.solve(sk.guess(r_f=rf), verbose=verbose)
            if best is None or r.cost < best.cost:
                best = r
            if r.success:
                break
        r = best
    else:
        r = sk.solve(x0, verbose=verbose)
    return sk, r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default="B1ring", help="B1ring | B3ring | B2ring (6 x d16 at r=100)")
    ap.add_argument("--V", type=float, default=11.0)
    ap.add_argument("--W", type=float, default=None, help="loaded mass, g (default 2641)")
    ap.add_argument("--K_in", type=float, default=None)
    ap.add_argument("--json")
    ap.add_argument("-v", type=int, default=0)
    a = ap.parse_args()
    P = case_params(a.case, a.V, a.W)
    if a.K_in is not None:
        P["K_in"] = a.K_in
    sk, r = run_reduced(P, verbose=a.v)
    out, prof = summarize(sk, r.x)
    out["cost"] = float(r.cost)
    out["converged"] = bool(r.success)
    print(json.dumps(out, indent=1))
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(summary=out, profile=prof, x=r.x.tolist()), f)


if __name__ == "__main__":
    main()
