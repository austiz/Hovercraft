"""collect.py -- table of every run in runs/ (pillow_3d), drag at mu 0.05/0.2/0.3, and maps.

    python collect.py                  # prints the table, writes results/all_runs.json
    python collect.py --map NAME[,..]  # contact / gap / pressure maps -> results/map_<NAME>.png
"""
import argparse
import glob
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
OUT = os.path.join(HERE, "results")
MUS = (0.05, 0.2, 0.3)


def footprint_shape(name):
    """contact-patch description from the fields: area, bounding box, centroid, number of patches."""
    from scipy import ndimage
    z = np.load(os.path.join(RUNS, name + "_fields.npz"))
    pc, xc = z["pc"], z["xc"] * 1e3
    cont = pc > 1.0
    lab, n = ndimage.label(cont)
    D = xc[1] - xc[0]
    out = dict(n_patches=int(n))
    # film gap where the sheet rides on air (inside the footprint h < 0.5 mm, not a hole, no contact)
    h, hole = z["h"] * 1e3, z["hole"]
    ride = np.isfinite(h) & (h < 0.5) & (hole < 0) & ~cont if hole.min() < 0 else np.isfinite(h) & (h < 0.5) & (hole == 0) & ~cont
    if ride.any():
        out["ride_gap_mm"] = dict(p10=float(np.percentile(h[ride], 10)), median=float(np.median(h[ride])),
                                  p90=float(np.percentile(h[ride], 90)), area_cm2=float(ride.sum() * (xc[1] - xc[0]) ** 2 / 100))
    if n == 0:
        return out
    X, Y = np.meshgrid(xc, xc, indexing="ij")
    F = pc * (D * 1e-3) ** 2
    out["bbox_mm"] = [float(X[cont].min()), float(X[cont].max()), float(Y[cont].min()), float(Y[cont].max())]
    out["force_centroid_mm"] = [float((F * X).sum() / F.sum()), float((F * Y).sum() / F.sum())]
    sizes = ndimage.sum(F, lab, range(1, n + 1))
    big = np.argsort(-sizes)[:6]
    pat = []
    for k in big:
        m = lab == k + 1
        pat.append(dict(F_N=float(sizes[k]), area_cm2=float(m.sum() * D * D / 100),
                        centroid_mm=[float(X[m].mean()), float(Y[m].mean())],
                        r_centroid_mm=float(np.hypot(X[m].mean(), Y[m].mean()))))
    out["patches"] = pat
    # force by radius band
    R = np.hypot(X, Y)
    out["F_by_r_mm"] = {f"{a}-{b}": float(F[(R >= a) & (R < b)].sum()) for a, b in ((0, 50), (50, 100), (100, 140), (140, 180), (180, 300))}
    return out


def row(r):
    if "error" in r:
        return None
    pad = r.get("pad") or {}
    d = dict(name=r["name"], layout=r.get("layout"), n_holes=r.get("n_holes"), hole_area_mm2=r.get("hole_area_mm2"),
             V=r["V"], W_g=r["W_g"], p_b=r["p_b_Pa"], Q=r["Q_Ls"], I=r["fan_I_A"], F_c=r["F_contact_N"],
             F_c_pad=pad.get("contact_force_N", 0.0), A_c=r["contact_area_cm2"], fp=r["footprint_area_cm2_h_lt_0.5mm"],
             gap=r.get("min_gap_film_mm"), lip=r["lip_height_mm"]["centre"], roll=r["roll_deg"], pitch=r["pitch_deg"],
             plan=[r["plan_mm"]["size_x"], r["plan_mm"]["size_y"]], conv=r["converged"], run_s=r["run_s"],
             root_r=r["root"]["r_Pa"], floats=r["floats"])
    for mu in MUS:
        d[f"drag_{mu}"] = mu * r["F_contact_N"]
    hs = r.get("holes") or []
    if hs:
        d["dp_orifice_mean"] = float(np.mean([h["dp_orifice_Pa"] for h in hs]))
        d["dp_orifice_max"] = float(np.max([h["dp_orifice_Pa"] for h in hs]))
        d["rim_gap_mean"] = float(np.mean([h["rim_gap_mean_mm"] for h in hs]))
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", default=None)
    ap.add_argument("--shape", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if a.map:
        import skirt3d_p as S
        for n in a.map.split(","):
            r = json.load(open(os.path.join(RUNS, n + ".json")))
            z = np.load(os.path.join(RUNS, n + "_fields.npz"))
            r["_fields"] = {k: z[k] for k in z.files}
            S.plot_maps(r, os.path.join(OUT, f"map_{n}.png"))
            print("map", n)
        return
    rows, errs = [], []
    for f in sorted(glob.glob(os.path.join(RUNS, "*.json"))):
        r = json.load(open(f))
        if f.endswith(".err.json"):
            errs.append(r)
            continue
        d = row(r)
        if d is None:
            errs.append(r)
            continue
        if a.shape:
            d["shape"] = footprint_shape(r["name"])
        rows.append(d)
    rows.sort(key=lambda d: d["F_c"])
    print(f"{'name':54s} {'A_h':>6s} {'p_b':>5s} {'Q':>5s} {'I':>4s} {'F_c':>6s} {'pad':>5s} {'A_c':>4s} {'fp':>4s} {'dpo':>5s} {'lip':>5s} {'roll':>5s} {'pit':>5s} conv")
    for d in rows:
        print(f"{d['name']:54s} {d['hole_area_mm2'] or 0:6.0f} {d['p_b']:5.0f} {d['Q']:5.2f} {d['I']:4.2f} {d['F_c']:6.3f} {d['F_c_pad']:5.2f} "
              f"{d['A_c']:4.0f} {d['fp']:4.0f} {d.get('dp_orifice_mean', 0):5.1f} {d['lip']:5.1f} {d['roll']:+5.2f} {d['pitch']:+5.2f} {d['conv']}")
    for e in errs:
        print("ERROR", e.get("name"), e.get("error"))
    json.dump(dict(rows=rows, errors=errs), open(os.path.join(OUT, "all_runs.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
