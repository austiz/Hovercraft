#!/usr/bin/env python3
"""Build-option numbers for the blower skirt: tie anchors, hole layouts, slack, bench tests.

Run from the repo root:
    python skirt_cfd/build/build_options.py            # tables to stdout
    python skirt_cfd/build/build_options.py --json out.json
    python skirt_cfd/build/build_options.py --holes 6 --d 16 --r 96 --start 90 --patch 36 --tie-r 55

Standard library only. Runs in well under a second.
Every geometry number comes from skirt_cfd/research/geometry_spec.md (repo HEAD 1064d3b);
nothing here reads or writes repo files. Frame: origin at the deck centre on the top face,
+x right, +y front, mm. The bag's ceiling (rib bottoms, lip bottom) is z = -10.84.
"""
import argparse
import json
import math
import sys

# ---------------------------------------------------------------- repo geometry (geometry_spec.md)
CELL = 55.0                       # DECK_CELL: triangle side
PITCH = CELL * math.sqrt(3) / 2   # 47.63, rib line spacing
RIB_W = 0.9                       # DECK_RIB_W
SEAM_HALF = 1.6                   # seam ribs 1.6 wide each side of x = 0 and y = 0
RIB_BOTTOM_Z = -10.84             # rib and lip bottom
SKIN_UNDER_Z = -0.84
PORT_OUT = (-4.1, 60.1, -16.1, 16.1)   # deck port incl. its 1.6 wall: x0, x1, y0, y1
EAR_COLS = [(36, 29.1), (-36, 29.1), (36, -22.9), (-36, -22.9)]   # Ø10, M4 pilots
TF_COLS = [(56.15, -96), (-56.15, -96), (56.15, -140), (-56.15, -140)]  # Ø10
COL_R = 5.0
KEY_BLOCKS = [(73, 0), (118, 0), (-73, 0), (-118, 0), (0, 73), (0, 100), (0, -73), (0, -91)]  # 10 x 10
KEY_HALF = 5.0
RIB_ZONE = (125.0, 120.0)         # edge offset in by DECK_BAND 40 (approx |x|, |y|)
RIDGE = (333.2, 323.2)            # ridge outline bbox
WRAP = 13.0                       # sheet used up the lip wall and round the ridge (skirt_layout.py)
SHEET_NOW = (480.0, 470.0)
PAD_D_NOW, PAD_T_NOW = 140.0, 0.48
BOX = 400.0
TRACK_W_MIN = 445.0               # 45.0 +- 0.5 cm between rails
G = 9.80665
W_DESIGN_N = 2.73 * G             # design mass (EC 5.2); BAL echo is 2.641 kg
W_LIGHT_N = 1.70 * G              # no nickels (rules_track 4g)
FAN_P0, FAN_Q0, FAN_V0 = 1020.0, 28.5, 12.0   # Pa, L/s at 12 V; p ~ V^2, Q ~ V
VOLTS = [9.9, 11.0, 12.2]
THRUST_MARGIN_N = 0.025           # from the task context
TEMPLATE_HALF = (215.9 / 2 - 6.35, 279.4 / 2 - 6.35)   # Letter, 1/4 in margin (skirt_template.js)
TEMPLATE_TICK = 5.0


def p_shut(v):
    return FAN_P0 * (v / FAN_V0) ** 2


def footprint_r(w_n, p):
    """tyre law: pillow footprint radius, mm (first_principles.md eq. 5)"""
    return 1000 * math.sqrt(w_n / (math.pi * p))


# ---------------------------------------------------------------- distances
def d_rect(p, r):
    x0, x1, y0, y1 = r
    dx = max(x0 - p[0], 0, p[0] - x1)
    dy = max(y0 - p[1], 0, p[1] - y1)
    return math.hypot(dx, dy)


def d_cols(p, cols):
    return min(math.hypot(p[0] - c[0], p[1] - c[1]) - COL_R for c in cols)


def d_blocks(p, skip_inside=True):
    best = 1e9
    for b in KEY_BLOCKS:
        d = d_rect(p, (b[0] - KEY_HALF, b[0] + KEY_HALF, b[1] - KEY_HALF, b[1] + KEY_HALF))
        best = min(best, d)
    return best


