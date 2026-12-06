# tools/skirt_layout.py: draws skirt_layout.png, the one-page picture of the
# race build's skirt (blower deck, the TIED CENTRE): where the sheet is cut,
# where the deck, skirt_pad, its four screws and the six air holes go, a
# section of the craft floating, the simulated lift numbers and the build
# steps.
#
#   python tools/skirt_layout.py
#
# It is a picture to build from, NOT an actual-size template: cut the sheet
# from skirt_cut_template.pdf (tools/skirt_cut_template.js).  Sizes come from
# hovercraft_parts.scad and skirt_cfd/template_tied_blower.json, the floating
# figures from the as-built cases of the pad-height x bag-height sweep
# (skirt_cfd/tied_opt/results), so the picture can't drift from the printed
# parts or the spec.  Everything about this skirt is simulated only.
# Needs Python 3 and matplotlib.
#
# (Until 2026-12-05 this drew the two-hole skirt with a taped wear pad.  That
# skirt is superseded; its hole template is page 1 of skirt_hole_template.pdf.)

import json
import math
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "skirt_layout.png")
CFG = os.path.join(ROOT, "skirt_cfd", "template_tied_blower.json")
SWEEP = os.path.join(ROOT, "skirt_cfd", "tied_opt", "results")


def knob(text, name):
    m = re.search(r"^%s\s*=\s*([\d.]+)\s*;" % name, text, re.M)
    assert m, name + " not found"
    return float(m.group(1))


scad = open(os.path.join(ROOT, "hovercraft_parts.scad"), encoding="utf-8").read()
DECK_X = knob(scad, "DECK_X")
DECK_Y = knob(scad, "DECK_Y")
DECK_SKIN = knob(scad, "DECK_SKIN")
DECK_RIB_H = knob(scad, "DECK_RIB_H")
DECK_BAND_SKIN = knob(scad, "DECK_BAND_SKIN")
DECK_CELL = knob(scad, "DECK_CELL")
LIP_CROWN = knob(scad, "LIP_CROWN")
LIP_H = knob(scad, "LIP_H")
LIP_RIDGE = knob(scad, "LIP_RIDGE")
LIP_RIDGE_H = knob(scad, "LIP_RIDGE_H")
SKIRT_TAPE_W = knob(scad, "SKIRT_TAPE_W")
PAD_D = knob(scad, "WEAR_PAD_D")           # skirt_pad's disc is the wear pad's size
HOLE_N = int(knob(scad, "SK_HOLE_N"))
HOLE_D = knob(scad, "SK_HOLE_D")
HOLE_R = knob(scad, "SK_HOLE_R")
SKP_DROP = knob(scad, "SKP_DROP")
SKP_PIL_D = knob(scad, "SKP_PIL_D")
BOSS_D = knob(scad, "SKPAD_BOSS_D")
BOSS_H = knob(scad, "SKPAD_FLOOR") + knob(scad, "SKPAD_HEAD_H")   # a boss, over all
PEG_D = knob(scad, "SKPAD_PEG_D")
BLW_SIZE = knob(scad, "BLW_SIZE")
BLW_OUT_L = knob(scad, "BLW_OUT_L")
BLW_LOW_H = knob(scad, "BLW_LOW_H")
SCREWS = [(sx * DECK_CELL / 2, sy * DECK_CELL * math.sqrt(3) / 2)      # skp_nodes()
          for sx in (-1, 1) for sy in (-1, 1)]

cfg = json.load(open(CFG, encoding="utf-8"))
OFFSET = float(cfg["sheet"]["offset"])     # the cut: the deck edge grown this far
LATER = sorted({float(d) for h in cfg["holes"] for d in h.get("later", [])})
assert cfg["sheet"]["outline"] == "deck_offset" and cfg["pad_fix"] == "screws", "not the tied-centre template"
assert len(cfg["holes"]) == HOLE_N and all(h["d"] == HOLE_D for h in cfg["holes"]), \
    "template_tied_blower.json's holes are not SK_HOLE_N x SK_HOLE_D"
assert all(abs(math.hypot(h["x"], h["y"]) - HOLE_R) < 0.01 for h in cfg["holes"]), \
    "template_tied_blower.json's holes are not on SK_HOLE_R"
