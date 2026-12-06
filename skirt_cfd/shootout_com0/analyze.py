"""analyze.py -- collects results/*.json of run_shootout.py into results/shootout.json + results/table.txt,
applies the decision rule, and draws results/contact_maps.png (all cases on one sheet).

python analyze.py
"""
import glob
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
MUS = (0.05, 0.2, 0.3, 0.4)
THRESH = {"calibratable float": 0.03, "TT-6 tolerable": 0.2, "run completes": 1.0}   # N, unverified (task text)
PILLOW3D_REF = os.path.join(HERE, "..", "pillow_3d", "runs", "P50d32r120__p0__rect__11.0V__2641g__ctr.json")

EVAL_RE = re.compile(r"(eval\d+|final) fb(\d+): p_b ([\d.]+) Pa\s+Q ([\d.]+) L/s\s+r ([+-][\d.]+).*?Fc loc/glob ([\d.]+)/([\d.]+) N")


def parse_log(name):
    p = os.path.join(RES, "logs", name + ".log")
    ev = []
    if os.path.exists(p):
        for line in open(p, encoding="utf-8", errors="replace"):
            m = EVAL_RE.search(line)
            if m:
                ev.append(dict(stage=m.group(1), fb=int(m.group(2)), p_b=float(m.group(3)), Q_Ls=float(m.group(4)),
                               r=float(m.group(5)), Fc_loc=float(m.group(6)), Fc_glob=float(m.group(7))))
    return ev


def regions(name, r):
    """contact force split by region from the saved fields."""
    fp = os.path.join(RES, name + "_fields.npz")
    if not os.path.exists(fp):
        return None
    f = np.load(fp)
    xc = f["xc"] * 1e3
    D = (xc[1] - xc[0]) * 1e-3
    pc = f["pc"]
    X, Y = np.meshgrid(xc, xc, indexing="ij")
    R = np.hypot(X, Y)
    TH = np.degrees(np.arctan2(Y, X))
    holes = [(h["x_mm"], h["y_mm"], h["d_mm"]) for h in r["holes"] if "x_mm" in h]
    near_hole = np.zeros_like(R, bool)
    for (hx, hy, hd) in holes:
        near_hole |= np.hypot(X - hx, Y - hy) < hd     # within one radius of the rim
    out = {}
    cen = R < 70.0
    dcor = np.min([np.abs((TH - a + 180) % 360 - 180) for a in (45, 135, -135, -45)], axis=0) < 22.5
    land = R >= 100.0
    masks = {
        "centre_r<70 (pad zone)": cen,
        "hole crescents (within 1 radius of a rim)": near_hole & ~cen,
        "inner annulus 70-100 (not at holes)": (~cen) & (~land) & ~near_hole,
        "corner land r>=100 (diagonal +-22.5 deg)": land & dcor & ~near_hole,
        "side land r>=100": land & ~dcor & ~near_hole,
    }
    for k, m in masks.items():
        out[k] = dict(F_N=float((pc * m).sum() * D * D), area_cm2=float(((pc > 1.0) & m).sum() * D * D * 1e4))
    return out


def classify(F):
    return {k: bool(F < v) for k, v in THRESH.items()}


def hop(r, ev):
    """Q(p_b) jump: the root bracket closed (<= 4 Pa wide) with |r| still large, or a large dQ/dp_b between
    adjacent evaluated bag pressures."""
    root = r.get("root") or {}
    E = sorted([(e["p_b"], e["Q_Ls"]) for e in (root.get("evals") or [])])
    slopes = []
    for (p1, q1), (p2, q2) in zip(E[:-1], E[1:]):
        if p2 - p1 > 0.05:
            slopes.append(((q2 - q1) / (p2 - p1), p1, p2, q1, q2))
    smax = max(slopes, key=lambda s: abs(s[0])) if slopes else None
    br = root.get("bracket_Pa") or [None, None]
    jump = bool(not root.get("converged", False) and br[0] is not None and br[1] - br[0] < 5.0)
    # steep: dQ/dp_b > 0.2 L/s per Pa with a step of >= 5 L/s (the fan's own dQ/dp is ~0.04-0.05 L/s/Pa at 9.9-12.2 V)
    steep = bool(smax is not None and abs(smax[0]) > 0.2 and abs(smax[4] - smax[3]) >= 5.0)
    return dict(bracket_Pa=br, final_r_Pa=root.get("r_Pa"), steepest_dQ_dpb_Ls_per_Pa=None if smax is None else round(smax[0], 4),
                steepest_between_pb_pb_Q_Q=None if smax is None else [round(smax[1], 1), round(smax[2], 1), round(smax[3], 3), round(smax[4], 3)],
                Q_of_pb_evals=[[round(p, 1), round(q, 3)] for p, q in E],
                bracket_closed_unconverged=jump, jump_flag=jump or steep)