def rib_offsets(p):
    """distance from p to the nearest lattice rib centreline, per family (0, 60, 120 deg)"""
    out = []
    for a in (0, 60, 120):
        t = math.radians(a)
        s = -math.sin(t) * p[0] + math.cos(t) * p[1]
        out.append(abs(s - round(s / PITCH) * PITCH))
    return out


def junctions():
    """lattice nodes plus seam/rib crossings inside the rib zone"""
    pts = set()
    for j in range(-4, 5):
        for i in range(-6, 7):
            x, y = CELL * i + CELL / 2 * j, PITCH * j
            if abs(x) <= RIB_ZONE[0] and abs(y) <= RIB_ZONE[1]:
                pts.add((round(x, 2), round(y, 2)))
    for k in range(-3, 4):               # x = 0 seam crosses the rib lines at y = k * PITCH
        pts.add((0.0, round(k * PITCH, 2)))
    return sorted(pts)


JUNCTIONS = junctions()


def d_junction(p):
    return min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in JUNCTIONS)


def what_is_there(p):
    if d_rect(p, PORT_OUT) == 0:
        return "PORT"
    if d_blocks(p) == 0:
        return "key block (10x10, bed to skin)"
    if abs(p[0]) <= SEAM_HALF or abs(p[1]) <= SEAM_HALF:
        return "seam rib pair (3.2, glued)"
    if min(rib_offsets(p)) <= RIB_W / 2:
        return "rib (0.9)"
    return "open cell (skin only)"


def anchor_row(name, p, note=""):
    r = math.hypot(*p)
    return {
        "name": name, "x": round(p[0], 2), "y": round(p[1], 2), "r": round(r, 1),
        "angle_deg": round(math.degrees(math.atan2(p[1], p[0])) % 360, 1),
        "on": what_is_there(p),
        "clear_port": round(d_rect(p, PORT_OUT), 1),
        "clear_ear_col": round(d_cols(p, EAR_COLS), 1),
        "clear_tf_col": round(d_cols(p, TF_COLS), 1),
        "clear_key_block": round(d_blocks(p), 1),
        "to_junction": round(d_junction(p), 1),
        "drill_room": round(1.732 * d_junction(p), 1),   # free length perpendicular to a 0.9 rib
        "note": note,
    }


def anchor_sets():
    sets = {
        "E1 r49.6 (0-deg ribs y=+-47.63, midway seam-node)":
            [(sx * 13.75, sy * PITCH) for sx in (1, -1) for sy in (1, -1)],
        "N55 r55.0 (lattice nodes)":
            [(sx * 27.5, sy * PITCH) for sx in (1, -1) for sy in (1, -1)],
        "N55-3 r55 (3 at 120 deg: two nodes + seam)":
            [(27.5, PITCH), (27.5, -PITCH), (-55.0, 0.0)],
        "K73 r73.0 (dovetail key blocks, '+')":
            [(73, 0), (-73, 0), (0, 73), (0, -73)],
        "E2 r72.8 (0-deg ribs y=+-47.63, mid-span x=+-55)":
            [(sx * 55, sy * PITCH) for sx in (1, -1) for sy in (1, -1)],
        "B3 r49.5 (+-35,+-35) [flagged: 1 mm from front ear columns]":
            [(sx * 35, sy * 35) for sx in (1, -1) for sy in (1, -1)],
    }
    out = {}
    for k, pts in sets.items():
        out[k] = [anchor_row(f"{k.split()[0]}-{i+1}", p) for i, p in enumerate(pts)]
    return out


