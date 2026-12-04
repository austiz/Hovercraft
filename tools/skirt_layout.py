# tools/skirt_layout.py: draws skirt_layout.png, the one-page picture of the
# skirt for the blower race build: where to cut the sheet, where the deck, the
# wear pad and the two holes go, a section of the craft floating, and the lift
# numbers at full weight.
#
#   python tools/skirt_layout.py
#
# It is a picture to build from, NOT an actual-size template: the actual-size
# hole template is skirt_hole_template.pdf (tools/skirt_template.js).  Sizes
# come from hovercraft_parts.scad and skirt_template.js, so the picture can't
# drift from the printed parts.  Needs Python 3 and matplotlib.

import math
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "skirt_layout.png")


def knob(text, name):
    m = re.search(r"^%s\s*=\s*([\d.]+)\s*;" % name, text, re.M)
    assert m, name + " not found"
    return float(m.group(1))


scad = open(os.path.join(ROOT, "hovercraft_parts.scad"), encoding="utf-8").read()
DECK_X = knob(scad, "DECK_X")
DECK_Y = knob(scad, "DECK_Y")
LIP_CROWN = knob(scad, "LIP_CROWN")
LIP_H = knob(scad, "LIP_H")
LIP_RIDGE = knob(scad, "LIP_RIDGE")
WEAR_PAD_D = knob(scad, "WEAR_PAD_D")

js = open(os.path.join(ROOT, "tools", "skirt_template.js"), encoding="utf-8").read()
HOLE_R = float(re.search(r"const HOLE_R\s*=\s*([\d.]+)", js).group(1))
m = re.search(r"holes:\s*(\d+),\s*d:\s*([\d.]+),\s*later:\s*\[([\d.,\s]*)\]", js)   # the first page: the blower
HOLES, HOLE_D = int(m.group(1)), float(m.group(2))
LATER = [float(v) for v in m.group(3).split(",") if v.strip()]
assert HOLES == 2, "this picture is the two-hole blower skirt"

# ------- knobs (mm unless said)
SHEET = (480.0, 470.0)   # the plastic, left-right x front-back (ENGINEERING_CHECK 9.1b)
EDGE_H = LIP_H + 0.8     # the deck edge the sheet climbs: the lip wall and the band's skin
WRAP = EDGE_H + 2.2      # sheet used getting round the ridge and up the wall to the top face
PATCH = 45.0             # the clear-tape patch a hole is cut through (4-5 cm)
BOX = 400.0              # rule 3a
CRAFT_KG = 2.669         # loaded, all 200 nickels aboard (ENGINEERING_CHECK 5.1)
DESIGN_KG = 2.73         # the figure the margins in ENGINEERING_CHECK are worked at
P0, Q0 = 1020.0, 28.5e-3  # Delta BFB1212GH at 12 V: shut-off Pa, free air m3/s; a straight line between
PATH_LOSS = 8.0          # Pa, the guarded air path (ENGINEERING_CHECK 8.7)
CD = 0.62                # sharp-edged hole
VOLTS = [("tired", 9.9), ("nominal", 11.0), ("fresh", 12.2)]   # at the blower's leads (8.7)
RHO, G = 1.2, 9.80665

# ------- geometry
RIDGE_X, RIDGE_Y = DECK_X + 2 * LIP_RIDGE, DECK_Y + 2 * LIP_RIDGE
SLACK = (SHEET[0] - RIDGE_X) / 2 - WRAP          # free sheet a side, the bag's puffed wall
assert abs((SHEET[1] - RIDGE_Y) / 2 - WRAP - SLACK) < 0.01, "the sheet's slack differs front-back and left-right"
PUFF = SLACK / math.pi                           # floating: the wall is a half circle, this far past the ridge
BAG_H = 2 * PUFF                                 # ... and the bag this deep
PUFF_MAX = max(SLACK * (1 - math.sin(p)) / (p - math.sin(p))
               for p in [math.pi / 2 + i * 0.001 for i in range(4700)])   # the worst arc the slack allows


