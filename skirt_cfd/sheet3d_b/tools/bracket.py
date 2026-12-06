"""Bounds for runs whose nested outer loop does not converge (the donut cases B3/B5).

The outer Newton on (p_b, H, pitch, roll) 2-cycles around the equilibrium because the field
solve at fixed globals itself stalls (inner 'maxit'/'stalled'): with the ring near-sealed the
plenum is a degenerate state (p_f -> p_b, slack inner wall, the ring opening and closing on a
sub-0.1 mm scale).  The iterates still bracket the equilibrium.  This script reads the outer
lines of a run log and reports, over the second half of the iterates:
  * the range (min..max) of p_b, H, pitch, roll   -> the bracket
  * a residual-weighted estimate (weights 1/r^2, r = |fan residual|/(5 % p_b) (+) |Fz|/(5 % W))
  * Q and fan current from the fan curve at those p_b (fan residual taken as 0), and the hole flow
    of each iterate's field (from p_b and the fan residual)
and attaches the field quantities of the last iterate (contact, footprint, plenum p_f, gaps),
which are labelled as NOT an equilibrium.

Usage: python tools/bracket.py NAME LOG [JSON_OF_LAST_ITERATE] [--W g] [--V volts] --out results/NAME_bracket.json"""
import argparse
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import skirt3d_b as S  # noqa: E402

PAT = re.compile(r"outer (\d+): inner (\w+) \((\d+) it\) G=\[([^\]]+)\] g=\(([-\d.e+]+) Pa, ([-\d.e+]+) mm, ([-\d.e+]+), ([-\d.e+]+)\)")


def q_from_pb(pb, V, cfg):
    """Q (m3/s) with fan(Q) - k_port Q^2 = p_b, by bisection."""
    kp = cfg["port_dp"] / cfg["port_Q"] ** 2
    lo, hi = 0.0, 28.5e-3 * V / 12 * cfg["fan_qscale"]
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if S.fan_p(m, V, cfg["fan"], cfg["fan_pscale"], cfg["fan_qscale"]) - kp * m * m > pb:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("log")
    ap.add_argument("last", nargs="?")
    ap.add_argument("--W", type=float, required=True, help="craft weight, g")
    ap.add_argument("--V", type=float, required=True)
    ap.add_argument("--h", type=float, default=8.0, help="mesh size of the run, mm")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = S.default_config()
    W = a.W * 1e-3 * 9.81
    its = []
    for line in open(a.log):
        m = PAT.search(line)
        if m:
            G = [float(v) for v in m.group(4).split()]
            pb, H, tx, ty = (float(m.group(i)) for i in range(5, 9))
            its.append(dict(k=int(m.group(1)), inner=m.group(2), G=G, p_b=pb, H=H, pitch=tx, roll=ty))
    if not its:
        sys.exit("no outer lines in " + a.log)
    tail = its[len(its) // 2:]
    for it in tail:
        r = math.hypot(it["G"][0] / (0.05 * it["p_b"]), it["G"][1] / (0.05 * W))
        it["r"] = max(r, 1e-3)
    wsum = sum(1 / it["r"] ** 2 for it in tail)

    def wmean(key):
        return sum(it[key] / it["r"] ** 2 for it in tail) / wsum

    def rng(key):
        return [min(it[key] for it in tail), max(it[key] for it in tail)]

    out = dict(name=a.name, V=a.V, W_g=a.W, mesh_h_mm=a.h, converged=False,
               why=("outer Newton 2-cycles: the field solve at fixed globals stalls (inner maxit/stalled) because the "
                    "near-sealed ring is a degenerate state; numbers are the bracket of the iterates, not an equilibrium"),
               n_outer=len(its), iterates_used=len(tail))
    for key, unit in (("p_b", "Pa"), ("H", "mm"), ("pitch", "deg"), ("roll", "deg")):
        out[f"{key}_{unit}_range"] = rng(key)
        out[f"{key}_{unit}_weighted"] = wmean(key)
    pbs = out["p_b_Pa_range"]
    qs = [q_from_pb(p, a.V, cfg) for p in pbs]
    out["Q_Ls_range_from_fan_curve"] = sorted(v * 1e3 for v in qs)
    qw = q_from_pb(out["p_b_Pa_weighted"], a.V, cfg)
    out["Q_Ls_weighted"] = qw * 1e3
    out["fan_current_A_unverified_range"] = sorted(S.fan_current(q, a.V) for q in qs)
    best = min(tail, key=lambda it: it["r"])
    out["best_iterate"] = dict(k=best["k"], p_b_Pa=best["p_b"], H_mm=best["H"], pitch_deg=best["pitch"], roll_deg=best["roll"],
                               fan_residual_Pa=best["G"][0], Fz_residual_N=best["G"][1], inner=best["inner"])
    # hole flow of each iterate's field: G[0] = p_b - (fan(Q) - k_port Q^2)  ->  Q = fan^-1(p_b - G[0])
    qh = [q_from_pb(it["p_b"] - it["G"][0], a.V, cfg) * 1e3 for it in tail]
    out["Q_Ls_holes_range"] = [min(qh), max(qh)]
    out["Q_Ls_holes_weighted"] = sum(q / it["r"] ** 2 for q, it in zip(qh, tail)) / wsum
    out["fan_current_A_unverified_at_Q_holes_weighted"] = S.fan_current(out["Q_Ls_holes_weighted"] * 1e-3, a.V)
    out["Fz_residual_N_range"] = [min(it["G"][1] for it in tail), max(it["G"][1] for it in tail)]
    if a.last and os.path.exists(a.last):
        d = json.load(open(a.last))
        r = d[0] if isinstance(d, list) else d
        keep = ("p_b_Pa", "Q_Ls", "Q_per_hole_Ls", "lip_bottom_height_mm", "contact_force_N", "contact_area_cm2",
                "footprint_area_cm2_gap_lt_0p5mm", "film_lift_N", "min_gap_mm", "min_gap_at_mm", "gap_at_holes", "tie_tension_N",
                "centre", "p_f_max_Pa", "plan_size_mm", "rule3a_margin_mm", "pad", "vertical_balance_floor_over_W")
        out["last_iterate_NOT_equilibrium"] = {k: r.get(k) for k in keep if k in r}
    with open(a.out, "w") as f:
        json.dump(out, f, indent=1, default=float)
    print(json.dumps({k: v for k, v in out.items() if k != "last_iterate_NOT_equilibrium"}, default=float, indent=None))


if __name__ == "__main__":
    main()