assert not cfg["patch"], "the tied skirt has no tape patches"
HOLES = [(h["x"], h["y"]) for h in cfg["holes"]]

# ------- knobs (mm unless said)
DECK_CORNER_R = 10.0     # deck_edge_2d()'s corner radius
EDGE_H = LIP_H + DECK_BAND_SKIN   # the deck edge the sheet climbs: the lip wall and the band's skin
WRAP = EDGE_H + 2.16     # sheet used getting round the ridge and up the wall to the top face (13.0)
BOX = 400.0              # rule 3a
CRAFT_KG = 2.463         # loaded, all 200 nickels aboard: assembly's BAL line
P0 = 1020.0              # Delta BFB1212GH at 12 V: shut-off Pa (it goes with volts squared)
PACK_A = 2.0             # the NiMH packs' continuous rating
VOLTS = [("tired", 9.9), ("nominal", 11.0), ("fresh", 12.2)]   # at the blower's leads
SHOW_V = 11.0            # the section is drawn at this voltage
GAP_DRAWN = 1.5          # the air gap under the film as drawn (the real one is ~0.6)
# the 3-D sheet model, which has the real corners: SKIRT_SPEC.md 3.1, second
# batch, at 11 V and 2600 / 2730 g, for holes of this size
SHEET3D = dict(d=28.0, pa=(360, 393), lip=(53, 55), fc=0.1)

# ------- geometry


def crowned(dx, dy, c, n=80):
    """the deck's bowed edge before its corners are rounded (deck_edge_2d), counter-clockwise"""
    cx, cy = dx / 2, dy / 2
    for _ in range(50):                          # where the top side meets the right side
        cy = dy / 2 - c * (2 * cx / dx) ** 2
        cx = dx / 2 - c * (2 * cy / dy) ** 2
    top = [(-cx + 2 * cx * i / n, dy / 2 - c * (2 * (-cx + 2 * cx * i / n) / dx) ** 2) for i in range(n + 1)]
    right = [(dx / 2 - c * (2 * (cy - 2 * cy * i / n) / dy) ** 2, cy - 2 * cy * i / n) for i in range(n + 1)]
    return (top[:-1] + right[:-1] + [(-x, -y) for x, y in top[:-1]] + [(-x, -y) for x, y in right[:-1]])[::-1]


def inset(poly, d):
    """a convex counter-clockwise polygon shrunk by d, mitred: offset(delta = -d)"""
    out = poly
    for (px, py), (qx, qy) in zip(poly, poly[1:] + poly[:1]):
        ln = math.hypot(qx - px, qy - py)
        nx, ny = -(qy - py) / ln, (qx - px) / ln                 # inward
        side = [(x - px - nx * d) * nx + (y - py - ny * d) * ny for x, y in out]
        nxt = []
        for i, p in enumerate(out):
            j = (i + 1) % len(out)
            if side[i] >= 0:
                nxt.append(p)
            if (side[i] >= 0) != (side[j] >= 0):
                t = side[i] / (side[i] - side[j])
                nxt.append((p[0] + t * (out[j][0] - p[0]), p[1] + t * (out[j][1] - p[1])))
        out = nxt
    return [p for i, p in enumerate(out) if math.dist(p, out[i - 1]) > 1e-6]


def grown(poly, r, step=math.radians(2)):
    """a convex counter-clockwise polygon grown by r with round corners: offset(r = r)"""
    out = []
    for i, v in enumerate(poly):
        p, q = poly[i - 1], poly[(i + 1) % len(poly)]
        a0 = math.atan2(-(v[0] - p[0]), v[1] - p[1])             # outward normal of the edge before
        a1 = math.atan2(-(q[0] - v[0]), q[1] - v[1])             # ... and after
        da = (a1 - a0) % (2 * math.pi)
        m = max(1, math.ceil(da / step))
        out += [(v[0] + r * math.cos(a0 + da * k / m), v[1] + r * math.sin(a0 + da * k / m)) for k in range(m + 1)]
    return out


