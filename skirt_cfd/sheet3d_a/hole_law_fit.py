#!/usr/bin/env python3
"""hole_law_fit.py -- fit the CFD-calibrated hole law used by skirt3d_a.py.

    python skirt_cfd/sheet3d_a/hole_law_fit.py [--snap DIR] [--out FILE] [--plot PNG]

Reads the OpenFOAM hole-sweep results (one result.json per case, copied to
results/cfd_hole_snapshot/ by fetch_cfd.sh) and fits

    dp_total = 1/2 rho Q^2 / A_eff^2  +  6 mu Q (ln(R/a) + lam) / (pi h^3)
    1/A_eff^2 = 1/(C_o pi d^2/4)^2 + 1/(C_c pi d h)^2,   a = d/2, R = a + lgap

The ln(R/a) part is the parallel radial land of the CFD case, which the
skirt3d_a film solver computes itself (uniform gap -> pure Poiseuille, no
inertial term).  So the HOLE LAW used in skirt3d_a is the rest:

    dp_hole(Q, h, d) = 1/2 rho Q^2 / A_eff^2 + 6 mu Q lam / (pi h^3)

lam is the near-field viscous excess (jet turning / profile development) that
CFD shows on top of fully developed Poiseuille flow in the land.  C_c may
depend on the gap Reynolds number Re_g = rho Q/(pi d mu) (flow per unit rim
length / nu); the fit tries C_c = c0 + c1*tanh(Re_g/Re0) and reports both.

Also fits the near-hole suction ring seen at larger gaps (p_floor_min < 0):
    p_min = -Cs(Re_g) * 1/2 rho v_rim^2,  v_rim = Q/(pi d h)
Run time: < 5 s.
"""
import argparse, glob, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares

RHO, MU = 1.20, 1.81e-5
HERE = os.path.dirname(os.path.abspath(__file__))


def load(snap):
    rows = []
    for f in sorted(glob.glob(os.path.join(snap, "*.json"))):
        r = json.load(open(f))
        if "d_mm" not in r or r.get("Q_Ls") is None:
            continue
        if not r.get("mesh_ok", True):
            continue
        rows.append(r)
    return rows


def cc_of(par, form, Reg, x):
    """curtain coefficient.  'hd': C_c = (ci + cp exp(-ln^2(x/x0)/2s^2)) sqrt(tanh(Re_g/Re0)), x = h/d
    (peak ~0.9 near h/d 0.04, 0.63 at large h/d, falls at Re_g < ~300)."""
    if form == "hd":
        Co, ci, cp, x0, s, lam, Re0 = par
        return (ci + cp * np.exp(-np.log(x / x0) ** 2 / (2 * s * s))) * np.sqrt(np.tanh(Reg / Re0))
    Co, c0, c1, Re0, lam = par
    return c0 + (c1 * np.tanh(Reg / Re0) if form == "re" else 0.0)


def model_dp(par, Q, d, h, R, form):
    Co, lam = par[0], par[-2] if form == "hd" else par[4]
    a = d / 2
    Reg = RHO * Q / (np.pi * d * MU)
    Cc = cc_of(par, form, Reg, h / d)
    Ah = np.pi * d * d / 4
    inv = 1 / (Co * Ah) ** 2 + 1 / (Cc * np.pi * d * h) ** 2
    return 0.5 * RHO * Q ** 2 * inv + 6 * MU * Q * (np.log(R / a) + lam) / (np.pi * h ** 3)


def hole_dp(Q, d, h, law):
    """the part of the law skirt3d_a uses (no land)."""
    par, form = law["par"], law["form"]
    Co, lam = par[0], (par[5] if form == "hd" else par[4])
    Reg = max(RHO * abs(Q) / (math.pi * d * MU), 1e-6)
    Cc = float(cc_of(par, form, Reg, h / d))
    Ah = math.pi * d * d / 4
    inv = 1 / (Co * Ah) ** 2 + 1 / (Cc * math.pi * d * h) ** 2
    return 0.5 * RHO * Q * abs(Q) * inv + 6 * MU * Q * lam / (math.pi * h ** 3)


def fit(rows, form):
    d = np.array([r["d_mm"] for r in rows]) * 1e-3
    h = np.array([r["h_mm"] for r in rows]) * 1e-3
    dp = np.array([r["dp_Pa"] for r in rows])
    Q = np.array([r["Q_Ls"] for r in rows]) * 1e-3
    R = d / 2 + np.array([r.get("lgap_mm", 24) for r in rows]) * 1e-3

    def mk(p):
        if form == "hd":
            return tuple(p)
        return (p[0], p[1], p[2], p[3], p[4]) if form == "re" else (p[0], p[1], 0.0, 1.0, p[2])

    def res(p):
        return np.log(model_dp(mk(p), Q, d, h, R, form) / dp)
    if form == "hd":
        x0, lb, ub = [0.6, 0.64, 0.3, 0.05, 0.7, 0.2, 100], [0.4, 0.3, 0, 0.005, 0.2, 0.0, 1], [0.8, 1.2, 1, 0.5, 3, 3, 3000]
    elif form == "re":
        x0, lb, ub = [0.61, 0.6, 0.2, 500, 0.5], [0.4, 0.2, -1.0, 20, -0.5], [0.8, 1.5, 1.5, 5000, 3]
    else:
        x0, lb, ub = [0.61, 0.7, 0.5], [0.4, 0.2, -0.5], [0.8, 1.5, 3]
    s = least_squares(res, x0, bounds=(lb, ub))
    p = s.x
    par = mk(p)
    r = res(p)
    # Q error at given dp (dp ~ Q^1..2 -> Q error ~ 0.5..1 x log dp error); report the dp error
    return dict(form=form, par=[float(v) for v in par], rms_logdp=float(np.sqrt(np.mean(r ** 2))),
                max_logdp=float(np.max(np.abs(r))), n=len(rows))


