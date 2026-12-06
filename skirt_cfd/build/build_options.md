# Skirt build options: centre tie, holes, pad, slack, bench tests

> **2026-12-05: superseded in part.** The race skirt is the tied centre held by the deck's four pillars and
> `skirt_pad` with 4 × M4 × 10 (six Ø28 holes on r 95; Ø25 until the 3-D runs of 2026-12-05). The cords, buttons and tape tabs in this file are
> superseded. `skirt_cfd/SKIRT_SPEC.md` is the spec. `tools/skirt_layout.py` now draws that skirt, not the two-hole one section 2.4 describes. This file is kept unchanged below as the study record.

This is a builder's guide and the optimiser's constraint list for the race build: blower lift with a taped 3-mil bag
skirt. Nothing in the repo was edited. The numbers come from `skirt_cfd/build/build_options.py`, which uses only the
standard library and runs in 0.6 s:

```
python skirt_cfd/build/build_options.py                      # all tables
python skirt_cfd/build/build_options.py --json out.json      # the same tables as JSON
python skirt_cfd/build/build_options.py --holes 6 --d 16 --r 96 --tie-r 55   # check one ring
```

Its output as of 2026-12-05 is saved as `build_options_out.txt` and `build_options.json` in this folder.

**Frame:** as in `skirt_cfd/research/geometry_spec.md`. The origin is the deck centre on the top face, +x is right,
+y is front, and units are mm.
- Rib bottoms and the lip bottom (the bag's ceiling) are at z −10.84.
- The blower port, including its wall, covers x −4.1 to 60.1 and y ±16.1, so it is **centred at (28, 0)**.
- The holes as built are 2 × Ø24 at (±100, 0).
- The wear pad is Ø140 × 0.48 PLA.
- Sheet slack S is 60.4 mm per side.

## 0. Numbers first

| Quantity | Value |
|---|---|
| Tie anchor sets that need no change to the deck's top face | E1 r 49.6, N55 r 55.0, E2 r 72.8, K73 r 73.0 (section 1.1) |
| Tie load per cord (4 cords), δ = p_b − p_c of 50–500 Pa over r_eff 80–100 | 0.25–3.9 N; proof-test each anchor at 4.9 N (500 g) |
| Pillow footprint radius r_f = √(W/πp_b), 2.73 kg | 89.9 / 99.7 / 110.8 mm at 12.2 / 11.0 / 9.9 V |
| Same at 1.70 kg (no nickels) | 70.9 / 78.7 / 87.4 mm. **At full charge with no nickels the footprint ends at the pad edge** |
| Smallest hole radius allowed by the template rules, pad Ø140 | 88.5–96.5 mm, depending on the layout (section 2.2) |
| Hole layouts with the same area as now (905 mm²) | 4 × Ø17, 6 × Ø14, 8 × Ø12 |
| Hole layouts with more area | 4 × Ø20, 6 × Ø16, 8 × Ø14 (1206–1257 mm²) |
| Largest slack inside rule 3a with 5 mm margin (worst-arc model, factor 0.370) | S ≤ 75 mm, sheet 509 × 499 |
| Slack today | S 60.4, sheet 480 × 470, worst-arc puff 22.3 mm, box margin 11.2 (x) / 16.2 (y) |
| Slope equal to a resisting force F (θ = F/W) at 2.73 kg | 0.025 N (the thrust margin) = 0.93 mm/m = 0.054°; 0.1 N = 3.7 mm/m |
| Same at 1.70 kg | 0.025 N = 1.50 mm/m |
| 1 cent (2.5 g) as a pull weight | 0.0245 N, which is the thrust margin |
| Manometer reading | 1 mm water = 9.81 Pa; p_b 1050 Pa = 107 mm; a 1:5 inclined tube gives 0.51 mm of tube per Pa |
| Pillow heave stiffness (push-down, rule 3c), first-principles estimate | 1.23 N/mm (≈126 g/mm); 200 g gives a 1.6 mm drop |
| Pillow deck height, first-principles prediction (lip bottom above the floor) | 89–98 mm. The repo's semicircle model gives 38.5. **Measuring it tells the two models apart** |
| Film tent width beside the pad edge (T = 50–100 N/m, Δp 1000 Pa) | 7–10 mm for 0.5 mm pads; 20–32 mm for 4–5 mm pads |

## 1. Centre tie

The idea is to pull the sheet's centre up toward the deck with 3–4 short cords. The bag then becomes a torus around
a centre plenum fed by the holes, as on an air caster (donut mode). Without the tie the centre and pad sit on the floor
(pillow mode). The cords hang vertically, from an anchor on the deck underside to a point on the sheet directly below it.

### 1.1 Anchor points

The ribs form a triangle grid at 0/60/120° with 55 mm cells and a line pitch of 47.63 mm. The lattice nodes are at
(55i + 27.5j, 47.63j). The ribs are fused to the skin along their whole length, so **a cord cannot be looped round a
rib**. It needs a tape tab, a glue blob or a small hole through the rib wall (section 1.2).

"Room" below is the free length perpendicular to the rib at that point. It equals 1.73 × the distance to the nearest
rib junction, and it is the space a straight drill would have. All clearances are in mm, measured from the point to the
nearest face of each obstacle.

| Set | Points (x, y) | r | On | Port | Ear column (M4) | Thrust column | Key block | Junction / room |
|---|---|---|---|---|---|---|---|---|
| **E1** | (±13.75, ±47.63) | 49.6 | 0° rib, midway between the x = 0 seam and a node | 31.5–33.0 | 24.0 / 28.3 | ≥ 59 | 22.2 | 13.8 / 23.8 |
| **N55** | (±27.5, ±47.63) | 55.0 | lattice node | 31.5–39.3 | 15.4 / 21.2 | ≥ 51 | 30.4 | 0 / 0: glue or tape only, or a hot needle at an angle |
| N55-3 | (27.5, ±47.63), (−55, 0) | 55.0 | two nodes plus the y = 0 seam pair (3.2 wide, glued) | ≥ 31.5 | ≥ 15.4 | ≥ 51 | 13.0 | 3 cords at 120° |
| **E2** | (±55, ±47.63) | 72.8 | 0° rib at mid-span | 31.5–59.9 | 21.5 / 26.2 | ≥ 43 | 44.6 | 27.5 / 47.6 (easiest to drill) |
| **K73** | (±73, 0), (0, ±73) | 73.0 | dovetail key blocks, 10 × 10 solid from the bed to the skin | (73, 0): block face 7.9 from the port wall | ≥ 38 | ≥ 55 | on the block | 18–22 / 31–39 |
| B3 (flagged) | (±35, ±35) | 49.5 | 60/120° rib, mid-span | 18.9–36.2 | **1.0** (front) / 7.1 | | | Rejected: the front pair is 1 mm from the M4 ear columns at (±36, 29.1) |

Notes:
- Every set is symmetric about the origin. The CoM is at (3.7, −1.7), so a symmetric set is close enough.
- (55, 0) would complete a 6-point ring at r 55, but it is inside the port, so no 6-point set exists there.
- (−55, 0) lies on the y = 0 seam pair. That is the strongest rib section on the deck: two glued 1.6 ribs and packing
  tape (EC §9.3 step 5).
- Recommendation: **E1 (r 49.6) for a small centre plate** and **K73 (r 73) for a large one**. Both are well clear of
  the port and the M4 columns. K73 uses solid blocks, so a hole there costs no rib strength. N55 matches the
  research notes' "r 55" but sits on nodes, where nothing can be drilled straight.

### 1.2 How to attach the cord to the deck

Ranked from least change to the printed part to most:

1. **Tape tab (no change to the deck: try this first).**
   - Fold a 25 mm wide × 120 mm strip of packing tape over the rib at the anchor point, with the cord loop trapped in
     the fold just below the rib bottom.
   - The two halves stick to the two faces of the rib (10 mm × 25 mm each) and continue onto the skin underside on
     each side (about 25 × 45 mm each).
   - The cord pulls parallel to the rib faces, which loads the tape in shear (strong). The skin part is loaded in peel
     (weak) and is only a backup.
   - Holding power is **unverified**: proof-test one tab with 500 g hanging for 10 min (4.9 N, 1.25 × the largest
     per-cord load in section 1.5).
   - Removal leaves nothing, and the top face is untouched.
2. **Hot-glue blob (no hole).**
   - Fill the 60° corner at a node (N55) or a rib/seam corner with a blob of low-temperature glue, with the cord's
     knotted end embedded in it.
   - PLA softens at about 55–60 °C (unverified), so use a low-temperature gun and keep the nozzle off the rib.
   - Use the same 500 g proof test.
   - It peels off PLA with a fingernail, so the repair is reversible.
3. **Drilled eye (modifies the printed deck: needs the user's OK).**
   - Make a Ø1.5 hole through the rib (E1, E2) or across a key block (K73).
   - Centre it 3 mm above the rib bottom (z ≈ −7.8), so the plastic below the hole is about 2.2 mm thick.
   - This is not the top face, so the smooth-skin rule is kept. It is still a change to a printed part, and the user
     decides on it.
   - Tool: a pin vise **held tilted 30–45° from below** (the cells are open downward). Even at E2 the straight-in room
     is only 47 mm, so tilting is the practical way. A darning needle heated in pliers also works and leaves a
     smoother hole.
   - At K73 drill along the seam (parallel to the glued dovetail joint), not across it.
   - Strength is estimated at more than 20 N per eye (unverified). Use the same 500 g proof test.
4. **Printed snap-on rib clip.** This is a new printed part, so it needs the full repo procedure:
   - module, dispatch line, header PART list;
   - `$parts` in `export_stl.ps1` and the `slice_all.ps1` table;
   - a `PRINT_SETTINGS.md` row and the AGENTS PART list;
   - `node tools/check_parts.js` and `tools/verify.ps1 -Stl`.

   It is **not done here**. Only worth it if the tape tabs and glue blobs both fail their tests.

### 1.3 How to attach the cord to the sheet (no leak)

- The tie point is a **button on the sheet's inner (bag-side) face**: Ø18–22 mm, 2- or 4-hole, rounded edges. A
  Ø20 milk-jug disc with two hot-needle holes also works.
- Cover the button with a 50 × 50 mm packing-tape patch stuck onto the sheet. **There is no hole in the sheet**, so
  nothing leaks.
- The cord goes through the button holes, with the knot on the deck side.
- Load check: 4 N over the patch perimeter (about 200 mm) is about 20 N/m. That is below the film's working tension of
  50–100 N/m (first_principles.md), so the patch does not create a new weak spot. Proof-test one patch on scrap sheet
  with 500 g for 10 min.
- The pad (Ø140) is taped to the **outside** face as now. Ties at r ≤ 55 then sit over the pad, which spreads the
  load. Ties at r 73 are just outside a Ø140 pad.
- Cord:
  - Use **braided PE (Dyneema/Spectra) fishing or kite line**, about 9–14 kg class, Ø 0.2–0.3 mm (unverified).
    Waxed polyester thread is second choice.
  - **Avoid nylon monofilament**: it stretches and creeps under constant load (unverified magnitude).
  - Knots: a Palomar knot at the button and a double figure-eight loop at the anchor, with 5 mm tails. Braided PE knots
    slip, so add a dab of CA glue to lock the knot (it does not bond to PE, but it stiffens the knot).
- Added mass: 4 buttons about 4 × 0.5 g, tape patches about 4 × 0.15 g, cord under 0.2 g. **Under 3 g in total**
  (estimate).

### 1.4 Setting equal lengths (jig)

- Define **L = the distance from the rib bottom (z −10.84) to the sheet's inner face** at the tie, with the button
  included in the cord length.
- Build the gauge from LEGO bricks: a brick is 9.6 mm and a plate 3.2 mm, so bricks and plates make an accurate,
  repeatable stack (±0.1 mm, unverified).

Steps:

1. Lay the sheet flat, inner face up, with the pad already taped to the outside. Mark the tie points from the template
   (section 2.4). Fix the buttons with their patches, cords left long.
2. Stand four identical stacks of height L on the sheet, about 120 mm out from the centre (between the ties and the
   lip).
3. Set the deck on them, top face up. Line up the deck centre over the sheet centre with the template's centre mark and
   a plumb line or square.
4. Reach in from the open side. Pull each cord just taut without lifting its button, and tie it off at its anchor.
   Lengths come out equal to about ±0.5 mm.
5. Lift the deck, remove the stacks, and tape the skirt on as in EC §9.3 step 6. The sheet centre must stay under the
   deck centre.

To change L you have to re-tie, which means untaping one side of the skirt. Plan the trial lengths in advance
(section 6).

Whiffle-tree alternative: one continuous cord through all the anchors and buttons. It sets the average height by
itself, but it gives no pitch or roll stiffness from the centre, so it is not recommended.

### 1.5 Loads

Total tie load = (p_b − p_c) × π r_eff² ≈ 1.0–15.7 N for δ = 50–500 Pa and r_eff = 80–100 mm. That is 0.25–3.9 N per
cord with 4 cords, and 1.3× more with 3 cords. Proof-test every anchor type at 4.9 N.

### 1.6 Start-up, rule 4l, impound, rule 4j

- **At rest** the cords are slack and the deck rests on the sheet as it does today.
- **At switch-on** (rule 4l: inflated against the ES's block, then hands off):
  - the torus fills from the port;
  - the cords go taut once the deck rises to L;
  - the centre then lifts and the holes clear the floor.
- The ties make the bag smaller, so inflation should take no longer than today's ~2 s (EC §9.4; estimate).
- Check with a 60 fps phone video: time from switch-on until the deck is level (a bubble level on the deck) and the
  centre is off the floor (floor-tap reading, section 5.3).
- The official FAQ on lifting the craft slightly during inflation is unresolved (rules_track.md). **Do not plan on
  lifting it.**
- **Rule 4j:** the cords, buttons and tabs are all **inside the closed bag**. A failed tie cannot fall onto the track.
  The pad and the outer patches are the only outside parts, as now.
- **Impound:** nothing new is outside. Rule 4g's no-tape rule covers only the nickels and rolls.
- **Rule 3f-i:** no hole is added under the port (the port projection is inside the pad, r ≤ 62.2). The guard plates
  stay the dowel shield.

## 2. Holes

### 2.1 Constraints (template rules plus physics)

- **Hole edge ≥ 10 mm outside the pad cut-out** (template assert). For pad Ø140:
  r_h ≥ 70.5 + 10 + d/2.
- **Tape patch inside edge ≥ 2 mm outside the pad** (template assert): r_h ≥ 72 + patch/2. Patch = d + 21 as built
  (45 for Ø24).
- **Port:** its projection (r ≤ 62.2) lies entirely inside the pad, so any legal hole automatically clears it. Its jet
  lands on the pad. Its dynamic pressure is only about 10 Pa (6 L/s through 1468 mm² open is about 4 m/s; estimate),
  so it cannot drive a nearby hole.
- **Ties:** hole edge ≥ r_tie + 20. The tie ring must sit inside the hole ring with room for the plenum ceiling. This
  is an assumption until the sim gives the land position.
- **Footprint:** in pillow mode r_f is 71–111 mm across battery and load (section 0). A hole outside r_f vents
  straight into the bulge, and a hole inside r_f is covered by film. Keep **r_h ≤ 110**.
- **Patches must not overlap:** 2 r_h sin(π/N) ≥ patch.

### 2.2 Candidate layouts (from aircaster_pillow.md R3; pad Ø140, patch = d + 21)

| Layout | Area mm² | Smallest r_h | Fits a Letter template at the smallest r_h | at r_h 100 |
|---|---|---|---|---|
| 2 × Ø24 (now) | 905 | 94.5 | yes | yes |
| 2 × Ø28 (the planned "open to 28") | 1232 | 96.5 | yes | yes |
| 4 × Ø17 | 908 | 91.0 | yes | **no** |
| 4 × Ø20 | 1257 | 92.5 | **no** | **no** |
| 6 × Ø14 | 924 | 89.5 | yes | yes |
| 6 × Ø16 | 1206 | 90.5 | yes | yes |
| 8 × Ø12 | 905 | 88.5 | yes | **no** |
| 8 × Ø14 | 1232 | 89.5 | yes | **no** |
| 4 × 14 × 20 oblong (long side tangential) | 952 | 89.5 | yes | **no** |
| 6 × 12 × 18 oblong | 1111 | 88.5 | yes | yes |

- "Letter" is the template's page with `start: 90`. A "no" means a hole or one of its ticks runs off the printable
  area (half-width 101.6).
- With E1 ties (r 49.6) every row passes the tie rule. With K73 ties (r 73), r_h ≥ 93 + d/2 (for example 6 × Ø16
  needs r_h ≥ 101).

### 2.3 Oblong and bypass holes

- **Oblong holes** (Crowley's fix against flutter, from aircaster_pillow.md):
  - Put the long axis **tangential**, so the hole's radial extent (w) stays inside the narrow footprint-edge band.
  - Area = (l − w)·w + πw²/4.
  - Cut them as two punched circles with straight knife cuts joining them.
- **Bypass holes:**
  - Ø4–6, one per main hole, 12–15 mm inward on the same radius line. They must still sit outside the pad + 2 mm, so
    for pad Ø140 they need r ≥ 75 + d_b/2.
  - Purpose: when the film covers a main hole, the centre is still fed through the bypass.
  - They need their own small patch (20 × 20). Check that it does not overlap the main patch.

### 2.4 Template change (`tools/skirt_template.js`): described only, not done

- **HOLE_R per page** instead of one global value: `{holes, d, r, start, later}`. The pad still comes from
  `WEAR_PAD_D`.
- **`shape: "round" | "oblong"`**, with `w`, `l` and the long axis tangential. Draw the obround plus its patch square.
- **`bypass: {d, inset}`**: one per hole, drawn with its own patch.
- **`ties: [[x, y], ...]`**: cross marks with a Ø50 patch outline, in **deck** coordinates.
  - Template angle a maps to deck angle a + 90, because FRONT is on the page's +x and deck front is +y.
  - The template is read from the bag's inner face. Say which face on the page, because the button patches go inside.
- **Port keep-out:** draw the 64.2 × 32.2 port outline at (28, 0) dashed, so the builder sees it is inside the pad.
- **New asserts:**
  - patches do not overlap (2 r sin(π/N) ≥ patch);
  - bypass patch clear of the main patch and of the pad + 2;
  - hole edge ≥ max tie radius + 20 when ties are given;
  - r ≤ 110.
- **Page:** layouts with holes near the page's ±x need either tiling (two Letter pages joined on the y-axis with
  registration marks), a Tabloid/A3 option (`PAGE_W/H` per page), or `start` rotated so that no hole sits within about
  30° of the page x-axis.
  - The 4-hole layouts fit at start 45 (checked: 4 × Ø20 and 4 × Ø17 at r 100).
  - 6-hole layouts at start 90 already fit at r 100: their holes nearest the page x-axis sit at ±30°, so
    x = 86.6 + d/2 ≤ 101.6.
  - 8 × Ø14 fits at r 92 with start 67.5, but not at r 100.
- `tools/skirt_layout.py` asserts `HOLES == 2` and reads only the first page's `holes, d, later`. It would need the
  same per-page fields before it can draw a new layout.

### 2.5 Patch and cutting

- **Patch:** packing tape (clear polypropylene with acrylic adhesive), square, side = d + 21, on the **bag-side face**
  as in EC §9.3 step 7. The floor face stays smooth, so no tape edge catches a track joint. For oblong holes, use a
  second patch on the floor face too (oblongs tear at their ends).
- **Order:** patch first, then cut through patch and film together. The tape is the reinforced edge.
- **Clean holes in 3-mil film**, best first:
  1. **Arch/hollow punch** of the hole size (sets with Ø3–Ø32 dies are common; unverified). Work on an HDPE cutting
     board or end-grain wood, with one firm hammer blow through patch and film. The edge is clean and round.
  2. **Thin-wall tube, heated** (a copper or brass tube cut square, warmed with a heat gun or a candle, held in
     pliers). Press it through the patch and film on a glass or ceramic tile. It melts a beaded edge that resists
     tearing. Ventilate; adult supervision.
  3. **Fresh craft-knife blade** round a card ring template on a cutting mat, in many short strokes with no
     over-cuts.
  - Never start with scissors from a slit: the notch it leaves is where a tear starts.
- **Check:** hold each hole up to a light. No nicks, and the patch overlaps the hole edge all round.

## 3. Pad options (Ø140; mass = areal mass × 0.0154 m²)

| Pad | t mm | Mass g | μ on wood | Tent width beside the edge (T 50–100 N/m) | Attachment | Notes |
|---|---|---|---|---|---|---|
| **PLA disc (as built)** `wear_pad` | 0.48 | 9.15 (sliced) | 0.25–0.35, **unverified estimate** (no PLA–wood source found) | 6.9–9.8 mm | Packing tape over the chamfered edge onto the sheet (EC §9.3 step 7) | Exists, flat and durable. A repo part, so any change needs a re-export |
| **Milk-jug HDPE** | 0.4–0.6 (unverified) | 5.8–8.8 | **μ_s 0.31, μ_k 0.20** HDPE on hardwood (SAE 2002-01-3104) | 7–10 mm | Tape barely sticks to HDPE (low surface energy). Use a tape ring lapping 10 mm on the pad and 15 mm on the sheet, after sanding the pad's rim with 220 grit (estimate) | The workshop recipe. Lightest, with the lowest cited μ. Slightly curved, so flatten it under a book overnight |
| **Foam board 5 mm**, paper faced | 5 | 6.2–9.2 (unverified areal mass) | 0.3–0.5, **unverified** | 22–32 mm | Tape bonds well to the paper face | **A thick pad lifts the film for 22–32 mm round its edge.** In pillow mode the pad then carries that ring's load too (about +4–6 N; estimate), which is worse. In donut mode it is a stiff centre plate that spreads the tie loads, which is better. The paper scuffs and the edge crushes |
| **Corrugated PP 4 mm** | 4 | 7.7–12.3 (unverified) | 0.2–0.3, **unverified** | 20–28 mm | Same low-surface-energy issue as HDPE. Sand, then ring-tape | Stiff in one direction only, along the flutes. Same thick-pad tradeoff as foam board. Sand the edge round |

- Friction sources: SAE 2002-01-3104 (HDPE/hardwood μ_s 0.31, μ_k 0.20; LLDPE 0.29/0.24), and the Engineering ToolBox
  table (polystyrene/steel 0.3–0.35, PE/PE 0.2).
- **No numeric friction value for a urethane-finished gym floor was found.** Assume wood values ±50 %, and measure it
  with the slope test (section 5.8). That one number matters more than this table.
- In pillow mode the pad carries 21–26 N (first_principles.md §5), so friction is about μ × 21–26 = 4–9 N, far above the
  0.025 N margin. **No pad material saves pillow mode.** The pad choice matters only for the landing, the start (rule
  4i), and touch-downs in donut mode.

## 4. Sheet slack and rule 3a

- **Sheet size** = ridge + 2 × (WRAP 13.0 + S), where ridge = 333.2 × 323.2.
- **Puff** past the ridge:
  - semicircle model S/π (`skirt_layout.py`);
  - repo worst-arc 0.370·S, used here for limits;
  - the first-principles axisymmetric solve puts the bulge only about 3 mm outside R_a = 181.4 (in pillow mode). The
    models disagree, so **measure it**.
- Rails 44.5–45.5 cm apart. Rail gap = (445 − ridge_x − 2·puff)/2.

| S | Sheet | Puff (semicircle / worst arc) | Box margin x / y (worst) | Rail gap (worst, 44.5 cm track) |
|---|---|---|---|---|
| 40 | 439 × 429 | 12.7 / 14.8 | 18.6 / 23.6 | 41.1 |
| 50 | 459 × 449 | 15.9 / 18.5 | 14.9 / 19.9 | 37.4 |
| **60.4 (now)** | **480 × 470** | **19.2 / 22.3** | **11.2 / 16.2** | **33.7** |
| 70 | 499 × 489 | 22.3 / 25.9 | 7.5 / 12.5 | 30.0 |
| **75 (limit)** | 509 × 499 | 23.9 / 27.7 | 5.7 / 10.7 | 28.2 |
| 85 | 529 × 519 | 27.1 / 31.4 | 2.0 / 7.0 | 24.5 |
| 90 | 539 × 529 | 28.6 / 33.3 | 0.1 / 5.1 | 22.6 |

- Recommended range **S 40–75**: 5 mm box margin in x on the worst-arc model.
- Hard limit on the semicircle model: S ≤ 105 (x) / 120 (y).
- More slack means a deeper bag. That gives more height for a tie length L and a gentler land, but more puff and more
  sheet mass (70 g/m², +1.4 g per +10 mm of S).
- **Cutting the sheet:**
  1. Lay the slit-open 3-mil bag flat on a clean floor and tape its corners down.
  2. Check that a **single layer** is at least the sheet size. The bag's size is not in the repo, so measure it.
  3. Mark the rectangle with a fine marker and a long metal rule. Check the diagonals agree to ±2 mm.
  4. Cut with a rotary cutter or a fresh blade along the rule on a mat.
  5. Mark the centre (diagonals) and the front edge (+y) before anything else.
- The bowed edge adds about 5 mm near the corners, and the corners are parcel-folded (EC §9.1b). The extra sheet goes
  into the fold.
- **Rule 3a check while floating:**
  - Float the craft between two straight boards set 395 mm apart. That is 400 minus 5 mm for measuring error and the
    track variation.
  - It must pass both ways (x and y), and at 12.2 V (fullest puff).
  - Then put the measured puff into `SKIRT_OVER` (the repo asks for this: scad:384 placeholder 30).

## 5. Bench test kit

Run every test **twice**: on the baseline skirt (pillow), then on the candidate. Record the pack voltage at the blower
leads with each reading (p ∝ V², Q ∝ V).

### 5.1 Deck height H (ruler or caliper on a stand)

- **Measure:** the top-face height at the 4 corners; H = mean − 10.84.
- **Pillow:** the first-principles prediction is H ≈ 89–98 mm; the repo's semicircle model says 38.5.
- **Donut:** H ≈ L + button + centre gap g_c. **H − L is the plenum depth at the centre.** If H ≈ L, the centre is on
  the floor.
- **Validates:** the membrane-shape model. This is the cheapest test and should come first.

### 5.2 Bag pressure p_b (water manometer)

- **Kit:**
  - 2 m of clear 4–6 mm ID vinyl tube, taped in a U to a board with a mm scale;
  - water with food colour and a drop of dish soap (for a clean meniscus);
  - for resolution better than ±1 mm, tilt one leg to 1:5 (sin 0.2), which gives 0.51 mm of tube per Pa.
- **Tap without a new hole:** run the tube end in between the sheet and the lip wall, under the tape wrap, and seal
  round it with a pea of Blu-Tack. The bag is static, so p_b is the same anywhere away from the port jet.
- **Expected:**
  - pillow (small leak): p_b close to shut-off, 690–1050 Pa (70–107 mm);
  - the lumped model says 355–510 Pa;
  - donut (more flow): lower p_b.
- **Validates:** the fan operating point, together with 5.6. Q = Q_max(V/12)·(1 − p_b/p_shut(V)) on the straight fan
  line used in `skirt_layout.py`.

### 5.3 Floor pressure profile p_f(r): floor-tap board (tells pillow from donut directly)

- **Kit:**
  - a 600 × 600 melamine or MDF board on two battens;
  - Ø1.5 mm taps drilled square and deburred flush at r = 0, 30, 60, 80, 90, 100, 110, 120, 140, 180, staggered on two
    radial lines at least 15 mm apart;
  - a vinyl tube epoxied under each tap, to one manometer through a pinch-clip selector (or move the one tube).
- **Expected:**
  - **pillow:** p_f ≈ p_b from r = 0 out to r_f, then down to 0 within about 10 mm;
  - **donut:** p_f(0) = p_c < p_b, flat over the plenum, a peak of about p_b at the land, then 0 outside.
- Rotate the craft so that some taps sit under a hole and some between holes.
- **Validates:**
  - the sim's p(r) point by point (±10 Pa);
  - the tyre law (r_f vs W/p_b);
  - the contact force: F_contact = W − ∫p_f dA, integrated with the trapezoid rule on the tap readings.

### 5.4 Footprint (talc or flour)

- **Kit:** a dark board or bin bag, dusted with talc or flour through a sieve to an even haze.
- **Method:** float the craft for 10 s, tethered by threads to stop it drifting. Switch off, then lift it straight up.
- **Read:**
  - contact shows as wiped or compacted powder;
  - air exits show as radial streaks, starting at the holes in donut mode and at the footprint edge in pillow mode.
- **Expected:** pillow shows a solid disc of r_f with the pad imprint inside. Donut shows a ring land with an
  undisturbed centre.
- **Validates:** r_f and land width against the sim. The lift-off may smear the edge, so it is about ±10 mm (estimate).

### 5.5 Paper-strip gap feeler

- **Kit:** strips 10 × 250 mm of 80 g/m² paper (about 0.1 mm) and of index card (about 0.25–0.3 mm), thickness
  unverified, so measure a stack.
- **Method:**
  - lay 6–8 strips radially **before** switching on, with inner ends at r = 0, 40, 70, 90, 110 and outer ends outside
    the craft;
  - while floating, pull each one gently;
  - a strip that slides freely has no contact over its covered length;
  - a clamped strip has contact somewhere inside its inner end.
- **Expected:** pillow clamps every strip that reaches r < r_f. Donut frees the strips that end inside the plenum,
  while the strips crossing the land clamp.
- With a 50 g spring scale, the pull ≈ 2 μ_paper × local load, which gives a rough contact-load map.
- **Validates:** where contact is (r_f or the land). The 0.1 / 0.3 mm thicknesses bound the gap against the sim's
  0.2–0.45 mm.

### 5.6 Blower current

- **Kit:** a multimeter on its 10 A range in series with the blower lead (short, thick leads), or a DC clamp meter.
  Read the voltage at the blower leads at the same time. The meter's burden drop is about 0.1 V (unverified), so
  measure it.
- **Calibrate on the bench, blower alone in its cradle:**
  - I_shut with the outlet sealed by a flat plate;
  - I_free with the outlet open (the datasheet says about 3.30 A at 12 V, ∝ V²).
- Q ≈ Q_max·(I − I_shut)/(I_free − I_shut) (linear, **an assumption**: Delta publishes no power–flow curve).
- **Expected:** pillow (Q 0.9–2.8 L/s first-principles) reads close to I_shut. Donut leaks more and reads higher.
- Also check against the pack's 2 A continuous rating (AGENTS).
- **Validates:** Q, as a second estimate alongside p_b in 5.2. If the two disagree by more than 30 %, the fan line or
  the calibration is wrong.

### 5.7 Push-down (rule 3c)

- **Kit:** 100 / 200 / 500 g weights (a bag of nickels) placed at the CoM (3.7, −1.7), and a dial gauge or caliper on a
  stand.
- **Method:** measure ΔH for each weight, then remove it and check the craft rises back. That rise is the rule 3c pass.
- **Expected:**
  - pillow: k ≈ 1.23 N/mm (126 g/mm), so 200 g gives a 1.6 mm drop;
  - donut: k comes from the land gap and the plenum, and the sim gives it;
  - if the centre touches down under a load, the drop curve shows a kink at that load.
- **Validates:** the sim's heave stiffness, and rule 3c directly.

### 5.8 Drift / slope test (friction to 0.002 N)

- **Kit:**
  - a flat board 1.2 m or longer (a melamine shelf), or a smooth floor;
  - printer paper as shims (measure a 500-sheet ream and divide, about 0.1 mm a sheet).
- Lift on, thrust **off**.
- **Slope that equals the thrust margin:**
  - 0.025 N needs θ = 0.93 mm/m at 2.73 kg, i.e. 1.1 mm over 1.2 m, about 11 sheets;
  - at 1.70 kg it is 1.50 mm/m.
- **Band method** (cancels the unknown floor slope and the exhaust bias B):
  1. Shim one end until the craft, set down gently, travels 50 mm within 30 s. Record that threshold.
  2. Shim the other end until it goes the other way. Record that threshold.
  3. Rotate the craft 180° and repeat both.
  4. Friction F_s = W·(θ₊ − θ₋)/2 for each orientation. Bias B = W·(c₋ − c₊)/2, from the two band centres.
- Resolution: 1 sheet / 1.2 m = 0.083 mm/m = 0.0022 N.
- **Coin-pull variant:** a thread from the deck over a smooth table edge (better, a free spool) to a cup. Add cents
  one at a time: one cent = 2.5 g = 0.0245 N ≈ the thrust margin. Edge friction is unknown, so use this only as a
  cross-check.
- Dynamic check: from rest on 2 mm/m, 1 m takes 10.1 s with F = 0, and 13.8 s with F = 0.025 N.
- **Expected:**
  - pillow (pad loaded with 21–26 N): it does not move at any shim height that is practical (F > 4 N needs
    θ > 150 mm/m);
  - a clean donut moves at ≤ 0.93 mm/m;
  - anything in between is partial contact.
- **Validates:** F_contact × μ, against the floor-tap integral in 5.3.
- **This is the pass/fail test for the race.**

## 6. Step list (one change at a time; keep the race skirt intact)

1. **Baseline:** run tests 5.1–5.8 on the race skirt as built (2 × Ø24 at (±100, 0), pad Ø140 PLA, S 60.4) at fresh
   and at nominal voltage. Write the numbers down. They decide whether the craft is in pillow mode now.
2. **Test sheets:** cut 2–3 sheets from the same bag stock at S = 60.4 (480 × 470) for the trials. Mark the centre and
   +y on each.
3. **Anchors:** fit **tape-tab anchors at E1** (no deck change). Proof-test one tab with 500 g for 10 min.
4. **Sheet A (ties only):**
   - pad taped outside as now;
   - buttons and patches at E1 (±13.75, ±47.63) on the inner face;
   - the same 2 × Ø24 holes.
5. **Jig:** set L = 70 mm first (LEGO stack 7 bricks + 1 plate = 70.4). That is below the predicted pillow H of 89–98,
   so the ties act a little. Tape the skirt on.
6. **Test** 5.1, 5.3, 5.8. If H − L is about 0 (centre still down), go to step 7. If the centre gap is greater than 0
   and the slope band is ≤ 0.93 mm/m, go to step 8.
7. **Shorter ties:** re-tie at L = 55, then 40, and re-test after each. Then **sheet B**: the same ties plus 6 × Ø16 at
   r_h 96 (1206 mm², template rule margin 5.5). Re-test.
8. **Rule checks:** 3a box gate at 12.2 V; 3c push-down; 4l start against a block, hands off, level within the video.
   Proof-test all four tabs again after 10 runs.
9. **If the tape tabs creep** (the cords lengthen, and H drifts up over runs): ask the user about drilled eyes at E2 or
   K73 (section 1.2, item 3). If they say yes, move the ties to K73 and the holes out to r_h ≥ 93 + d/2.
10. **Write back** the measured H, p_b, p_f(r), r_f, I, k and F_s for the sim. Do not change the .scad or the template
    until a skirt layout has passed step 8.

## 7. Constraint list for the optimiser

Frame and datums are as above. "Hard" limits come from a rule or the template asserts. "Soft" limits are build
practicality or model validity.

| Variable | Unit | Min | Max | Discrete / coupling | Why |
|---|---|---|---|---|---|
| N holes | – | 4 | 8 | {4, 5, 6, 8}; 2 = baseline | symmetry, template |
| d (round) | mm | 10 | 28 | punch sizes in 1–2 mm steps | Crowley's flutter; template |
| oblong w × l | mm | 10 × 14 | 16 × 26 | l/w 1.3–1.6, long axis tangential | flutter |
| total hole area | mm² | 600 | 1400 | soft | baseline 905; R3 opened to 1206–1257 |
| r_h (hole ring) | mm | max(r_pad + 10.5 + d/2, r_pad + 2 + (d + 21)/2, r_tie + 20 + d/2) | 110 | hard lower (template); soft upper (r_f at 9.9 V, 2.73 kg = 110.8) | pad, patch, ties, footprint |
| patch side | mm | 30 | 50 | default d + 21; 2 r_h sin(π/N) ≥ patch | template PATCH_MAX 50 |
| bypass d_b | mm | 0 | 6 | inset 12–15 inward; r ≥ r_pad + 2 + 10 | |
| N ties | – | 0 | 4 | {0, 3, 4} | anchor sets |
| r_tie | mm | 45 | 75 | discrete: **49.6 (E1), 55.0 (N55 / N55-3), 72.8 (E2), 73.0 (K73)**; any point on a rib ≥ 6 mm from the ear columns and port if tape tabs | section 1.1 |
| L_tie (rib bottom z −10.84 to the sheet's inner face) | mm | 15 | 85 | effective only if L < measured pillow H (predicted 89–98); first trials 70 / 55 / 40 | section 1.4 |
| tie load per cord | N | – | 4.0 | proof 4.9 | anchors untested |
| pad diameter | mm | 100 | 160 | couples to r_h lower bound | task range; Ø140 now |
| pad thickness | mm | 0.4 | 5 | discrete materials: 0.48 PLA, 0.5 HDPE, 4 PP, 5 foam board | section 3 |
| pad μ | – | 0.20 | 0.50 | HDPE 0.20–0.31 (cited); others unverified | section 3 |
| pad mass | g | 5.8 | 12.3 | per material | section 3 |
| sheet slack S | mm | 40 | 75 | sheet = (333.2 + 2(13 + S)) × (323.2 + 2(13 + S)) | rule 3a with 5 mm margin (worst arc) |
| floating width | mm | – | 395 | measured | rule 3a (400) minus margin |
| craft mass | kg | 1.70 | 2.73 | | rule 4g load range |
| blower voltage | V | 9.9 | 12.2 | p_shut 694–1054 Pa | pack range |

Machine-readable copy:

```json
{
  "frame": "origin deck centre top face, +x right, +y front, mm; bag ceiling z=-10.84",
  "holes": {"n": [4, 8], "d": [10, 28], "oblong_w": [10, 16], "oblong_l": [14, 26], "area_mm2": [600, 1400],
            "r_h_min": "max(pad_d/2+10.5+d/2, pad_d/2+2+(d+21)/2, r_tie+20+d/2)", "r_h_max": 110,
            "patch": [30, 50], "patch_rule": "2*r_h*sin(pi/n) >= patch", "bypass_d": [0, 6]},
  "ties": {"n": [0, 3, 4], "r_tie_discrete": [49.6, 55.0, 72.8, 73.0], "r_tie": [45, 75],
           "L_tie": [15, 85], "L_tie_note": "effective only if L < measured pillow deck height (pred 89-98)",
           "load_per_cord_max_N": 4.0,
           "points": {"E1": [[13.75, 47.63], [-13.75, 47.63], [13.75, -47.63], [-13.75, -47.63]],
                      "N55": [[27.5, 47.63], [-27.5, 47.63], [27.5, -47.63], [-27.5, -47.63]],
                      "N55_3": [[27.5, 47.63], [27.5, -47.63], [-55.0, 0.0]],
                      "E2": [[55, 47.63], [-55, 47.63], [55, -47.63], [-55, -47.63]],
                      "K73": [[73, 0], [-73, 0], [0, 73], [0, -73]]}},
  "pad": {"d": [100, 160], "t_discrete": [0.48, 0.5, 4.0, 5.0], "mu": [0.20, 0.50]},
  "sheet": {"slack": [40, 75], "wrap": 13.0, "ridge": [333.2, 323.2], "float_width_max": 395},
  "load": {"mass_kg": [1.70, 2.73], "volts": [9.9, 12.2]},
  "pass_fail": {"resist_force_max_N": 0.025, "slope_equiv_mm_per_m_2.73kg": 0.93}
}
```

## 8. Assumptions and unverified numbers

- **Geometry:** from `geometry_spec.md` (repo HEAD 1064d3b). The key-block positions come from the echoed DT_KEYS_V/H.
  The rib zone is approximated as |x| ≤ 125, |y| ≤ 120.
- **Unverified, from memory or estimates:**
  - cord class and diameter;
  - PLA softening temperature;
  - tape-tab and hot-glue holding force;
  - eye strength over 20 N;
  - milk-jug thickness;
  - foam-board and corrugated-PP areal mass;
  - all μ values except HDPE;
  - paper and card thickness;
  - meter burden;
  - inflation time with ties;
  - punch-set sizes;
  - LEGO stack tolerance.
- **Physics** from `first_principles.md`: r_f law, heave stiffness 1.23 N/mm, H 89–98 mm, pad load 21–26 N in pillow
  mode. The tent width uses w ≈ √(2tT/Δp) with T 50–100 N/m (estimate).
- **Thrust margin:** 0.025 N, from the task context, not re-derived.
- **Hole tie rule:** "hole edge ≥ r_tie + 20" is an assumption until the sim gives the land position.
- **Linear current-to-flow interpolation:** an assumption.
- **Hole axis contradiction:** the context says fore-aft, the repo says left/right (±100, 0). This guide uses the repo.
