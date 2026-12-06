# Skirt system geometry spec: sources and contradictions

Companion to `geometry_spec.json`. Everything was taken from the repo at HEAD `1064d3b` on 2026-12-05.
Numbers come from three places: knob values read from `hovercraft_parts.scad`, values that OpenSCAD
echoed headless with `FAN_TYPE = "blower"`, and an SVG export of `deck_edge_2d()`. The scratch `_gs_*`
wrappers have been deleted. `tools/verify.ps1` (fast pass): all checks passed.

Frame: origin at the deck centre on the deck **top face**. +x right, +y front, +z up. Units are mm, g and Pa.
Line numbers refer to `hovercraft_parts.scad` (abbreviated `scad`) unless another file is named.
"EC" means `ENGINEERING_CHECK.md`.

## Deck edge

| Value | Number | Source |
|---|---|---|
| DECK_X × DECK_Y | 330 × 320 | scad:381-382 |
| LIP_CROWN (sides bowed; corners 5 mm in) | 5 | scad:529 |
| Edge law: four parabolas intersected, then `offset(r=10) offset(delta=-10)` (R10 fillets) | | `deck_edge_2d()` scad:2047-2064 |
| Edge area / perimeter (true outline, exported) | 103 459 mm² / 1 249.9 mm | SVG export of `deck_edge_2d()` |
| Half-width at y = 0/100/150 | 165.0 / 163.05 / 159.87 | same |
| Corner point on the diagonal | (158.57, 152.14) | same |
| Polyline | 250 pts at 5.0 mm, CCW, starts on +x | same, resampled by arc length |
| Ridge outline (edge + 1.6): area / perimeter / bbox | 105 467 mm² / 1 260.0 mm / 333.2 × 323.2 | `offset(delta=1.6)` export |
| Lip inner face (edge − 1.35) | 101 777 mm², 1 241.4 mm | export |
| Rib-zone boundary (edge − 40) | 250 × 240, 59 088 mm² | export; DECK_BAND scad:440 |

## Z datums and underside

- Top face z = 0. Skin DECK_SKIN = DECK_BAND_SKIN = 0.84 (scad:404, 453), so the skin underside is at −0.84.
- Lip wall: LIP_H 10 below the band skin and LIP_T 1.35 thick (scad:536-537), so it spans z −10.84 to −0.84.
  `deck_bed_z() = −(DECK_BAND_SKIN + LIP_H)` = −10.84 (scad:547).
- Ridge: LIP_RIDGE 1.6 outward and LIP_RIDGE_H 1.2 tall at the lip bottom (z −10.84 to −9.64). Above it, four 0.4 mm
  steps at 45° run back to the wall (`deck_lip()` scad:2226-2242).
- Ribs: DECK_RIB_H 10, DECK_RIB_W 0.9, triangle cell 55 (pitch 47.63), at 0/60/120° (scad:423-433, `deck_grid_2d` scad:2176).
  They reach z −10.84, flush with the lip bottom, so the bag's ceiling is an egg-crate.
  The blower deck has no half-ribs and no band ties (scad:412-421).
  Seam ribs are 1.6 wide on each side of x = 0 and y = 0 (scad:454).
  Dovetail key blocks are 10 × 10 (echoed DT_KEYS_V/H).
  Ø10 screw columns: blower ears at (±36, −22.9 / 29.1), echoed `blw_ears()`; thrust cradle at (±56.15, −96 / −140),
  from `tf_bolts()` scad:1439, TF_BOLT_Y 22 at slot centre (0, −118).

## Blower port (echoed `BLOWER` line plus `blw_*` functions, scad:2362-2397)

- Deck port 61 × 29, x [−2.5, 58.5], y [−14.5, 14.5]. **Its centre is (28, 0), not the deck centre.**
  This follows from `blw_xs()` with BLW_HAND = +1 and BLW_OUT_END 2 (scad:768, 791).
  The port runs through z = 0 to −10.84 with a 1.6 wall (`blw_deck_add` scad:2460).
