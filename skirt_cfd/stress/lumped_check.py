"""lumped_check.py -- second, independent method: hand algebra, no mesh, one fan model per build.

Two states a holed bag skirt can sit in:

  SEALED  (air caster)  the sheet lies on the floor round the holes; the bag pressure pushes on the
          floor only over the patch the holes span, so  p_bag = W / (pi r_out^2),  r_out = outer
          edge of the outermost holes.  Almost no flow.  Lifts only if the fan's shut-off pressure
          is above that.
  VENTED  (classic cushion)  the holes are open, the air fills the space under the whole deck and
          leaks out under the rim:  p_cushion = W / A_deck,  bag = cushion + orifice drop,
          flow = where the fan curve meets it, gap = flow / (Cd x rim length x jet speed).

Blower build: Delta BFB1212GH curve, current 3.30 (V/12)^2 (0.55 + 0.45 x) A, pack limit 2 A.
RS-550 build: 5030 propeller, ENGINEERING_CHECK 5.3 line (stall 364 Pa, 115 L/s at 17 000 rpm),
              rpm / amps from tools/motor_model.js motor A.

python lumped_check.py        (prints and writes results/lumped.txt)
"""
import math
import os

from scipy.optimize import brentq

RHO, G, CD = 1.20, 9.81, 0.62
A_DECK = 0.1056            # m^2, 330 x 320 (ENGINEERING_CHECK 5.2)
RIM = 1.30                 # m, deck perimeter
HERE = os.path.dirname(os.path.abspath(__file__))


def blower(V, p_scale=1.0):
    s = V / 12.0
    pm, qm = 1020.0 * s * s * p_scale, 28.5e-3 * s
    k = 8.0 / 0.013 ** 2

    def p(Q):
        x = max(Q, 0.0) / qm
        return pm * (1 - 0.757 * x - 0.251 * x ** 3.74) - k * Q * Q

    def amps(Q):
        return 3.30 * s * s * p_scale * (0.55 + 0.45 * min(Q / qm, 1.0))

    return dict(p=p, amps=amps, shut=pm, qfree=qm)


def prop(rpm, amps_):
    s = rpm / 17000.0
    p0, q0 = 364.0 * s * s, 0.115 * s
    k = 10.0 / 0.038 ** 2
    return dict(p=lambda Q: p0 * (1 - Q / q0) - k * Q * Q, amps=lambda Q: amps_, shut=p0, qfree=q0)


def sealed(W_kg, r_out_mm):
    return W_kg * G / (math.pi * (r_out_mm * 1e-3) ** 2)


def vented(fan, W_kg, hole_area_mm2):
    pc = W_kg * G / A_DECK
    A = hole_area_mm2 * 1e-6
    if fan["p"](0.0) <= pc:
        return None

    def f(Q):
        return fan["p"](Q) - pc - RHO / 2 * (Q / (CD * A)) ** 2

    Q = brentq(f, 0.0, fan["qfree"])
    pb = fan["p"](Q)
    gap = Q / (CD * RIM * math.sqrt(2 * pc / RHO))
    return dict(pc=pc, pb=pb, Q=Q, gap_mm=gap * 1e3, I=fan["amps"](Q))


SKIRTS = {
    # name: (n, d mm, outer hole edge radius mm)
    "P50 19xD32": (19, 32.0, 116.0),
    "R12 12xD32": (12, 32.0, 126.0),
    "as built 2xD24": (2, 24.0, 112.0),
    "W6 6xD25": (6, 25.0, 112.5),
}

BUILDS = [
    # label, mass kg, fan states, skirts to test, pack limit A
    ("BLOWER build (BFB1212GH), 2730 g", 2.730,
     [("fresh 12.2 V", blower(12.2)), ("nominal 11.0 V", blower(11.0)), ("tired 9.9 V", blower(9.9)),
      ("tired 9.9 V, fan -10 %", blower(9.9, 0.9))],
     ["P50 19xD32", "R12 12xD32", "as built 2xD24"], 2.0),
    ("BLOWER build (BFB1212GH), 1700 g (no nickels, light)", 1.700,
     [("fresh 12.2 V", blower(12.2)), ("nominal 11.0 V", blower(11.0)), ("tired 9.9 V", blower(9.9))],
     ["P50 19xD32", "R12 12xD32"], 2.0),
    ("RS-550 build (5030 prop, motor A), 2710 g", 2.710,
     [("fresh 18441 rpm", prop(18441, 6.3)), ("nominal 16938 rpm", prop(16938, 5.4)), ("tired 15210 rpm", prop(15210, 4.6)),
      ("nominal, stall -30 %", dict(prop(16938, 5.4), p=lambda Q, f=prop(16938, 5.4): 0.7 * f["p"](Q), shut=0.7 * prop(16938, 5.4)["shut"]))],
     ["W6 6xD25", "P50 19xD32", "R12 12xD32"], 2.0),
]


