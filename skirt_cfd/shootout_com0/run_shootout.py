"""run_shootout.py -- equal-basis 3-D shoot-out, donut S4 vs the best pillows, COM trimmed to (0, 0).

One solver for every case: skirt3d_sc.py (= donut_3d/skirt3d_a_trim.py + the pillow_3d retry patch + a wall-time
budget; built by make_solver.py).  Hole law: sheet3d_a/results/hole_law.json.  Mesh 8 mm, grid 2 mm (default).
LDPE 76 um / 70 g/m2 (solver default).

Common basis: sheet = donut_3d trim (sheets.trim(): ridge + 60.4 mm free all round = deck edge + 75 mm cut),
COM (0, 0, 20.1) mm, W 2730 g.

  A  donut S4: 4 ties (+-34.87, -34.87, L25), (+-34.87, 47.63, L25); 6 x D16.6 at r 80; pad D140 (default)
  B  pillow P50d32r120 = pillow_3d hexgrid(50, 32, 120): 19 x D32; no pad, no ties
  C  pillow R12d32r110 = pillow_3d ring(12, 110, 32); no pad, no ties
  D  validation: P50d32r120 on the RECT sheet, 11.0 V, 2641 g, COM (0, 0), no pad (= pillow_3d's
     P50d32r120__p0__rect__11.0V__2641g__ctr)

python run_shootout.py --batch 1|2 [--jobs 4] [--winner B]     run a batch (each case in its own process)
python run_shootout.py --one NAME                               one case (used by --batch)
python run_shootout.py --list
Writes results/<name>.json, results/<name>_fields.npz, results/map_<name>.png, results/logs/<name>.log.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sheets  # noqa: E402

RES = os.path.join(HERE, "results")
LOGS = os.path.join(RES, "logs")
LAW = os.path.abspath(os.path.join(HERE, "..", "sheet3d_a", "results", "hole_law.json"))
WALL_CAP_S = 35 * 60          # hard cap per run
BUDGET_S = 27 * 60            # regula falsi stops here; the final evaluation then runs inside the cap


def ring(N, r, d, a0=0.0):     # pillow_3d/run_set.py
    return [(round(r * math.cos(math.radians(a0 + 360.0 * k / N)), 3), round(r * math.sin(math.radians(a0 + 360.0 * k / N)), 3), d) for k in range(N)]


def hexgrid(pitch, d, rmax, rmin=0.0):     # pillow_3d/run_set.py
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


def six(r, d, a0=0.0):     # donut_3d/run_donut_a.py
    return [(round(r * math.cos(math.radians(a + a0)), 3), round(r * math.sin(math.radians(a + a0)), 3), d) for a in range(0, 360, 60)]


S4 = [(34.87, -34.87, 25.0), (-34.87, -34.87, 25.0), (34.87, 47.63, 25.0), (-34.87, 47.63, 25.0)]
DESIGNS = {
    "A": dict(label="donut S4", holes=six(80.0, 16.6), ties=S4, pad="default"),
    "B": dict(label="pillow P50d32r120", holes=hexgrid(50, 32, 120), ties=[], pad=None),
    "C": dict(label="pillow R12d32r110", holes=ring(12, 110, 32), ties=[], pad=None),
}
COM0 = (0.0, 0.0, 20.1)


def name_of(des, sheet, V, W):
    return f"{des}_{sheet}_{V:.1f}V_{W:.0f}g_com0"


def config(name):
    des, sheet, V, W, _ = name.split("_")
    import skirt3d_sc as S
    d = DESIGNS[des]
    cfg = dict(name=name, V=float(V[:-1]), W_g=float(W[:-1]), com_mm=COM0, holes=[tuple(map(float, h)) for h in d["holes"]],
               ties=[tuple(map(float, t)) for t in d["ties"]], hole_law_file=LAW, mesh_mm=8.0, grid_mm=2.0, verbose=1,
               time_budget_s=BUDGET_S)
    if d["pad"] is None:
        cfg["pad"] = None
    else:
        cfg["pad"] = dict(S.CFG_DEFAULT["pad"])
    if sheet == "trim":
        cfg["sheet_poly"] = sheets.trim().tolist()
    elif sheet != "rect":
        raise ValueError(sheet)
    return cfg


def batch(n, winner="B"):
    if n == 1:
        return [name_of("A", "trim", 9.9, 2730), name_of("B", "trim", 9.9, 2730), name_of("C", "trim", 9.9, 2730),
                name_of("B", "rect", 11.0, 2641)]
    if n == 2:
        return [name_of("A", "trim", 11.0, 2730), name_of("B", "trim", 11.0, 2730), name_of("C", "trim", 11.0, 2730),
                name_of(winner, "trim", 12.2, 2641)]
    raise ValueError(n)


def run_one(name):
    import skirt3d_sc as S
    cfg = config(name)
    t0 = time.time()
    try:
        r = S.solve(cfg)
    except Exception as e:
        import traceback
        traceback.print_exc()
        json.dump(dict(name=name, error=repr(e), run_s=time.time() - t0), open(os.path.join(RES, name + ".err.json"), "w"), indent=1)
        return
    f = r["_fields"]
    try:
        S.plot_maps(r, os.path.join(RES, f"map_{name}.png"))
    except Exception as e:
        print("plot failed", e)
    out = S.strip(r)
    out["design"] = DESIGNS[name.split("_")[0]]["label"]
    out["sheet_kind"] = name.split("_")[1]
    out["com_mm"] = list(COM0)
    out["pad_cfg"] = cfg["pad"]
    out["n_holes"] = len(cfg["holes"])
    out["hole_area_mm2"] = sum(math.pi * d * d / 4 for (_, _, d) in cfg["holes"])
    json.dump(out, open(os.path.join(RES, name + ".json"), "w"), indent=1, default=float)
    z = {}
    for k, v in f.items():
        try:
            z[k] = np.asarray(v)
        except Exception:
            pass
    np.savez_compressed(os.path.join(RES, name + "_fields.npz"), **z)
    print("SAVED", name, flush=True)


def run_batch(names, jobs):
    os.makedirs(LOGS, exist_ok=True)
    todo = [n for n in names if not os.path.exists(os.path.join(RES, n + ".json"))]
    print("batch", todo, flush=True)
    procs = {}
    queue = list(todo)
    t0 = time.time()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    while queue or procs:
        while queue and len(procs) < jobs:
            n = queue.pop(0)
            lf = open(os.path.join(LOGS, n + ".log"), "w")
            p = subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "--one", n], stdout=lf, stderr=subprocess.STDOUT,
                                 cwd=HERE, env=env)
            procs[n] = (p, lf, time.time())
            print(f"[{time.time() - t0:5.0f}s] start {n} pid {p.pid}", flush=True)
        time.sleep(10)
        for n in list(procs):
            p, lf, ts = procs[n]
            if p.poll() is not None:
                lf.close()
                print(f"[{time.time() - t0:5.0f}s] end {n} rc {p.returncode} after {time.time() - ts:.0f}s", flush=True)
                del procs[n]
            elif time.time() - ts > WALL_CAP_S:
                p.kill()
                p.wait()
                lf.close()
                json.dump(dict(name=n, error="wall cap %d s hit; killed" % WALL_CAP_S, run_s=time.time() - ts),
                          open(os.path.join(RES, n + ".err.json"), "w"), indent=1)
                print(f"[{time.time() - t0:5.0f}s] KILLED {n} at wall cap", flush=True)
                del procs[n]
    print("batch done", round(time.time() - t0), "s", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", type=int)
    ap.add_argument("--one")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--winner", default="B")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--cases", default=None, help="comma list of case names (any design/sheet/V/W)")
    a = ap.parse_args()
    if a.cases:
        os.makedirs(RES, exist_ok=True)
        run_batch(a.cases.split(","), a.jobs)
        return
    os.makedirs(RES, exist_ok=True)
    if a.list:
        for b in (1, 2):
            for n in batch(b, a.winner):
                c = config(n)
                print(b, n, len(c["holes"]), "holes", len(c["ties"]), "ties", "pad" if c["pad"] else "no pad",
                      "poly" if "sheet_poly" in c else "rect")
        return
    if a.one:
        run_one(a.one)
        return
    run_batch(batch(a.batch, a.winner), a.jobs)


if __name__ == "__main__":
    main()
