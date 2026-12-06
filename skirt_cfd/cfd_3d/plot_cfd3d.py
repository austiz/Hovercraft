"""skirt_cfd/cfd_3d/plot_cfd3d.py: slice PNGs + summary table from the 3-D runs (Windows python).

    python skirt_cfd/cfd_3d/plot_cfd3d.py [--results skirt_cfd/cfd_3d/results] [--only name1,name2]

For each results/<case>/maps.npz writes results/<case>/<case>.png:
  (a) plan view of the gap h (mm, log colour) with the hole and the h0 contact line,
  (b) plan view of the film / gap-top pressure p_f (Pa, diverging about 0, sub-ambient blue),
  (c) the x-z slice through the hole centre plane (y = first cell row): static p,
  (d) same slice, |U|,
  (e) centre-line profiles h(x), h0(x), p_f(x) at y = 0.
Writes results/summary_3d.json (one row per case).  Run time ~2 s a case.
"""
import argparse, glob, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, TwoSlopeNorm

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUTED = "#222222", "#6b6b6b"


def plot_case(cdir):
    name = os.path.basename(cdir)
    m = np.load(os.path.join(cdir, "maps.npz"))
    R = json.load(open(os.path.join(cdir, "result.json")))
    P = R["params"]
    X, Y = m["X"] * 1e3, m["Y"] * 1e3
    hn, h0 = m["hn"] * 1e3, m["h0n"] * 1e3
    pf = m["pf"]
    hole = m["hole"]
    fig = plt.figure(figsize=(13, 9.5), constrained_layout=True)
    gs = fig.add_gridspec(3, 2, height_ratios=[1.15, 1, 0.9])
    # mirror y for display
    Yf = np.concatenate([-Y[::-1], Y[1:]])
    hf = np.concatenate([hn[:, ::-1], hn[:, 1:]], 1)
    ax = fig.add_subplot(gs[0, 0])
    pc = ax.pcolormesh(X, Yf, hf.T, norm=LogNorm(vmin=max(hf.min(), 1e-3), vmax=max(hf.max(), 0.1)), cmap="Blues_r", shading="gouraud")
    fig.colorbar(pc, ax=ax, label="gap h (mm)")
    ax.contour(X, Yf, (hf - np.concatenate([h0[:, ::-1], h0[:, 1:]], 1)).T, levels=[0.02, 0.1, 0.3], colors="#c2410c", linewidths=1)
    th = np.linspace(0, 2 * np.pi, 200)
    r = P["d"] * 1e3 / 2
    for hx, hy in P["holes"]:
        for sgn in (1, -1):
            ax.plot(hx * 1e3 + r * np.cos(th), sgn * hy * 1e3 + r * np.sin(th), color=INK, lw=1)
    ax.axvline(0, color=MUTED, lw=0.8, ls="--")
    ax.set_aspect("equal"); ax.set_xlabel("x (mm), + = outward"); ax.set_ylabel("y (mm)")
    ax.set_title("gap h; orange = blister h - h0 at 0.02/0.1/0.3 mm; dashed = far-field contact line", fontsize=9)
    ax = fig.add_subplot(gs[0, 1])
    pff = np.concatenate([pf[:, ::-1], pf], 1)
    pff = np.where(np.concatenate([hole[:, ::-1], hole], 1), np.nan, pff)
    vmax = max(P["pb"], 1.0)
    vmin = min(np.nanmin(pff), -1.0)
    pc = ax.pcolormesh(X, Yf, pff.T, cmap="RdBu_r", norm=TwoSlopeNorm(0, vmin, vmax), shading="flat")
    fig.colorbar(pc, ax=ax, label="p under the film (Pa gauge)")
    for hx, hy in P["holes"]:
        for sgn in (1, -1):
            ax.plot(hx * 1e3 + r * np.cos(th), sgn * hy * 1e3 + r * np.sin(th), color=INK, lw=1)
    ax.set_aspect("equal"); ax.set_xlabel("x (mm)")
    ax.set_title(f"film pressure; p_b={P['pb']:.0f}, inner p_c={P['pin']:.0f}, outer {P['pout']:.0f} Pa (hole blank)", fontsize=9)
    # slices
    sx, sz, sp, sU = m["sx"] * 1e3, m["sz"] * 1e3, m["sp"], np.linalg.norm(m["sU"], axis=1)
    hx0 = P["holes"][0][0] * 1e3
    near = np.abs(X - hx0) < 1.5 * r
    zlim = float(np.clip(1.6 * hn[near, 0].max(), 1.0, 12.0))
    win = (sx > hx0 - 2.2 * r) & (sx < hx0 + 2.2 * r) & (sz < zlim)
    for k, (val, lab, cmap) in enumerate([(sp, "p (Pa)", "RdBu_r"), (sU, "|U| (m/s)", "viridis")]):
        ax = fig.add_subplot(gs[1, k])
        if win.sum() > 10:
            norm = TwoSlopeNorm(0, min(val[win].min(), -1), max(val[win].max(), 1)) if k == 0 else None
            sc = ax.tricontourf(sx[win], sz[win], val[win], levels=40, cmap=cmap, norm=norm)
            fig.colorbar(sc, ax=ax, label=lab)
        ax.set_xlabel("x (mm)"); ax.set_ylabel("z (mm)")
        ax.set_title(f"x-z slice at y = 0 (hole centre plane): {lab}", fontsize=9)
    ax = fig.add_subplot(gs[2, :])
    ax.plot(X, hn[:, 0], color="#1d4ed8", lw=2, label="h (y=0)")
    ax.plot(X, h0[:, 0], color=MUTED, lw=1.2, ls="--", label="h0 far field")
    ax.set_yscale("log"); ax.set_ylabel("gap (mm)"); ax.set_xlabel("x (mm)")
    ax2 = ax.twinx()
    xc = 0.5 * (X[1:] + X[:-1])
    p0 = np.where(hole[:, 0], np.nan, pf[:, 0])
    ax2.plot(xc, p0, color="#c2410c", lw=1.5, label="p_f (y=0)")
    ax2.axhline(0, color=MUTED, lw=0.6)
    ax2.set_ylabel("p_f (Pa)")
    ax.legend(loc="upper left", fontsize=8); ax2.legend(loc="upper right", fontsize=8)
    Q = R.get("Q_hole_Ls", float("nan"))
    ax.set_title(f"{name}: Q/hole {Q:.3f} L/s, inward {R.get('Q_inward_Ls', 0):.4f}, outward {R.get('Q_outward_Ls', 0):.3f},"
                 f" blister max {R.get('blister_max_mm', 0):.3f} mm, film p min {R.get('p_film_min_Pa', 0):.0f} Pa", fontsize=9)
    fig.savefig(os.path.join(cdir, name + ".png"), dpi=110)
    plt.close(fig)
    row = {k: v for k, v in R.items() if k not in ("params", "history")}
    row["d_mm"] = P["d"] * 1e3; row["pb"] = P["pb"]; row["pin"] = P["pin"]; row["pout"] = P["pout"]
    row["T"] = P["T"]; row["model"] = P["model"]; row["profile"] = P["profile"]; row["holes_mm"] = [[a * 1e3, b * 1e3] for a, b in P["holes"]]
    row["history"] = R.get("history")
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", default=os.path.join(HERE, "results"))
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    rows = []
    for cdir in sorted(glob.glob(os.path.join(a.results, "*"))):
        if not os.path.exists(os.path.join(cdir, "maps.npz")):
            continue
        if a.only and os.path.basename(cdir) not in a.only.split(","):
            continue
        try:
            rows.append(plot_case(cdir))
            print("plotted", os.path.basename(cdir))
        except Exception as e:  # noqa
            print("FAILED", cdir, e)
    if not a.only:
        json.dump(rows, open(os.path.join(a.results, "summary_3d.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