- Guard plates (`blw_plates` scad:2482-2495): pitch GRID_OPEN + BLW_BAR = 7.7, giving plates at y = −7.7, 0 (2.4 wide, GRID_BAR) and 7.7.
  They are 6 deep, at z −6 to 0. Openings are 6.2 / 5.9 / 5.9 / 6.2 (echo: edge opening 6.2), so the port is 83 % open.
- Cradle base port (scad:2432-2436): it flares from 61 × 29 at z = 0 to the 60 × 26.7 outlet at z = 3.
  The foam ring under the blower is BLW_FOAM 3, compressed to BLW_GASKET 2.25 (scad:826-829), so the blower bottom is at z = 5.25 (`blw_zb()`).
- Housing: x ±60, y ±16, z 5.25 to 125.25. Inlet Ø76 on the front face at x = −5, z = 65.25 (scad:773-780, `blw_zc()`).
- Fan line: 1020 Pa shut-off, 28.5 L/s free air, ~8 Pa path loss (EC 8.7 lines 762-763 and 860-861, skirt_layout.py:55-56).

## Skirt sheet

- 48 × 47 cm, 3 mil, 70 g/m², about 15.8 g of film (EC 9.1b:1279, EC 5.1:229, skirt_layout.py:48).
- Taped on (EC 9.1b:1219-1229, EC 9.3 step 6). The cap (cord in a 20 mm hem) is only the documented alternative.
- Free sheet below the ridge (skirt_layout.py:49-63):
  - From the ridge to the sheet edge: (480 − 333.2) / 2 = 73.4 per side.
  - The wrap uses WRAP = (LIP_H + 0.8) + 2.2 = 13.0: up the wall to top-face level, plus 2.2 round the ridge.
  - That leaves **SLACK = 60.4 mm** per side at mid-side, the same both ways.
  - Near the corners the bowed edge adds about 5 mm, and the corners are parcel-folded.
- Inflated-shape estimates in the repo:
  - Half-circle wall: puff 19.2 past the ridge, bag depth 38.5, footprint 371.7 × 361.7.
  - Worst arc: 22.3, giving 377.9 × 367.9 (skirt_layout.py:65-68).
  - EC 9.1b:1240-1247 (cap): 17-20 mm, 365-372 × 355-362.
- Wear pad: Ø140, 0.48 thick, chamfer 0.2 (scad:513-515, `wear_pad()` scad:1961). Weight 9.15 g: four pads slice to 36.6 g (PRINT_SETTINGS.md:35).
- Holes:
  - Blower: 2 × Ø24 at R100, later Ø26 then Ø28 (skirt_template.js:29, 42; EC 8.7:899-901; EC 9.3:1474-1476).
  - Positions are **(±100, 0), left and right**. The template has `start: 90` with its FRONT arrow on +x (skirt_template.js:42, 123).
    skirt_layout.py:130-137 draws them at (±HOLE_R, 0), and its step text (line 248) says "left and right of the centre".
  - Tape patch 45 mm (layout:51), 4-5 cm (EC 9.3), ≤ 50 mm (template:30). Cd 0.62 (layout:57).
  - Prop backup: 6 × Ø25 at R100 (template:48).

## Mass and centre of mass (`assembly()` BAL list, scad:2918-2928; knobs scad:591-611, 576-579)

These items are listed in the JSON with their (x, y) positions. Echo with FAN_TYPE = "blower": **2641 g, CoM (3.7, −1.7)**; BAL_MAX is 15.

- 1097 g at (0, 0): deck 212, skirt 35, and 2 × 425 for trays plus nickels.
- Blower and cradle: 398 g at (0, 0).
- Thrust fan: 287 g at (0, −123).
- Bin: 223 g at (62, 118).
- Stand: 22 g at (0, 142).
- Switches: 50 g at (0, −66).
- Packs: 282 g each at (110, −109.5) and (−124, 126).

The z values in the JSON are **my estimates**, not from the repo (z_CoM ≈ 20 mm above the top face).

## Rule 3a

