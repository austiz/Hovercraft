"""run_tied_opt.py -- pad height x bag height for the tied centre (blower build only).

The axisymmetric membrane model (../axisym2/axisym2.py, imported unchanged) shoots the film's real
inflated shape from the pad out to the lip: the flank the holes sit on, the land that seals on the
floor, the bulge.  So every row carries the deformed shape, not a drawn one.

  pad height  = L_t, how far the film's centre is held below the ribs (SKP_DROP in the .scad)
  bag height  = slack, the free film per side below the lip's ridge (the cut offset less 14.6 mm:
                offset 75 = 60.4)

Fixed: 2730 g, 6 x D25 on r 95 (SK_HOLE_*), ties on r 55 (skp_nodes()), 3 mil film.
The pad: "thin" = the 0.48 mm disc as printed (it bends, so the film is taken to leave at the
screws' circle), "rigid" = a disc that stays flat to its r 70 rim.

python run_tied_opt.py --run [--jobs 12] [--only L5_,L10_]   (skips finished cases)
python run_tied_opt.py --retry [--jobs 3]  (cases that came back "none": the model's flow scan runs
                                            0.3 L/s upward in 18 coarse steps and stops where a step
                                            fails, in these cases just short of the answer; this
                                            repeats them from 6 L/s in 24 finer steps.  The result
                                            notes "retry")
python run_tied_opt.py --stiff             (adds the fast-push heave stiffness and the tilt margin
                                            to every case that floats; a few seconds a case)
python run_tied_opt.py --table             (results/table.txt)
python run_tied_opt.py --md                (the two tables in ../SKIRT_SPEC.md section 3.2)

Tilt margin (GM): the cushion's righting stiffness K_tilt = 1/2 k_frozen R_a r_land (axisym2's sector
model) less the craft's own toppling moment W z_G, as a height: GM = K_tilt / W - z_G.  z_G is the
centre of mass above the lip's bottom, 31 mm +- 15 (axisym2's estimate, not measured).  GM > 0 = the
craft rights itself; the bigger, the less it leans for a given centre-of-mass offset.
"""
import argparse
import json
import multiprocessing as mp
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "axisym2")))
RES = os.path.join(HERE, "results")

W_G = 2730.0
VOLTS = (11.0, 9.9, 12.2)
DROPS = (15.0, 20.0, 25.0, 30.0, 35.0)
SLACKS = (50.0, 60.4, 70.0)
BASE = dict(mode="donut", W_g=W_G, N_h=6, d_h=0.025, r_h=0.095, r_t=0.055)


def cases():
    out = {}

    def add(V, Lt, slack, d=25.0, pad="thin"):
        name = f"L{Lt:g}_s{slack:g}_d{d:g}_{pad}_{V:g}V"
        cfg = dict(BASE, V=V, L_t=Lt / 1e3, slack=slack / 1e3, d_h=d / 1e3)
        if pad == "rigid":
            cfg["pad_Et"] = float("inf")
        out[name] = cfg

    for V in VOLTS:                       # the grid, 11 V first
        for Lt in DROPS:
            for s in SLACKS:
                add(V, Lt, s)
    for V in VOLTS:                       # as built, with a pad that stays flat, and with D28 holes
        add(V, 25.0, 60.4, pad="rigid")
        add(V, 25.0, 60.4, d=28.0)
    for V in VOLTS:                       # shorter pillars still
        for Lt in (5.0, 10.0):
            for s in (50.0, 60.4):
                add(V, Lt, s)
    return out


RETRY_QLO = 6e-3     # m3/s: every solved case sits at 11-19 L/s
RETRY_N = 24