# ---------------------------------------------------------------- hole layouts
def hole_check(n, d, r, start=90.0, patch=None, pad_d=PAD_D_NOW, tie_r=None, oblong=None):
    """checks one ring of n holes Ø d (or oblong (w, l), l tangential) at radius r.
    start: angle of hole 0 in the template's frame (skirt_template.js: FRONT on +x, so
    template angle a is deck angle a + 90... see build_options.md section 5)."""
    patch = patch if patch is not None else d + 21.0          # 45 for Ø24, as built
    ro = d / 2 if oblong is None else max(oblong) / 2
    rad_half = d / 2 if oblong is None else oblong[0] / 2      # radial half-extent
    area = n * (math.pi * d * d / 4 if oblong is None else
                (oblong[1] - oblong[0]) * oblong[0] + math.pi * oblong[0] ** 2 / 4)
    pad_r = pad_d / 2 + 0.5
    cs = [(r * math.cos(math.radians(start + i * 360 / n)), r * math.sin(math.radians(start + i * 360 / n)))
          for i in range(n)]
    hx, hy = TEMPLATE_HALF
    page_ok = True
    for x, y in cs:
        if abs(x) + ro > hx or abs(y) + ro > hy:
            page_ok = False
        ux, uy = x / r, y / r
        for dx, dy in ((-ux, -uy), (-uy, ux), (uy, -ux)):
            tx, ty = x + dx * (ro + TEMPLATE_TICK), y + dy * (ro + TEMPLATE_TICK)
            if abs(tx) > hx or abs(ty) > hy:
                page_ok = False
    spacing = 2 * r * math.sin(math.pi / n)
    res = {
        "n": n, "d": d, "oblong": oblong, "r": r, "start": start, "patch": patch,
        "area_mm2": round(area),
        "edge_to_pad_mm": round(r - rad_half - pad_r, 1),            # template wants >= 10
        "patch_to_pad_mm": round(r - patch / 2 - pad_d / 2, 1),      # template wants >= 2
        "centre_spacing_mm": round(spacing, 1),
        "patches_overlap": spacing < patch,
        "fits_letter_page": page_ok,
        "r_min_allowed": round(max(pad_r + 10 + rad_half, pad_d / 2 + 2 + patch / 2), 1),
    }
    if tie_r is not None:
        res["hole_edge_minus_tie_r"] = round(r - rad_half - tie_r, 1)
    res["ok"] = (res["edge_to_pad_mm"] >= 10 and res["patch_to_pad_mm"] >= 2
                 and (tie_r is None or res["hole_edge_minus_tie_r"] >= 20))
    return res


LAYOUTS = [  # (n, d, oblong) at equal or opened area, from aircaster_pillow.md R3
    (2, 24, None), (2, 28, None), (4, 17, None), (4, 20, None), (6, 14, None),
    (6, 16, None), (8, 12, None), (8, 14, None), (4, 14, (14, 20)), (6, 12, (12, 18)),
]


# ---------------------------------------------------------------- slack and rule 3a
def worst_arc_factor():
    return max((1 - math.sin(p)) / (p - math.sin(p)) for p in [math.pi / 2 + i * 0.001 for i in range(4700)])


def slack_rows():
    f = worst_arc_factor()
    rows = []
    for s in range(30, 100, 5):
        semi = s / math.pi
        worst = s * f
        sheet = (RIDGE[0] + 2 * (WRAP + s), RIDGE[1] + 2 * (WRAP + s))
        width = RIDGE[0] + 2 * worst
        rows.append({
            "slack": s, "sheet_x": round(sheet[0]), "sheet_y": round(sheet[1]),
            "puff_semi": round(semi, 1), "puff_worst": round(worst, 1),
            "bag_depth_semi": round(2 * semi, 1),
            "box_margin_x_worst": round((BOX - RIDGE[0]) / 2 - worst, 1),
            "box_margin_y_worst": round((BOX - RIDGE[1]) / 2 - worst, 1),
            "rail_gap_worst": round((TRACK_W_MIN - width) / 2, 1),
        })
    return rows, f


# ---------------------------------------------------------------- bench-test numbers
def slope_rows(w_n):
    rows = []
    for f in (0.01, 0.025, 0.05, 0.1, 0.2, 0.5):
        th = f / w_n
        rows.append({"F_N": f, "theta_deg": round(math.degrees(th), 4), "mm_per_m": round(1000 * th, 2),
                     "coins_2.5g": round(f / (0.0025 * G), 1)})
    return rows


def slide_time(theta_mm_per_m, f_n, w_n, d_m=1.0):
    a = G * theta_mm_per_m / 1000 - f_n * G / w_n
    return math.sqrt(2 * d_m / a) if a > 0 else float("inf")


def manometer_rows():
    return [{"Pa": p, "mm_water": round(p / 9.81, 1), "mm_along_tube_sin0.2": round(p / 9.81 / 0.2)}
            for p in (10, 25, 50, 100, 250, 500, 700, 850, 1050)]


def tent_width(t_mm, tension, dp):
    return 1000 * math.sqrt(2 * t_mm / 1000 * tension / dp)


