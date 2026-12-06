"""run_set.py -- pillow optimiser driver for skirt3d_p.py (pillow_3d).

    python run_set.py --list                 # layouts and sets
    python run_set.py SET [--jobs 4]         # run every case of SET, skip ones already in runs/
    python run_set.py --case NAME            # one case (name syntax below), verbose

Case name syntax:  <layout>__<pad>__<sheet>__<V>V__<mass>g__<com>[__m<mesh>g<grid>]
  layout : key of LAYOUTS
  pad    : p0 (none) | p140 | p140h (pad with the layout's holes through it) | p250 ...
  sheet  : rect (48 x 47 as built, corners crammed) | trim (corners cut R89, crammed) |
           even (corners cut R89, gathered evenly) | trimR<mm>
  com    : off (3.7, -1.7) | ctr (0, 0)
Each result is written to runs/<name>.json (+ runs/<name>_fields.npz).  Centre is never tied.
"""
import argparse
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")


def ring(N, r, d, a0=0.0):
    return [(round(r * math.cos(math.radians(a0 + 360.0 * k / N)), 3), round(r * math.sin(math.radians(a0 + 360.0 * k / N)), 3), d) for k in range(N)]


def hexgrid(pitch, d, rmax, rmin=0.0):
    out = []
    dy = pitch * math.sqrt(3) / 2
    nrow = int(rmax / dy) + 1
    for j in range(-nrow, nrow + 1):
        y = j * dy
        off = pitch / 2 if j % 2 else 0.0
        for i in range(-int(rmax / pitch) - 2, int(rmax / pitch) + 3):
            x = i * pitch + off
            r = math.hypot(x, y)
            if rmin <= r <= rmax:
                out.append((round(x, 3), round(y, 3), d))
    return out


def sqgrid(pitch, d, half):
    n = int(half / pitch)
    return [(i * pitch, j * pitch, d) for i in range(-n, n + 1) for j in range(-n, n + 1)]


LAYOUTS = {
    # as built
    "B1": [(-100.0, 0.0, 24.0), (100.0, 0.0, 24.0)],
    # rings
    "R4d24r100": ring(4, 100, 24),
    "R4d24r100x": ring(4, 100, 24, 45),            # on the diagonals
    "R6d24r100": ring(6, 100, 24),
    "R8d24r100": ring(8, 100, 24),
    "R12d24r100": ring(12, 100, 24),
    "R8d24r130": ring(8, 130, 24),
    "R12d16r100": ring(12, 100, 16),
    "R8d40r100": ring(8, 100, 40),
    "R12d32r110": ring(12, 110, 32),
    # diagonals: holes where the sheet has the most free length
    "D4d30r140": ring(4, 140, 30, 45),
    "D8d24r120_150": ring(4, 120, 24, 45) + ring(4, 150, 24, 45),
    # multi ring
    "M6r50_12r110d20": ring(6, 50, 20) + ring(12, 110, 20, 15),
    "M1c_8r80_16r130d16": [(0.0, 0.0, 16.0)] + ring(8, 80, 16) + ring(16, 130, 16, 11.25),
    # centre holes (open bottom)
    "C1d80": [(0.0, 0.0, 80.0)],
    "C1d113": [(0.0, 0.0, 113.0)],
    "C1d113_R8d24r120": [(0.0, 0.0, 113.0)] + ring(8, 120, 24, 22.5),
    # distributed perforation
    "P30d14r100": hexgrid(30, 14, 100),            # ~ 43 holes
    "P30d14r130": hexgrid(30, 14, 130),
    "P40d24r110": hexgrid(40, 24, 110),
    "P40d24r140": hexgrid(40, 24, 140),
    "P40d20r110": hexgrid(40, 20, 110),
    "P50d26r120": hexgrid(50, 26, 120),
    "P50d32r120": hexgrid(50, 32, 120),
    "P25d10r120": hexgrid(25, 10, 120),
    # set B: fill the bare diagonals of P50d32r120 (where its contact was), square grids, bigger holes
    "P50d32r120x": hexgrid(50, 32, 120) + ring(4, 118, 28, 45),
    "P50d36r120": hexgrid(50, 36, 120),
    "P50d32r135": hexgrid(50, 32, 135),
    "P50d28r120x": hexgrid(50, 28, 120) + ring(4, 118, 28, 45),
    "S50d32": sqgrid(50, 32, 100),
    "S50d28": sqgrid(50, 28, 100),
    "S45d28": sqgrid(45, 28, 90),
    "S50d24": sqgrid(50, 24, 100),
    # set D: same 19 x D32 holes as P50d32r120 but a round outer envelope (contact sat in the hex's 4 notches)
    "H7R12d32r100": hexgrid(50, 32, 55) + ring(12, 100, 32, 15),
}


