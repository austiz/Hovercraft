"""Design families for pillow_opt.py (run: python pillow_opt.py fam1|fam2|fam3|fam4|fam5|best).
Every case is solved at the binding corner 9.9 V / 2730 g unless the family varies V or W."""
import json
import math
import os
import sys

import pillow_opt as po

MM = 1e-3
# pads ------------------------------------------------------------------------------------------
# areal masses: solid PLA = t * 1240 kg/m^3.  "Sandwich" = a printed plate with two 0.6 mm skins and a
# 15 % infill core (ESTIMATE, unverified: (1.2 mm + 0.15 (t - 1.2 mm)) * 1240).  Foam board 0.20 kg/m^2 is
# axisym2's THICK value (its own assumption).
def sandwich_areal(t):
    return (1.2e-3 + 0.15 * (t - 1.2e-3)) * 1240.0


AS_BUILT = dict(kind="rigid", r_p=0.070, t_p=0.48e-3, areal=None, r_r=0.0, e=0.0)
B1_RINGS = [dict(s=0.100, N=2, d=0.024)]


def pocket(r_p, land, e, t=3e-3, areal=None):
    return dict(kind="rigid", r_p=r_p, t_p=t, areal=sandwich_areal(t) if areal is None else areal,
                r_r=r_p - land, e=e)


def fam1():
    """multi-ring / distributed perforation, thin pad (as built) and no pad."""
    sets = {"20-50-90": (0.02, 0.05, 0.09), "30-60-90": (0.03, 0.06, 0.09), "40-90": (0.04, 0.09),
            "30-60-90-120": (0.03, 0.06, 0.09, 0.12), "60-100-140": (0.06, 0.10, 0.14), "100-150": (0.10, 0.15),
            "50-100-170(wall)": (0.05, 0.10, 0.17), "90-200(wall)": (0.09, 0.20)}
    items = []
    for nm, radii in sets.items():
        for A_tot in (1000e-6, 4000e-6, 10000e-6, 20000e-6):
            for d in (0.008, 0.020):
                rings, A_act = [], 0.0
                for s in radii:
                    Nmax = int(0.9 * 2 * math.pi * s / d)
                    N = max(1, min(Nmax, round(A_tot / len(radii) / (math.pi * d * d / 4))))
                    rings.append(dict(s=s, N=N, d=d))
                    A_act += N * math.pi * d * d / 4
                for pn, pad in (("pad70", AS_BUILT), ("nopad", dict(kind="none", r_p=0.0, t_p=0.0, r_r=0.0, e=0.0))):
                    tag = f"F1 {pn} r={nm} d={d/MM:.0f} A={A_act*1e6:.0f}"
                    items.append((tag, po.D_(pad=pad, rings=rings)))
    return items


def fam1v():
    """the same perforation sets under the vented-interface contact convention (covered holes pressurise the
    contact interior to p_b): optimistic bound, D20 holes only, plus B1 itself."""
    items = [(t.replace("F1 ", "F1v "), dict(D, vent_contact=True)) for t, D in fam1() if " d=20 " in t]
    items.append(("F1v B1 pad70", po.D_(pad=AS_BUILT, rings=B1_RINGS, vent_contact=True)))
    items.append(("F1v B1 nopad", po.D_(pad=dict(kind="none", r_p=0.0, t_p=0.0, r_r=0.0, e=0.0), rings=B1_RINGS,
                                        vent_contact=True)))
    return items


def fam2():
    items = []
    # (a) plain pads, stiff vs soft, B1 holes
    for r_p in (0.050, 0.070, 0.100, 0.125):
        for t in (0.5e-3, 2e-3, 5e-3, 10e-3):
            ar = t * 1240.0 if t <= 2e-3 else sandwich_areal(t)
            items.append((f"F2a rigid r_p={r_p/MM:.0f} t={t/MM:.1f}",
                          po.D_(pad=dict(kind="rigid", r_p=r_p, t_p=t, areal=ar, r_r=0.0, e=0.0), rings=B1_RINGS)))
            if t <= 2e-3:
                items.append((f"F2a soft r_p={r_p/MM:.0f} t={t/MM:.1f}",
                              po.D_(pad=dict(kind="soft", r_p=r_p, t_p=t, areal=ar, r_r=0.0, e=0.0), rings=B1_RINGS)))
    items.append(("F2a nopad", po.D_(pad=dict(kind="none", r_p=0.0, t_p=0.0, r_r=0.0, e=0.0), rings=B1_RINGS)))
    items.append(("F2a foam5 r_p=70", po.D_(pad=dict(kind="rigid", r_p=0.07, t_p=5e-3, areal=0.20, r_r=0, e=0),
                                            rings=B1_RINGS)))
    # (b) pocket pads = hydrostatic air-caster bearing fed from the bag
    for r_p in (0.100, 0.110, 0.120, 0.125):
        for land in (0.005, 0.010, 0.015):
            for e in (1e-3, 3e-3):
                r_r = r_p - land
                feeds = {"8xD6": [dict(s=0.5 * r_p, N=8, d=0.006)],
                         "2xD24": [dict(s=min(0.100, r_r - 0.015), N=2, d=0.024)],
                         "12xD10": [dict(s=0.6 * r_p, N=12, d=0.010)],
                         "4xD24": [dict(s=0.6 * r_p, N=4, d=0.024)]}
                for fn, rings in feeds.items():
                    items.append((f"F2b pocket r_p={r_p/MM:.0f} land={land/MM:.0f} e={e/MM:.0f} {fn}",
                                  po.D_(pad=pocket(r_p, land, e), rings=rings)))
    return items


