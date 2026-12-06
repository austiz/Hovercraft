"""sheets.py -- free-sheet outlines for the donut_3d runs (mm, sheet coordinates = deck xy when flat).

The free sheet is the cut sheet minus the 13 mm wrap that goes up the 10.84 mm lip and round the ridge.
Every outline here is convex and counter-clockwise.

  rect     480 x 470 as cut today: free 454 x 444 (sheet3d_a/b's own rectangle path is used for it)
  trim     ridge outline offset by F_FREE = 60.4 mm all round (even free length).  Cut line on the real sheet
           = the free outline + 13 mm wrap = ridge + 73.4 = deck edge (deck_edge_2d) offset by 75.0 mm.
  rrect    simple-to-cut approximation: the 480 x 470 rectangle with its corners rounded, R 85 cut (R 72 free)
  chamfer  uncut rectangle, each dog-ear folded up along a straight 45 deg line and taped into the wrap,
           placed so the free length on the diagonal is also 60.4 mm

python sheets.py   prints the numbers and writes results/cut_shapes.json + results/cut_shapes.png
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.join(HERE, "..", "research")
F_FREE = 60.4      # mm, free length past the ridge at mid-side of today's 480 x 470 sheet
WRAP = 13.0        # mm, sheet taped up the lip and round the ridge (sheet3d_a/b assumption)
RIDGE_OUT = 1.6    # mm, ridge = deck edge offset by LIP_RIDGE


def ridge():
    g = json.load(open(os.path.join(RESEARCH, "geometry_spec.json")))
    return np.array(g["deck"]["ridge_outline_polyline"]["points"], float)


def deck_edge():
    g = json.load(open(os.path.join(RESEARCH, "geometry_spec.json")))
    return np.array(g["deck"]["edge_polyline"]["points"], float)


def offset_convex(P, F, dphi_deg=3.0):
    """exact outward offset (Minkowski with a disc) of a CCW convex polyline polygon."""
    n = len(P)
    E = np.roll(P, -1, axis=0) - P
    N = np.c_[E[:, 1], -E[:, 0]]
    N /= np.linalg.norm(N, axis=1)[:, None]
    out = []
    for i in range(n):
        a0 = math.atan2(N[i - 1, 1], N[i - 1, 0])
        a1 = math.atan2(N[i, 1], N[i, 0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        if da <= 0:
            nn = N[i - 1] + N[i]
            nn /= np.linalg.norm(nn)
            out.append(P[i] + F * nn)
            continue
        m = max(1, int(math.ceil(math.degrees(da) / dphi_deg)))
        for k in range(m + 1):
            a = a0 + da * k / m
            out.append(P[i] + F * np.array([math.cos(a), math.sin(a)]))
    Q = np.array(out)
    keep = [0]
    for k in range(1, len(Q)):
        if np.linalg.norm(Q[k] - Q[keep[-1]]) > 0.5:
            keep.append(k)
    return Q[keep]


def check_convex(P):
    E = np.roll(P, -1, axis=0) - P
    cr = E[:, 0] * np.roll(E, -1, axis=0)[:, 1] - E[:, 1] * np.roll(E, -1, axis=0)[:, 0]
    return float(cr.min())


def trim(F=F_FREE):
    return offset_convex(ridge(), F)


def rrect(R_free=72.0, ax=227.0, ay=222.0, dphi_deg=3.0):
    pts = []
    for (cx, cy, a0) in ((ax - R_free, ay - R_free, 0), (-ax + R_free, ay - R_free, 90),
                         (-ax + R_free, -ay + R_free, 180), (ax - R_free, -ay + R_free, 270)):
        m = int(90 / dphi_deg)
        for k in range(m + 1):
            a = math.radians(a0 + 90 * k / m)
            pts.append((cx + R_free * math.cos(a), cy + R_free * math.sin(a)))
    return np.array(pts)


def chamfer_c(F=F_FREE):
    R = ridge()
    return float((R[:, 0] + R[:, 1]).max() + F * math.sqrt(2)), R


def chamfer(F=F_FREE, ax=227.0, ay=222.0):
    c, _ = chamfer_c(F)
    # corner cut |x| + |y| = c; vertices CCW
    pts = [(ax, -(c - ax)), (ax, c - ax), (c - ay, ay), (-(c - ay), ay), (-ax, c - ax), (-ax, -(c - ax)),
           (-(c - ay), -ay), (c - ay, -ay)]
    return np.array(pts, float), c


def chamfer_segments(F=F_FREE, ax=227.0, ay=222.0):
    P, c = chamfer(F, ax, ay)
    return [[*P[1], *P[2]], [*P[3], *P[4]], [*P[5], *P[6]], [*P[7], *P[0]]]


def free_length(poly, n_ang=360):
    """free length past the ridge along the ridge's outward normal at each ridge point: distance from the
    ridge point to the outline along its normal (convex outline).  Returns angle (deg) and length."""
    R = ridge()
    E = np.roll(R, -1, axis=0) - np.roll(R, 1, axis=0)
    N = np.c_[E[:, 1], -E[:, 0]]
    N /= np.linalg.norm(N, axis=1)[:, None]
    A = poly
    B = np.roll(A, -1, axis=0)
    e = B - A
    ne = np.c_[e[:, 1], -e[:, 0]]
    ne /= np.linalg.norm(ne, axis=1)[:, None]
    c = (ne * A).sum(1)
    L = []
    for P, u in zip(R, N):
        nu = ne @ u
        t = np.where(nu > 1e-12, (c - ne @ P) / np.where(nu > 1e-12, nu, 1), np.inf)
        L.append(t.min())
    ang = np.degrees(np.arctan2(R[:, 1], R[:, 0]))
    return ang, np.array(L)


def rect_poly(ax=227.0, ay=222.0):
    return np.array([(ax, -ay), (ax, ay), (-ax, ay), (-ax, -ay)], float)


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = {}
    R = ridge()
    T = trim()
    C, c = chamfer()
    RR = rrect()
    for nm, P in (("rect", rect_poly()), ("trim", T), ("rrect", RR), ("chamfer", C)):
        ang, L = free_length(P)
        diag = [L[np.argmin(np.abs(((ang - a) + 180) % 360 - 180))] for a in (45, 135, -135, -45)]
        out[nm] = dict(free_len_min=float(L.min()), free_len_max=float(L.max()), free_len_diag=[float(v) for v in diag],
                       free_len_mid=[float(L[np.argmin(np.abs(ang))]), float(L[np.argmin(np.abs(ang - 90))])],
                       bbox=[float(P[:, 0].min()), float(P[:, 1].min()), float(P[:, 0].max()), float(P[:, 1].max())],
                       convexity_min_cross=check_convex(P), n_vertices=len(P))
        print(f"{nm:8s} free length min {L.min():6.1f} max {L.max():6.1f}  diag {np.round(diag, 1)}  bbox {np.round(out[nm]['bbox'], 1)}")
    # cut lines on the real sheet (free outline + wrap), in deck coordinates
    cut_trim = offset_convex(deck_edge(), RIDGE_OUT + F_FREE + WRAP)
    out["cut_trim_deck_edge_offset_mm"] = RIDGE_OUT + F_FREE + WRAP
    out["cut_trim_bbox"] = [float(cut_trim[:, 0].min()), float(cut_trim[:, 1].min()), float(cut_trim[:, 0].max()), float(cut_trim[:, 1].max())]
    # radius per angle of the trimmed cut line (sheet centre = deck centre)
    angs = np.arange(0, 91, 5)
    th = np.degrees(np.arctan2(cut_trim[:, 1], cut_trim[:, 0]))
    r = np.hypot(cut_trim[:, 0], cut_trim[:, 1])
    o = np.argsort(th)
    out["cut_trim_radius_per_angle_q1"] = {int(a): float(np.interp(a, th[o], r[o])) for a in angs}
    # how far the trimmed cut line is inside the 480 x 470 rectangle corner, along the diagonal
    q1 = cut_trim[(cut_trim[:, 0] > 0) & (cut_trim[:, 1] > 0)]
    k = np.argmin(np.abs(np.degrees(np.arctan2(q1[:, 1] - 235.0 + 0, q1[:, 0] - 240.0)) + 135))
    corner = np.array([240.0, 235.0])
    dd = np.linalg.norm(q1 - corner, axis=1)
    out["cut_trim_corner_setback_mm"] = float(dd.min())
    # where the trimmed cut leaves the rectangle sides (setback > 0.5 mm)
    sx = q1[(q1[:, 1] < 200)]
    out["cut_trim_points_q1_every_10mm"] = [[round(float(x), 1), round(float(y), 1)] for (x, y) in q1[::max(1, len(q1) // 40)]]
    out["chamfer_c_free"] = c
    out["chamfer_cut_c_sheet"] = c + WRAP * math.sqrt(2)
    out["chamfer_fold_line_q1_sheet"] = [[240.0, out["chamfer_cut_c_sheet"] - 240.0], [out["chamfer_cut_c_sheet"] - 235.0, 235.0]]
    out["chamfer_leg_from_corner_mm"] = [235.0 - (out["chamfer_cut_c_sheet"] - 240.0), 240.0 - (out["chamfer_cut_c_sheet"] - 235.0)]
    out["rrect_cut_R_mm"] = 72.0 + WRAP
    out["trim_poly_free_mm"] = T.round(2).tolist()
    out["cut_trim_poly_sheet_mm"] = cut_trim.round(2).tolist()
    json.dump(out, open(os.path.join(HERE, "results", "cut_shapes.json"), "w"), indent=1)
    print("cut line = deck edge offset", out["cut_trim_deck_edge_offset_mm"], "bbox", np.round(out["cut_trim_bbox"], 1))
    print("trim corner setback from the 480x470 corner", round(out["cut_trim_corner_setback_mm"], 1))
    print("cut radius per angle (q1)", {k: round(v, 1) for k, v in out["cut_trim_radius_per_angle_q1"].items()})
    print("chamfer: free c", round(c, 1), "sheet fold line x+y =", round(out["chamfer_cut_c_sheet"], 1),
          "legs from corner", np.round(out["chamfer_leg_from_corner_mm"], 1))
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 2, figsize=(13, 6.2))
        E = deck_edge()
        for a in ax:
            a.plot(*np.vstack([E, E[:1]]).T, "k-", lw=1, label="deck edge")
            a.plot(*np.vstack([R, R[:1]]).T, "k--", lw=0.7, label="ridge (tape line)")
            a.plot([-240, 240, 240, -240, -240], [-235, -235, 235, 235, -235], "C7-", lw=1, label="480 x 470 sheet as cut")
            a.plot(*np.vstack([cut_trim, cut_trim[:1]]).T, "C3-", lw=1.5, label="trim cut: deck edge + 75 mm")
            cs = out["chamfer_cut_c_sheet"]
            for sx in (1, -1):
                for sy in (1, -1):
                    a.plot([sx * 240, sx * (cs - 235)], [sy * (cs - 240), sy * 235], "C0-", lw=1.2)
            a.set_aspect("equal"); a.grid(alpha=0.3)
        ax[0].plot([], [], "C0-", label="fold line (chamfer, option iii)")
        ax[0].legend(loc="center", fontsize=8)
        ax[0].set_title("sheet cut lines (mm, deck frame)")
        ax[1].set_xlim(120, 250); ax[1].set_ylim(115, 245)
        ax[1].set_title("one corner")
        fig.tight_layout()
        fig.savefig(os.path.join(HERE, "results", "cut_shapes.png"), dpi=110)
    except Exception as e:
        print("plot failed", e)


if __name__ == "__main__":
    main()