def _job(item, retry=False):
    name, cfg = item
    import axisym2 as A
    t0 = time.time()
    try:
        if retry:
            scan0 = A.scan
            A.scan = lambda P, n=18, qlo=None, verbose=False: scan0(P, n=n, qlo=RETRY_QLO, verbose=verbose)
            r = A.solve(cfg, n_scan=RETRY_N)
            r["retry"] = f"flow scan from {RETRY_QLO * 1e3:g} L/s in {RETRY_N} steps"
        else:
            r = A.solve(cfg)
    except Exception as e:
        r = dict(status="error", error=repr(e))
    r["name"] = name
    r["runtime_s"] = time.time() - t0
    json.dump(A.clean(r), open(os.path.join(RES, name + ".json"), "w"), indent=1)
    return name, r.get("status"), r["runtime_s"]


def run(jobs, only=None):
    os.makedirs(RES, exist_ok=True)
    todo = [(n, c) for n, c in cases().items() if not os.path.exists(os.path.join(RES, n + ".json"))
            and (not only or any(n.startswith(o) for o in only.split(",")))]
    print("todo", len(todo), flush=True)
    t0 = time.time()
    with mp.Pool(jobs) as pool:
        for name, status, rt in pool.imap_unordered(_job, todo):
            print(f"[{time.time() - t0:6.0f}s] {name:28s} {status}  ({rt:.0f}s)", flush=True)
    print("done", round(time.time() - t0), "s", flush=True)


def _retry_job(item):
    return _job(item, retry=True)


def retry(jobs):
    todo = []
    for n, c in cases().items():
        f = os.path.join(RES, n + ".json")
        if os.path.exists(f):
            d = json.load(open(f))
            if d.get("status") in ("none", "error") and "retry" not in d:
                todo.append((n, c))
    print("retry todo", len(todo), flush=True)
    t0 = time.time()
    with mp.Pool(jobs) as pool:
        for name, status, rt in pool.imap_unordered(_retry_job, todo):
            print(f"[{time.time() - t0:6.0f}s] {name:28s} {status}  ({rt:.0f}s)", flush=True)


def _stiff_job(item):
    name, cfg = item
    import numpy as np
    import axisym2 as A
    f = os.path.join(RES, name + ".json")
    d = json.load(open(f))
    b = d["best"]
    P = A.derived(dict(A.default_config(), **cfg))
    x = np.array(d["best_x"])
    dH = 0.5e-3
    Fp = A.frozen_F(P, x, b["H_mm"] * 1e-3 + dH, b["p_b"], b["delta"])
    Fm = A.frozen_F(P, x, b["H_mm"] * 1e-3 - dH, b["p_b"], b["delta"])
    if Fp is None or Fm is None:
        s = dict(k_frozen_N_per_mm=None)
    else:
        kf = -(Fp - Fm) / (2 * dH)
        K = 0.5 * kf * P["R_a"] * b["r_hmin_mm"] * 1e-3
        s = dict(k_frozen_N_per_mm=kf * 1e-3, K_tilt_Nm_per_rad=K, zG_mm=A.ZG_ABOVE_LIP * 1e3,
                 GM_mm=(K / P["W"] - A.ZG_ABOVE_LIP) * 1e3, KM_mm=K / P["W"] * 1e3)
    d["stiff"] = s
    json.dump(A.clean(d), open(f, "w"), indent=1)
    return name, s


def stiff(jobs):
    todo = []
    for n, c in cases().items():
        f = os.path.join(RES, n + ".json")
        if os.path.exists(f):
            d = json.load(open(f))
            if d.get("best") and d.get("status") == "float" and "stiff" not in d:
                todo.append((n, c))
    print("stiff todo", len(todo), flush=True)
    with mp.Pool(jobs) as pool:
        for name, s in pool.imap_unordered(_stiff_job, todo):
            print(f"{name:29s} {s}", flush=True)