def tied(fan, W_kg, hole_area_mm2, frac):
    """Tied centre (donut): the bag is a ring, the holes feed a cushion inside the ring's floor line.
    frac = cushion area / deck area (1.0 = floor line under the deck edge, a nearly flat bag;
    0.70 = a fat ring whose floor line sits ~25 mm inboard).  Same algebra as vented()."""
    pc = W_kg * G / (A_DECK * frac)
    A = hole_area_mm2 * 1e-6
    if fan["p"](0.0) <= pc:
        return None
    Q = brentq(lambda Q: fan["p"](Q) - pc - RHO / 2 * (Q / (CD * A)) ** 2, 0.0, fan["qfree"])
    gap = Q / (CD * RIM * math.sqrt(frac) * math.sqrt(2 * pc / RHO))
    return dict(pc=pc, pb=fan["p"](Q), Q=Q, gap_mm=gap * 1e3, I=fan["amps"](Q))


TIED_HOLES = [("6xD16.6", 6, 16.6), ("6xD25", 6, 25.0), ("6xD32", 6, 32.0), ("8xD32", 8, 32.0)]
TIED_BUILDS = [
    ("BLOWER build, tied centre, 2730 g", 2.730,
     [("12.2 V", blower(12.2)), ("11.0 V", blower(11.0)), ("9.9 V", blower(9.9)), ("9.9 V -10 %", blower(9.9, 0.9))]),
    ("RS-550 build, tied centre, 2710 g", 2.710,
     [("fresh", prop(18441, 6.3)), ("nominal", prop(16938, 5.4)), ("tired", prop(15210, 4.6))]),
]


def tied_table():
    out = []
    for label, m, fans in TIED_BUILDS:
        out.append(f"\n== {label}")
        out.append("  cushion/deck  holes     fan state     cushion    bag   bag/cushion   flow   gap mm  amps")
        for frac in (1.0, 0.85, 0.70):
            for hn, n, d in TIED_HOLES:
                for fl, fan in fans:
                    v = tied(fan, m, n * math.pi * d * d / 4, frac)
                    out.append(f"  {frac:4.2f}          {hn:8s}  {fl:12s}" + (
                        f"  cannot hold the cushion ({m * G / (A_DECK * frac):.0f} Pa > shut-off {fan['shut']:.0f} Pa)" if v is None else
                        f"  {v['pc']:4.0f} Pa  {v['pb']:4.0f} Pa   {v['pb'] / v['pc']:4.2f}   {v['Q'] * 1e3:5.1f} L/s  {v['gap_mm']:5.2f}  {v['I']:4.1f}"))
    return out


def main():
    out = tied_table() if "--tied" in os.sys.argv else []
    if out:
        txt = "\n".join(out)
        open(os.path.join(HERE, "results", "lumped_tied.txt"), "w").write(txt + "\n")
        print(txt)
        return
    for label, m, fans, skirts, lim in BUILDS:
        out.append(f"\n== {label}   cushion over the deck {m * G / A_DECK:.0f} Pa")
        out.append("  skirt            fan state                shut-off |  SEALED: needs  margin  lifts? |  VENTED: bag   flow  gap mm  amps  (pack 2 A)")
        for sk in skirts:
            n, d, r_out = SKIRTS[sk]
            area = n * math.pi * d * d / 4
            for fl, fan in fans:
                ps = sealed(m, r_out)
                ok = fan["shut"] > ps
                v = vented(fan, m, area)
                vs = ("cannot hold the cushion" if v is None else
                      f"{v['pb']:5.0f} Pa {v['Q'] * 1e3:5.1f} L/s {v['gap_mm']:5.2f}  {v['I']:4.1f} {'OVER' if v['I'] > lim else 'ok'}")
                out.append(f"  {sk:15s}  {fl:23s} {fan['shut']:6.0f} Pa |  {ps:6.0f} Pa  {100 * (fan['shut'] / ps - 1):+5.0f} %   {'yes' if ok else 'NO '}   |  {vs}")
    txt = "\n".join(out)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    open(os.path.join(HERE, "results", "lumped.txt"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