def fam2c(best_pad, best_rings):
    """pocket pad variants: thickness / mass / stiff-light, outside-brief diameters."""
    items = []
    for t, ar, nm in ((2e-3, sandwich_areal(2e-3), "sandwich2"), (3e-3, sandwich_areal(3e-3), "sandwich3"),
                      (5e-3, sandwich_areal(5e-3), "sandwich5"), (10e-3, sandwich_areal(10e-3), "sandwich10"),
                      (3e-3, 3e-3 * 1240, "solid3"), (5e-3, 0.20, "foam5")):
        pad = dict(best_pad, t_p=t, areal=ar)
        items.append((f"F2c {nm}", po.D_(pad=pad, rings=best_rings)))
    for r_p in (0.130, 0.140):   # D260 / D280: bigger than the brief's 250 and the P1S bed (256)
        land = best_pad["r_p"] - best_pad["r_r"]
        pad = dict(best_pad, r_p=r_p, r_r=r_p - land)
        rings = [dict(rg, s=rg["s"] * r_p / best_pad["r_p"]) for rg in best_rings]
        items.append((f"F2c D{2*r_p/MM:.0f} (outside brief)", po.D_(pad=pad, rings=rings)))
    return items


def fam3(designs):
    items = []
    for nm, D in designs:
        for ds in (-0.040, -0.020, 0.0, 0.020, 0.040):
            items.append((f"F3 {nm} slack={(0.0604+ds)/MM:.1f}", dict(D, slack=0.0604 + ds)))
    return items


def fam4(designs):
    items = []
    for nm, D in designs:
        for N in (4, 8, 16):
            for d in (0.004, 0.006):
                items.append((f"F4 {nm} bypass {N}xD{d/MM:.0f}", dict(D, bypass=dict(N=N, d=d))))
    # oblong holes replacing B1's two round ones
    for l, w, radial in ((0.040, 0.012, True), (0.060, 0.012, True), (0.060, 0.024, True), (0.060, 0.012, False),
                         (0.080, 0.016, True)):
        for N in (2, 4):
            items.append((f"F4 oblong {N}x{l/MM:.0f}x{w/MM:.0f} {'radial' if radial else 'tangential'} @100",
                          po.D_(pad=AS_BUILT, rings=[dict(s=0.100, N=N, l=l, w=w, radial=radial)])))
    return items


def fam5(designs):
    items = []
    for nm, D in designs:
        for V in (12.2, 11.0, 9.9):
            for W in (1700.0, 2641.0, 2730.0):
                items.append((f"F5 {nm} V={V} W={W:.0f}", dict(D, V=V, W_g=W)))
    return items


def load(name):
    with open(os.path.join(po.RES, name + ".json")) as f:
        return json.load(f)


def main(cmd):
    if cmd == "fam1":
        po.run(fam1(), "fam1")
    elif cmd == "fam2":
        po.run(fam2(), "fam2")
    elif cmd == "fam12":
        po.run(fam2() + fam1() + fam1v(), "fam12")
    elif cmd == "post":
        best = json.load(open(os.path.join(po.RES, "best_designs.json")))
        designs = [(b["name"].split()[0], b["design"]) for b in best]
        d0 = designs[0][1]
        po.run(fam2c(d0["pad"], d0["rings"]) + fam3(designs) + fam4(designs) + fam5(designs), "fam_post")
    elif cmd in ("fam2c", "fam3", "fam4", "fam5"):
        best = json.load(open(os.path.join(po.RES, "best_designs.json")))
        designs = [(b["name"], b["design"]) for b in best]
        if cmd == "fam2c":
            d0 = designs[0][1] if not best[0].get("pocket_ref") else best[0]["pocket_ref"]
            po.run(fam2c(d0["pad"], d0["rings"]), "fam2c")
        elif cmd == "fam3":
            po.run(fam3(designs), "fam3")
        elif cmd == "fam4":
            po.run(fam4(designs), "fam4")
        else:
            po.run(fam5(designs), "fam5")
    elif cmd.startswith("rerun:"):
        _, a, b = cmd.split(":")
        rerun_failed(a, b)
    else:
        print(__doc__)
        print(po.__doc__)


def rerun_failed(name, out_name):
    """re-solve the cases of results/<name>.json whose status is none/error, write results/<out_name>.json"""
    prev = load(name)
    items = [(o["tag"], o["design"]) for o in prev if o["status"] in ("none", "error")]
    print(f"rerun {len(items)} cases", flush=True)
    po.run(items, out_name)