def area(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


def span(poly):
    return (max(x for x, _ in poly) - min(x for x, _ in poly), max(y for _, y in poly) - min(y for _, y in poly))


CORE = inset(crowned(DECK_X, DECK_Y, LIP_CROWN), DECK_CORNER_R)
DECK = grown(CORE, DECK_CORNER_R)                        # deck_edge_2d()
RIDGE = grown(CORE, DECK_CORNER_R + LIP_RIDGE)           # the lip's ridge: where the film leaves the deck
CUT = grown(CORE, DECK_CORNER_R + OFFSET)                # the sheet
RIM = grown(CORE, DECK_CORNER_R + OFFSET - WRAP)         # outside this the film is on the lip wall
SHEET = span(CUT)
RIDGE_X, RIDGE_Y = span(RIDGE)
SLACK = OFFSET - LIP_RIDGE - WRAP                        # free film a side: the bag's wall
PUFF_MAX = max(SLACK * (1 - math.sin(p)) / (p - math.sin(p))
               for p in [math.pi / 2 + i * 0.001 for i in range(4700)])   # the worst arc the slack allows
TAPE_LAP = SKIRT_TAPE_W - (LIP_RIDGE_H + LIP_RIDGE * math.sqrt(2)         # tape_lap()
                           + DECK_BAND_SKIN + LIP_H - LIP_RIDGE_H - LIP_RIDGE)
assert all(abs(a - b) < 0.05 for a, b in zip(span(DECK), (DECK_X, DECK_Y))), "the deck edge is not DECK_X x DECK_Y"
assert abs(SHEET[0] - cfg["sheet"]["x"]) < 0.5 and abs(SHEET[1] - cfg["sheet"]["y"]) < 0.5, \
    "the cut is not the template's %g x %g" % (cfg["sheet"]["x"], cfg["sheet"]["y"])
assert abs(WRAP - 13) < 0.01, "the wrap is not SKIRT_SPEC.md's 13 mm"
assert HOLE_R - max([HOLE_D] + LATER) / 2 - PAD_D / 2 >= 10, "a hole is under 10 mm from the pad"
assert all(math.hypot(x, y) + BOSS_D / 2 < PAD_D / 2 for x, y in SCREWS), "a screw is off the pad"
worst_x, worst_y = RIDGE_X + 2 * PUFF_MAX, RIDGE_Y + 2 * PUFF_MAX
assert worst_x < BOX and worst_y < BOX, "rule 3a: the sheet's slack lets the bag puff past the 40 cm box"


def solved(volts):
    """the axisymmetric model's floating craft, as built, at this voltage"""
    name = "L%g_s%g_d%g_thin_%gV.json" % (SKP_DROP, SLACK, HOLE_D, volts)
    path = os.path.join(SWEEP, name)
    assert os.path.exists(path), "no sweep result for the skirt as built: " + name
    d = json.load(open(path, encoding="utf-8"))
    assert d["status"] == "float", name + " does not float"
    return dict(d["best"], kg=d["config"]["W_g"] / 1000, shut=P0 * (volts / 12) ** 2)


pts = {name: solved(v) for name, v in VOLTS}
show = solved(SHOW_V)
RUN_KG = show["kg"]
assert all(p["kg"] == RUN_KG for p in pts.values()), "the sweep's cases differ in mass"
assert all(p["plan"]["width_mm"] < BOX and p["plan"]["length_mm"] < BOX for p in pts.values()), "rule 3a"
assert pts["tired"]["shut"] > 1.5 * pts["tired"]["p_b"], "the blower's margin on a tired pack is under 1.5x"
assert SHEET3D["d"] == HOLE_D, "SHEET3D is for other holes: take the new figures from SKIRT_SPEC.md 3.1"

# the film's section at SHOW_V, centre to lip: flat across the screws, the
# model's flank out past the holes, eased onto the floor, then the arc the
# model gives the real deck's side (plan.x) up to the lip
H = show["H_mm"]                                 # the lip above the floor
prof = [(r, z) for r, z, _ in show["profile"] if r <= HOLE_R + HOLE_D / 2 + 1.5]
R_F = show["plan"]["x"]["r_f"] * 1000            # where the wall's arc meets the floor
R_C = show["plan"]["x"]["R_c"] * 1000
THETA = show["plan"]["x"]["theta"]
(r0, z0), (r1, z1) = prof[-2], prof[-1]
m0 = (z1 - z0) / (r1 - r0)
ease = []
for i in range(1, 25):                           # a cubic from the flank's last point to the floor
    t = i / 24
    h00, h10, h01 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2
    ease.append((r1 + t * (R_F - r1), h00 * z1 + h10 * m0 * (R_F - r1) + h01 * GAP_DRAWN))
arc = [(R_F + R_C * math.sin(THETA * i / 40), GAP_DRAWN + R_C * (1 - math.cos(THETA * i / 40))) for i in range(1, 41)]
FILM = [(0.0, prof[0][1])] + prof + ease + arc
assert abs(FILM[-1][0] - RIDGE_X / 2) < 1 and abs(FILM[-1][1] - H) < GAP_DRAWN + 1, "the film's section misses the lip"
ARC_S = [0.0]
for a, b in zip(FILM, FILM[1:]):
    ARC_S.append(ARC_S[-1] + math.dist(a, b))
Z_PAD = prof[0][1]                               # the film under the pillars


def film_piece(s0, s1):
    """the film's section between two distances from the centre, measured along the film"""
    pts_ = []
    for (a, sa), (b, sb) in zip(zip(FILM, ARC_S), zip(FILM[1:], ARC_S[1:])):
        lo, hi = max(sa, s0), min(sb, s1)
        if lo < hi:
            for s in (lo, hi):
                t = (s - sa) / (sb - sa)
                pts_.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return pts_


# ------- drawing
INK, BLUE, RED, GREY, PALE, GOLD = "#1a1a1a", "#1f5fa8", "#c0392b", "#7a7a7a", "#e9eef4", "#b8962e"
FIG_H = 12.0             # inches; the text column's line spacing is worked from it
fig = plt.figure(figsize=(16, FIG_H), dpi=150, facecolor="white")
fig.text(0.03, 0.962, "AEOLUS skirt: the tied centre (race build, blower deck)", fontsize=22, weight="bold", color=INK)
fig.text(0.03, 0.937, "A picture to build from, NOT actual size: cut the sheet from skirt_cut_template.pdf.  "
         "Every figure here is simulated; nothing is bench-tested yet.", fontsize=11, color=RED)

# --- plan
ax = fig.add_axes([0.03, 0.04, 0.56, 0.87])
ax.set_aspect("equal")
ax.set_xlim(-300, 300)
ax.set_ylim(-292, 290)
ax.axis("off")
sx, sy = SHEET[0] / 2, SHEET[1] / 2
ax.add_patch(Polygon(CUT, fc="#d5dbe2", ec=INK, lw=2))                                     # the wrap strip shows as the rim
ax.add_patch(Polygon(RIM, fc=PALE, ec=GREY, lw=0.8, ls=(0, (4, 3))))
ax.add_patch(Polygon(RIDGE, fc="white", ec=BLUE, lw=1.6, ls=(0, (7, 3))))
ax.plot([-sx + 30, sx - 30], [0, 0], color=GREY, lw=0.5, ls=(0, (10, 3, 2, 3)))
ax.plot([0, 0], [-sy + 30, sy - 60], color=GREY, lw=0.5, ls=(0, (10, 3, 2, 3)))
ax.add_patch(Circle((0, 0), HOLE_R, fc="none", ec=RED, lw=0.6, ls=(0, (1, 3))))
ax.add_patch(Circle((0, 0), PAD_D / 2, fc="#f3e6b8", ec=INK, lw=1.4))
ax.add_patch(Circle((0, 0), PEG_D / 2, fc="white", ec=INK, lw=0.9))
for x, y in SCREWS:
    ax.add_patch(Circle((x, y), BOSS_D / 2, fc="white", ec=INK, lw=1.2))
    ax.add_patch(Circle((x, y), 2, fc=INK, ec="none"))
ax.text(0, 16, "SKIRT PAD", ha="center", fontsize=11, weight="bold", color=INK)
ax.text(0, -7, "Ø%g, under the film.\n%d × M4 × 10 through its\nbosses into the pillars" % (PAD_D, len(SCREWS)),
        ha="center", va="top", fontsize=8.5, color=INK)
for x, y in HOLES:
    for d in LATER:
        ax.add_patch(Circle((x, y), d / 2, fc="none", ec=RED, lw=0.7, ls=(0, (2, 1.5))))
    ax.add_patch(Circle((x, y), HOLE_D / 2, fc="white", ec=RED, lw=2))
    ax.plot([x - 4, x + 4], [y, y], color=RED, lw=0.8)
    ax.plot([x, x], [y - 4, y + 4], color=RED, lw=0.8)


def dim(a, b, text, off=(0, 0), color=INK, fs=9.5, **kw):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>", mutation_scale=9, lw=0.9, color=color, shrinkA=0, shrinkB=0))
    ax.text((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], text, fontsize=fs, color=color, ha="center", va="center", **kw)


def note(xy, xytext, text, color=INK, ha="left", fs=9.5):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.8, color=color, shrinkA=2, shrinkB=1))