def crowned(dx, dy, c, n=80):
    """the deck's bowed edge (deck_edge_2d), grown to dx x dy; corners left sharp"""
    cx, cy = dx / 2, dy / 2
    for _ in range(50):                          # where the top side meets the right side
        cy = dy / 2 - c * (2 * cx / dx) ** 2
        cx = dx / 2 - c * (2 * cy / dy) ** 2
    top = [(-cx + 2 * cx * i / n, dy / 2 - c * (2 * (-cx + 2 * cx * i / n) / dx) ** 2) for i in range(n + 1)]
    right = [(dx / 2 - c * (2 * (cy - 2 * cy * i / n) / dy) ** 2, cy - 2 * cy * i / n) for i in range(n + 1)]
    return top + right + [(-x, -y) for x, y in top] + [(-x, -y) for x, y in right]


def area(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


A_CUSHION = area(crowned(DECK_X, DECK_Y, LIP_CROWN)) * 1e-6     # m2: the deck, nothing for the bag's walls


def float_point(volts, kg, holes=HOLES, d=HOLE_D):
    """blower line against the holes, which empty into the cushion at weight / area"""
    p0, q0 = P0 * (volts / 12) ** 2, Q0 * volts / 12
    pc = kg * G / A_CUSHION
    k = RHO / 2 / (CD * holes * math.pi * (d / 2000) ** 2) ** 2
    a, b, c = k, p0 / q0, -(p0 - PATH_LOSS - pc)
    q = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return dict(pc=pc, bag=pc + k * q * q, q=q * 1000, shut=p0)


pts = {name: float_point(v, CRAFT_KG) for name, v in VOLTS}
float_x, float_y = RIDGE_X + 2 * PUFF, RIDGE_Y + 2 * PUFF
worst_x, worst_y = RIDGE_X + 2 * PUFF_MAX, RIDGE_Y + 2 * PUFF_MAX
assert worst_x < BOX and worst_y < BOX, "rule 3a: the sheet's slack lets the bag puff past the 40 cm box"
assert pts["tired"]["shut"] > 2 * pts["tired"]["pc"], "the blower's margin on a tired pack is under 2x"
assert HOLE_R - max([HOLE_D] + LATER) / 2 - WEAR_PAD_D / 2 >= 10, "a hole is too near the pad"
assert HOLE_R + PATCH / 2 < RIDGE_X / 2 - 20, "a tape patch reaches the bag's wall"

# ------- drawing
INK, BLUE, RED, GREY, PALE = "#1a1a1a", "#1f5fa8", "#c0392b", "#7a7a7a", "#e9eef4"
FIG_H = 12.0             # inches; the text column's line spacing is worked from it
fig = plt.figure(figsize=(16, FIG_H), dpi=150, facecolor="white")
fig.text(0.03, 0.962,"AEOLUS skirt: cut and hole layout", fontsize=22, weight="bold", color=INK)
fig.text(0.03, 0.937,"Blower race build. Bag's outside face, deck upside down. NOT actual size: "
         "print skirt_hole_template.pdf (page 1) at 100 % for the holes.", fontsize=11, color=GREY)

# --- plan
ax = fig.add_axes([0.03, 0.04, 0.56, 0.87])
ax.set_aspect("equal")
ax.set_xlim(-300, 300)
ax.set_ylim(-292, 290)
ax.axis("off")
sx, sy = SHEET[0] / 2, SHEET[1] / 2
ax.add_patch(Rectangle((-sx, -sy), SHEET[0], SHEET[1], fc="#d5dbe2", ec=INK, lw=2))                  # the wrap strip shows as the rim
ax.add_patch(Rectangle((-sx + WRAP, -sy + WRAP), SHEET[0] - 2 * WRAP, SHEET[1] - 2 * WRAP, fc=PALE, ec=GREY, lw=0.8, ls=(0, (4, 3))))
ax.add_patch(Polygon(crowned(RIDGE_X, RIDGE_Y, LIP_CROWN), fc="white", ec=BLUE, lw=1.6, ls=(0, (7, 3))))
ax.plot([-sx + 30, sx - 30], [0, 0], color=GREY, lw=0.5, ls=(0, (10, 3, 2, 3)))
ax.plot([0, 0], [-sy + 30, sy - 60], color=GREY, lw=0.5, ls=(0, (10, 3, 2, 3)))
ax.add_patch(Circle((0, 0), WEAR_PAD_D / 2, fc="#f3e6b8", ec=INK, lw=1.4))
ax.text(0, 16, "WEAR PAD", ha="center", fontsize=11, weight="bold", color=INK)
ax.text(0, -4, "Ø%g, taped to the outside,\nchamfer toward the track" % WEAR_PAD_D, ha="center", va="top", fontsize=8.5, color=INK)
for s in (-1, 1):
    x = s * HOLE_R
    ax.add_patch(Rectangle((x - PATCH / 2, -PATCH / 2), PATCH, PATCH, fc="white", ec=GREY, lw=0.9, ls=(0, (2, 2))))
    for d in LATER:
        ax.add_patch(Circle((x, 0), d / 2, fc="none", ec=RED, lw=0.7, ls=(0, (2, 1.5))))
    ax.add_patch(Circle((x, 0), HOLE_D / 2, fc="white", ec=RED, lw=2))
    ax.plot([x - 4, x + 4], [0, 0], color=RED, lw=0.8)
    ax.plot([x, x], [-4, 4], color=RED, lw=0.8)


def dim(a, b, text, off=(0, 0), color=INK, fs=9.5, **kw):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=9, lw=0.9, color=color, shrinkA=0, shrinkB=0))
    ax.text((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], text, fontsize=fs, color=color, ha="center", va="center", **kw)


