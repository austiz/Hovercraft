"""run_donut_a.py -- the centre-tie donut on solver A (skirt3d_a_trim.py, a patched copy of sheet3d_a), four sheets.

Donut (axisym2 top 1, moved onto real rib bottoms): 4 ties at E1 = (+-13.75, +-47.63) mm, r 49.6, on the 0 deg rib
bottoms clear of the ear columns, cord L 25 mm (rib bottom z -10.84 to the sheet's inner face); 6 x D16.6 holes at
r 80 (0, 60, .. 300 deg); pad D140 (default).

Sheets: rect (480 x 470 as cut), trim (ridge + 60.4 all round = deck edge + 75 mm cut), rrect (R85 cut corners),
chamfer (dog-ears folded up and taped: free outline |x|+|y| <= 398.4 plus a stiffened 15 mm band, Et and mass x3),
rect4 (rect + 4 x D10 corner holes at (+-120, +-120)).

python run_donut_a.py --jobs 4 [--only name1,name2] [--mesh 8] [--smoke]
Results append to results/donut_a.json (+ _fields.npz, map PNGs).
"""
import argparse
import json
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sheets  # noqa: E402

RES = os.path.join(HERE, "results")
LAW = os.path.abspath(os.path.join(HERE, "..", "sheet3d_a", "results", "hole_law.json"))


def six(r, d, a0=0.0):
    return [(round(r * math.cos(math.radians(a + a0)), 3), round(r * math.sin(math.radians(a + a0)), 3), d) for a in range(0, 360, 60)]


def ties(L=25.0, x=13.75, y=47.63):
    return [(sx * x, sy * y, L) for sx in (1, -1) for sy in (1, -1)]


HOLES = six(80.0, 16.6)
CORNER4 = [(sx * 120.0, sy * 120.0, 10.0) for sx in (1, -1) for sy in (1, -1)]


def sheet_over(kind):
    if kind == "rect":
        return {}
    if kind == "trim":
        return dict(sheet_poly=sheets.trim().tolist())
    if kind == "rrect":
        return dict(sheet_poly=sheets.rrect().tolist())
    if kind == "chamfer":
        P, c = sheets.chamfer()
        return dict(sheet_poly=P.tolist(), band=dict(segments=sheets.chamfer_segments(), width_mm=15.0, factor=3.0))
    raise ValueError(kind)


T35 = [(sx * 35.0, sy * 35.0, 25.0) for sx in (1, -1) for sy in (1, -1)]           # sheet3d_a B3 ties (rejected: ear columns)
# S4: spread 4 ties on rib bottoms, clear of the M4 ear columns (+-36, 29.1)/(+-36, -22.9) and the port:
# rear pair on the 120/60 deg ribs at (+-34.87, -34.87) (r 49.3, 12.0 mm from the rear ear centres),
# front pair on the 0 deg rib y = 47.63 at x = +-34.87 (r 59.0, 18.6 mm from the front ear centres)
S4 = [(34.87, -34.87, 25.0), (-34.87, -34.87, 25.0), (34.87, 47.63, 25.0), (-34.87, 47.63, 25.0)]
D67 = [(sx * 47.63, sy * 47.63, 25.0) for sx in (1, -1) for sy in (1, -1)]           # 0 deg ribs on the diagonals, r 67.4
K73 = [(73.0, 0.0, 25.0), (-73.0, 0.0, 25.0), (0.0, 73.0, 25.0), (0.0, -73.0, 25.0)]  # dovetail key blocks


def case(name, kind, V, W, com=(3.7, -1.7, 20.1), L=25.0, extra_holes=(), tie_pts=None, holes=None):
    c = dict(name=name, V=V, W_g=W, com_mm=com, holes=(holes if holes is not None else HOLES) + list(extra_holes),
             ties=tie_pts if tie_pts is not None else ties(L), hole_law_file=LAW, verbose=1)
    c.update(sheet_over(kind))
    c["_kind"] = kind
    return c