def edge_x(poly, y):
    """the right-hand edge of an outline at this height"""
    return max(x0 + (y - y0) / (y1 - y0) * (x1 - x0)
               for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]) if (y0 - y) * (y1 - y) <= 0 and y0 != y1)


dim((-sx, -sy - 16), (sx, -sy - 16), "%.0f mm  (%.0f cm)  left to right" % (SHEET[0], SHEET[0] / 10), off=(0, -11))
dim((-sx - 16, -sy), (-sx - 16, sy), "%.0f mm  (%.0f cm)  front to back" % (SHEET[1], SHEET[1] / 10), off=(-11, 0), rotation=90)
yr = -125                                        # the hole radius, dimensioned below the pad
dim((-HOLE_R, yr), (0, yr), "%g mm to each hole" % HOLE_R, off=(0, -9), color=RED)
ax.plot([-HOLE_R, -HOLE_R], [-HOLE_D / 2 - 3, yr - 6], color=RED, lw=0.5)
ax.plot([0, 0], [-PAD_D / 2 - 2, yr - 6], color=RED, lw=0.5)
ra = HOLE_R + HOLE_D / 2 + 12                    # the spacing, as an arc outside two of the holes
step = 2 * math.pi / HOLE_N
ax.plot([ra * math.cos(step * i / 30) for i in range(31)], [ra * math.sin(step * i / 30) for i in range(31)], color=RED, lw=0.8)
ax.text((ra + 14) * math.cos(step / 2), (ra + 14) * math.sin(step / 2), "%g°\napart" % math.degrees(step),
        fontsize=9.5, color=RED, ha="center", va="center")