def note(xy, xytext, text, color=INK, ha="left", fs=9.5):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.8, color=color, shrinkA=2, shrinkB=1))


dim((-sx, -sy - 16), (sx, -sy - 16), "%g mm  (48 cm)  left to right" % SHEET[0], off=(0, -11))
dim((-sx - 16, -sy), (-sx - 16, sy), "%g mm  (47 cm)  front to back" % SHEET[1], off=(-11, 0), rotation=90)
dim((0, -52 - PATCH / 2), (HOLE_R, -52 - PATCH / 2), "%g" % HOLE_R, off=(0, -9), color=RED)
dim((-HOLE_R, -52 - PATCH / 2), (0, -52 - PATCH / 2), "%g" % HOLE_R, off=(0, -9), color=RED)
for x in (-HOLE_R, 0, HOLE_R):
    ax.plot([x, x], [-PATCH / 2 - 4 if x else -WEAR_PAD_D / 2 - 2, -58 - PATCH / 2], color=RED, lw=0.5)
yd = -105
dim((sx - WRAP, yd), (RIDGE_X / 2 - LIP_CROWN * (2 * yd / RIDGE_Y) ** 2, yd), "", color=BLUE)
note((sx - WRAP - SLACK / 2, yd - 2), (88, yd - 34), "%.0f mm of slack a side:\nthe bag's puffed wall" % SLACK, color=BLUE, ha="center")
note((sx - WRAP / 2, 150), (sx + 6, 150), "%.0f mm rim:\nup the lip\nwall, under\nthe tape" % WRAP)
note((RIDGE_X / 2 - 1.5, 80), (sx + 6, 80), "deck lands\nhere when\nit floats", color=BLUE)
note((HOLE_R + HOLE_D / 2 * 0.7, HOLE_D / 2 * 0.7), (106, 70), "HOLE: cut Ø%g\nthrough the\ntape patch" % HOLE_D, color=RED, ha="center")
note((HOLE_R + max(LATER) / 2 * 0.7, -max(LATER) / 2 * 0.72), (sx + 6, -40),
     "dashed:\nØ%s,\nonly if it\ndrags" % ", Ø".join("%g" % d for d in LATER), color=RED)
note((-HOLE_R - PATCH / 2, PATCH / 2 - 6), (-100, 70), "%g mm square of\nclear packing tape,\nstuck on first" % PATCH, color=GREY, ha="center")
ax.add_patch(FancyArrowPatch((0, 96), (0, 150), arrowstyle="-|>", mutation_scale=26, lw=3.5, color=INK))
ax.text(14, 122, "FRONT", fontsize=15, weight="bold", color=INK, va="center")
ax.text(14, 106, "write it on the sheet", fontsize=8.5, color=INK, va="center")
ax.text(0, sy - 30, "deck edge (lip ridge) %.0f × %.0f, sides bowed %g" % (RIDGE_X, RIDGE_Y, LIP_CROWN),
        ha="center", fontsize=9, color=BLUE)
ax.text(0, -sy + 32, "corners: fold like a parcel, tape flat", ha="center", fontsize=9, color=INK)
ax.text(0, sy + 8, "CUT THE SHEET ON THIS LINE (3 mil plastic)", ha="center", fontsize=10, weight="bold", color=INK)