- Limit: 400 × 400 × 400 while floating.
- Check: DECK_X + 2·LIP_RIDGE + 2·SKIRT_OVER = 393.2 × 383.2, which passes (scad:2798-2801).
- **SKIRT_OVER = 30** (scad:384) is a safe-side placeholder: "Measure yours while it floats". EC 9.1b:1245-1247 says to measure it and set it.
- Limit SKIRT_OVER for 400: 33.4.
- Height ≈ 125.25 (cradle top) + 10.84 + ~38.5 bag ≈ 175 plus the gap.

## Contradictions found

1. **Hole axis.** The task context says the two holes are fore-aft (one front, one back). Both repo tools put them **left/right at (±100, 0)**
   (template `start: 90` with FRONT on +x; layout draws ±x). EC 9.3 only says "evenly spaced".
   Relative to the off-centre port (28, 0), the right hole is 72 mm away and the left hole 128 mm, so the layout is not symmetric.
2. **The port is off centre by +28 mm in x.** The context's "at the deck centre" is true only of the blower housing.
3. **Loaded mass.** Four figures are in use:
   - BAL echo: 2641 g (blower build).
   - verify.ps1's default (prop) BAL: 2621 g.
   - EC 5.1 table: 2669 g. The difference from BAL is +12 for keys, +9 for the pad, +2 for screws/foam and +5 for tape.
   - Design figure 2.73 kg, used in EC 5.2 and in the context, which EC 5.1:246 calls "~2 % heavy". motor_model RACE_KG is 2.63.
4. **Cushion area.**
   - The context and cushion_sim.py:60 use A = 0.1124 m² (EC 5.2: "deck plus ~8 mm flat bottom").
   - The true edge area is 0.10346 m², and skirt_layout.py uses 0.10353.
   - W/A at 2.73 kg is therefore 238 Pa with A = 0.1124 or 259 Pa with the deck area; at 2.669 kg it is 233 or 253.
5. **Hem perimeter 1.38 m** (cushion_sim.py:60) does not come from any repo geometry.
   The edge is 1.250 m, the ridge 1.260 m, and the puffed outline (371.7 × 361.7) about 1.43-1.47 m.
6. **Free sheet.** skirt_layout gives 60.4 mm per side. EC 9.1b:1244-1245 says ~47 for the cap and "~2 cm more" when taped (≈ 67).
   The context says 6-7 cm. The taped wrap still uses ~13 mm, so 60 is the better figure.
7. **Guard-plate chamfer.**
   - EC 8.7:853-859 and the BLW_BAR comment (scad:834-840) say the plates' **upstream** edges are chamfered (K ≈ 0.08, ~4 Pa).
   - On the top-face-down race deck, `blw_plates` puts the chamfer on the **lower, downstream** edge (scad:2477-2479, 2486).
   - The upstream face is therefore square, and by EC's own numbers that is K ≈ 0.2 (~10 Pa), so the "~8 Pa path" is ~6 Pa light.
8. **Mass bookkeeping.**
   - G_SKIRT 35 (BAL) leaves out the 9 g wear pad that EC 5.1 counts (44).
   - The G_PROP_FAN comment (scad:600-602) says the decks are "314 vs 232" (+82 g), but G_DECK is 212 and the prop deck 322 (+110). Prop-build BAL may be ~28 g light.
9. **Defaults and preview.**
   - FAN_TYPE defaults to "prop" (scad:331), so verify.ps1's BAL line is the backup build, not the race build.
   - The assembly preview draws the skirt as a 390 × 380 R24 slab at z −39 to −5, i.e. under a 5 mm foam deck (scad:2938-2941), not at the printed lip bottom (−10.84).
10. **Small stale text in EC 8.7.**
    - It says "1.5 mm deck pocket" (DECK_SOCKETS is false now, scad:482) and "~124 mm" cradle (echo: 125.25).
    - It says plates "7 mm apart" (pitch 7.7, gaps 5.9-6.2).
11. Bag pressure is quoted three ways: 400-550 Pa (EC 5.2), 510/430/355 Pa (EC 8.7, fresh/nominal/tired) and the context's 410-570. All are lumped-model outputs, not measurements.
