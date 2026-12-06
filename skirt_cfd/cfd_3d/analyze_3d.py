"""skirt_cfd/cfd_3d/analyze_3d.py: tables + the effective 3-D hole law from the cfd3d.py runs (Windows python).

    python skirt_cfd/cfd_3d/analyze_3d.py [--results skirt_cfd/cfd_3d/results]

Reads results/*/result.json (cfd3d.py), results/axisym_sweep.json and results/hole_law_fit.json
(fit_hole_law.py).  Writes results/hole_law_3d.json and results/summary_3d.png.  Run time < 10 s.

What it computes
  * validation: 3-D flat-film Q, Cd_curtain and floor/film suction against the axisymmetric case at
    the same d, h, dp (both kOmegaSST unless the name says laminar).
  * per straddle / FSI / pair case: Q per hole, inward/outward split, curtain area round the rim
    (inner half facing the craft centre, outer half), seat pressure (annulus d/2..d/2+6 mm),
    film suction, blister.
  * the local hole law in 3-D: the axisymmetric bracket
        Q = sqrt(2 dp_eff / rho) / sqrt( 1/(C_o A_h)^2 + 1/(C_c A_c)^2 )
    with A_c = the rim curtain area (closed integral of h round the hole edge, from the run) and
    dp_eff = p_b - (A_c,in p_c + A_c,out p_out) / A_c.  The ratio Q_cfd / Q_law = K3 says how
    well a 2-D film solver that uses the bracket at the hole edge would do; a K3 fit is reported.
"""
import argparse, glob, json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RHO = 1.20
HERE = os.path.dirname(os.path.abspath(__file__))


