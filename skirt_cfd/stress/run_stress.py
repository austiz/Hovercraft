"""run_stress.py -- adversarial stress runs on the skirt recommendation, one method per build.

Same 3-D solver as the shoot-out (../shootout_com0/skirt3d_sc.py, unchanged, imported), but each
build gets its OWN fan model, mass and skirt:

  blower build (race):  Delta BFB1212GH curve (the solver's "real" fan: 1020 Pa shut-off, 28.5 L/s
                        at 12 V), port loss 8 Pa at 13 L/s, current 3.30 (V/12)^2 (0.55 + 0.45 x) A,
                        pack limit 2 A.  Skirts: P50 (19 x D32 hex, no pad) and R12 (12 x D32, r 110).
  RS-550 build (backup): 5030 propeller in the duct, ENGINEERING_CHECK 5.3: straight line from stall
                        364 (rpm/17000)^2 Pa to free flow 115 (rpm/17000) L/s, guard loss 10 Pa at
                        38 L/s, rpm and amps from tools/motor_model.js motor A (fresh / nominal /
                        tired pack: 18441 / 16938 / 15210 rpm, 6.3 / 5.4 / 4.6 A).  2710 g.
                        Skirt: rs550/skirt_template_rs550.json (6 x D25 on r 100, D140 pad, rect sheet).
                        The prop fan is patched in here (S.fan_p, S.fan_current); the solver file is
                        not edited.

python run_stress.py --list
python run_stress.py --cases a,b,c --jobs 8      (each case in its own process; skips finished ones)
python run_stress.py --all --jobs 8
python run_stress.py --table                     (results/table.txt from the finished runs)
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
SHOOT = os.path.abspath(os.path.join(HERE, "..", "shootout_com0"))
sys.path.insert(0, SHOOT)
import sheets  # noqa: E402
from run_shootout import hexgrid, ring, six  # noqa: E402

RES = os.path.join(HERE, "results")
LOGS = os.path.join(RES, "logs")
LAW = os.path.abspath(os.path.join(HERE, "..", "sheet3d_a", "results", "hole_law.json"))
WALL_CAP_S = int(os.environ.get("STRESS_WALL_S", 27 * 60))   # env overrides for long batches
BUDGET_S = int(os.environ.get("STRESS_BUDGET_S", 20 * 60))

P50 = hexgrid(50, 32, 120)
R12 = ring(12, 110, 32)
W6 = six(100.0, 25.0, 90.0)          # rs550/skirt_template_rs550.json: holes at 90, 150, ... deg
COM0 = (0.0, 0.0, 20.1)

# RS-550 motor A operating points, tools/motor_model.js (rpm, amps)
PROP = dict(fresh=(18441.0, 6.3), nominal=(16938.0, 5.4), tired=(15210.0, 4.6))


def blower(holes, V, W, **kw):
    return dict(dict(build="blower", holes=holes, pad=None, sheet="trim", V=V, W_g=W, com=COM0), **kw)


def prop(holes, state, W=2710.0, pad="default", sheet="rect", **kw):
    return dict(dict(build="rs550", holes=holes, pad=pad, sheet=sheet, V=12.0, W_g=W, com=COM0, prop_state=state), **kw)


CASES = {
    # ---- blower build: P50 at the masses the spec lists as "not run"
    "blw_P50_11.0V_1700g": blower(P50, 11.0, 1700),
    "blw_P50_12.2V_1700g": blower(P50, 12.2, 1700),
    "blw_P50_11.0V_2200g": blower(P50, 11.0, 2200),
    "blw_P50_12.2V_2200g": blower(P50, 12.2, 2200),
    "blw_R12_11.0V_1700g": blower(R12, 11.0, 1700),
    "blw_R12_12.2V_1700g": blower(R12, 12.2, 1700),
    # ---- blower build: floor not perfectly smooth (roughness gap 10 um -> 50 / 100 um)
    "blw_P50_11.0V_2730g_h50": blower(P50, 11.0, 2730, hmin_um=50.0),
    "blw_P50_11.0V_2730g_h100": blower(P50, 11.0, 2730, hmin_um=100.0),
    "blw_R12_11.0V_2730g_h50": blower(R12, 11.0, 2730, hmin_um=50.0),
    # ---- blower build: blower 10 % under its datasheet pressure, tired pack
    "blw_P50_9.9V_2730g_fan90": blower(P50, 9.9, 2730, fan_p_scale=0.9),
    "blw_R12_9.9V_2730g_fan90": blower(R12, 9.9, 2730, fan_p_scale=0.9),
    # ---- blower build: 6 mil film instead of 3 mil; COM trim missed by ~3.6 mm; other start state
    "blw_P50_11.0V_2730g_t150": blower(P50, 11.0, 2730, t_um=150.0, gsm=138.0),
    "blw_P50_11.0V_2730g_com3": blower(P50, 11.0, 2730, com=(3.0, -2.0, 20.1)),
    "blw_P50_11.0V_2730g_float": blower(P50, 11.0, 2730, start="float"),
    # ---- RS-550 backup: its own skirt and fan
    "rs_W6_nominal_2710g": prop(W6, "nominal"),
    "rs_W6_fresh_2710g": prop(W6, "fresh"),
    "rs_W6_tired_2710g": prop(W6, "tired"),
    "rs_W6d32_nominal_2710g": prop(six(100.0, 32.0, 90.0), "nominal"),
    # ---- RS-550 backup: the blower's P50 skirt put on it (expected not to lift)
    "rs_P50_nominal_2710g": prop(P50, "nominal", pad=None, sheet="trim"),
}

# ---------------------------------------------------------------------------- tied centre (donut)
# Blower deck anchors (build/build_options.md 1.1, donut_3d/run_donut_a.py): (x, y) on rib bottoms.
S4 = [(34.87, -34.87), (-34.87, -34.87), (34.87, 47.63), (-34.87, 47.63)]
E1 = [(13.75, 47.63), (13.75, -47.63), (-13.75, 47.63), (-13.75, -47.63)]
# RS-550 deck: PLACEHOLDER anchors on the duct's guard spokes, r 45 (not measured on the prop deck).
G45 = [(32.0, 32.0), (-32.0, 32.0), (32.0, -32.0), (-32.0, -32.0)]


def tie(pts, L):
    return [(x, y, L) for (x, y) in pts]


def tied(holes, V, W, pts=S4, L=25.0, **kw):
    return blower(holes, V, W, pad="default", ties=tie(pts, L), **kw)


CASES.update({
    # blower build, tied centre, D140 pad kept.  Reference (shoot-out A): 6 x D16.6 r 80, S4 L25 = 1.67 N at 11 V.
    "blw_tieS4_6d25r95_11.0V_2730g": tied(six(95.0, 25.0), 11.0, 2730),
    "blw_tieS4_6d32r100_11.0V_2730g": tied(six(100.0, 32.0), 11.0, 2730),
    "blw_tieS4_12d17r80_11.0V_2730g": tied(ring(12, 80.0, 16.6), 11.0, 2730),
    "blw_tieS4L40_6d25r95_11.0V_2730g": tied(six(95.0, 25.0), 11.0, 2730, L=40.0),
    "blw_tieE1_6d25r95_11.0V_2730g": tied(six(95.0, 25.0), 11.0, 2730, pts=E1),
    "blw_tieS4_6d25r95_9.9V_2730g": tied(six(95.0, 25.0), 9.9, 2730),
    "blw_tieS4_6d25r95_12.2V_2730g": tied(six(95.0, 25.0), 12.2, 2730),
    "blw_tieS4_6d25r95_11.0V_2730g_h50": tied(six(95.0, 25.0), 11.0, 2730, hmin_um=50.0),
    "blw_tieS4_6d25r95_11.0V_1700g": tied(six(95.0, 25.0), 11.0, 1700),
    # RS-550 build, tied centre: its own six-hole skirt, the prop's fan line
    "rs_tieG45_W6_nominal_2710g": prop(W6, "nominal", ties=tie(G45, 30.0)),
    "rs_tieG45_W6_tired_2710g": prop(W6, "tired", ties=tie(G45, 30.0)),
    "rs_tieG45_W6_fresh_2710g": prop(W6, "fresh", ties=tie(G45, 30.0)),
    "rs_tieG45_6d32r100_nominal_2710g": prop(six(100.0, 32.0, 90.0), "nominal", ties=tie(G45, 30.0)),
    # RS-550, flatter bag: the tired pack (291 Pa stall) cannot hold the 480 x 470 sheet's cushion, so less slack
    "rs_tieG45_W6_tired_2710g_s440": prop(W6, "tired", ties=tie(G45, 30.0), sheet_xy=(440, 430)),
    "rs_tieG45L20_W6_tired_2710g_s440": prop(W6, "tired", ties=tie(G45, 20.0), sheet_xy=(440, 430)),
    "rs_tieG45L20_W6_tired_2710g_s410": prop(W6, "tired", ties=tie(G45, 20.0), sheet_xy=(410, 400)),
    "rs_tieG45L20_W6_nominal_2710g_s440": prop(W6, "nominal", ties=tie(G45, 20.0), sheet_xy=(440, 430)),
    "rs_tieG45L20_W6_fresh_2710g_s440": prop(W6, "fresh", ties=tie(G45, 20.0), sheet_xy=(440, 430)),
    "rs_tieG45L20_W6_tired_2710g": prop(W6, "tired", ties=tie(G45, 20.0)),
    # blower, between the two hole sizes that bracket the target
    "blw_tieS4_6d28r95_11.0V_2730g": tied(six(95.0, 28.0), 11.0, 2730),
    "blw_tieS4_6d28r95_9.9V_2730g": tied(six(95.0, 28.0), 9.9, 2730),
    "blw_tieS4_6d32r100_9.9V_2730g": tied(six(100.0, 32.0), 9.9, 2730),
    "blw_tieS4_6d32r100_12.2V_2730g": tied(six(100.0, 32.0), 12.2, 2730),
})

# the printed skirt_posts: one on the rib crossing nearest the centre in each quarter (r 55; solid
# in the .scad at z -5, checked 2026-12-05).  A post is rigid, but in flight it is in tension like a tie.
N4 = [(27.5, 47.63), (-27.5, 47.63), (27.5, -47.63), (-27.5, -47.63)]
CASES.update({
    "blw_tieN4_6d25r95_11.0V_2730g": tied(six(95.0, 25.0), 11.0, 2730, pts=N4),
    "blw_tieN4_6d25r95_9.9V_2730g": tied(six(95.0, 25.0), 9.9, 2730, pts=N4),
    "blw_tieN4_6d28r95_9.9V_2730g": tied(six(95.0, 28.0), 9.9, 2730, pts=N4),
})


# ---------------------------------------------------------------------------- latest docs (2026-12-05)
# The race build as drawn now: skirt_pad screwed to the bdeck pillars (N4 = skp_nodes(), SKP_DROP 25),
# six holes on r 95 (skirt_cfd/template_tied_blower.json: 25 now, 28 / 32 if it drags), skirt_pad 12.9 g
# sliced, the assembly's loaded mass (~2595 g -> 2600) and its BAL line (3.8, 1.2) mm as the off-trim case.
# The N4 runs above diverged when the root search stepped down near its low end (~295 Pa, the bag folds
# into several plenums), so these start at 370 Pa with the bracket floored at 300 Pa.  A result whose p_b
# sits at 300 means the root is below the floor: re-run it without p_lo_Pa.
COM_BAL = (3.8, 1.2, 20.1)


def pil(d, V, W=2600, **kw):
    kw.setdefault("p_first_Pa", 370.0)
    kw.setdefault("p_lo_Pa", 300.0)
    return tied(six(95.0, d), V, W, pts=N4, pad_mass_g=12.9, **kw)


LATEST = {}
for _d in (25, 28, 32):
    for _V in (9.9, 11.0, 12.2):
        LATEST[f"blw_pil_6d{_d}r95_{_V}V_2600g"] = pil(_d, _V)
    LATEST[f"blw_pil_6d{_d}r95_11.0V_2600g_bal"] = pil(_d, 11.0, com=COM_BAL)
for _d in (25, 28):
    LATEST[f"blw_pil_6d{_d}r95_11.0V_2730g"] = pil(_d, 11.0, 2730)
CASES.update(LATEST)

# Re-runs of the ones that did not balance: the first batch stepped to shut-off (613 Pa) on its second eval,
# the sheet blew into a lifted-off state there, and later evals inherited it (Q jumping 17 <-> 41 L/s).  These
# start at the best iterate's p_b, nudged toward the root by the sign of r, inside a [-40, +50] Pa bracket.
# A result at either bracket end means the root is outside it.
_RR = {"6d25r95_9.9V_2600g": 365, "6d25r95_11.0V_2600g": 372, "6d25r95_12.2V_2600g": 420,
       "6d28r95_9.9V_2600g": 330, "6d28r95_12.2V_2600g": 380, "6d28r95_11.0V_2730g": 368,
       "6d28r95_11.0V_2600g_bal": 360, "6d32r95_11.0V_2600g_bal": 322, "6d32r95_12.2V_2600g": 340,
       "6d32r95_11.0V_2600g": 321}
for _k, _p in _RR.items():
    _c = dict(LATEST["blw_pil_" + _k])
    _c.update(p_first_Pa=float(_p), p_lo_Pa=_p - 40.0, p_hi_Pa=_p + 50.0)
    CASES[f"blw_pil_{_k}_rr"] = _c

# Rebalanced craft (hovercraft_parts.scad, 2026-12-05): makers' weights, BAL ~2461 g at (0, 0.1) mm plus
# ~5 g of pack tape -> 2466 g.  "_shed" = 20 nickels (~100 g) out of the bin at (0, 98): CoM ~4 mm back.
# Starts scaled from the 2600 g roots (p_b ~ W at fixed lift area), same [-40, +50] Pa bracket.
COM_REB = (0.0, 0.1, 20.1)
COM_SHED = (0.0, -3.9, 20.1)
for _d in (25, 28):
    for _V, _p in ((9.9, 322), (11.0, 352), (12.2, 395)):
        CASES[f"blw_pil_6d{_d}r95_{_V}V_2466g"] = pil(_d, _V, 2466, com=COM_REB, p_first_Pa=float(_p),
                                                       p_lo_Pa=_p - 40.0, p_hi_Pa=_p + 50.0)
    CASES[f"blw_pil_6d{_d}r95_11.0V_2366g_shed"] = pil(_d, 11.0, 2366, com=COM_SHED, p_first_Pa=338.0,
                                                       p_lo_Pa=298.0, p_hi_Pa=388.0)


def best_iterate(name):
    """The solver reports its LAST fan-balance iterate; when the sheet lifts clear on that one the saved
    numbers are junk.  Return the 'final fbN' line with the smallest fan residual |r| instead."""
    import re
    path = os.path.join(RES, "logs", name + ".log")
    if not os.path.exists(path):
        return None
    best = None
    for ln in open(path, errors="replace"):
        m = re.search(r"final fb\d+: p_b ([-\d.]+) Pa\s+Q ([-\d.]+) L/s\s+r ([-+\d.]+).*?Fc loc/glob ([\d.]+)/([\d.]+) N\s+plen (\d+)", ln)
        if m:
            pb, Q, r, fl, fg, pl = map(float, m.groups())
            if best is None or abs(r) < abs(best["r"]):
                best = dict(p_b=pb, Q=Q, r=r, Fc_loc=fl, Fc_glob=fg, plen=int(pl))
    return best


def patch_prop(S, state):
    rpm, amps = PROP[state]
    s = rpm / 17000.0
    p0, q0 = 364.0 * s * s, 0.115 * s
    k = 10.0 / 0.038 ** 2

    def fan_p(Q, cfg):
        return p0 * (1 - Q / q0) - k * Q * Q, -p0 / q0 - 2 * k * Q

    def fan_current(Q, cfg):
        return amps

    S.fan_p = fan_p
    S.fan_current = fan_current
    return dict(model="RS-550 + 5030 prop, line", rpm=rpm, stall_Pa=p0, free_Ls=q0 * 1e3, amps=amps)


def config(name, S):
    c = CASES[name]
    cfg = dict(name=name, V=float(c["V"]), W_g=float(c["W_g"]), com_mm=tuple(c["com"]),
               holes=[tuple(map(float, h)) for h in c["holes"]],
               ties=[tuple(map(float, t)) for t in c.get("ties", [])], hole_law_file=LAW,
               mesh_mm=8.0, grid_mm=2.0, verbose=1, time_budget_s=BUDGET_S)
    cfg["pad"] = None if c["pad"] is None else dict(S.CFG_DEFAULT["pad"])
    if c["sheet"] == "trim":
        cfg["sheet_poly"] = sheets.trim().tolist()
    if "fan_p_scale" in c:
        cfg["fan_p_scale"] = c["fan_p_scale"]
    for k in ("p_lo_Pa", "p_first_Pa", "p_hi_Pa"):   # root-search start (solver options, 2026-12-05)
        if k in c:
            cfg[k] = float(c[k])
    if "pad_mass_g" in c and cfg["pad"]:
        cfg["pad"]["mass_g"] = float(c["pad_mass_g"])
    if "start" in c:
        cfg["start"] = c["start"]
    if "t_um" in c:
        cfg["sheet"] = dict(S.CFG_DEFAULT["sheet"], t_um=c["t_um"], gsm=c["gsm"])
    if "sheet_xy" in c:                      # a smaller rectangular sheet = a flatter bag
        cfg["sheet"] = dict(cfg.get("sheet", S.CFG_DEFAULT["sheet"]), Lx=float(c["sheet_xy"][0]), Ly=float(c["sheet_xy"][1]))
    return cfg


def run_one(name):
    import skirt3d_sc as S
    c = CASES[name]
    fan = dict(model="Delta BFB1212GH (solver 'real')", shutoff_Pa=1020.0 * (c["V"] / 12) ** 2 * c.get("fan_p_scale", 1.0))
    if c["build"] == "rs550":
        fan = patch_prop(S, c["prop_state"])
    if "hmin_um" in c:
        S.LocalSolver.HMIN = c["hmin_um"] * 1e-6
    cfg = config(name, S)
    t0 = time.time()
    try:
        r = S.solve(cfg)
    except Exception as e:
        import traceback
        traceback.print_exc()
        json.dump(dict(name=name, build=c["build"], fan=fan, error=repr(e), run_s=time.time() - t0),
                  open(os.path.join(RES, name + ".err.json"), "w"), indent=1)
        return
    try:
        S.plot_maps(r, os.path.join(RES, f"map_{name}.png"))
    except Exception as e:
        print("plot failed", e)
    out = S.strip(r)
    out["build"] = c["build"]
    out["fan_model"] = fan
    out["hmin_um"] = c.get("hmin_um", 10.0)
    out["sheet_kind"] = c["sheet"]
    out["sheet_t_um"] = c.get("t_um", 76.0)
    out["com_mm"] = list(c["com"])
    out["pad_cfg"] = cfg["pad"]
    out["ties_cfg"] = cfg["ties"]
    out["n_holes"] = len(cfg["holes"])
    out["hole_area_mm2"] = sum(math.pi * d * d / 4 for (_, _, d) in cfg["holes"])
    json.dump(out, open(os.path.join(RES, name + ".json"), "w"), indent=1, default=float)
    print("SAVED", name, flush=True)


def run_batch(names, jobs):
    os.makedirs(LOGS, exist_ok=True)
    todo = [n for n in names if not os.path.exists(os.path.join(RES, n + ".json"))
            and not os.path.exists(os.path.join(RES, n + ".err.json"))]
    print("batch", todo, flush=True)
    procs, queue, t0 = {}, list(todo), time.time()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    while queue or procs:
        while queue and len(procs) < jobs:
            n = queue.pop(0)
            lf = open(os.path.join(LOGS, n + ".log"), "w")
            p = subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "--one", n], stdout=lf,
                                 stderr=subprocess.STDOUT, cwd=SHOOT, env=env)
            procs[n] = (p, lf, time.time())
            print(f"[{time.time() - t0:5.0f}s] start {n}", flush=True)
        time.sleep(10)
        for n in list(procs):
            p, lf, ts = procs[n]
            if p.poll() is not None:
                lf.close()
                print(f"[{time.time() - t0:5.0f}s] end {n} rc {p.returncode} after {time.time() - ts:.0f}s", flush=True)
                del procs[n]
            elif time.time() - ts > WALL_CAP_S:
                p.kill(); p.wait(); lf.close()
                json.dump(dict(name=n, error="wall cap %d s hit; killed" % WALL_CAP_S, run_s=time.time() - ts),
                          open(os.path.join(RES, n + ".err.json"), "w"), indent=1)
                print(f"[{time.time() - t0:5.0f}s] KILLED {n} at wall cap", flush=True)
                del procs[n]
    print("batch done", round(time.time() - t0), "s", flush=True)


def table():
    rows = ["case                          build   fan p0   p_b  p_b/p0   Q L/s    I A  Fc_loc  min gap um  lip mm  plan      conv  r_Pa"]
    for n in CASES:
        f = os.path.join(RES, n + ".json")
        e = os.path.join(RES, n + ".err.json")
        if os.path.exists(f):
            d = json.load(open(f))
            fm = d["fan_model"]
            p0 = fm.get("shutoff_Pa", fm.get("stall_Pa"))
            pl = d["plan_mm"]
            lip = d["lip_height_mm"]
            lipv = lip["centre"]
            plan = f"{pl['size_x']:.0f}x{pl['size_y']:.0f}"
            rows.append(f"{n:29s} {d['build']:7s} {p0:6.0f} {d['p_b_Pa']:5.0f}  {d['p_b_Pa'] / p0:5.2f}  {d['Q_Ls']:6.2f}  {d['fan_I_A']:5.2f}  "
                        f"{d['F_contact_N']:6.3f}  {d['min_gap_film_mm'] * 1e3:10.1f}  {lipv:6.1f}  {plan:9s} {'T' if d['converged'] else 'F'}  "
                        f"{d['root'].get('r_Pa', float('nan')):+6.1f}"
                        + (f"  plen {d['n_plenums']} gap c/s {d['worst_corner_gap_mm']:.2f}/{d['worst_side_gap_mm']:.2f}"
                           f" ties {[round(t, 1) for t in d['tie_tension_N']]}" if d.get("tie_tension_N") else ""))
            b = best_iterate(n)
            if b and abs(d["root"].get("r_Pa", 0.0)) > 20.0 and abs(b["r"]) < abs(d["root"]["r_Pa"]) - 5.0:
                rows.append(f"    ^ saved iterate is off balance; best-balanced final iterate: p_b {b['p_b']:.0f} Pa  Q {b['Q']:.2f} L/s"
                            f"  r {b['r']:+.1f} Pa  Fc loc/glob {b['Fc_loc']:.1f}/{b['Fc_glob']:.1f} N  plen {b['plen']}")
        elif os.path.exists(e):
            d = json.load(open(e))
            rows.append(f"{n:29s} ERROR {d['error'][:110]}")
        else:
            rows.append(f"{n:29s} (not run)")
    txt = "\n".join(rows)
    open(os.path.join(RES, "table.txt"), "w").write(txt + "\n")
    print(txt)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--one")
    ap.add_argument("--cases")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    if a.list:
        for n, c in CASES.items():
            print(n, c["build"], len(c["holes"]), "holes", "pad" if c["pad"] else "no pad", c["sheet"])
    elif a.one:
        run_one(a.one)
    elif a.table:
        table()
    elif a.cases or a.all:
        run_batch(a.cases.split(",") if a.cases else list(CASES), a.jobs)


if __name__ == "__main__":
    main()
