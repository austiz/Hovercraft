"""skirt_cfd/cfd_3d/fit_hole_law.py: fit a hole law to the CFD runs (Windows or WSL python).

    python skirt_cfd/cfd_3d/fit_hole_law.py [--sweep skirt_cfd/cfd_3d/results/axisym_sweep.json]

Law (Q in m^3/s, dp in Pa, d, h in m; a sharp hole in a thin sheet at stand-off h):

    dp = rho/2 * Q^2 * [ 1/(C_o*A_h)^2 + 1/(C_c*pi*d*h)^2 ]  +  k_v * 6 mu Q ln(r_o/r_i) / (pi h^3)
         `---------------- hole + turn (local) ------------'     `-- radial film run (r_i=d/2 .. r_o) --'

The axisymmetric sweep (tools/cfd/hole_cd.py, kOmegaSST) has a 24 mm radial run at uniform h
after the hole, so the fit carries the film term with r_o = d/2 + 24 mm.  A 2-D film solver
that computes the film flow itself should use ONLY the local bracket (C_o, C_c) as the
source law at the hole edge.  Also fits the floor suction p_floor_min/dp against h/d.
Writes skirt_cfd/cfd_3d/results/hole_law_fit.json and prints a table.  Run time < 5 s.
"""
import argparse, json, math, os
import numpy as np
from scipy.optimize import least_squares

RHO, NU = 1.20, 1.51e-5
MU = RHO * NU
HERE = os.path.dirname(os.path.abspath(__file__))


def q_of(dp, d, h, Co, Cc, kv, L=24e-3):
    Ah = math.pi * d * d / 4
    a = RHO / 2 * (1 / (Co * Ah) ** 2 + 1 / (Cc * math.pi * d * h) ** 2)
    b = kv * 6 * MU * math.log((d / 2 + L) / (d / 2)) / (math.pi * h ** 3) if L > 0 else 0.0
    return (-b + math.sqrt(b * b + 4 * a * dp)) / (2 * a)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sweep", default=os.path.join(HERE, "results", "axisym_sweep.json"))
    ap.add_argument("--out", default=os.path.join(HERE, "results", "hole_law_fit.json"))
    a = ap.parse_args()
    rows = [r for r in json.load(open(a.sweep)) if r.get("Q_Ls") and r["model"] == "kOmegaSST"]
    d = np.array([r["d_mm"] for r in rows]) / 1e3
    h = np.array([r["h_mm"] for r in rows]) / 1e3
    dp = np.array([r["dp_Pa"] for r in rows])
    Q = np.array([r["Q_Ls"] for r in rows]) / 1e3
    L = np.array([r.get("lgap_mm", 24) for r in rows]) / 1e3

    def res(x):
        Co, Cc, kv = x
        return np.log([q_of(dp[i], d[i], h[i], Co, Cc, kv, L[i]) for i in range(len(d))]) - np.log(Q)
    fit = least_squares(res, [0.61, 0.65, 1.0], bounds=([0.3, 0.2, 0.3], [1.0, 1.2, 5.0]))
    Co, Cc, kv = fit.x
    r = res(fit.x)
    # Jacobian-based 1-sigma
    J = fit.jac
    s2 = np.sum(r ** 2) / max(1, len(r) - 3)
    try:
        cov = np.linalg.inv(J.T @ J) * s2
        sig = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        sig = [float("nan")] * 3
    # fixed kv = 1 variant
    def res2(x):
        return res([x[0], x[1], 1.0])
    fit2 = least_squares(res2, [0.61, 0.65], bounds=([0.3, 0.2], [1.0, 1.2]))
    print(f"N = {len(rows)} kOmegaSST cases")
    print(f"fit: C_o = {Co:.3f} +- {sig[0]:.3f}, C_c = {Cc:.3f} +- {sig[1]:.3f}, k_v = {kv:.2f} +- {sig[2]:.2f};"
          f" rms log err {np.sqrt(np.mean(r**2))*100:.1f} %, max {np.max(np.abs(r))*100:.1f} %")
    print(f"fit (k_v = 1): C_o = {fit2.x[0]:.3f}, C_c = {fit2.x[1]:.3f}; rms {np.sqrt(np.mean(res2(fit2.x)**2))*100:.1f} %")
    print(" d   h    dp    Q_cfd   Q_fit   err%  h/d    pmin/dp")
    tab = []
    for i, rr in enumerate(rows):
        qf = q_of(dp[i], d[i], h[i], Co, Cc, kv, L[i])
        pm = rr.get("p_floor_min_Pa", float("nan")) / dp[i]
        tab.append(dict(d_mm=d[i] * 1e3, h_mm=h[i] * 1e3, dp=dp[i], Q_cfd_Ls=Q[i] * 1e3, Q_fit_Ls=qf * 1e3,
                        err_pct=100 * (qf / Q[i] - 1), h_over_d=h[i] / d[i], pmin_over_dp=pm,
                        Cd_curtain=rr.get("Cd_curtain")))
        print(f"{d[i]*1e3:3.0f} {h[i]*1e3:5.2f} {dp[i]:4.0f}  {Q[i]*1e3:6.3f}  {qf*1e3:6.3f}  {100*(qf/Q[i]-1):+5.1f}"
              f"  {h[i]/d[i]:.3f}  {pm:+.2f}")
    # suction fit: pmin/dp vs h/d (for h/d in 0.02..0.4), a simple piecewise table
    hd = np.array([t["h_over_d"] for t in tab]); pm = np.array([t["pmin_over_dp"] for t in tab])
    bins = [0, 0.02, 0.04, 0.07, 0.1, 0.15, 0.2, 0.3, 1.5]
    suction = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (hd >= lo) & (hd < hi)
        if m.any():
            suction.append(dict(h_over_d=[lo, hi], pmin_over_dp_mean=float(pm[m].mean()),
                                pmin_over_dp_min=float(pm[m].min()), n=int(m.sum())))
    out = dict(law="dp = rho/2 Q^2 [1/(C_o A_h)^2 + 1/(C_c pi d h)^2] + k_v 6 mu Q ln(r_o/r_i)/(pi h^3)",
               C_o=Co, C_c=Cc, k_v=kv, sigma=list(map(float, sig)), C_o_kv1=fit2.x[0], C_c_kv1=fit2.x[1],
               rms_log_err=float(np.sqrt(np.mean(r ** 2))), n=len(rows), table=tab, suction=suction)
    json.dump(out, open(a.out, "w"), indent=1)
    print("suction p_floor_min/dp by h/d:")
    for s in suction:
        print(f"  h/d {s['h_over_d'][0]:.2f}-{s['h_over_d'][1]:.2f}: mean {s['pmin_over_dp_mean']:+.2f}  min {s['pmin_over_dp_min']:+.2f} (n={s['n']})")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