# --- section, floating (heights drawn x2)
ZS = 2.0
gap = 2.0                                        # drawn; the real one is in the label
bx = fig.add_axes([0.61, 0.60, 0.37, 0.32])
bx.set_aspect("equal")
bx.set_xlim(-215, 215)
bx.set_ylim(-52, 225)
bx.axis("off")
bx.text(-215, 216, "Floating, seen from the front", fontsize=13, weight="bold", color=INK)
bx.text(-215, 201,"heights drawn ×2, the gap under the bag much more", fontsize=8.5, color=GREY)
bx.plot([-215, 215], [0, 0], color=INK, lw=1.5)
for x in range(-210, 215, 12):
    bx.plot([x, x - 7], [0, -7], color=GREY, lw=0.5)
zb = (BAG_H + gap) * ZS                          # the ridge's underside
bx.add_patch(Rectangle((-DECK_X / 2, zb), DECK_X, EDGE_H * ZS, fc="#c9c9c9", ec=INK, lw=1))
bx.add_patch(Rectangle((-30, zb - 1), 60, EDGE_H * ZS + 2, fc="white", ec="none"))
bx.add_patch(Rectangle((-60, zb + EDGE_H * ZS), 120, 34, fc="#8fb7b3", ec=INK, lw=1))
bx.text(0, zb + EDGE_H * ZS + 17, "blower", ha="center", va="center", fontsize=9)
t = [math.pi / 2 - math.pi * i / 40 for i in range(41)]
for s in (-1, 1):
    wall = [(s * (RIDGE_X / 2 + PUFF * math.cos(a)), (gap + PUFF + PUFF * math.sin(a)) * ZS) for a in t]
    bx.plot(*zip(*wall), color=BLUE, lw=2)
    for x0, x1 in ((0, HOLE_R - HOLE_D / 2), (HOLE_R + HOLE_D / 2, RIDGE_X / 2)):
        bx.plot([s * x0, s * x1], [gap * ZS, gap * ZS], color=BLUE, lw=2)
    bx.add_patch(FancyArrowPatch((s * 12, zb + 4), (s * 80, 30), arrowstyle="-|>", mutation_scale=11, lw=1.2, color=RED,
                                 connectionstyle="arc3,rad=%g" % (-0.25 * s)))
    bx.add_patch(FancyArrowPatch((s * HOLE_R, 22), (s * HOLE_R, -3), arrowstyle="-|>", mutation_scale=11, lw=1.2, color=RED))
    bx.add_patch(FancyArrowPatch((s * 122, -14), (s * 196, -14), arrowstyle="-|>", mutation_scale=11, lw=1.2, color=RED))
    bx.plot([s * BOX / 2, s * BOX / 2], [0, 186], color=INK, lw=1, ls=(0, (6, 3)))
bx.plot([-WEAR_PAD_D / 2, WEAR_PAD_D / 2], [gap * ZS - 2.2, gap * ZS - 2.2], color="#b8962e", lw=3.5, solid_capstyle="butt")
bx.text(0, 42, "BAG  %.0f–%.0f Pa" % (pts["tired"]["bag"], pts["fresh"]["bag"]), ha="center", fontsize=11, weight="bold", color=BLUE)
bx.text(0, -17, "pad", ha="center", fontsize=8.5, color="#8a6d14")
bx.text(0, -36, "CUSHION  %.0f Pa: it carries the craft" % pts["nominal"]["pc"], ha="center", fontsize=11, weight="bold", color=RED)
bx.text(BOX / 2 - 3, 178, "40 cm box", ha="right", fontsize=8.5, color=INK)
bx.add_patch(FancyArrowPatch((-float_x / 2, 152), (float_x / 2, 152),arrowstyle="<|-|>", mutation_scale=9, lw=0.9, color=INK,
                             shrinkA=0, shrinkB=0))
for s in (-1, 1):
    bx.plot([s * float_x / 2, s * float_x / 2], [(gap + PUFF) * ZS, 158], color=INK, lw=0.5)
bx.text(0, 156,"%.0f mm across the puffed bag (%.0f front to back)" % (float_x, float_y),
        ha="center", va="bottom", fontsize=9, color=INK)