def matrix():
    C0 = (0.0, 0.0, 20.1)
    m = [
        case("rect_11.0_2641", "rect", 11.0, 2641),
        case("rect_9.9_2730", "rect", 9.9, 2730),
        case("trim_12.2_2641", "trim", 12.2, 2641),
        case("trim_11.0_2641", "trim", 11.0, 2641),
        case("trim_9.9_2641", "trim", 9.9, 2641),
        case("trim_9.9_2730", "trim", 9.9, 2730),
        case("trim_9.9_2730_com0", "trim", 9.9, 2730, com=C0),
        case("trim_11.0_2641_com0", "trim", 11.0, 2641, com=C0),
        case("chamfer_11.0_2641", "chamfer", 11.0, 2641),
        case("chamfer_9.9_2730", "chamfer", 9.9, 2730),
        case("rect4_11.0_2641", "rect", 11.0, 2641, extra_holes=CORNER4),
        case("rect4_9.9_2730", "rect", 9.9, 2730, extra_holes=CORNER4),
        case("trim_9.9_2730_L22", "trim", 9.9, 2730, L=22.0),
        case("trim_9.9_2730_L28", "trim", 9.9, 2730, L=28.0),
        case("rrect_9.9_2730", "rrect", 9.9, 2730),
        case("trim_12.2_1700", "trim", 12.2, 1700),
        case("rect_12.2_2641", "rect", 12.2, 2641),
        case("trim_11.0_2730", "trim", 11.0, 2730),
        case("rect_9.9_2641", "rect", 9.9, 2641),
        case("rect_11.0_2730", "rect", 11.0, 2730),
        # S4 spread ties
        case("trimS4_11.0_2641", "trim", 11.0, 2641, tie_pts=S4),
        case("trimS4_9.9_2730", "trim", 9.9, 2730, tie_pts=S4),
        case("rectS4_9.9_2730", "rect", 9.9, 2730, tie_pts=S4),
        case("rectS4_11.0_2641", "rect", 11.0, 2641, tie_pts=S4),
        case("trimS4_12.2_2641", "trim", 12.2, 2641, tie_pts=S4),
        case("trimS4_9.9_2641", "trim", 9.9, 2641, tie_pts=S4),
        case("trimS4_9.9_2730_com0", "trim", 9.9, 2730, tie_pts=S4, com=(0.0, 0.0, 20.1)),
        case("trimS4_9.9_2730_L22", "trim", 9.9, 2730, tie_pts=[(x, y, 22.0) for (x, y, _) in S4]),
        case("trimS4_9.9_2730_L28", "trim", 9.9, 2730, tie_pts=[(x, y, 28.0) for (x, y, _) in S4]),
        case("chamferS4_9.9_2730", "chamfer", 9.9, 2730, tie_pts=S4),
        case("rect4S4_9.9_2730", "rect", 9.9, 2730, tie_pts=S4, extra_holes=CORNER4),
        case("trimS4_12.2_1700", "trim", 12.2, 1700, tie_pts=S4),
        case("rrectS4_9.9_2730", "rrect", 9.9, 2730, tie_pts=S4),
        case("trimD67r110_11.0_2641", "trim", 11.0, 2641, tie_pts=D67, holes=six(110.0, 16.6)),
        # diagnostics / alternatives
        case("valB3_rect_11.0_2641", "rect", 11.0, 2641, tie_pts=T35, holes=six(80.0, 16.0)),
        case("trimT35_11.0_2641", "trim", 11.0, 2641, tie_pts=T35),
        case("trimT35_9.9_2730", "trim", 9.9, 2730, tie_pts=T35),
        case("rectT35_9.9_2730", "rect", 9.9, 2730, tie_pts=T35),
        case("trimK73r110_11.0_2641", "trim", 11.0, 2641, tie_pts=K73, holes=six(110.0, 16.6)),
        case("trimK73r110_9.9_2730", "trim", 9.9, 2730, tie_pts=K73, holes=six(110.0, 16.6)),
        case("rectK73r110_9.9_2730", "rect", 9.9, 2730, tie_pts=K73, holes=six(110.0, 16.6)),
    ]
    return m