yd = -105
dim((edge_x(RIM, yd), yd), (edge_x(RIDGE, yd), yd), "", color=BLUE)
note(((edge_x(RIM, yd) + edge_x(RIDGE, yd)) / 2, yd - 2), (92, yd - 38),
     "%.0f mm of free film all round:\nthe bag's wall" % SLACK, color=BLUE, ha="center")
note((edge_x(CUT, 150) - WRAP / 2, 150), (sx + 6, 150), "%.0f mm rim:\nup the lip\nwall, under\nthe tape" % WRAP)
note((edge_x(RIDGE, 84), 84), (sx + 6, 84), "the deck's\nedge lands\nhere", color=BLUE)
note((HOLES[0][0] + HOLE_D / 2 * 0.8, HOLE_D / 2 * 0.6), (sx + 6, 24), "HOLE: cut\nØ%g, no\ntape patch" % HOLE_D, color=RED)
if LATER:
    note((HOLES[0][0] + max(LATER) / 2 * 0.75, -max(LATER) / 2 * 0.66), (sx + 6, -38),
         "dashed:\nØ%s, only\nif it still\ndrags" % ", Ø".join("%g" % d for d in LATER), color=RED)
cr = DECK_CORNER_R + OFFSET
kx, ky = max(CUT, key=lambda p: p[0] - p[1])     # the middle of the rear right corner's arc
note((kx, ky), (sx + 6, -190), "corners\nR%g: the\ndeck's R%g\n+ %g" % (cr, DECK_CORNER_R, OFFSET))
ax.add_patch(FancyArrowPatch((0, 100), (0, 150), arrowstyle="-|>", mutation_scale=26, lw=3.5, color=INK))
ax.text(14, 127, "FRONT", fontsize=15, weight="bold", color=INK, va="center")
ax.text(14, 111, "write it on the sheet", fontsize=8.5, color=INK, va="center")
ax.text(0, sy - 30, "deck edge (lip ridge) %.0f × %.0f, sides bowed %g" % (RIDGE_X, RIDGE_Y, LIP_CROWN),
        ha="center", fontsize=9, color=BLUE)