def pad_rows():
    a = math.pi * 0.07 ** 2   # Ø140, m^2
    pads = [  # name, thickness mm, areal g/m^2 (lo, hi), mu (lo, hi), source flag
        ("PLA disc (printed, as built)", 0.48, (594, 594), (0.25, 0.35), "mass sliced (PRINT_SETTINGS); mu unverified estimate"),
        ("Milk-jug HDPE", 0.5, (380, 570), (0.20, 0.31), "mu: SAE 2002-01-3104 HDPE/hardwood mu_k 0.20, mu_s 0.31; thickness 0.4-0.6 unverified"),
        ("Foam board 5 mm (paper faced)", 5.0, (400, 600), (0.3, 0.5), "areal mass and mu unverified estimates"),
        ("Corrugated PP 4 mm", 4.0, (500, 800), (0.2, 0.3), "areal mass and mu unverified estimates"),
    ]
    rows = []
    for name, t, (glo, ghi), (mlo, mhi), src in pads:
        rows.append({"pad": name, "t_mm": t, "mass_g": [round(glo * a, 1), round(ghi * a, 1)],
                     "mu": [mlo, mhi],
                     "tent_mm_T50_T100": [round(tent_width(t, 50, 1000), 1), round(tent_width(t, 100, 1000), 1)],
                     "source": src})
    return rows