def area(lay):
    return sum(math.pi * d * d / 4 for (_, _, d) in lay)


def parse(name):
    parts = name.split("__")
    lay, pad, sheet, V, mass, com = parts[:6]
    mesh, grid = 8.0, 2.0
    if len(parts) > 6:
        t = parts[6]
        assert t[0] == "m"
        mesh, grid = (float(v) for v in t[1:].split("g"))
    return lay, pad, sheet, float(V.rstrip("V")), float(mass.rstrip("g")), com, mesh, grid


def config(name, verbose=1):
    import skirt3d_p as S
    lay, pad, sheet, V, mass, com, mesh, grid = parse(name)
    holes = [tuple(map(float, h)) for h in LAYOUTS[lay]]
    cfg = dict(S.CFG_DEFAULT, name=name, V=V, W_g=mass, holes=holes, ties=[],
               com_mm=(3.7, -1.7, 20.1) if com == "off" else (0.0, 0.0, 20.1),
               mesh_mm=mesh, grid_mm=grid, verbose=verbose)
    if pad == "p0":
        cfg["pad"] = None
    else:
        d = float(pad[1:].rstrip("h"))
        # PLA pad 0.48 thick: mass scales with area (9.15 g at D140)
        cfg["pad"] = dict(d=d, t=0.48, E=3.5e9, nu=0.35, mass_g=9.15 * (d / 140.0) ** 2)
    sh = dict(cfg["sheet"])
    if sheet == "rect":
        sh.update(outline="rect", attach="corner")
    elif sheet == "trim":
        sh.update(outline="round", attach="corner", corner_R=89.0)
    elif sheet == "even":
        sh.update(outline="round", attach="even", corner_R=89.0)
    elif sheet.startswith("trimR"):
        sh.update(outline="round", attach="corner", corner_R=float(sheet[5:]))
    elif sheet.startswith("evenR"):
        sh.update(outline="round", attach="even", corner_R=float(sheet[5:]))
    else:
        raise ValueError(sheet)
    cfg["sheet"] = sh
    return cfg


def summary(r):
    if "error" in r:
        return f"{r['name']}: ERROR {r['error']}"
    pad = r.get("pad") or {}
    return (f"{r['name']:52s} pb {r['p_b_Pa']:6.1f} Q {r['Q_Ls']:6.2f} Fc {r['F_contact_N']:6.3f} N "
            f"(pad {pad.get('contact_force_N', 0):5.2f}) Ac {r['contact_area_cm2']:5.0f} fp {r['footprint_area_cm2_h_lt_0.5mm']:5.0f} "
            f"gap {r.get('min_gap_film_mm', float('nan')):.3f} lip {r['lip_height_mm']['centre']:5.1f} "
            f"roll {r['roll_deg']:+.2f} pitch {r['pitch_deg']:+.2f} plan {r['plan_mm']['size_x']:.0f}x{r['plan_mm']['size_y']:.0f} "
            f"I {r['fan_I_A']:.2f} conv={r['converged']} {r['run_s']:.0f}s")