def bracket_q(dp, d, Ac, Co, Cc):
    Ah = math.pi * d * d / 4
    return math.sqrt(2 * max(dp, 0) / RHO) / math.sqrt(1 / (Co * Ah) ** 2 + 1 / (Cc * Ac) ** 2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", default=os.path.join(HERE, "results"))
    a = ap.parse_args()
    R = {}
    for f in sorted(glob.glob(os.path.join(a.results, "*", "result.json"))):
        r = json.load(open(f))
        if "Q_hole_Ls" in r:
            R[os.path.basename(os.path.dirname(f))] = r
    sweep = json.load(open(os.path.join(a.results, "axisym_sweep.json")))
    fit = json.load(open(os.path.join(a.results, "hole_law_fit.json")))
    Co, Cc = fit["C_o"], fit["C_c"]
    out = dict(local_bracket=dict(C_o=Co, C_c=Cc, source="axisymmetric kOmegaSST sweep, fit_hole_law.py"))

    # ---- validation
    val = []
    for n, r in R.items():
        if not n.startswith("val_"):
            continue
        P = r["params"]
        model = P["model"]
        ref = [s for s in sweep if abs(s["d_mm"] - P["d"] * 1e3) < 1e-6 and abs(s["h_mm"] - P["h"] * 1e3) < 1e-6
               and abs(s["dp_Pa"] - P["pb"]) < 1e-6 and s["model"] == model and s.get("Q_Ls")]
        s = ref[0] if ref else {}
        val.append(dict(case=n, d_mm=P["d"] * 1e3, h_mm=P["h"] * 1e3, dp=P["pb"], model=model,
                        Q3d=r["Q_hole_Ls"], Qax=s.get("Q_Ls"), dQ_pct=100 * (r["Q_hole_Ls"] / s["Q_Ls"] - 1) if s else None,
                        Cd_curtain_3d=r.get("Cd_curtain"), Cd_curtain_ax=s.get("Cd_curtain"),
                        floor_min_3d=r["p_floor_min_Pa"], floor_min_ax=s.get("p_floor_min_Pa"),
                        film_min_3d=r["p_film_min_Pa"], wall_s=r.get("wall_s"),
                        # steady laminar has no converged solution at high Re_h (simpleFoam blows up)
                        diverged=bool(s and abs(r["Q_hole_Ls"] / s["Q_Ls"] - 1) > 1.0)))
    out["validation"] = val

    # ---- straddle / fsi / pair
    rows = []
    for n, r in R.items():
        if n.startswith("val_") or n == "smoke":
            continue
        P = r["params"]
        rim = r["rim"][0]
        Ac = rim["A_curtain_mm2"] * 1e-6
        Ai, Ao = rim["A_curtain_inner_mm2"] * 1e-6, rim["A_curtain_outer_mm2"] * 1e-6
        dpe = P["pb"] - (Ai * P["pin"] + Ao * P["pout"]) / max(Ac, 1e-12)
        Ql = bracket_q(dpe, P["d"], Ac, Co, Cc) * 1e3
        dps = P["pb"] - r.get("p_seat_mean_Pa", float("nan"))
        Qs = bracket_q(dps, P["d"], Ac, Co, Cc) * 1e3 if dps == dps else float("nan")
        suc = {}
        mp = os.path.join(a.results, n, "maps.npz")
        if os.path.exists(mp):        # sub-ambient zone on the film (both halves of the mirrored domain)
            m = np.load(mp)
            nh = sum(2 if hy > 1e-9 else 1 for hx, hy in P["holes"])     # holes in the mirrored domain
            dA = np.outer(np.diff(m["X"]), np.diff(m["Y"])) * 2 / nh       # per hole
            pf = np.where(m["hole"], np.nan, m["pf"])
            for thr in (0, -50, -100, -200):
                suc[f"A_film_below_{-thr}Pa_mm2"] = float(np.nansum(np.where(pf < thr, dA, 0)) * 1e6)
            suc["F_suction_N"] = float(np.nansum(np.minimum(pf, 0) * dA))
        rows.append(dict(case=n, **suc, d_mm=P["d"] * 1e3, holes_mm=[[x * 1e3, y * 1e3] for x, y in P["holes"]],
                         profile=P["profile"], model=P["model"], T=P["T"], pb=P["pb"], pc=P["pin"], pout=P["pout"],
                         dp_bc=P["pb"] - P["pin"], Q=r["Q_hole_Ls"], Q_in=r["Q_inward_Ls"], Q_out=r["Q_outward_Ls"],
                         inward_fraction=r["Q_inward_Ls"] / r["Q_hole_Ls"] if r["Q_hole_Ls"] else None,
                         A_curtain_mm2=Ac * 1e6, A_curtain_in_mm2=Ai * 1e6, A_curtain_out_mm2=Ao * 1e6,
                         h_rim_in_mm=rim["h_rim_inner_mid_mm"], h_rim_out_mm=rim["h_rim_outer_mid_mm"],
                         blister_mm=r.get("blister_max_mm"), film_min=r["p_film_min_Pa"], floor_min=r["p_floor_min_Pa"],
                         subamb_mm2=r["area_film_subambient_mm2"], seat_mean=r.get("p_seat_mean_Pa"),
                         seat_in=r.get("p_seat_inner_mean_Pa"), seat_out=r.get("p_seat_outer_mean_Pa"),
                         dp_eff=dpe, Q_bracket=Ql, K3=r["Q_hole_Ls"] / Ql if Ql > 0 else None,
                         Q_bracket_seat=Qs, K3_seat=r["Q_hole_Ls"] / Qs if Qs and Qs == Qs and Qs > 0 else None,
                         fsi_dh_mm=r.get("fsi_converged_dh_mm"), history=r.get("history"), wall_s=r.get("wall_s")))
    out["cases"] = rows
    k3 = [x["K3"] for x in rows if x["K3"] and x["model"] == "kOmegaSST" and x["Q"] > 0.01]
    if k3:
        out["K3_far_field"] = dict(mean=float(np.mean(k3)), sd=float(np.std(k3)), n=len(k3))
    k3s = [x["K3_seat"] for x in rows if x["K3_seat"] and x["model"] == "kOmegaSST" and x["Q"] > 0.01]
    if k3s:
        out["K3_seat"] = dict(mean=float(np.mean(k3s)), sd=float(np.std(k3s)), n=len(k3s))
    # ---- the law a 2-D film solver should use at a hole on the footprint edge (single hole, SST)
    k3e = [x["K3"] for x in rows if x["K3"] and x["model"] == "kOmegaSST" and x["profile"] != "flat"
           and not x["case"].startswith("pair") and x["Q"] > 0.01]
    if k3e:
        out["law_for_2d"] = dict(
            formula="Q = K3 * sqrt(2*dp_eff/rho) / sqrt(1/(C_o*A_h)^2 + 1/(C_c*A_c)^2)",
            A_c="integral of the local gap h round the hole edge (rim curtain), from the 2-D solver's h field",
            dp_eff="p_b - (A_c,in*p_c + A_c,out*p_out)/A_c (curtain-weighted downstream pressure)",
            C_o=Co, C_c=Cc, K3=float(np.mean(k3e)), K3_sd=float(np.std(k3e)), n=len(k3e),
            small_curtain_limit="A_c << A_h: Q ~= K3*C_c*A_c*sqrt(2 dp_eff/rho)",
            inward_split="0 while the inner side is in contact (h_c 0.05 mm): all flow goes outward",
            pair_factor_30mm="flat h1: 0.76 per hole; straddle x0: 1.05 (within mesh error)")
    json.dump(out, open(os.path.join(a.results, "hole_law_3d.json"), "w"), indent=1, default=float)

    print("validation (3-D vs axisymmetric):")
    for v in val:
        print(f"  {v['case']:28s} Q {v['Q3d']:.3f} vs {v['Qax'] or float('nan'):.3f} L/s ({v['dQ_pct'] or float('nan'):+.1f} %)"
              f"  floor min {v['floor_min_3d']:.0f} vs {v['floor_min_ax'] or float('nan'):.0f}  film min {v['film_min_3d']:.0f}"
              + ("  DIVERGED (steady laminar, no solution)" if v["diverged"] else ""))
    print("cases:")
    print("  case                              dp   Q     in%   Ac(in/out) mm2   hrim in/out  blister  filmmin subamb  K3   K3seat")
    for x in rows:
        print(f"  {x['case']:32s} {x['dp_bc']:4.0f} {x['Q']:.3f} {100*(x['inward_fraction'] or 0):5.1f}"
              f"  {x['A_curtain_in_mm2']:6.1f}/{x['A_curtain_out_mm2']:6.1f}  {x['h_rim_in_mm']:.2f}/{x['h_rim_out_mm']:.2f}"
              f"  {x['blister_mm'] or 0:6.3f}  {x['film_min']:6.0f} {x['subamb_mm2']:6.0f}  {x['K3'] or 0:.2f}  {x['K3_seat'] or 0:.2f}")
    if k3:
        print("K3 (far-field dp) =", out["K3_far_field"], " K3 (seat dp) =", out.get("K3_seat"))

    # ---- figure: Q and blister against dp for the FSI set; curtain area history
    fsi = [x for x in rows if x["T"] > 0 and x["history"]]
    if fsi:
        fig, axs = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)
        for x in fsi:
            H = x["history"]
            axs[0].plot([h["it"] for h in H], [h.get("Ac", np.nan) for h in H], marker="o", ms=3, lw=1.5, label=x["case"])
            axs[1].plot([h["it"] for h in H], [h["Q"] for h in H], marker="o", ms=3, lw=1.5, label=x["case"])
        axs[0].set_xlabel("FSI iteration"); axs[0].set_ylabel("curtain area round the rim (mm2)")
        axs[1].set_xlabel("FSI iteration"); axs[1].set_ylabel("Q per hole (L/s)")
        axs[0].legend(fontsize=7)
        axs[0].set_title("FSI convergence: curtain area", fontsize=9); axs[1].set_title("FSI convergence: flow", fontsize=9)
        fig.savefig(os.path.join(a.results, "summary_3d.png"), dpi=110)
    print("wrote", os.path.join(a.results, "hole_law_3d.json"))


if __name__ == "__main__":
    main()
