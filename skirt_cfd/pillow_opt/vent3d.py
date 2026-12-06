"""3-D check of the 'vented interface' contact convention.

In a contact disc (sheet or pad pressed on the floor out to r_c) the air in the floor roughness is a
Hele-Shaw medium: in steady state its pressure obeys Laplace's equation (uniform roughness assumed).
Covered holes hold it at p_b, the lift-off line r_c holds it at p0.  pillow_opt smears each ring of
holes into a full band, which makes everything inside a covered ring sit at p_b; with a few discrete
holes the interior sits much lower.  This solves the 2-D Laplace problem on a 1 mm grid for the real hole
pattern and returns psi = (p - p0) / (p_b - p0) and the contact load it implies:

    F_c(3-D vented) = F_c(sealed) - (p_b - p0) * sum_{contact, not hole} psi dA

which is exact inside the axisymmetric model because the membrane solution does not depend on how the
contact pressure is shared (Iw + load = integral of p_b + weight in contact-disc mode).

Usage: python vent3d.py  (runs the checks used in pillow_opt.md)"""
import math

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


def holes_mask(X, Y, rings):
    m = np.zeros(X.shape, bool)
    for rg in rings:
        N, s = int(rg["N"]), rg["s"]
        for k in range(N):
            a = 2 * math.pi * k / N
            cx, cy = s * math.cos(a), s * math.sin(a)
            if "d" in rg:
                m |= (X - cx) ** 2 + (Y - cy) ** 2 <= (rg["d"] / 2) ** 2
            else:   # oblong (stadium): length l along radial or tangential direction, width w
                l, w = rg["l"], rg["w"]
                ux, uy = (math.cos(a), math.sin(a)) if rg.get("radial", True) else (-math.sin(a), math.cos(a))
                u = (X - cx) * ux + (Y - cy) * uy
                v = -(X - cx) * uy + (Y - cy) * ux
                uc = np.clip(u, -(l - w) / 2, (l - w) / 2)
                m |= (u - uc) ** 2 + v ** 2 <= (w / 2) ** 2
    return m


def interface_psi(rings, r_c, h=1e-3):
    n = int(math.ceil(r_c / h)) + 1
    xs = np.arange(-n, n + 1) * h
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    inside = X ** 2 + Y ** 2 < r_c ** 2
    hole = holes_mask(X, Y, rings) & inside
    unk = inside & ~hole
    idx = -np.ones(X.shape, int)
    idx[unk] = np.arange(unk.sum())
    rows, cols, vals = [], [], []
    b = np.zeros(unk.sum())
    I, J = np.nonzero(unk)
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        I2, J2 = I + di, J + dj
        k = idx[I, J]
        nb_unk = unk[I2, J2]
        rows += list(k[nb_unk]); cols += list(idx[I2, J2][nb_unk]); vals += [1.0] * int(nb_unk.sum())
        b -= hole[I2, J2].astype(float)            # Dirichlet psi = 1 at holes, 0 outside r_c
    k = idx[I, J]
    rows += list(k); cols += list(k); vals += [-4.0] * len(k)
    A = coo_matrix((vals, (rows, cols)), shape=(len(b), len(b))).tocsr()
    psi = np.zeros(X.shape)
    psi[unk] = spsolve(A, b)
    psi[hole] = 1.0
    return dict(psi=psi, inside=inside, hole=hole, unk=unk, h=h,
                psi_int=float(psi[unk].sum() * h * h), A_c=float(inside.sum() * h * h),
                A_hole=float(hole.sum() * h * h), psi_centre=float(psi[n, n]))


def smeared_psi_int(rings, r_c):
    """what pillow_opt's vented option assumes: p_b inside the outermost covered band, linear to r_c."""
    cov = [min(rg["s"] + 0.5 * max(rg.get("d", rg.get("w", 0.0)), 2e-3), r_c) for rg in rings
           if rg["s"] - 0.5 * max(rg.get("d", rg.get("w", 0.0)), 2e-3) < r_c]
    if not cov:
        return 0.0
    s_h = max(cov)
    s = np.linspace(0, r_c, 2000)
    psi = np.where(s < s_h, 1.0, 1 - (s - s_h) / max(r_c - s_h, 1e-6))
    return float(np.trapz(psi * 2 * math.pi * s, s))


def correct(F_c_sealed, p_b, p0, rings, r_c, h=1e-3):
    out = interface_psi(rings, r_c, h)
    return F_c_sealed - (p_b - p0) * out["psi_int"], out


if __name__ == "__main__":
    B1 = [dict(s=0.100, N=2, d=0.024)]
    cases = [("B1 2xD24 @100, r_c 110.5 (9.9 V sealed)", B1, 0.1105),
             ("B1 2xD24 @100, r_c 97.8 (11 V)", B1, 0.0978),
             ("B1 2xD24 @100, r_c 89.9 (12.2 V)", B1, 0.0899),
             ("4xD24 @100, r_c 110.5", [dict(s=0.100, N=4, d=0.024)], 0.1105),
             ("8xD24 @90, r_c 110.5", [dict(s=0.090, N=8, d=0.024)], 0.1105),
             ("20-50-90 D20 x~11 each", [dict(s=0.02, N=5, d=0.02), dict(s=0.05, N=14, d=0.02),
                                         dict(s=0.09, N=25, d=0.02)], 0.1105),
             ("20-50-90 D8 x~66 each (A 10000)", [dict(s=0.02, N=12, d=0.008), dict(s=0.05, N=35, d=0.008),
                                                  dict(s=0.09, N=63, d=0.008)], 0.1105)]
    for nm, rings, rc in cases:
        o = interface_psi(rings, rc)
        sm = smeared_psi_int(rings, rc)
        print(f"{nm:42s} A_c={o['A_c']*1e4:6.1f} cm2  psi_mean={o['psi_int']/o['A_c']:.3f} "
              f"psi_centre={o['psi_centre']:.3f}  smeared psi_mean={sm/o['A_c']:.3f}  "
              f"-> F_c relief at 694 Pa: 3-D {694*o['psi_int']:.1f} N, smeared {694*sm:.1f} N")