def main():
    rows = []
    for fp in sorted(glob.glob(os.path.join(RES, "*.json"))):
        bn = os.path.basename(fp)
        if bn in ("shootout.json",) or bn.endswith(".err.json"):
            continue
        r = json.load(open(fp))
        name = r["name"]
        h = r["history"][-1]
        ev = parse_log(name)
        Fl, Fg = r["F_contact_N"], h["F_contact_global"]
        row = dict(name=name, design=r.get("design"), sheet=r.get("sheet_kind"), V=r["V"], W_g=r["W_g"],
                   F_c_local_N=Fl, F_c_global_N=Fg,
                   drag_local_N={str(m): round(m * Fl, 4) for m in MUS}, drag_global_N={str(m): round(m * Fg, 4) for m in MUS},
                   classes_local=classify(Fl), classes_global=classify(Fg),
                   p_b_Pa=r["p_b_Pa"], Q_Ls=r["Q_Ls"], I_A_law_unverified=r["fan_I_A"],
                   plan_mm=[r["plan_mm"]["size_x"], r["plan_mm"]["size_y"]], rule3a_ok=r.get("rule3a_ok"),
                   lip_mm=r["lip_height_mm"]["centre"], roll_deg=r["roll_deg"], pitch_deg=r["pitch_deg"],
                   worst_corner_gap_mm=r.get("worst_corner_gap_mm"), worst_side_gap_mm=r.get("worst_side_gap_mm"),
                   land_min_gap_mm=r.get("land_min_gap_mm"), min_gap_film_mm=r.get("min_gap_film_mm"),
                   sectors={k: dict(gap=v["min_gap_mm"], F=round(v["contact_N"], 3)) for k, v in r["sectors"].items()},
                   pad=r.get("pad"), tie_tension_N=r.get("tie_tension_N"),
                   contact_area_cm2=r["contact_area_cm2"], footprint_cm2=r["footprint_area_cm2_h_lt_0.5mm"],
                   regions=regions(name, r),
                   converged=r["converged"], root_r_Pa=r["root"]["r_Pa"], root_bracket_Pa=r["root"]["bracket_Pa"],
                   n_eval=r["root"]["n_eval"], time_budget_hit=r["root"].get("time_budget_hit"),
                   dr_res=(r.get("dr_final") or {}).get("res"), ptc_res=h["ptc_res"], ptc_conv=h["ptc_conv"],
                   last_deck_increment=r.get("last_deck_increment"), hop=hop(r, ev), run_s=r["run_s"],
                   n_holes=r.get("n_holes"), hole_area_mm2=r.get("hole_area_mm2"))
        rows.append(row)
    errs = []
    for fp in sorted(glob.glob(os.path.join(RES, "*.err.json"))):
        e = json.load(open(fp))
        ev = parse_log(e["name"])
        e["log_evals"] = ev
        if ev:
            e["last_eval"] = ev[-1]
        errs.append(e)
    by = {r["name"]: r for r in rows}

    # validation D vs pillow_3d
    val = None
    if "B_rect_11.0V_2641g_com0" in by and os.path.exists(PILLOW3D_REF):
        ref = json.load(open(PILLOW3D_REF))
        d = by["B_rect_11.0V_2641g_com0"]
        rl, rg = ref["F_contact_N"], ref["history"][-1]["F_contact_global"]
        val = dict(ours=dict(F_loc=d["F_c_local_N"], F_glob=d["F_c_global_N"], p_b=d["p_b_Pa"], Q=d["Q_Ls"]),
                   pillow_3d=dict(F_loc=rl, F_glob=rg, p_b=ref["p_b_Pa"], Q=ref["Q_Ls"]),
                   dev_F_loc=d["F_c_local_N"] / rl - 1, dev_F_glob=d["F_c_global_N"] / rg - 1,
                   within_30pct=bool(abs(d["F_c_local_N"] / rl - 1) <= 0.30))

    # decision rule
    dec = dict(rule="donut justified only if at BOTH 9.9 V and 11 V (2730 g, trim, COM 0): F_c(donut) <= 0.5 x min(F_c pillows) "
                    "AND F_c(donut) <= min(F_c pillows) - 0.3 N; else keep the pillow: P50d32r120 if its F_c is lowest and its "
                    "12.2 V current <= 2.0 A (law), else R12d32r110.  Applied on local F_c (global shown alongside).")
    per_v = {}
    for V in (9.9, 11.0):
        A = by.get(f"A_trim_{V:.1f}V_2730g_com0")
        B = by.get(f"B_trim_{V:.1f}V_2730g_com0")
        C = by.get(f"C_trim_{V:.1f}V_2730g_com0")
        if not (A and B and C):
            per_v[str(V)] = "incomplete"
            continue
        for key in ("F_c_local_N", "F_c_global_N"):
            best = min(B[key], C[key])
            per_v[f"{V}_{key}"] = dict(donut=A[key], P50=B[key], R12=C[key], best_pillow=best,
                                       ratio=A[key] / best if best > 0 else float("inf"), diff=best - A[key],
                                       donut_passes=bool(A[key] <= 0.5 * best and A[key] <= best - 0.3))
    dec["per_voltage"] = per_v
    ok = [per_v.get(f"{V}_F_c_local_N", {}).get("donut_passes") for V in (9.9, 11.0)]
    if None in ok:
        dec["verdict"] = "incomplete"
    elif all(ok):
        dec["verdict"] = "donut justified"
    else:
        w = by.get("B_trim_12.2V_2641g_com0")
        p50_low = all(by[f"B_trim_{V:.1f}V_2730g_com0"]["F_c_local_N"] <= by[f"C_trim_{V:.1f}V_2730g_com0"]["F_c_local_N"] for V in (9.9, 11.0))
        I = w["I_A_law_unverified"] if w else None
        dec["P50_lowest_both"] = p50_low
        dec["P50_12.2V_I_A"] = I
        if p50_low and I is not None and I <= 2.0:
            dec["verdict"] = "keep the pillow: P50d32r120"
        elif p50_low and I is None:
            dec["verdict"] = "keep the pillow: P50d32r120 (12.2 V current not computed)"
        else:
            dec["verdict"] = "keep the pillow: R12d32r110"
    json.dump(dict(solver="skirt3d_sc.py = donut_3d/skirt3d_a_trim.py + pillow_3d retry + time budget",
                   thresholds_N_unverified=THRESH, cases=rows, errors=errs, validation=val, decision=dec),
              open(os.path.join(RES, "shootout.json"), "w"), indent=1, default=float)

    L = []
    L.append(f"{'case':26s} {'Fc_loc':>6s} {'Fc_glb':>6s}  drag(loc) mu .05/.2/.3/.4      {'p_b':>5s} {'Q':>6s} {'I':>5s} "
             f"{'plan':>9s} {'lip':>5s} {'cornGap':>7s} {'pad':>5s} conv  r_Pa   bracket     hop")
    for r in rows:
        dr = "/".join(f"{v:.3f}" for v in r["drag_local_N"].values())
        L.append(f"{r['name']:26s} {r['F_c_local_N']:6.3f} {r['F_c_global_N']:6.3f}  {dr:28s} {r['p_b_Pa']:5.0f} {r['Q_Ls']:6.2f} "
                 f"{r['I_A_law_unverified']:5.2f} {r['plan_mm'][0]:4.0f}x{r['plan_mm'][1]:4.0f} {r['lip_mm']:5.1f} "
                 f"{(r['worst_corner_gap_mm'] if r['worst_corner_gap_mm'] is not None else float('nan')):7.3f} "
                 f"{((r['pad'] or {}).get('contact_force_N', 0.0)):5.2f} {str(r['converged'])[0]}  {r['root_r_Pa']:+6.1f} "
                 f"{r['root_bracket_Pa'][0]:5.0f}-{r['root_bracket_Pa'][1]:5.0f} {r['hop']['jump_flag']}")
    L.append("")
    for r in rows:
        L.append(r["name"] + " regions: " + ", ".join(f"{k} {v['F_N']:.3f} N" for k, v in (r["regions"] or {}).items() if v["F_N"] > 0.005))
        L.append("    sectors: " + ", ".join(f"{k} gap {v['gap'] if v['gap'] is None else round(v['gap'], 3)} F {v['F']}" for k, v in r["sectors"].items()))
        L.append("    classes(local): " + ", ".join(f"{k}={v}" for k, v in r["classes_local"].items()) +
                 f"   time budget hit {r['time_budget_hit']}, n_eval {r['n_eval']}, dr_res {r['dr_res']}, ptc_res {r['ptc_res']}")
    for e in errs:
        L.append(f"ERROR {e['name']}: {e['error']}  last eval {e.get('last_eval')}")
    if val:
        L.append(f"\nVALIDATION D: ours F_loc {val['ours']['F_loc']:.3f} / glob {val['ours']['F_glob']:.3f}, p_b {val['ours']['p_b']:.0f}, Q {val['ours']['Q']:.2f}"
                 f"  vs pillow_3d F_loc {val['pillow_3d']['F_loc']:.3f} / glob {val['pillow_3d']['F_glob']:.3f}, p_b {val['pillow_3d']['p_b']:.0f}, Q {val['pillow_3d']['Q']:.2f}"
                 f"  -> dev {100 * val['dev_F_loc']:+.0f} % local, within 30 %: {val['within_30pct']}")
    L.append("\nDECISION: " + json.dumps(dec, indent=1, default=float))
    open(os.path.join(RES, "table.txt"), "w").write("\n".join(L))
    print("\n".join(L))

    # combined contact maps
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.colors import LogNorm
        n = len(rows)
        if n:
            nc = min(4, n)
            nr = int(math.ceil(n / nc))
            fig, axs = plt.subplots(nr, nc, figsize=(4.2 * nc, 4.4 * nr), squeeze=False)
            for ax, r in zip(axs.ravel(), rows):
                f = np.load(os.path.join(RES, r["name"] + "_fields.npz"))
                xc = f["xc"] * 1e3
                ext = [xc[0], xc[-1], xc[0], xc[-1]]
                h = np.where(np.isfinite(f["h"]), f["h"], np.nan) * 1e3
                ax.imshow(np.clip(h, 1e-2, 30).T, origin="lower", extent=ext, norm=LogNorm(1e-2, 30), cmap="Greys_r")
                pc = np.where(f["pc"] > 1.0, f["pc"], np.nan)
                ax.imshow(pc.T, origin="lower", extent=ext, cmap="autumn", alpha=0.9)
                js = json.load(open(os.path.join(RES, r["name"] + ".json")))
                for hl in js["holes"]:
                    if "x_mm" in hl:
                        ax.add_patch(plt.Circle((hl["x_mm"], hl["y_mm"]), hl["d_mm"] / 2, fill=False, ec="c", lw=0.7))
                for t in js.get("ties_mm") or []:
                    ax.plot(t[0], t[1], "b+", ms=7)
                ax.set_xlim(-200, 200); ax.set_ylim(-200, 200); ax.set_aspect("equal")
                ax.set_title(f"{r['name']}\nF_c {r['F_c_local_N']:.2f} N (glob {r['F_c_global_N']:.2f}), Q {r['Q_Ls']:.1f}", fontsize=8)
                ax.tick_params(labelsize=7)
            for ax in axs.ravel()[n:]:
                ax.axis("off")
            fig.suptitle("contact (orange/red) over gap (grey, log 0.01-30 mm); cyan holes, blue + ties", fontsize=9)
            fig.tight_layout()
            fig.savefig(os.path.join(RES, "contact_maps.png"), dpi=110)
    except Exception as e:
        print("combined plot failed", e)


if __name__ == "__main__":
    main()
