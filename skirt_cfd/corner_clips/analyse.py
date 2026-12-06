"""analyse.py -- table of the corner-clip runs against their control, and the foot estimate.

python analyse.py            (prints, and writes results/table.txt)
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
STRESS = os.path.join(HERE, "..", "stress", "results")
ORDER = ["ctrl", "S28", "S32", "E30", "E34", "E38", "O4h12", "O4h25", "O4h40", "C5", "T48", "T44"]
WHAT = {"ctrl": "no clip (control)", "S28": "inside, short, a 28", "S32": "inside, short, a 32",
        "E30": "inside, tall, a 30", "E34": "inside, tall, a 34", "E38": "inside, tall, a 38",
        "O4h12": "outside guard, 12 deep", "O4h25": "outside guard, 25 deep", "O4h40": "outside guard, 40 deep",
        "C5": "no clip, corners cut -5", "T48": "corner tether 48", "T44": "corner tether 44"}
MU = (0.1, 0.3)             # sliding friction, PTFE-tipped .. bare PLA or film on a smooth floor (assumed)
K_HEAVE = (0.9, 1.2)        # N/mm, the model's push stiffness (SKIRT_SPEC.md 3.1)


def load(name):
    p = os.path.join(RES, name + ".json")
    if os.path.exists(p):
        return json.load(open(p))
    return None


def last_eval(name):
    """a run that did not finish: the last 'final' line of its log, if any."""
    p = os.path.join(RES, "logs", name + ".log")
    if not os.path.exists(p):
        return None
    lines = [l.strip() for l in open(p, errors="replace") if "p_b" in l]
    return lines[-1] if lines else None


def row(r):
    s = r["sectors"]
    c = [s[k]["contact_N"] for k in ("corner_FR", "corner_FL", "corner_BL", "corner_BR")]
    sd = sum(s[k]["contact_N"] for k in s if k.startswith("side"))
    return dict(p=r["p_b_Pa"], res=r["root"]["r_Pa"], Q=r["Q_Ls"], I=r["fan_I_A"], lip=r["lip_height_mm"]["centre"],
                Fc=r["F_contact_N"], corners=c, sides=sd, area=r["contact_area_cm2"],
                plan=(r["plan_mm"]["size_x"], r["plan_mm"]["size_y"]), pad=r["pad"]["min_clearance_mm"],
                side_gap=r["worst_side_gap_mm"], ties=r["tie_tension_N"], clip=r.get("clip"), t=r["run_s"],
                roll=r["roll_deg"], pitch=r["pitch_deg"], rule=r["rule3a_ok"])


def main():
    out = []
    P = out.append
    conds = sorted({re.sub(r"^cc_[^_]+_", "", os.path.basename(f)[:-5]) for f in glob.glob(os.path.join(RES, "cc_*.json")) if not f.endswith(".err.json")})
    for cn in conds:
        P(f"\n=== {cn}  (race skirt: pad on the pillars, 6 x D25 on r 95; SIMULATED ONLY) ===")
        P(f"{'case':7s} {'what':24s} {'p_b':>6s} {'resid':>6s} {'Q':>6s} {'I':>5s} {'lip':>5s} {'F_c':>6s} {'d F_c':>6s}  {'corners FR/FL/BL/BR N':27s} {'sides':>5s} {'cm2':>4s} "
          f"{'plan mm':>13s} {'pad':>5s} {'clip push N':>11s} {'s':>5s}")
        ctrl = load(f"cc_ctrl_{cn}")
        c0 = row(ctrl) if ctrl else None
        for k in ORDER:
            name = f"cc_{k}_{cn}"
            r = load(name)
            if r is None:
                e = os.path.join(RES, name + ".err.json")
                msg = json.load(open(e))["error"] if os.path.exists(e) else "not run / still running"
                P(f"{k:7s} {WHAT[k]:24s} -- {msg[:90]}")
                le = last_eval(name)
                if le:
                    P(f"{'':32s} last: {le[:150]}")
                continue
            a = row(r)
            d = "" if c0 is None else f"{a['Fc'] - c0['Fc']:+.2f}"
            cl = "" if not a["clip"] else f"{sum(a['clip']['push_N']) / 4:.2f} each"
            P(f"{k:7s} {WHAT[k]:24s} {a['p']:6.1f} {a['res']:+6.1f} {a['Q']:6.2f} {a['I']:5.2f} {a['lip']:5.1f} {a['Fc']:6.2f} {d:>6s}  "
              f"{'/'.join('%.2f' % v for v in a['corners']):27s} {a['sides']:5.2f} {a['area']:4.0f} {a['plan'][0]:6.1f}x{a['plan'][1]:5.1f} {a['pad']:5.1f} {cl:>11s} {a['t']:5.0f}")
            if len(a["ties"]) > 4:
                P(f"{'':32s} corner tether tension N: {' '.join('%.2f' % t for t in a['ties'][4:])}   pillar ties: {' '.join('%.2f' % t for t in a['ties'][:4])}")
            if a["clip"]:
                P(f"{'':32s} film nodes on each clip: {a['clip']['nodes']}   clip bottoms above the floor mm: {' '.join('%.1f' % v for v in a['clip']['bottom_above_floor_mm'])}")
    # ---- the foot estimate (not a film-solver result)
    P("\n=== a clip long enough to be a FOOT (estimate from ride heights, not a film-solver run) ===")
    lips = {}
    for V, f in (("9.9", "blw_pil_6d25r95_9.9V_2600g*"), ("11.0", "blw_pil_6d25r95_11.0V_2600g*"), ("12.2", "blw_pil_6d25r95_12.2V_2600g*")):
        for p in sorted(glob.glob(os.path.join(STRESS, f + ".json"))):
            r = json.load(open(p))
            if abs(r["root"]["r_Pa"]) < 10:
                lips[V] = r["lip_height_mm"]["centre"]
    P("lip height in flight at 2600 g, D25 (stress batch, balanced runs): " + ", ".join(f"{v} V {h:.1f} mm" for v, h in lips.items()))
    if lips:
        lo, hi = min(lips.values()), max(lips.values())
        P(f"a foot that 'just touches' has to be {lo:.1f} mm long on a tired pack and {hi:.1f} mm on a fresh one: {hi - lo:.1f} mm apart.")
        for over in (1.0, 2.0, hi - lo):
            f = [k * over for k in K_HEAVE]
            P(f"  foot {over:.1f} mm too long: carries {f[0]:.1f}-{f[1]:.1f} N of the weight, drag {MU[0] * f[0]:.2f}-{MU[1] * f[1]:.2f} N (mu {MU[0]}-{MU[1]})")
        P(f"  today's film contact for comparison: 0.5-0.8 N, drag {MU[0] * 0.5:.2f}-{MU[1] * 0.8:.2f} N at the same mu")
    txt = "\n".join(out)
    print(txt)
    open(os.path.join(RES, "table.txt"), "w").write(txt + "\n")


if __name__ == "__main__":
    main()