def tie_load(dp, r_eff_mm, n):
    tot = dp * math.pi * (r_eff_mm / 1000) ** 2
    return tot, tot / n


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", metavar="PATH", help="also write every table as JSON")
    ap.add_argument("--holes", type=int, help="check one custom ring: number of holes")
    ap.add_argument("--d", type=float, default=16.0, help="hole diameter, mm (custom ring)")
    ap.add_argument("--r", type=float, default=96.0, help="hole-ring radius, mm (custom ring)")
    ap.add_argument("--start", type=float, default=90.0, help="template angle of hole 0, deg")
    ap.add_argument("--patch", type=float, help="tape patch side, mm (default d + 21)")
    ap.add_argument("--pad", type=float, default=PAD_D_NOW, help="pad diameter, mm")
    ap.add_argument("--tie-r", type=float, help="tie radius, mm, for the hole/tie spacing check")
    a = ap.parse_args()

    out = {}
    print("== tie anchors (clearances in mm; drill_room = 1.73 x distance to nearest rib junction)")
    out["anchors"] = anchor_sets()
    for k, rows in out["anchors"].items():
        print(f"-- {k}")
        for r in rows:
            print(f"   {r['name']:8s} ({r['x']:7.2f},{r['y']:7.2f}) r {r['r']:5.1f}  on {r['on']:30s} "
                  f"port {r['clear_port']:5.1f} ear {r['clear_ear_col']:5.1f} tf {r['clear_tf_col']:5.1f} "
                  f"key {r['clear_key_block']:5.1f} junction {r['to_junction']:5.1f} room {r['drill_room']:5.1f}")

    print("\n== tie load: (p_b - p_c) x pi r_eff^2, split over n cords")
    out["tie_load"] = []
    for dp in (50, 100, 250, 500):
        for reff in (80, 100):
            tot, per = tie_load(dp, reff, 4)
            out["tie_load"].append({"dp_Pa": dp, "r_eff": reff, "total_N": round(tot, 2), "per_cord_4_N": round(per, 2)})
            print(f"   dp {dp:4d} Pa  r_eff {reff:3d}  total {tot:5.2f} N  per cord (4) {per:4.2f} N")

    print("\n== hole layouts on R100 and at each layout's smallest allowed radius (pad Ø140)")
    out["layouts"] = []
    for n, d, ob in LAYOUTS:
        for r in (100.0, None):
            probe = hole_check(n, d, 100.0, oblong=ob)
            rr = r if r is not None else probe["r_min_allowed"]
            res = hole_check(n, d, rr, oblong=ob, tie_r=55.0)
            out["layouts"].append(res)
            shape = f"{n} x Ø{d}" if ob is None else f"{n} x {ob[0]}x{ob[1]} obl"
            print(f"   {shape:15s} r {rr:5.1f} area {res['area_mm2']:5d}  edge-pad {res['edge_to_pad_mm']:5.1f}  "
                  f"patch-pad {res['patch_to_pad_mm']:5.1f}  spacing {res['centre_spacing_mm']:5.1f}  "
                  f"overlap {str(res['patches_overlap']):5s} letter {str(res['fits_letter_page']):5s} ok {res['ok']}")
    if a.holes:
        res = hole_check(a.holes, a.d, a.r, a.start, a.patch, a.pad, a.tie_r)
        out["custom"] = res
        print("\n== custom ring\n   " + json.dumps(res))

    print("\n== pillow footprint radius r_f = sqrt(W / pi p_b), mm (p_b = shut-off)")
    out["footprint"] = []
    for v in VOLTS:
        p = p_shut(v)
        row = {"V": v, "p_shut": round(p), "r_f_2.73kg": round(footprint_r(W_DESIGN_N, p), 1),
               "r_f_1.70kg": round(footprint_r(W_LIGHT_N, p), 1)}
        out["footprint"].append(row)
        print(f"   {v:4.1f} V  p {row['p_shut']:5d} Pa  r_f {row['r_f_2.73kg']:5.1f} (2.73 kg)  {row['r_f_1.70kg']:5.1f} (1.70 kg)")

    rows, f = slack_rows()
    out["slack"] = rows
    print(f"\n== slack S (free sheet below the ridge per side); worst-arc factor {f:.3f}")
    for r in rows:
        print(f"   S {r['slack']:3d}  sheet {r['sheet_x']}x{r['sheet_y']}  puff semi {r['puff_semi']:4.1f} worst {r['puff_worst']:4.1f}"
              f"  box margin x {r['box_margin_x_worst']:5.1f} y {r['box_margin_y_worst']:5.1f}  rail gap {r['rail_gap_worst']:5.1f}")

    print("\n== slope that equals a resisting force F (theta = F / W)")
    out["slope"] = {}
    for lab, w in (("2.73kg", W_DESIGN_N), ("1.70kg", W_LIGHT_N)):
        out["slope"][lab] = slope_rows(w)
        print(f"-- W = {w:.1f} N ({lab})")
        for r in out["slope"][lab]:
            print(f"   F {r['F_N']:5.3f} N  {r['theta_deg']:7.4f} deg  {r['mm_per_m']:6.2f} mm/m  = {r['coins_2.5g']:5.1f} cents (2.5 g)")
    out["slide_time_1m"] = []
    for th in (1, 2, 3, 5):
        for fN in (0.0, 0.025, 0.05):
            t = slide_time(th, fN, W_DESIGN_N)
            out["slide_time_1m"].append({"mm_per_m": th, "F_N": fN, "t_s": None if t == float("inf") else round(t, 1)})
    print("   1 m from rest, 2.73 kg: " + ", ".join(
        f"{r['mm_per_m']} mm/m F {r['F_N']}: {r['t_s'] if r['t_s'] else 'stays'} s" for r in out["slide_time_1m"]))

    out["manometer"] = manometer_rows()
    print("\n== manometer: " + ", ".join(f"{r['Pa']} Pa = {r['mm_water']} mm ({r['mm_along_tube_sin0.2']} along a 1:5 tube)"
                                        for r in out["manometer"]))

    out["pads"] = pad_rows()
    print("\n== pads (Ø140): mass g, mu, film tent width beside the pad edge at dp 1000 Pa, T 50/100 N/m")
    for r in out["pads"]:
        print(f"   {r['pad']:32s} t {r['t_mm']:4.2f}  {r['mass_g']} g  mu {r['mu']}  tent {r['tent_mm_T50_T100']} mm  [{r['source']}]")

    k = 1054 * 2 * math.pi * 0.09 * 2.07     # N/m: p_b * 2 pi r_f * |dr_f/dH| (first_principles.md sec. 6)
    out["pushdown"] = {"k_N_per_mm": round(k / 1000, 2), "g_per_mm": round(k / G, 0)}
    print(f"\n== pillow heave stiffness ~ p_b 2 pi r_f |dr_f/dH| = {k/1000:.2f} N/mm ({k/G:.0f} g/mm) at 12.2 V;"
          f" 200 g on the deck -> {0.2*G/(k/1000):.1f} mm drop")

    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=1)
        print(f"\nwrote {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