def run_one(name):
    import numpy as np
    import skirt3d_p as S
    out = os.path.join(RUNS, name + ".json")
    if os.path.exists(out):
        return json.load(open(out))
    log = open(os.path.join(RUNS, name + ".log"), "w")
    so = sys.stdout
    sys.stdout = log
    try:
        cfg = config(name)
        r = S.solve(cfg)
        f = r.pop("_fields")
        r["layout"] = parse(name)[0]
        r["hole_area_mm2"] = area(cfg["holes"])
        r["n_holes"] = len(cfg["holes"])
        r["sheet_cfg"] = cfg["sheet"]
        r["pad_cfg"] = cfg["pad"]
        json.dump(r, open(out, "w"), indent=1, default=float)
        np.savez_compressed(os.path.join(RUNS, name + "_fields.npz"), **f)
    except Exception as e:
        import traceback
        traceback.print_exc(file=log)
        r = dict(name=name, error=repr(e))
        json.dump(r, open(out.replace(".json", ".err.json"), "w"))
    finally:
        sys.stdout = so
        log.close()
    return r


def SETS():
    s = {}
    base = lambda lay, pad="p0", sheet="rect", V=11.0, m=2641, com="off": f"{lay}__{pad}__{sheet}__{V:.1f}V__{m}g__{com}"
    s["A"] = [base(l) for l in ["R4d24r100x", "R8d24r100", "R12d24r100", "R8d40r100", "D4d30r140", "M6r50_12r110d20",
                                "C1d113", "P30d14r100", "P40d24r110", "P50d32r120", "B1", "R12d32r110"]] + \
             [base("B1", pad="p140")]
    s["_t"] = [base("P40d24r110")]
    s["B"] = [base("P50d32r120x"), base("S50d32"), base("P50d32r120", V=9.9), base("P50d32r120", m=2730),
              base("S50d28"), base("S45d28"), base("P50d36r120"), base("P50d32r120", com="ctr"),
              base("P50d32r120", sheet="trim"), base("P50d32r120", sheet="even"), base("P50d32r120", pad="p140"),
              base("P50d32r135"), base("P50d28r120x"), base("S50d24")]
    L = "P50d32r120"
    s["C"] = [base(L, V=9.9, m=2730), base(L, V=12.2, m=2730), base(L, m=2730), base(L, com="ctr"),
              base(L) + "__m6g2", base(L) + "__m10g2", base(L, sheet="trim"), base(L, pad="p140"),
              base(L, V=9.9), base(L, V=12.2), base(L, sheet="even"), base(L) + "__m8g1.5"]
    s["D"] = [base(L, V=9.9, m=2730, com="ctr"), base(L, V=12.2, m=2730, com="ctr"), base(L, m=2730, com="ctr"),
              base("H7R12d32r100", com="ctr")]
    return s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("set", nargs="?")
    ap.add_argument("--case", default=None)
    ap.add_argument("--cases", default=None, help="comma list of case names")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    os.makedirs(RUNS, exist_ok=True)
    if a.list:
        for k, v in LAYOUTS.items():
            print(f"{k:22s} {len(v):3d} holes  {area(v):7.0f} mm2")
        for k, v in SETS().items():
            print(k, len(v))
        return
    if a.case:
        import skirt3d_p as S
        r = S.solve(config(a.case))
        r.pop("_fields")
        print(summary(r))
        return
    names = a.cases.split(",") if a.cases else SETS()[a.set]
    todo = [n for n in names if not os.path.exists(os.path.join(RUNS, n + ".json"))]
    print(f"{len(names)} cases, {len(todo)} to run on {a.jobs} cores", flush=True)
    t0 = time.time()
    if a.jobs > 1 and len(todo) > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(a.jobs, maxtasksperchild=1) as pool:
            for r in pool.imap_unordered(run_one, todo, chunksize=1):
                print(f"[{time.time() - t0:6.0f}s] " + summary(r), flush=True)
    else:
        for n in todo:
            r = run_one(n)
            print(f"[{time.time() - t0:6.0f}s] " + summary(r), flush=True)
    print("done", round(time.time() - t0), "s")


if __name__ == "__main__":
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(_v, "1")
    main()
