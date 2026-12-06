"""Adversarial check (refute/): does an UNTIED pillow float if the single ring of a few holes is
replaced by a DENSE ring (many holes, close enough that their outflow curtains merge and the
interior becomes a sealed dead end held near the bag pressure)?

Uses the Phase-2 3-D sheet code skirt_cfd/sheet3d_a/skirt3d_a.py UNCHANGED (imported, not edited):
its rim faces apply the hole/curtain law with the LOCAL film pressure, so a dead-end interior is
handled correctly (unlike axisym2's series curtain loss). Only the hole list and W change.

    python dense_ring_3d.py --cases R24,R36,R48,R24in --volts 11.0 --jobs 4
Writes results/dense_ring_<tag>.json (+ _fields.npz). Single-threaded BLAS per process.
"""
import os, sys, json, math, time, argparse
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sheet3d_a"))
import numpy as np
import skirt3d_a as S

W_RACE = 2730.0   # g, full race mass (task statement / buffer review)


def ring(N, r, d, phase=0.0):
    return [(r * math.cos(2 * math.pi * k / N + phase), r * math.sin(2 * math.pi * k / N + phase), d) for k in range(N)]


CASES = {
    # name: (holes, note)
    "R24":   (ring(24, 100.0, 12.0), "24 x d12 @ r100, 2714 mm^2, pitch 26 mm"),
    "R36":   (ring(36, 100.0, 10.0), "36 x d10 @ r100, 2827 mm^2, pitch 17 mm"),
    "R48":   (ring(48, 100.0, 8.0), "48 x d8 @ r100, 2413 mm^2, pitch 13 mm"),
    "R24in": (ring(24, 85.0, 12.0), "24 x d12 @ r85, 2714 mm^2, pitch 22 mm"),
    "R36b":  (ring(36, 100.0, 12.0), "36 x d12 @ r100, 4072 mm^2, pitch 17 mm"),
    "R48b":  (ring(48, 105.0, 10.0), "48 x d10 @ r105, 3770 mm^2, pitch 14 mm"),
    "R24s":  (ring(24, 100.0, 8.0), "24 x d8 @ r100, 1206 mm^2, pitch 26 mm"),
    "B1ref": (None, "Phase-2 B1 (2 x d24 @ r100), same driver, for reference"),
}


def run(args):
    case, V, W, tag = args
    holes, note = CASES[case]
    cfg = S.benchmark("B1", V, W_g=W, name=f"{case}@{V:.1f}V{tag}", verbose=1)
    if holes is not None:
        cfg["holes"] = holes
    t0 = time.time()
    try:
        r = S.solve(cfg)
    except Exception as e:
        import traceback; traceback.print_exc()
        return dict(name=cfg["name"], note=note, error=repr(e)), None
    out = S.strip(r)
    out["note"] = note
    out["wall_s"] = time.time() - t0
    return out, r["_fields"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default="R24,R36,R48,R24in")
    ap.add_argument("--volts", default="11.0")
    ap.add_argument("--W", type=float, default=W_RACE)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    jobs = [(c, float(V), a.W, a.tag) for c in a.cases.split(",") for V in a.volts.split(",")]
    jobs_n = min(a.jobs, 4, len(jobs))      # never more than 4 cores
    if jobs_n > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(jobs_n) as pool:
            outs = pool.map(run, jobs, chunksize=1)
    else:
        outs = [run(j) for j in jobs]
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    stem = os.path.join(HERE, "results", f"dense_ring_{a.cases.replace(',', '_')}_{a.volts.replace(',', '_')}{a.tag}")
    json.dump(dict(model="skirt3d_a (unchanged) via refute/dense_ring_3d.py", assumptions=S.ASSUMPTIONS,
                   results=[o[0] for o in outs]), open(stem + ".json", "w"), indent=1, default=float)
    np.savez_compressed(stem + "_fields.npz", **{f"{r['name']}__{k}": v for (r, f) in outs if f is not None for k, v in f.items()})
    for r, _ in outs:
        if "error" in r:
            print(r["name"], "ERROR", r["error"]); continue
        print(f"{r['name']:14s} p_b {r['p_b_Pa']:6.1f}  Q {r['Q_Ls']:6.2f} L/s  I {r['fan_I_A']:.2f} A  contact {r['F_contact_N']:6.2f} N "
              f"({r['contact_area_cm2']:.0f} cm2)  film {r['F_film_N']:.2f} N  mingap {r['min_gap_film_mm']}  plan {r['plan_mm']['size_x']:.0f}x{r['plan_mm']['size_y']:.0f} "
              f"floats={r['floats']} conv={r['converged']}  {r['run_s']:.0f}s")
    print("->", stem + ".json")


if __name__ == "__main__":
    main()
