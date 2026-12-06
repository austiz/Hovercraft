"""plot_shapes.py -- draw the inflated film's cross-section for the pad-height x bag-height sweep.

Re-shoots each solved case of run_tied_opt.py (results/<case>.json, best_x) through
../axisym2/axisym2.py and draws the film from the pad's screws out to the lip, the deck's underside
and the pillar.  Half a cross-section, centre on the left; both axes in mm at the same scale, so
the shapes are true.  The deck is the model's round equivalent (lip at r 181 mm), not the real
330 x 320 outline.

python plot_shapes.py [--v 12.2]     ->  results/shapes_<V>V.png
"""
import argparse
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "axisym2")))
sys.path.insert(0, HERE)
import axisym2 as A
import run_tied_opt as R

INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
SERIES = ["#257de0", "#f47230", "#00b894"]      # categorical slots 1-3, fixed order (validated)
AS_BUILT = (25.0, 60.4)                         # SKP_DROP, free film at the +75 mm cut


def meridian(name):
    """(r, z) mm along the film from the screws' circle to the lip, plus the solved numbers."""
    f = os.path.join(R.RES, name + ".json")
    if not os.path.exists(f):
        return None
    d = json.load(open(f))
    if d.get("status") != "float":
        return None
    P = A.derived(dict(A.default_config(), **R.cases()[name]))
    y, info = A.shoot(np.array(d["best_x"]), P, want_profile=True)
    r = np.concatenate([Y[0] for zone, t, Y in info["segs"]]) * 1e3
    z = np.concatenate([Y[1] for zone, t, Y in info["segs"]]) * 1e3
    return r, z, d["best"], P


def panel(ax, V, picks, title):
    ax.axhline(0, color=INK2, lw=1.2)
    ax.text(2, -2.5, "floor", color=INK2, fontsize=8, va="top")
    drawn = 0
    for colour, (Lt, slack, label) in zip(SERIES, picks):
        m = meridian(f"L{Lt:g}_s{slack:g}_d25_thin_{V:g}V")
        if m is None:
            ax.plot([], [], color=colour, lw=2, label=f"{label}: no solution found")
            continue
        r, z, b, P = m
        H, c = b["H_mm"], b["centre_clear_mm"]
        rt, Ra = P["r_t"] * 1e3, P["R_a"] * 1e3
        built = (Lt, slack) == AS_BUILT
        ax.plot(np.r_[0, rt, r], np.r_[c, c, z], color=colour, lw=2.6 if built else 1.8, solid_capstyle="round",
                label=f"{label}{' (as built)' if built else ''}: lip {H:.0f} mm up, pad {c:.0f} mm clear, "
                      f"{b['Q_Ls']:.1f} L/s, {b['current_A']:.2f} A")
        ax.plot([0, Ra], [H, H], color=colour, lw=1, alpha=0.55)             # the deck's underside (rib bottoms)
        ax.plot([rt, rt], [c, H], color=colour, lw=1, alpha=0.55)             # the pillar
        ax.plot([Ra], [H], "o", color=colour, ms=5, mec="white", mew=1)       # the lip
        drawn += 1
    ax.plot([95 - 12.5, 95 + 12.5], [-6, -6], color=INK2, lw=3, solid_capstyle="butt")
    ax.text(95, -8, "air hole", color=INK2, fontsize=8, ha="center", va="top")
    ax.plot([70, 70], [-4.5, -7.5], color=INK2, lw=1)
    ax.text(70, -8, "pad rim", color=INK2, fontsize=8, ha="right", va="top")
    ax.set_title(title, loc="left", fontsize=10.5, color=INK, pad=6)
    ax.set_aspect("equal")
    ax.set_xlim(0, 205)
    ax.set_ylim(-16, 72)
    ax.set_yticks([0, 20, 40, 60])
    ax.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=INK2, labelsize=8, length=0)
    ax.set_ylabel("height above the floor, mm", color=INK2, fontsize=8.5)
    leg = ax.legend(loc="upper left", bbox_to_anchor=(0.0, -0.2), frameon=False, fontsize=8.5, labelcolor=INK,
                    handlelength=1.6, borderaxespad=0)
    return drawn


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--v", type=float, default=12.2)
    a = ap.parse_args()
    fig, axes = plt.subplots(2, 1, figsize=(9, 9.2), dpi=150)
    fig.patch.set_facecolor("white")
    n = panel(axes[0], a.v, [(15.0, 60.4, "pillar 15 mm"), (25.0, 60.4, "pillar 25 mm"), (35.0, 60.4, "pillar 35 mm")],
              "Pad height: the pillar's length, with the film as cut (60 mm free)")
    n += panel(axes[1], a.v, [(25.0, 50.0, "50 mm free film"), (25.0, 60.4, "60 mm free film"), (25.0, 70.0, "70 mm free film")],
               "Bag height: the free film below the lip, with the 25 mm pillar")
    axes[1].set_xlabel("distance from the craft's centre, mm", color=INK2, fontsize=8.5)
    fig.suptitle(f"Tied skirt centre: the inflated film in cross-section at {a.v:g} V, 2730 g", x=0.07, ha="left",
                 fontsize=12.5, color=INK, y=0.985)
    fig.text(0.07, 0.955, "Axisymmetric membrane model (simulated, not bench-tested). Thin lines: the deck's underside and "
             "the pillar. Dot: the lip.", fontsize=8.5, color=INK2, ha="left")
    fig.subplots_adjust(left=0.07, right=0.98, top=0.9, bottom=0.14, hspace=0.75)
    out = os.path.join(R.RES, f"shapes_{a.v:g}V.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out, f"({n} shapes)")


if __name__ == "__main__":
    main()
