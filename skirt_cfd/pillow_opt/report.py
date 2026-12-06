"""report.py - collect results/*.json, add the 3-D vented-interface estimate, print the family tables,
write results/all_cases.csv and the figures.  python report.py"""
import csv
import glob
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vent3d  # noqa: E402

RES = os.path.join(HERE, "results")
FILES = ["fam12", "fam12_rerun", "fam_post", "fam_post_rerun"]


def load_all():
    rows = {}
    for nm in FILES:
        p = os.path.join(RES, nm + ".json")
        if not os.path.exists(p):
            continue
        for o in json.load(open(p)):
            if nm == "fam12" and o["status"] in ("none", "error") and o["tag"] in rows:
                continue
            o["_src"] = nm
            rows[o["tag"]] = o        # reruns overwrite
    return list(rows.values())


def fed_pocket(D):
    pad = D["pad"]
    return pad["kind"] == "rigid" and pad.get("e", 0) > 0 and pad.get("r_r", 0) > 0


def add_vent3d(o):
    b = o.get("best")
    o["F_c_v3d"] = None
    if not b or o["status"] not in ("sealed", "contact"):
        return
    D = o["design"]
    r_c = (b.get("r_c_mm") or 0) * 1e-3
    if r_c <= 0 or fed_pocket(D) or not D.get("rings"):
        o["F_c_v3d"] = b["F_c"]
        return
    if D.get("vent_contact"):
        return
    rings = [rg for rg in D["rings"] if rg.get("N", 0) > 0]
    Fv, inf = vent3d.correct(b["F_c"], b["p_b"], b["p0"], rings, r_c, h=1e-3 if r_c < 0.13 else 1.5e-3)
    o["F_c_v3d"] = max(Fv, 0.0)
    o["psi_mean"] = inf["psi_int"] / inf["A_c"]


def fam_of(tag):
    return tag.split()[0]


def table(rows, keyf=None, n=None):
    out = []
    for o in rows[:n]:
        b = o.get("best") or {}
        out.append("| " + " | ".join([
            o["tag"], o["status"],
            f"{b.get('F_c', float('nan')):.2f}" if b else "-",
            f"{o['F_c_v3d']:.2f}" if o.get("F_c_v3d") is not None else "-",
            f"{0.2*b['F_c']:.2f}" if b else "-",
            f"{b.get('h_min_mm', 0):.3f}" if b else "-",
            f"{b.get('Q_Ls', 0):.2f}" if b else "-",
            f"{b.get('p_b', 0):.0f}" if b else "-",
            f"{b.get('current_A', 0):.2f}" if b else "-",
            (f"{b['plan_mm'][0]:.0f} x {b['plan_mm'][1]:.0f}" if b and b.get("plan_mm") and b["plan_mm"][0] else "-"),
            f"{o.get('W_tot_g', 0):.0f}"]) + " |")
    return "\n".join(out)


HEAD = ("| case | state | F_c sealed (N) | F_c 3-D vented (N) | drag mu 0.2 (N) | min gap (mm) | Q (L/s) | p_b (Pa) "
        "| I (A) | plan (mm) | W (g) |\n|---|---|---|---|---|---|---|---|---|---|---|")