def _run(cfg):
    import skirt3d_a_trim as A
    cfg = dict(cfg)
    cfg.pop("_kind", None)
    os.makedirs(os.path.join(RES, "logs"), exist_ok=True)
    sys.stdout = open(os.path.join(RES, "logs", cfg["name"] + ".log"), "w", buffering=1)
    sys.stderr = sys.stdout
    t0 = time.time()
    try:
        r = A.solve(cfg)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return dict(name=cfg["name"], error=repr(e), run_s=time.time() - t0), None
    return A.strip(r), r["_fields"]


def smoke(cfg):
    import skirt3d_a_trim as A
    c = dict(A.CFG_DEFAULT)
    c.update({k: v for k, v in cfg.items() if k != "_kind"})
    geo = A.Geometry(c)
    mesh = A.Mesh(c, geo)
    gm = A.GlobalModel(c, geo, mesh)
    gm.initial_shape(c["H0_mm"] * 1e-3)
    X = mesh.X * 1e3
    print(cfg["name"], "kind", geo.kind, "nodes", mesh.N, "tris", mesh.M, "bbox", X[:, 0].min().round(1), X[:, 0].max().round(1),
          X[:, 1].min().round(1), X[:, 1].max().round(1), "A_att m2", round(geo.A_att, 5))
    return geo, mesh, gm


def save(results, fields):
    path = os.path.join(RES, "donut_a.json")
    old = {}
    if os.path.exists(path):
        for r in json.load(open(path))["results"]:
            old[r["name"]] = r
    for r in results:
        old[r["name"]] = r
    json.dump(dict(model="skirt3d_a_trim (sheet3d_a copy + polygon sheet, band, sector gaps)", law=LAW,
                   results=list(old.values())), open(path, "w"), indent=1, default=float)
    fp = os.path.join(RES, "donut_a_fields.npz")
    z = dict(np.load(fp)) if os.path.exists(fp) else {}
    for name, f in fields.items():
        for k, v in f.items():
            try:
                z[f"{name}__{k}"] = np.asarray(v)
            except Exception:
                pass
    np.savez_compressed(fp, **z)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", default=None)
    ap.add_argument("--skip", default=None)
    ap.add_argument("--mesh", type=float, default=8.0)
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    m = matrix()
    if a.only:
        want = a.only.split(",")
        m = [c for c in m if c["name"] in want]
    if a.skip:
        sk = a.skip.split(",")
        m = [c for c in m if c["name"] not in sk]
    for c in m:
        c["mesh_mm"] = a.mesh
    if a.smoke:
        for c in m:
            smoke(c)
        return
    t0 = time.time()
    print("running", [c["name"] for c in m], "jobs", a.jobs, flush=True)
    if a.jobs > 1 and len(m) > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(a.jobs) as pool:
            for r, f in pool.imap_unordered(_run, m, chunksize=1):
                save([r], {r["name"]: f} if f is not None else {})
                print(f"DONE {r['name']} at {time.time() - t0:.0f}s: "
                      + ("ERROR " + r["error"] if "error" in r else
                         f"F_c {r.get('F_contact_N')} Q {r.get('Q_Ls')} p_b {r.get('p_b_Pa')} worst corner {r.get('worst_corner_gap_mm')}"),
                      flush=True)
    else:
        for c in m:
            r, f = _run(c)
            save([r], {r["name"]: f} if f is not None else {})
            print(f"DONE {r['name']} at {time.time() - t0:.0f}s", flush=True)
    print("total", time.time() - t0)


if __name__ == "__main__":
    main()