# --- numbers and steps
TXT_H = 0.55             # the text column's share of the page height
cx = fig.add_axes([0.61, 0.03, 0.37, TXT_H])
cx.axis("off")
cx.set_xlim(0, 1)
cx.set_ylim(0, 1)
LH = 10.5 * 1.45 / 72 / (FIG_H * TXT_H)   # one 10.5 pt line, in the column's units
y = 0.985
cx.text(0, y, "At full weight: %.2f kg, all 200 nickels aboard" % CRAFT_KG, fontsize=13, weight="bold", color=INK, va="top")
rows = [("", "tired", "nominal", "fresh"),
        ("volts at the blower", *["%.1f V" % v for _, v in VOLTS]),
        ("cushion needed", *["%.0f Pa" % pts[n]["pc"] for n, _ in VOLTS]),
        ("blower can hold (shut-off)", *["%.0f Pa" % pts[n]["shut"] for n, _ in VOLTS]),
        ("margin on the need", *["%.1f×" % (pts[n]["shut"] / pts[n]["pc"]) for n, _ in VOLTS]),
        ("bag, 2 × Ø%g holes" % HOLE_D, *["%.0f Pa" % pts[n]["bag"] for n, _ in VOLTS]),
        ("air under the craft", *["%.1f L/s" % pts[n]["q"] for n, _ in VOLTS])]
y -= 2.2 * LH
for i, r in enumerate(rows):
    w = "bold" if i == 0 else "normal"
    cx.text(0.0, y, r[0], fontsize=10.5, color=INK, va="top")
    for j, v in enumerate(r[1:]):
        cx.text(0.60 + 0.19 * j, y, v, fontsize=10.5, color=INK, va="top", ha="right", weight=w)
    y -= 1.25 * LH
d = float_point(11.0, DESIGN_KG)
cx.text(0, y - 0.2 * LH,"Deck area %.0f cm² (bowed edge), nothing counted for the bag's walls.  At the\n%.2f kg design figure the need is %.0f Pa.  "
        "Floating size %.0f × %.0f mm, at most\n%.0f × %.0f whatever shape the bag takes: inside the %g mm box (rule 3a)."
        % (A_CUSHION * 1e4, DESIGN_KG, d["pc"], float_x, float_y, worst_x, worst_y, BOX),
        fontsize=9, color=GREY, va="top", linespacing=1.45)
y -= 4.4 * LH
cx.text(0, y, "Build it", fontsize=13, weight="bold", color=INK, va="top")
steps = ["Cut the sheet %g × %g mm.  Write FRONT on it." % SHEET,
         "Deck upside down, sheet centred over it.  Wrap each edge over the ridge\nand up the lip wall, level with the deck's top face.  Tape round the wall,\n"
         "back first, then the sides, then the front.  Parcel-fold the corners.",
         "Tape the wear pad to the centre of the bag's outside face.",
         "Stick a tape patch %g mm left and right of the centre.  Cut one Ø%g\nhole through each patch.  Never cut under the pad." % (HOLE_R, HOLE_D),
         "Float it with every nickel aboard and push it by hand.  If it drags, open\nboth holes to Ø%s and test again after each."
         % ", then Ø".join("%g" % v for v in LATER),
         "Measure it floating inside a %g mm square." % BOX]
y -= 2.0 * LH
for i, s in enumerate(steps):
    cx.text(0.0, y, "%d." % (i + 1), fontsize=10.5, weight="bold", color=INK, va="top")
    cx.text(0.045, y, s, fontsize=10.5, color=INK, va="top", linespacing=1.4)
    y -= LH * (s.count("\n") + 1) + 0.5 * LH
assert y > 0, "the build steps run off the bottom of the page"

fig.savefig(OUT, dpi=150, facecolor="white")
print("sheet %g x %g, slack %.1f a side, puff %.1f (worst %.1f), bag %.0f deep" % (SHEET + (SLACK, PUFF, PUFF_MAX, BAG_H)))
print("floating %.0f x %.0f, worst %.0f x %.0f, deck area %.1f cm2" % (float_x, float_y, worst_x, worst_y, A_CUSHION * 1e4))
for n, _ in VOLTS:
    print("%-8s need %.0f Pa, shut-off %.0f, bag %.0f, flow %.1f L/s" % (n, pts[n]["pc"], pts[n]["shut"], pts[n]["bag"], pts[n]["q"]))
print("wrote " + os.path.relpath(OUT, ROOT))