def fit_suction(rows):
    """p_floor_min/(1/2 rho v_rim^2) vs Re_g (only rows with a dip)."""
    out = []
    for r in rows:
        d, h, Q = r["d_mm"] * 1e-3, r["h_mm"] * 1e-3, r["Q_Ls"] * 1e-3
        v = Q / (math.pi * d * h)
        ke = 0.5 * RHO * v * v
        Reg = RHO * Q / (math.pi * d * MU)
        out.append((Reg, h / d, -min(r["p_floor_min_Pa"], 0.0) / max(ke, 1e-9)))
    a = np.array(out)
    # smooth step Cs = Cmax * s((Re-Re1)/w) for h/d <= 0.25, fit Cmax, Re1, w
    m = a[:, 1] <= 0.26
    def res(p):
        return p[0] / (1 + np.exp(-(a[m, 0] - p[1]) / p[2])) - a[m, 2]
    s = least_squares(res, [1.3, 600, 100], bounds=([0, 50, 10], [3, 3000, 2000]))
    return dict(Cmax=float(s.x[0]), Re1=float(s.x[1]), w=float(s.x[2]),
                rms=float(np.sqrt(np.mean(s.fun ** 2))), data=a.tolist())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snap", default=os.path.join(HERE, "results", "cfd_hole_snapshot"))
    ap.add_argument("--out", default=os.path.join(HERE, "results", "hole_law.json"))
    ap.add_argument("--plot", default=os.path.join(HERE, "results", "hole_law_fit.png"))
    a = ap.parse_args()
    rows = load(a.snap)
    rows_t = [r for r in rows if r.get("model", "kOmegaSST") == "kOmegaSST"]
    fc = fit(rows_t, "const")
    fr = fit(rows_t, "re")
    fh = fit(rows_t, "hd")
    su = fit_suction(rows_t)
    best = min((fc, fr, fh), key=lambda f: f["rms_logdp"])
    table = []
    for r in rows:
        d, h, Q = r["d_mm"] * 1e-3, r["h_mm"] * 1e-3, r["Q_Ls"] * 1e-3
        R = d / 2 + r.get("lgap_mm", 24) * 1e-3
        mdp = model_dp(tuple(best["par"]), Q, d, h, R, best["form"])
        table.append(dict(case=r["case"], d=r["d_mm"], h=r["h_mm"], dp=r["dp_Pa"], model=r.get("model"),
                          Q_Ls=r["Q_Ls"], dp_fit=float(mdp), err_pct=float(100 * (mdp / r["dp_Pa"] - 1))))
    out = dict(law=best, alt=[fc, fr, fh], suction=su, n_cases=len(rows), n_fit=len(rows_t), table=table,
               note="dp_hole = 1/2 rho Q|Q|/A_eff^2 + 6 mu Q lam/(pi h^3); the CFD land (ln R/a) is solved by the film grid. par order: const/re (Co,c0,c1,Re0,lam); hd (Co,ci,cp,x0,s,lam,Re0)")
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"cases {len(rows)} (fit on {len(rows_t)} kOmegaSST)")
    for f in (fc, fr, fh):
        print(f"  form={f['form']:5s} par={np.round(f['par'],4).tolist()} rms log dp={f['rms_logdp']:.3f} max={f['max_logdp']:.3f}")
    print(f"  chosen: {best['form']}; suction Cmax={su['Cmax']:.2f} Re1={su['Re1']:.0f} w={su['w']:.0f} rms={su['rms']:.2f}")
    for t in table:
        print(f"   {t['case']:34s} Q={t['Q_Ls']:.4f} L/s  dp {t['dp']:4.0f} fit {t['dp_fit']:6.1f} ({t['err_pct']:+5.1f} %)")
    if a.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        for dd, c in ((16, "C0"), (24, "C1"), (32, "C2")):
            tt = [t for t in table if t["d"] == dd and t["model"] == "kOmegaSST"]
            if not tt:
                continue
            ax[0].scatter([t["h"] for t in tt], [t["err_pct"] for t in tt], c=c, label=f"d={dd}")
        ax[0].set_xscale("log"); ax[0].axhline(0, c="k", lw=0.5)
        ax[0].set_xlabel("gap h (mm)"); ax[0].set_ylabel("fitted dp error (%)"); ax[0].legend()
        ax[0].set_title("hole law + Poiseuille land vs CFD")
        s = np.array(su["data"])
        ax[1].scatter(s[:, 0], s[:, 2], c=s[:, 1], cmap="viridis")
        x = np.logspace(1.5, 4.5, 100)
        ax[1].plot(x, su["Cmax"] / (1 + np.exp(-(x - su["Re1"]) / su["w"])), "k-")
        ax[1].set_xscale("log"); ax[1].set_xlabel("Re_g = rho Q/(pi d mu)"); ax[1].set_ylabel("-p_min / (rho v_rim^2/2)")
        ax[1].set_title("near-hole suction ring (colour h/d)")
        fig.tight_layout(); fig.savefig(a.plot, dpi=110)


if __name__ == "__main__":
    main()