def table():
    rows = ["case                          status      p_b   p_c   Q L/s   I A   H mm  pad clear  land gap mm @ r   tie N   plan mm    resid   k N/mm  GM mm"]
    for n in cases():
        f = os.path.join(RES, n + ".json")
        if not os.path.exists(f):
            rows.append(f"{n:29s} (not run)")
            continue
        d = json.load(open(f))
        b = d.get("best")
        if not b:
            rows.append(f"{n:29s} {d.get('status')}  {d.get('error', '')[:80]}{'  (after retry)' if d.get('retry') else ''}")
            continue
        pl = b.get("plan") or {}
        rows.append(f"{n:29s} {d['status']:10s} {b['p_b']:5.0f} {b['p_c']:5.0f}  {b['Q_Ls']:6.2f}  {b['current_A']:4.2f}  "
                    f"{b['H_mm']:5.1f}  {b['centre_clear_mm']:9.1f}  {b['h_min_mm']:8.3f} @ {b['r_hmin_mm']:3.0f}  "
                    f"{b.get('F_tie') or 0:6.1f}   {pl.get('width_mm', float('nan')):.0f}x{pl.get('length_mm', float('nan')):.0f}  "
                    f"{b['max_resid']:.0e}"
                    + (f"   {s['k_frozen_N_per_mm']:6.2f}  {s['GM_mm']:5.0f}" if (s := d.get("stiff") or {}).get("k_frozen_N_per_mm") else "")
                    + ("   retry" if d.get("retry") else ""))
    txt = "\n".join(rows)
    open(os.path.join(RES, "table.txt"), "w").write(txt + "\n")
    print(txt)


def _load(name):
    f = os.path.join(RES, name + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def _md_row(label, d):
    if d is None:
        return f"| {label} | not run | | | | | | | |"
    b = d.get("best")
    if not b or d.get("status") != "float":
        return f"| {label} | no solution found | | | | | | | |"
    pl = b.get("plan") or {}
    s = d.get("stiff") or {}
    k = f"{s['k_frozen_N_per_mm']:.2f}" if s.get("k_frozen_N_per_mm") else "–"
    return (f"| {label} | {b['H_mm']:.0f} | {b['centre_clear_mm']:.0f} | {b['p_b']:.0f} | {b['Q_Ls']:.1f} | "
            f"{b['current_A']:.2f} | {b['h_min_mm']:.2f} | {pl.get('width_mm', float('nan')):.0f} × "
            f"{pl.get('length_mm', float('nan')):.0f} | {k} |")


MD_HEAD = ("| {0} | Lip above the floor (mm) | Film centre above the floor (mm) | Bag pressure (Pa) | Air flow (L/s) | "
           "Blower current (A) | Air gap under the skirt (mm) | Plan, side × length (mm) | Push stiffness (N/mm) |\n"
           "|---|---|---|---|---|---|---|---|---|")


def md():
    """The two tables SKIRT_SPEC.md section 3.2 carries (paste them between its markers)."""
    sys.stdout.reconfigure(encoding="utf-8")
    out = [MD_HEAD.format("Pillar / free film at 11 V")]
    for Lt in (5.0, 10.0) + DROPS:
        for s in SLACKS:
            n = f"L{Lt:g}_s{s:g}_d25_thin_11V"
            if n in cases():
                built = " **(as built)**" if (Lt, s) == (25.0, 60.4) else ""
                out.append(_md_row(f"{Lt:g} mm / {s:.0f} mm{built}", _load(n)))
    out += ["", MD_HEAD.format("As built (25 mm / 60 mm)")]
    for V in (9.9, 11.0, 12.2):
        for label, n in ((f"{V:g} V", f"L25_s60.4_d25_thin_{V:g}V"),
                         (f"{V:g} V, pad that stays flat", f"L25_s60.4_d25_rigid_{V:g}V"),
                         (f"{V:g} V, Ø28 holes", f"L25_s60.4_d28_thin_{V:g}V")):
            out.append(_md_row(label, _load(n)))
    print("\n".join(out))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--md", action="store_true", help="print the tables SKIRT_SPEC.md section 3.2 carries")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--stiff", action="store_true")
    ap.add_argument("--retry", action="store_true")
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--only", help="comma list of case-name prefixes, e.g. L5_,L10_")
    a = ap.parse_args()
    if a.run:
        run(a.jobs, a.only)
    if a.retry:
        retry(min(a.jobs, 3))
    if a.stiff:
        stiff(min(a.jobs, 4))
    if a.table:
        table()
    if a.md:
        md()