def figures(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
    ink, ink2, grid = "#191919", "#666666", "#e6e6e6"

    def style(ax):
        ax.set_facecolor("#ffffff")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(ink2)
        ax.tick_params(colors=ink2)
        ax.grid(True, color=grid, lw=0.6)
        ax.xaxis.label.set_color(ink)
        ax.yaxis.label.set_color(ink)
        ax.title.set_color(ink)

    # 1. F_c vs total hole area, family 1 (sealed and 3-D vented)
    f1 = [o for o in rows if fam_of(o["tag"]) == "F1" and o.get("best")]
    if f1:
        fig, ax = plt.subplots(figsize=(7.5, 4.6), facecolor="#ffffff")
        style(ax)
        for i, (lab, key) in enumerate((("sealed interface (Phase 2 convention)", "s"),
                                        ("3-D vented interface (optimistic bound)", "v"))):
            xs, ys = [], []
            for o in f1:
                A = float(o["tag"].split("A=")[1])
                xs.append(A)
                ys.append(o["best"]["F_c"] if key == "s" else (o.get("F_c_v3d") if o.get("F_c_v3d") is not None else np.nan))
            ax.scatter(xs, ys, s=22, color=C[i], label=lab, edgecolors="#ffffff", linewidths=0.6, zorder=3)
        ax.set_xscale("log")
        for yv, lab in ((0.08 / 0.2, "0.08 N drag at mu 0.2"), (0.08 / 0.05, "0.08 N drag at mu 0.05")):
            ax.axhline(yv, color=ink2, lw=1, ls="--")
            ax.text(900, yv + 0.35, "F_c for " + lab, color=ink2, fontsize=8)
        ax.set_xlabel("total hole area (mm$^2$)")
        ax.set_ylabel("floor contact force F_c (N)")
        ax.set_title("Family 1, multi-ring perforation, 9.9 V / 2730 g", fontsize=11, loc="left")
        ax.legend(frameon=False, fontsize=8, labelcolor=ink, loc="upper right")
        fig.tight_layout()
        fig.savefig(os.path.join(RES, "fig1_perforation_Fc.png"), dpi=140)
        plt.close(fig)

    # 2. caster screen: gap vs pad radius for land widths
    p = os.path.join(RES, "caster_screen.json")
    if os.path.exists(p):
        cs = [o for o in json.load(open(p)) if o["e"] == 3e-3 and o["feed"] == "4xD24@0.6"]
        fig, ax = plt.subplots(figsize=(7.5, 4.6), facecolor="#ffffff")
        style(ax)
        lands = sorted({o["land"] for o in cs})
        for i, ld in enumerate(lands):
            pts = sorted((o["r_p"] * 2e3, o["h"] * 1e3) for o in cs if o["land"] == ld)
            ax.plot([a for a, _ in pts], [b for _, b in pts], color=C[i], lw=2, marker="o", ms=5,
                    label=f"land {ld*1e3:.0f} mm")
        ax.axhline(0.2, color=ink2, lw=1, ls="--")
        ax.text(221, 0.207, "float criterion 0.2 mm", color=ink2, fontsize=8)
        ax.set_xlabel("pocket pad diameter (mm)")
        ax.set_ylabel("land gap h (mm)")
        ax.set_title("Pocket pad (air caster), lumped model, 9.9 V / 2730 g, e 3 mm, 4 x D24 feed",
                     fontsize=11, loc="left")
        ax.legend(frameon=False, fontsize=8, labelcolor=ink)
        fig.tight_layout()
        fig.savefig(os.path.join(RES, "fig2_caster_gap.png"), dpi=140)
        plt.close(fig)

    # 3. best design profile
    best = [o for o in rows if o["tag"].startswith("F5") and "V=9.9 W=2730" in o["tag"] and o.get("best")
            and o["best"].get("profile")]
    if best:
        fig, ax = plt.subplots(figsize=(7.5, 4.6), facecolor="#ffffff")
        style(ax)
        for i, o in enumerate(best[:4]):
            pr = o["best"]["profile"]
            # the profile's first sheet record at the pad rim carries gap 0 (a junction marker, not a gap): drop it
            pr = [q for q in pr if not (q[2] == 0.0 and q[1] > 100)]
            ax.plot([q[1] for q in pr], [q[2] for q in pr], color=C[i], lw=2, label=o["tag"])
        ax.set_ylim(0, 8)
        ax.set_xlabel("radius r (mm)")
        ax.set_ylabel("gap under sheet / pad (mm)")
        ax.set_title("Gap under the D250 pocket pad and sheet, full model, 9.9 V / 2730 g", fontsize=11, loc="left")
        ax.legend(frameon=False, fontsize=8, labelcolor=ink)
        fig.tight_layout()
        fig.savefig(os.path.join(RES, "fig3_best_profiles.png"), dpi=140)
        plt.close(fig)


def main():
    rows = load_all()
    for o in rows:
        add_vent3d(o)
    with open(os.path.join(RES, "all_cases.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tag", "status", "F_c_sealed_N", "F_c_vent3d_N", "drag_mu0.05", "drag_mu0.2", "drag_mu0.3",
                    "h_min_mm", "h0_mm", "r_c_mm", "Q_Ls", "p_b_Pa", "p0_Pa", "current_A", "plan_w_mm",
                    "plan_l_mm", "W_tot_g", "max_resid"])
        for o in rows:
            b = o.get("best") or {}
            w.writerow([o["tag"], o["status"], b.get("F_c"), o.get("F_c_v3d"), b.get("drag_0.05"), b.get("drag_0.2"),
                        b.get("drag_0.3"), b.get("h_min_mm"), b.get("h0_mm"), b.get("r_c_mm"), b.get("Q_Ls"),
                        b.get("p_b"), b.get("p0"), b.get("current_A"), (b.get("plan_mm") or [None])[0],
                        (b.get("plan_mm") or [None, None])[1], o.get("W_tot_g"), b.get("max_resid")])
    fams = {}
    for o in rows:
        fams.setdefault(fam_of(o["tag"]), []).append(o)
    for f, rs in sorted(fams.items()):
        ok = [o for o in rs if o.get("best")]
        fl = [o for o in ok if o["status"] == "float"]
        ab = [o for o in ok if o["status"] == "airborne_low"]
        print(f"\n## {f}: {len(rs)} cases, solved {len(ok)}, float {len(fl)}, airborne<0.2mm {len(ab)}, "
              f"none/error {len(rs)-len(ok)}")
        key = lambda o: (o["best"]["F_c"], -o["best"]["h_min_mm"])
        print(HEAD)
        print(table(sorted(ok, key=key), n=8))
        v = [o for o in ok if o.get("F_c_v3d") is not None]
        if v:
            vb = min(v, key=lambda o: o["F_c_v3d"])
            print(f"min 3-D vented F_c: {vb['F_c_v3d']:.2f} N  ({vb['tag']}, psi_mean {vb.get('psi_mean', float('nan')):.2f})")
        nf = [o for o in rs if not o.get("best")]
        if nf:
            print("unsolved:", "; ".join(o["tag"] for o in nf[:12]), "..." if len(nf) > 12 else "")
    figures(rows)


if __name__ == "__main__":
    main()