ax.text(0, -sy + 32, "seen from above, as the sheet lies under the deck", ha="center", fontsize=9, color=INK)
ax.text(0, sy + 8, "CUT THE SHEET ON THIS LINE: the deck edge + %g mm (3 mil plastic)" % OFFSET,
        ha="center", fontsize=10, weight="bold", color=INK)

# --- section, floating, to scale
fig.text(0.61, 0.915, "Floating, seen from the front", fontsize=13, weight="bold", color=INK)
fig.text(0.61, 0.899, "to scale except the gap under the film; the film's shape is the axisymmetric model's at %g V" % SHOW_V,
         fontsize=8.5, color=GREY)
bx = fig.add_axes([0.61, 0.645, 0.37, 0.25])
bx.set_aspect("equal")
bx.set_xlim(-235, 235)
bx.set_ylim(-34, 203)
bx.axis("off")
bx.plot([-235, 235], [0, 0], color=INK, lw=1.5)
for x in range(-228, 235, 12):
    bx.plot([x, x - 6], [0, -6], color=GREY, lw=0.5)
top = H + EDGE_H                                 # the deck's top face
bx.add_patch(Rectangle((-DECK_X / 2, H), DECK_X, EDGE_H, fc="#c9c9c9", ec=INK, lw=1))
bx.add_patch(Rectangle((-BLW_OUT_L / 2, H - 0.6), BLW_OUT_L, EDGE_H + 1.2, fc="white", ec="none"))
bx.add_patch(Rectangle((-BLW_SIZE / 2 - 4, top), BLW_SIZE + 8, BLW_LOW_H, fc="#dcdcdc", ec=INK, lw=0.8))
bx.add_patch(Rectangle((-BLW_SIZE / 2, top + 5), BLW_SIZE, BLW_SIZE, fc="#8fb7b3", ec=INK, lw=1))
bx.text(0, top + 5 + BLW_SIZE * 0.62, "blower", ha="center", va="center", fontsize=9.5)
half = show["plan"]["width_mm"] / 2
for s in (-1, 1):
    px = s * SCREWS[-1][0]
    bx.add_patch(Rectangle((px - SKP_PIL_D / 2, Z_PAD), SKP_PIL_D, H - Z_PAD, fc="#e3e3e3", ec=GREY, lw=0.8))
    bx.add_patch(Rectangle((px - BOSS_D / 2, Z_PAD - BOSS_H), BOSS_D, BOSS_H - 0.6, fc=GOLD, ec="none"))
    bx.plot([px, px], [Z_PAD - BOSS_H + 1, Z_PAD + 6], color=INK, lw=1.2)
    for a, b in ((0, HOLE_R - HOLE_D / 2), (HOLE_R + HOLE_D / 2, ARC_S[-1])):
        bx.plot(*zip(*[(s * x, z) for x, z in film_piece(a, b)]), color=BLUE, lw=2, solid_capstyle="round")
    bx.plot(*zip(*[(s * x, z - 1.3) for x, z in film_piece(0, PAD_D / 2)]), color=GOLD, lw=3, solid_capstyle="butt")
    hx, hz = film_piece(HOLE_R - 0.5, HOLE_R + 0.5)[0]
    bx.add_patch(FancyArrowPatch((s * 13, H - 9), (s * 66, hz + 19), arrowstyle="-|>", mutation_scale=10, lw=1.1, color=RED,
                                 connectionstyle="arc3,rad=%g" % (-0.12 * s)))
    bx.add_patch(FancyArrowPatch((s * hx, hz + 13), (s * hx, hz - 11), arrowstyle="-|>", mutation_scale=10, lw=1.1, color=RED))
    bx.add_patch(FancyArrowPatch((s * (half + 3), 4.5), (s * (BOX / 2 - 3), 4.5), arrowstyle="-|>", mutation_scale=9, lw=1.1, color=RED))
    bx.plot([s * BOX / 2, s * BOX / 2], [-20, 196], color=INK, lw=1, ls=(0, (6, 3)))
    bx.plot([s * half, s * half], [-19, 22], color=INK, lw=0.5)
bx.add_patch(FancyArrowPatch((0, top + 22), (0, Z_PAD + 5), arrowstyle="-|>", mutation_scale=11, lw=1.2, color=RED))
bx.text(-136, 31, "BAG\n%.0f Pa" % show["p_b"], ha="center", va="center", fontsize=10.5, weight="bold", color=BLUE,
        linespacing=1.15)
bx.text(136, 31, "at %g V" % SHOW_V, ha="center", va="center", fontsize=9, color=BLUE)
bx.text(0, 11, "the pad's feet ride %.0f mm clear" % (show["centre_clear_mm"] - BOSS_H), ha="center", va="center",
        fontsize=8.5, color="#8a6d14")
bx.annotate("deck pillars hold\nthe centre %g mm\nbelow the ribs" % SKP_DROP, xy=(SCREWS[-1][0] + SKP_PIL_D / 2, Z_PAD + 12),
            xytext=(72, top + 44), fontsize=8.5, color=INK, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", lw=0.7, color=INK, shrinkA=2, shrinkB=1))
bx.annotate("skirt_pad, screwed on\nthrough the film", xy=(-52, Z_PAD - 2), xytext=(-72, top + 44), fontsize=8.5,
            color="#8a6d14", ha="right", va="center", arrowprops=dict(arrowstyle="-", lw=0.7, color="#8a6d14", shrinkA=2, shrinkB=1))
bx.plot([-RIDGE_X / 2 - 2, -BOX / 2 - 22], [H, H], color=INK, lw=0.5)
bx.add_patch(FancyArrowPatch((-BOX / 2 - 16, 0), (-BOX / 2 - 16, H), arrowstyle="<|-|>", mutation_scale=8, lw=0.9, color=INK,
                             shrinkA=0, shrinkB=0))
bx.text(-BOX / 2 - 21, H / 2, "lip %.0f mm" % H, fontsize=8.5, color=INK, ha="right", va="center", rotation=90)
bx.text(BOX / 2 - 3, 188, "40 cm box", ha="right", fontsize=8.5, color=INK)
bx.add_patch(FancyArrowPatch((-half, -14), (half, -14), arrowstyle="<|-|>", mutation_scale=9, lw=0.9, color=INK, shrinkA=0, shrinkB=0))
bx.text(0, -17, "%.0f mm across the floating skirt (%.0f front to back)" % (show["plan"]["width_mm"], show["plan"]["length_mm"]),
        ha="center", va="top", fontsize=9, color=INK)

# --- numbers and steps
TXT_H = 0.61             # the text column's share of the page height
FS = 9.5
cx = fig.add_axes([0.61, 0.025, 0.37, TXT_H])
cx.axis("off")
cx.set_xlim(0, 1)
cx.set_ylim(0, 1)
LH = FS * 1.45 / 72 / (FIG_H * TXT_H)     # one line, in the column's units
y = 0.985
cx.text(0, y, "Simulated: six Ø%g holes, a %.2f kg craft" % (HOLE_D, RUN_KG), fontsize=13, weight="bold", color=INK, va="top")
rows = [("", "tired", "nominal", "fresh"),
        ("volts at the blower", *["%.1f V" % v for _, v in VOLTS]),
        ("blower can hold (shut-off)", *["%.0f Pa" % pts[n]["shut"] for n, _ in VOLTS]),
        ("bag pressure", *["%.0f Pa" % pts[n]["p_b"] for n, _ in VOLTS]),
        ("air through the holes", *["%.1f L/s" % pts[n]["Q_Ls"] for n, _ in VOLTS]),
        ("blower current (packs: %g A)" % PACK_A, *["%.1f A" % pts[n]["current_A"] for n, _ in VOLTS]),
        ("lip above the floor", *["%.0f mm" % pts[n]["H_mm"] for n, _ in VOLTS]),
        ("floating size", *["%.0f × %.0f" % (pts[n]["plan"]["width_mm"], pts[n]["plan"]["length_mm"]) for n, _ in VOLTS])]
y -= 2.3 * LH
for i, r in enumerate(rows):
    w = "bold" if i == 0 else "normal"
    cx.text(0.0, y, r[0], fontsize=FS, color=INK, va="top")
    for j, v in enumerate(r[1:]):
        cx.text(0.62 + 0.19 * j, y, v, fontsize=FS, color=INK, va="top", ha="right", weight=w)
    y -= 1.2 * LH
cx.text(0, y - 0.2 * LH,
        "The axisymmetric model (no corners); the loaded craft is about %.2f kg, so it needs a little less.\n"
        "The 3-D sheet model, with the real corners, gives %d–%d Pa and a lip %d–%d mm up at %g V, the\n"
        "corners brushing the floor at about %.1f N.  The current law is unverified: measure it.  At most\n"
        "%.0f × %.0f mm whatever shape the bag takes: inside the %g mm box (rule 3a)."
        % (CRAFT_KG, SHEET3D["pa"][0], SHEET3D["pa"][1], SHEET3D["lip"][0], SHEET3D["lip"][1], SHOW_V, SHEET3D["fc"],
           worst_x, worst_y, BOX), fontsize=8.5, color=GREY, va="top", linespacing=1.45)
y -= 5.0 * LH
cx.text(0, y, "Build it", fontsize=13, weight="bold", color=INK, va="top")
steps = ["Print skirt_cut_template.pdf at 100 %, tape its six pages together and cut\n"
         "the sheet on its outline.  Mark FRONT, and INSIDE on the deck's side.",
         "Cut the %d Ø%g holes: compass cutter at %g mm radius.  No tape patches."
         % (HOLE_N, HOLE_D, HOLE_D / 2),
         "Lay skirt_pad on the floor side, on its circle, arrow to the front.  Pin\n"
         "its four screw points through the film.  Tape the pad's rim down.",
         "Deck upside down, sheet over it, pad over the four pillars.  Drive the\n"
         "four M4 × 10 through the bosses and the film.  Snug only.",
         "Then the lip.  Wrap the edge over the ridge and up the wall; %g mm tape\n"
         "round the wall and %.1f mm onto the top face (no line to follow).  Front,\n"
         "back, left, right.  Pinch each corner's ear into one flap and tape it flat."
         % (SKIRT_TAPE_W, TAPE_LAP),
         "Float it with every nickel aboard and push it by hand.  If it drags, open\n"
         + ("all %d holes to Ø%s and no further." % (HOLE_N, ", then Ø".join("%g" % v for v in LATER)) if LATER
            else "trim the packs first; the holes have no later size."),
         "Measure it floating inside a %g mm square.  Let the tape sit 24 h." % BOX]
y -= 2.0 * LH
for i, s in enumerate(steps):
    cx.text(0.0, y, "%d." % (i + 1), fontsize=FS, weight="bold", color=INK, va="top")
    cx.text(0.045, y, s, fontsize=FS, color=INK, va="top", linespacing=1.4)
    y -= LH * (s.count("\n") + 1) + 0.5 * LH
assert y > 0, "the build steps run off the bottom of the page"

fig.savefig(OUT, dpi=150, facecolor="white")
print("sheet %.1f x %.1f (deck edge + %g, corners R%g), free film %.1f a side, wrap %.1f, tape lap %.1f"
      % (SHEET + (OFFSET, cr, SLACK, WRAP, TAPE_LAP)))
print("holes %d x D%g on r %g (later %s), pad D%g, screws at +/-%.2f, +/-%.2f"
      % (HOLE_N, HOLE_D, HOLE_R, LATER, PAD_D, SCREWS[-1][0], SCREWS[-1][1]))
print("worst floating size %.0f x %.0f, deck area %.1f cm2, sheet area %.1f cm2" % (worst_x, worst_y, area(DECK) / 100, area(CUT) / 100))
for n, v in VOLTS:
    p = pts[n]
    print("%-8s %4.1f V: shut-off %.0f Pa, bag %.0f, flow %.1f L/s, %.2f A, lip %.1f mm, plan %.0f x %.0f"
          % (n, v, p["shut"], p["p_b"], p["Q_Ls"], p["current_A"], p["H_mm"], p["plan"]["width_mm"], p["plan"]["length_mm"]))
print("wrote " + os.path.relpath(OUT, ROOT))
