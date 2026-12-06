# Skirt spec: the race skirt for the blower build (2026-12-05)

**The race skirt is the tied centre:** one flat sheet, its centre screwed up to four pillars under the
deck through a Ø140 printed pad (`skirt_pad`), with six Ø28 air holes on a 95 mm radius round the pad.
Inflated, the film is a ring-shaped bag (a donut) round a raised centre.

The earlier result of this study, the untied "P50" pillow (19 × Ø32 holes, no pad, no ties), is
**superseded**. It is kept in section 6 as a record only. Do not cut a race skirt from it.

This spec is written for the team and coach. The machine-readable version, with the full cut outline,
is `final_skirt.json` in this folder; the full-size paper template is `skirt_cut_template.pdf` in the
repo root. **Every result here is simulated. Nothing has been bench-tested yet.** Any number not
computed in these studies, or read from a file, is marked **unverified**. This skirt is for the blower
build only; the RS-550 backup has its own skirt (`rs550/`).

**Coordinates.** All positions are in mm, measured on the **flat** sheet from its centre, which is the
deck centre. **+x points forward** along the craft's length, away from the thrust fan. **+y points to
the craft's left.** (The .scad file uses +x right and +y forward, so x here = y in the .scad, and
y here = minus x in the .scad.) The sheet is 470 mm along x and 480 mm along y.

**Contact force (F_c)** is the part of the craft's weight that presses the sheet on the floor.
Floor drag is μ × F_c, where μ is the friction coefficient between the sheet and the floor. μ is
**unverified**: 0.2 is used below as an example.

**Mass.** The runs used 2730 g (26.8 N), the conservative figure, and the second 3-D batch also
2600 g. Since the 2026-12-05 rebalance the loaded craft is about 2506 g by the `assembly` BAL line (2463 g
before the finger guards went on), with its centre of mass at (0, 0.1) mm, so the real craft should
need about 8 % less pressure than
the 2730 g tables say. A third batch of 3-D runs used 2466 g (section 3.1): one of its eight runs
balanced, and the lower mass did not make Ø25 float.

---

## 1. Verdict

**Tie the centre.** With the centre held up, the weight is carried by air pressure over the whole
footprint inside the ring, not by the film itself. The bag then needs about 340–480 Pa, roughly half
of what the blower can make (shut-off 694 / 857 / 1054 Pa at 9.9 / 11 / 12.2 V), so the blower has
pressure to spare even on a tired pack. The untied pillow needed 670–710 Pa and pressed 0.6–1.7 N on
the floor.

| | What | Why |
|---|---|---|
| Centre | held 25 mm below the deck's ribs by four Ø12 pillars (`SKP_DROP`), one under each `bdeck_*` quarter | section 3.2: any pillar from 5 to 35 mm floats; 25 mm is in the flat middle |
| Pad | `skirt_pad`, Ø140 × 0.48 mm, on the floor side of the film, 4 × M4 × 10 through it and the film into the pillars | spreads the screws' pull; its four bosses are the craft's feet at rest |
| Holes | 6 × Ø28 on r 95 (`SK_HOLE_*`; Ø25 until 2026-12-05) is what the gauge traces and the template draws. At the pillars' real positions Ø25 leaves 0.5–0.8 N on the corners at 2466–2600 g (1.3 N at 2730 g); Ø28 leaves 0.1 N at 11 V and is no worse at 9.9 or 12.2 V. Cut Ø28; open them to Ø30 only if it still drags (Ø30 was not run) | section 3.1 |
| Sheet | deck edge + 75 mm, which leaves 60 mm of free film below the lip | section 3.2: 50–70 mm all float; 60 mm is in the flat middle |

**How well it flies, by the two models.** The table is for Ø25 holes, the size most runs used; the
holes are cut Ø28 now, and its figures follow the table (2600–2730 g, centre of mass at (0, 0)):

| Pack voltage | Bag pressure (Pa) | Air flow (L/s) | Blower current (A, unverified law) | Lip above the floor (mm) | Weight on the floor, F_c (N) |
|---|---|---|---|---|---|
| 9.9 V (tired) | 338–392 | 12.4–14.2 | 1.8 | 50–55 | 0–0.54 |
| 11.0 V (nominal) | 372–434 | 15.4–17.2 | 2.3 | 51–57 | 0–1.3 |
| 12.2 V (fresh) | 389–481 | 17.9–19.8 | 2.8–2.9 | 53–59 | 0–0.51 |

The low end of each pressure and height range and the high end of each F_c range is the 3-D sheet
model, which has the real corners and shows them brushing the floor. The other end is the
axisymmetric model, which has no corners and floats clear (section 3.3). At μ 0.2 the 3-D model's
contact with Ø25 holes at the pillars' real positions is 0.10–0.26 N of drag, which is no better
than the untied pillow's 0.12–0.33 N. With Ø28 holes it is 0.02 N at 11 V and, by runs that did
not balance, about 0.06–0.09 N at 9.9 and 12.2 V.

**What this does not fix: the blower's current.** About 2.3 A at 11 V and 2.8 A at 12.2 V, on packs
rated 2 A continuous. No pad height, bag height or hole size in the sweep brings it under 2 A.
Measure it (test 5).

---

## 2. The skirt

### Sheet

- **Material:** clear 3 mil (0.076 mm) virgin LLDPE, from a Uline S-12949C contractor bag panel, about
  70 g/m² (`research/materials.md`, `buy_list.md`). Every model used 76 µm, 70 g/m².
  **Measure your sheet** with a micrometer, or weigh a 100 × 100 mm piece (0.70 g means 3 mil).
  Thicker film was never modelled.
- **Size:** 470 mm (front to back, x) × 480 mm (side to side, y) across the middles of the sides.
- **Cut shape: trimmed corners.** The cut line is the deck edge (`deck_edge_2d()`) grown outward by
  **75.0 mm** all round. That is 1.6 mm to the lip ridge, plus 60.4 mm of free sheet, plus 13 mm taped
  up the lip.
  - The middle of each side stays on the 470 × 480 rectangle (x ±235, y ±240).
  - Each corner is an arc of **R 85 mm** centred at (x ±145.7, y ±150.8). It meets the slightly bowed
    sides smoothly. The cut takes **41.3 mm** off each corner, measured along the diagonal.
  - Distance from the centre to the cut: 235 mm forward, 243 at 15°, 268 at 30°, 291 at 40°, 295 at 45°,
    293 at 50°, 272 at 60°, 248 at 75° and 240 mm to the side. Angles are measured from forward
    towards the left, and the shape is the same in every quarter.
  - The full outline (344 points, 5 mm apart) is `sheet.cut_outline_mm` in `final_skirt.json`.
    `skirt_cut_template.pdf` draws it at actual size on six tiled Letter pages.
  - **Hand-cut option:** round each corner of the 470 × 480 rectangle to **R 99 mm** (arc centres at
    x ±136, y ±141). This lands within 3.7 mm of the exact cut (the template tool's check). It was
    not modelled.
  - Why trim: the free sheet is then an even 60.4 mm all round, against 60.4–96.2 mm on the rectangle.
    The baggy corners of the rectangle touch the floor.
- **Mark the sheet** with a fine marker before cutting: the centre, a "FRONT" arrow along +x, and
  "INSIDE" on the face that goes up against the deck.

### Holes (6 × Ø28 on r 95, no patches)

Diameter **28.0 mm ± 0.5**, centres within ±1 mm, 60° apart, the first one straight out to the
craft's right.

| Hole | This spec (x forward, y left) | .scad and the template (x right, y forward) |
|---|---|---|
| right | (0, −95) | (95, 0) |
| front right | (82.27, −47.5) | (47.5, 82.27) |
| front left | (82.27, 47.5) | (−47.5, 82.27) |
| left | (0, 95) | (−95, 0) |
| rear left | (−82.27, 47.5) | (−47.5, −82.27) |
| rear right | (−82.27, −47.5) | (47.5, −82.27) |

- The hole edges run from r 81 to r 109 mm. The pad's rim is at r 70 and the deck edge at
  160–165 mm. Total hole area 3,695 mm² (Ø25, the size until 2026-12-05, was 2,945 mm²).
- Cut with the OLFA compass cutter set to a **14.0 mm** radius with a ruler, not the dial. Cut on a
  mat with a clean, single pass, and check the hole edge for nicks.
- With the film already on the pad, `skirt_gauge` drops over the pad's centre peg and a boss and
  traces the same six circles.
- **If the craft still drags on a tired pack, open all six to Ø30** (15.0 mm radius, 4,241 mm²) and no
  further. Ø30 is the largest hole that leaves 10 mm of film to the pad's rim, which
  `skirt_cut_template.js` requires; Ø32 leaves 9 mm. Ø30 was not run. Ø32 on r 95 left 0.02 N at
  9.9 V (section 3.1); its other runs did not balance.
- **No hole patches on the floor face.** If a nicked test hole tears in the T3 tear test
  (`materials.md` §7), put a 6 mm-wide ring of PE greenhouse tape (tesa 4646) on the **inside** face
  only. The rings were not modelled.

### Pad and pillars

- **Pillars:** each `bdeck_*` quarter has a Ø12 pillar on its underside (`SKP_DECK`) with an M4 pilot
  hole in its end. The four ends are 25 mm below the ribs (`SKP_DROP`), at (±47.63, ±27.5) in this
  spec's frame, which is (±27.5, ±47.63) in the .scad: a 55 mm radius.
- **Pad:** `skirt_pad`, Ø140 mm, a 0.48 mm disc with four Ø16 bosses, a centre peg and a FRONT arrow.
  It goes on the **floor side** of the film, flat face against the film, bosses towards the floor.
  13 g, plus 6 g for the screws.
- **Screws:** 4 × M4 × 10, through each boss and the film into its pillar. Snug only: they cut their
  own thread in the plastic.
- A quarter printed before the pillars were added has none. Reprint it, or press one `skirt_posts`
  post onto its rib crossing (same end height; the press fit is untested).
- `SKPAD_GLIDE` (off) adds pockets for PTFE furniture glides under the bosses. It is an untested
  option and only matters at rest and at launch.

### Putting it on

1. Cut the sheet and its six holes from the template. The template also marks the pad's circle and
   its four screw points.
2. Lay the pad on the sheet's floor face, on its circle, arrow to the front. Poke the four screw
   holes through the film with a pin. Tape the pad's rim down to the film.
3. Turn the deck upside down. Lay the sheet over it, INSIDE face down, with the pad over the four
   pillars and the arrow to the front. Drive the four screws.
4. Tape the sheet to the lip (below). The centre goes on before the lip so that the film is not
   pulled sideways by the tape.

### Taping

- The last 13 mm of sheet goes up the lip wall under the tape, and the tape's inner edge lands
  about 18.5 mm in from the deck edge (no line is engraved there: `TAPE_MARK` is off).
- **Tape:** 30 mm strips. The DuPont Tyvek tape on hand is 1.88 in (47.75 mm), so slit it to 30 mm.
  Blue Tuck Tape 21908 is the PE-rated choice. Do not use packing tape or duct tape.
- **Prep:** wipe the sheet edge and the lip with isopropyl alcohol. Tape above 16 °C and rub every
  strip down hard.
- **Order:**
  1. Tape the middle of the front side, then the back, then the left, then the right.
  2. Tape each side flat to about 30 mm short of the corner, with no stretch. Each corner is left with
     a loose ear of rim (about 100 mm of extra edge: the sheet's corner arc is longer than the
     deck's). Pinch the ear at its middle into one flap, lay it flat against the left or right side
     wall (the same way on all four corners), tape over it and rub its edge down. The trimmed cut
     keeps the flap small; it does not remove it.
- Let the race skirt sit taped for **24 h, ideally 72 h**, before impound. Tyvek tape gains about 25 %
  peel strength by 72 h.

### Centre of mass

Slide the battery packs until the `assembly` BAL line reads **(0, 0) ± 1 mm**. Then check on the bench
(test 0). Sliding a pack about 10 mm moves the centre of mass about 1 mm (AGENTS.md). The ±1 mm
target comes from the untied study, where an offset of (3.7, −1.7) mm doubled the contact; it was not
recomputed for the tied centre. The tied skirt's tilt margin is large (section 3.2), so expect it to
be less sensitive.

### At rest

With the blower off, the craft stands on the pad's four bosses. The lip is then about 29.7 mm above
the floor (25 mm pillar + film + the pad's 4.6 mm), and the 60 mm of free film lies slack round it.
In flight the lip rises to 50–59 mm, so the bosses ride 20–29 mm clear of the floor: the bosses'
clearance is the lip's height less 29.7 mm. Lift-off from rest was not modelled.

---

## 3. What the models say

Two models, both of the blower build at 2730 g with the blower's own fan curve:

- **The 3-D sheet model** (`stress/run_stress.py`): the real trimmed sheet and deck outline with its
  corners, the pad as a stiff plate that can bend, four ties, contact with the floor. Slow, and
  several runs did not converge.
- **The axisymmetric model** (`axisym2/axisym2.py`, swept by `tied_opt/run_tied_opt.py`): a round
  craft of the same area (lip at r 181.5 mm). It solves the film's true inflated cross-section from
  the screws out to the lip, including the curved flank the holes sit on, the strip that runs
  closest to the floor and the outer bulge. Fast enough for a sweep, but it has no corners.

### 3.1 The 3-D sheet model: hole size

**First batch: an earlier tie layout.** Four cord ties 25 mm long at (−34.87, ±34.87) and
(+47.63, ±34.87), 2730 g.

| Holes | Pack voltage | F_c (N) | Bag pressure (Pa) | Air flow (L/s) | Current (A) | Lip height (mm) | Plan, side × length (mm) | Solve |
|---|---|---|---|---|---|---|---|---|
| 6 × Ø25, r 95 | 9.9 V | 0.13 | 356 | 13.7 | 1.82 | 50.2 | 361 × 352 | converged |
| 6 × Ø25, r 95 | 11.0 V | 0.44 | 377 | 16.3 | 2.30 | 51.5 | 360 × 351 | not converged (finer mesh) |
| 6 × Ø25, r 95 | 11.0 V | 0.1–0.4 | 401 | 16.5 | – | 53.7 | 358 × 349 | not converged (best iterate) |
| 6 × Ø25, r 95 | 12.2 V | 0.48 | 389 | 17.9 | 2.82 | 52.6 | 359 × 349 | not converged |
| 6 × Ø28, r 95 | 9.9 V | 0.03 | 339 | 14.3 | 1.85 | 49.3 | 362 × 353 | converged |
| 6 × Ø32, r 100 | 11.0 V | 0.01 | 333 | 16.9 | 2.33 | 48.8 | 363 × 353 | not converged |
| 12 × Ø17, r 80 | 11.0 V | 0.78 | 386 | 16.8 | 2.33 | 51.6 | 360 × 350 | converged |

**Second batch: the pillars' real positions**, (±47.63, ±27.5), six holes on r 95, the pad at
12.9 g (`stress/results/blw_pil_*`, the `_rr` re-runs where both exist). "Balanced" means the bag
pressure the fan gives and the pressure the holes need agree within the residual shown (the
12.2 V row is the loosest, 2 %); only two runs also met the solver's full convergence test. In the
others the deck was still settling by more than 0.1 mm on the last pass.

| Holes | Pack voltage | Mass (g) | F_c (N) | Bag pressure (Pa) | Air flow (L/s) | Current (A) | Lip height (mm) | Pad above the floor (mm) | Pull per tie (N) | Plan, side × length (mm) | Does the sheet float? | Solve |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 × Ø25 | 9.9 V | 2600 | 0.54 | 338 | 14.2 | 1.84 | 49.7 | 18.5 | 1.2 | 362 × 352 | no: 0.12–0.14 N a corner | balanced, +3.4 Pa |
| 6 × Ø25 | 11.0 V | 2600 | 0.61 | 372 | 17.2 | 2.35 | 51.6 | 19.4 | 1.5 | 360 × 351 | no: 0.15–0.16 N a corner | balanced, −2.0 Pa |
| 6 × Ø25 | 11.0 V | 2600, centre of mass at (3.8, 1.2) in the .scad frame | 0.77 | 374 | 17.1 | 2.34 | 53.0 | 19.8 | 1.5–2.0 | 358 × 349 | no: 0.05–0.34 N a corner, uneven | balanced, +0.7 Pa |
| 6 × Ø25 | 11.0 V | 2730 | 1.30 | 375 | 17.1 | 2.34 | 50.7 | 18.5 | 1.5 | 361 × 351 | no: 0.28–0.32 N a corner | converged |
| 6 × Ø25 | 12.2 V | 2600 | 0.51 | 418 | 19.8 | 2.92 | 54.4 | 20.2 | 2.2 | 359 × 348 | no | balanced, +9.2 Pa |
| 6 × Ø28 | 11.0 V | 2600 | 0.10 | 360 | 17.5 | 2.36 | 52.8 | 20.6 | 1.5 | 359 × 349 | yes: 0.18 mm gap along the sides | balanced, +1.7 Pa |
| 6 × Ø28 | 11.0 V | 2730 | 0.11 | 393 | 16.6 | 2.32 | 54.5 | 20.3 | 2.2 | 358 × 347 | yes: 0.05 mm gap along the sides | balanced, −2.3 Pa |
| 6 × Ø32 | 9.9 V | 2600 | 0.02 | 310 | 15.3 | 1.89 | 48.0 | 18.3 | 0.8 | 364 × 354 | yes: 0.24 mm gap along the sides | converged |

Not balanced (the flow jumps as the corners seal or lift, so these are ranges, not results):
Ø28 at 9.9 V about 331 Pa and 0.46 N; Ø28 at 12.2 V about 418 Pa and 0.3 N; Ø32 at 11 V about
322 Pa and 0.3–0.5 N; Ø32 at 12.2 V 330–340 Pa and 0.1 N or less. Ø28 and Ø32 with the centre of
mass off centre did not resolve.

**Third batch: the craft's present mass**, 2466 g with the centre of mass at (0, 0.1), same
pillars and pad (`blw_pil_*_2466g`), plus two runs at 2366 g with the centre of mass 3.9 mm
behind centre (`*_2366g_shed`). One of the eight balanced:

| Holes | Pack voltage | Mass (g) | F_c (N) | Bag pressure (Pa) | Air flow (L/s) | Current (A) | Lip height (mm) | Pad above the floor (mm) | Pull per tie (N) | Plan, side × length (mm) | Does the sheet float? | Solve |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 × Ø25 | 9.9 V | 2466 | 0.79 | 327 | 14.8 | 1.87 | 50.0 | 18.6 | 1.2 | 361 × 352 | no: 0.18–0.22 N a corner | balanced, −5.4 Pa |

Not balanced (ranges, not results): Ø25 at 11 V about 352 Pa, 17–18 L/s and 0.4–1.3 N; Ø25 at
12.2 V about 391 Pa, 18.6 L/s and 0.45 N; Ø28 at 9.9 V about 343 Pa, 16 L/s and 0.1–0.4 N; Ø28 at
11 V about 352 Pa, 17–19 L/s and 0.1–0.2 N; Ø28 at 12.2 V stopped with the corners sealed
(0.13 N) and did not resolve. At 2366 g Ø28 gave about 339 Pa, 16.8 L/s and 0.28 N, nearly all
of it on the two rear corners (0.13 N each); Ø25 did not resolve.

- All the contact is at the skirt's corners: they touch first in every run. The pad carries
  nothing and flies 18–24 mm clear.
- Each tie pulls 0.8–2.2 N.
- **Ø25 leaves 0.5–0.6 N on the corners at every voltage at 2600 g, 1.3 N at 2730 g, and
  0.79 N at 9.9 V at the craft's present 2466 g.**
- **Ø28 floats at 11 V at both masses (0.10–0.11 N).** At 9.9 and 12.2 V it sits at the edge of
  lifting off (about 0.3–0.5 N, not balanced), no worse than Ø25 anywhere.
- Contact falls with mass between 2730 and 2600 g (Ø25 at 11 V: 1.30 N to 0.61 N), but the
  lighter craft does not float on Ø25: at 2466 g its one balanced run leaves 0.79 N and the runs
  that did not balance stayed at 0.4 N or more. Ø28 stayed at 0.1–0.4 N in every 2466 g run (none
  balanced).
- Bigger holes also lower the bag pressure and the lip: Ø32 at 9.9 V rides at 48 mm, 3 mm above
  the bench test's 45 mm floor.
- An off-centre mass loads the corners unevenly (0.05 to 0.34 N). Trim the packs (test 0).
- The gauge and the template are drawn for Ø28 since 2026-12-05 (Ø25 before), and the template
  shows Ø30 dashed as the only later size. A hole can be opened but not closed. Ø32 is not drawn:
  its edge comes within 9 mm of the pad's rim and the template needs 10.

### 3.2 The axisymmetric model: pad height × bag height

The question: are the 25 mm pillar (pad height) and the 60 mm of free film (bag height) the right
sizes? The sweep ran pillars of 5–35 mm against 50, 60 and 70 mm of free film at 9.9, 11 and 12.2 V,
63 cases, each solving the deformed film shape. All 63 float. The figures
`tied_opt/results/shapes_11V.png` and `shapes_12.2V.png` draw six of the solved shapes to scale.

At 11 V, six Ø25 holes on r 95, the pad as printed:

<!-- sweep-11V-begin -->
| Pillar / free film at 11 V | Lip above the floor (mm) | Film centre above the floor (mm) | Bag pressure (Pa) | Air flow (L/s) | Blower current (A) | Air gap under the skirt (mm) | Plan, side × length (mm) | Push stiffness (N/mm) |
|---|---|---|---|---|---|---|---|---|
| 5 mm / 50 mm | 46 | 40 | 414 | 15.9 | 2.29 | 0.58 | 346 × 336 | 1.10 |
| 5 mm / 60 mm | 49 | 44 | 398 | 16.4 | 2.31 | 0.60 | 354 × 344 | 0.95 |
| 10 mm / 50 mm | 48 | 37 | 423 | 15.7 | 2.27 | 0.57 | 346 × 336 | 1.12 |
| 10 mm / 60 mm | 51 | 40 | 405 | 16.2 | 2.30 | 0.59 | 354 × 344 | 0.97 |
| 15 mm / 50 mm | 49 | 33 | 433 | 15.4 | 2.26 | 0.57 | 346 × 336 | 1.15 |
| 15 mm / 60 mm | 53 | 37 | 414 | 15.9 | 2.29 | 0.58 | 354 × 344 | 0.99 |
| 15 mm / 70 mm | 56 | 40 | 398 | 16.4 | 2.31 | 0.60 | 361 × 351 | 0.89 |
| 20 mm / 50 mm | 51 | 30 | 444 | 15.1 | 2.24 | 0.56 | 346 × 336 | 1.18 |
| 20 mm / 60 mm | 55 | 34 | 423 | 15.7 | 2.27 | 0.58 | 354 × 344 | 1.02 |
| 20 mm / 70 mm | 58 | 37 | 406 | 16.2 | 2.30 | 0.59 | 361 × 351 | 0.91 |
| 25 mm / 50 mm | 53 | 27 | 457 | 14.7 | 2.22 | 0.55 | 345 × 335 | 1.22 |
| 25 mm / 60 mm **(as built)** | 57 | 31 | 434 | 15.4 | 2.26 | 0.57 | 353 × 343 | 1.06 |
| 25 mm / 70 mm | 60 | 34 | 416 | 15.9 | 2.28 | 0.59 | 361 × 351 | 0.94 |
| 30 mm / 50 mm | 55 | 24 | 472 | 14.2 | 2.20 | 0.53 | 344 × 334 | 1.27 |
| 30 mm / 60 mm | 59 | 28 | 446 | 15.0 | 2.24 | 0.56 | 352 × 342 | 1.09 |
| 30 mm / 70 mm | 62 | 31 | 426 | 15.6 | 2.27 | 0.58 | 360 × 350 | 0.98 |
| 35 mm / 50 mm | 57 | 21 | 490 | 13.6 | 2.18 | 0.52 | 344 × 334 | 1.32 |
| 35 mm / 60 mm | 61 | 25 | 461 | 14.5 | 2.22 | 0.55 | 352 × 342 | 1.14 |
| 35 mm / 70 mm | 64 | 28 | 438 | 15.2 | 2.25 | 0.57 | 359 × 349 | 1.02 |
<!-- sweep-11V-end -->

"Film centre above the floor" is the film under the pad; the pad's bosses are 4.6 mm lower.
"Push stiffness" is how hard the cushion pushes back when the craft is pressed down quickly.

**What the sweep shows:**

- **Every size floats, and the air side barely moves.** Across the whole grid at 11 V the flow stays
  within 13.6–16.4 L/s, the current within 2.18–2.31 A and the air gap under the skirt within
  0.52–0.60 mm. Pad height and bag height do not decide whether the skirt works.
- **Pad height trades ride height against pad clearance.** Each extra mm of pillar raises the lip by
  about 0.4 mm and lowers the pad by about 0.6 mm. A 35 mm pillar leaves the film centre 21–28 mm up
  (bosses 17–24 mm; 15 mm at 9.9 V with the short bag); a 5 mm pillar leaves 40–44 mm but lets the craft sit 8 mm lower and stands it
  only 10 mm off the floor at rest. 25 mm keeps the bosses about 26 mm clear, five times the 5 mm
  minimum, with the lip 57 mm up.
- **Bag height sets the plan size and the softness.** Each 10 mm of free film adds 7–8 mm to the plan
  size (346 × 336 at 50 mm, 354 × 344 at 60 mm, 361 × 351 at 70 mm: all inside the 380 mm target),
  raises the lip 3–4 mm and makes the cushion 10–15 % softer. A longer bag also needs slightly less
  pressure.
- **The craft is stable at every size.** The cushion's righting moment is 16–22 times the craft's own
  toppling moment at 11 V (tilt margin 470–640 mm; 395–740 mm over all three voltages; against a centre of mass about 31 mm above the lip,
  **estimated**, ±15 mm). Stability does not pick a winner.
- **The pad's stiffness hardly matters.** The printed pad is thin enough to follow the film. A pad
  that stays perfectly flat changes the ride height and the pad clearance by about 2 mm and the
  flow by 0.5 L/s (table below). So a thicker pad is not needed.

**So: keep the 25 mm pillar and the +75 mm cut.** Both sit in the flat middle of the range. No size in
the sweep is better by more than the models' own disagreement (section 3.3), and changing the pillar
would mean reprinting all four quarters. If the bench shows the bag rubbing a wall or the plan size
over 380 mm, trim the sheet 10 mm (deck edge + 65): the model says that costs nothing in lift.

As built (25 mm pillar, 60 mm free film), at each voltage:

<!-- sweep-built-begin -->
| As built (25 mm / 60 mm) | Lip above the floor (mm) | Film centre above the floor (mm) | Bag pressure (Pa) | Air flow (L/s) | Blower current (A) | Air gap under the skirt (mm) | Plan, side × length (mm) | Push stiffness (N/mm) |
|---|---|---|---|---|---|---|---|---|
| 9.9 V | 55 | 29 | 392 | 12.4 | 1.77 | 0.49 | 356 × 346 | 0.89 |
| 9.9 V, pad that stays flat | 53 | 27 | 379 | 12.9 | 1.79 | 0.50 | 357 × 347 | 0.85 |
| 9.9 V, Ø28 holes | 54 | 28 | 377 | 12.9 | 1.79 | 0.50 | 357 × 347 | 0.83 |
| 11 V | 57 | 31 | 434 | 15.4 | 2.26 | 0.57 | 353 × 343 | 1.06 |
| 11 V, pad that stays flat | 55 | 29 | 417 | 15.9 | 2.28 | 0.58 | 355 × 345 | 1.00 |
| 11 V, Ø28 holes | 56 | 30 | 413 | 16.0 | 2.29 | 0.59 | 354 × 344 | 0.98 |
| 12.2 V | 59 | 33 | 481 | 18.4 | 2.85 | 0.65 | 351 × 341 | 1.24 |
| 12.2 V, pad that stays flat | 57 | 31 | 459 | 19.0 | 2.88 | 0.66 | 353 × 343 | 1.17 |
| 12.2 V, Ø28 holes | 58 | 32 | 451 | 19.1 | 2.89 | 0.67 | 352 × 342 | 1.13 |
<!-- sweep-built-end -->

The full table, with the tie pull and the tilt margin, is `tied_opt/results/table.txt`. Rows marked
"retry" needed a finer flow search: the model's first search stopped just short of the answer
in those cases.

### 3.3 Where the two models disagree

| | 3-D sheet model | Axisymmetric model |
|---|---|---|
| Does it float? | corners on the floor: 0.5–1.3 N with Ø25 at the real pillar positions; 0.1 N with Ø28 at 11 V | floats clear, air gap 0.5–0.65 mm |
| Bag pressure at 11 V | 360–401 Pa | 434 Pa (Ø25), 413 Pa (Ø28) |
| Lip height at 11 V | 51–54 mm | 57 mm |
| Plan size | 358–363 × 349–353 mm | 351–356 × 341–346 mm |
| Pull on the centre | 0.8–2.2 N per tie (3–9 N in all) | 5.2–8.9 N in all |

The difference is the corners. The axisymmetric craft is round, so it has none; the real film is
fuller at the corners and that is where the 3-D model finds contact. Read the axisymmetric numbers
as the trend (what pad height and bag height do) and the 3-D numbers as the better guess at the
real craft. Flow, current and the pull on the centre agree between the two.

---

## 4. Bench tests before a race

Run each test at the race mass (record it), with the centre of mass trimmed, the thrust fan **off**
(except in test 4's run check), on a smooth hard board or floor. Measure the voltage at the blower
leads while it runs. The "expected" values are the simulated tied skirt with Ø25 holes at 2730 g; with the Ø28 holes
now cut, expect about 20 Pa less in the bag (413 against 434 Pa at 11 V in the axisymmetric model).

Methods in more detail are in `build/build_options.md` §5 (written for the earlier study; the
methods still apply, its expected values do not).

| # | Test | How | Expected | Pass | Fail |
|---|---|---|---|---|---|
| 0 | Centre of mass | Balance the craft on a round pencil, first along x, then along y | The balance line within 2 mm of the centre mark | ≤ 2 mm off | > 3 mm: move the packs |
| 1 | Bag pressure (water manometer) | 1/4 in vinyl U-tube with water against a ruler. Push one end 30 mm into the bag under the lip tape at mid-side and seal round it with tape. 1 mm of water = 9.81 Pa | 338–392 Pa (34–40 mm) at 9.9 V, 372–434 Pa (38–44 mm) at 11 V, 389–481 Pa (40–49 mm) at 12.2 V | 320–500 Pa (33–51 mm) at every voltage | Above 600 Pa (61 mm): the holes are blocked or too small, or the centre has come loose (the untied pillow reads about 700 Pa). Below 300 Pa (31 mm): a leak at the lip tape, or a lighter craft than recorded |
| 2 | Footprint | Dust talc or flour thinly on a dark board (bench only: rule 4f bans substances at competition). Hover 10 s at 11 V, then lift straight up | Nothing under the pad or the centre. At most a thin mark at each of the four corners | No mark inside r 120 mm; corner marks alike on all four | Four boss prints or a pad print (the pad is on the floor: check the lip height, test 3). Marks on one side only (the centre of mass is off) |
| 3 | Ride height and push-down (rule 3c) | Ruler from the floor to the lip's bottom edge at the middle of each side while floating. Then add a 102 g mass (1 N) at the centre, read again, and remove it | Lip 50–59 mm above the floor, the same within 2 mm on all four sides; deck top 61–70 mm. Sinks about 1 mm for 1 N (model: 0.9–1.2 N/mm for a quick push) | Lip ≥ 45 mm (bosses ≥ 15 mm clear). Sinks < 2 mm and returns within 0.2 mm in under 1 s | Lip < 35 mm (bosses within 5 mm of the floor), sides differing by > 4 mm, does not come back up, or sinks > 3 mm |
| 4 | Slope drift (friction) | Band method, `build_options` §5.8: on a ≥ 1.2 m board, shim one end until the craft drifts 50 mm in 30 s, then the other end, and repeat with the craft turned 180°. Drag = weight × half the band. At 2730 g, 1 mm per m of slope = 0.027 N | At 11 V with Ø25 holes: 4.5–9.6 mm/m (0.12–0.26 N; the 3-D model's 0.6–1.3 N of contact at 2600–2730 g and an assumed μ of 0.2), so the model expects Ø25 to miss the pass mark. With Ø28: about 1 mm/m (0.02 N) | ≤ 3.0 mm/m (≤ 0.08 N) at 11 V: race-ready. 3.0–4.5 mm/m (0.08–0.12 N): it finishes, but expect time scatter | > 4.5 mm/m (> 0.12 N) at 11 V, or > 11.5 mm/m (> 0.31 N) at any voltage: open the holes to Ø28 and test again |
| 5 | Blower current | Multimeter on its 10 A range in series with the blower lead, on a fresh pack. Hover 3 min | 2.8–2.9 A at 12.2 V, 2.3 A at 11 V, 1.8 A at 9.9 V (law, **unverified**) | ≤ 3.0 A and steady (swings < 0.3 A). Pack warm but comfortable to hold after 3 min (**unverified** limit; the NiMH packs are rated 2 A, so this is over their rating by the model) | > 3.3 A (the blower is running nearly free: a big leak), or swinging by > 0.5 A (hopping), or a pack too hot to hold |
| 6 | Plan size while floating (rule 3a) | At 12.2 V, lower a 400 × 400 mm card frame over the floating craft, or measure across with two squares, both ways. Check the 400 mm height too | 351–363 mm side to side, 341–353 mm front to back. Total height about 305 mm | ≤ 380 mm both ways (20 mm margin) and nothing touches the frame | ≥ 400 mm either way: fails rule 3a. 380–400 mm: trim the sheet 10 mm (section 3.2) |

Also run the T3 tear test from `materials.md` on a scrap with a Ø28 hole, pull on the pad by hand
before each session (the four screws must not have torn the film), and listen for buzz or hopping.

---

## 5. What is still unproven

- **Nothing is built or bench-tested.** The pillars, the pad, the gauge and the skirt exist as
  drawings, STLs and simulations.
- **The pillars' real positions have nine balanced 3-D rows** (section 3.1), two of them fully
  converged, and only one at the craft's present 2466 g. Ø28 at 9.9 and 12.2 V, Ø32 at 11 and
  12.2 V, the off-centre-mass runs of Ø28 and Ø32 and seven of the eight runs of the third batch
  did not balance. The axisymmetric sweep uses the pillars' 55 mm radius.
- **Several 3-D runs did not converge** (marked in section 3.1), including both 11 V runs of the
  first batch. Their numbers are best iterates.
- **The models treat the centre as tied by tension, not held by rigid pillars.** A pillar can also
  push. In flight the pull is always downward on the pillar (the film pulls the pad towards the
  floor), so this should not matter there, but at rest, at launch and on a bump the pillars carry
  the craft's weight through the pad, and none of that was modelled.
- **Lift-off from rest** (standing on the bosses with the film slack) was not modelled.
- **The two models disagree** on whether the corners touch (section 3.3). The slope test (test 4)
  settles it.
- **μ of the sheet on the floor** is not measured.
- **Blower current.** The law I = 3.30 × (V/12)² × (0.55 + 0.45 Q/Qmax) A is **unverified**, and by it
  the blower draws more than the packs' 2 A rating at 11 V and above.
- **Hole size.** The model favours Ø28: it floats at 11 V where Ø25 does not, and it is no worse
  at 9.9 or 12.2 V, where its runs did not balance. The runs at the craft's present 2466 g did
  not change that: Ø25 still drags (0.79 N at 9.9 V) and Ø28 stayed at 0.1–0.4 N, though none of
  its runs there balanced. So `SK_HOLE_D`, the gauge and the template are Ø28 since 2026-12-05; the slope test (test 4) has
  the last word. If it still drags, the only step left is Ø30, which was not run.
- **Centre of mass.** The ±1 mm target and the 31 mm height used for the tilt margin are not
  recomputed or measured for this build.
- **Sheet thickness.** The models used 76 µm. Measure the film.
- **Hop / chatter.** The models are quasi-static. A craft that rocks or buzzes is possible and not
  modelled.
- **Tear.** The film round the four screws and the webs between holes were not modelled for tearing.
  The tape on the pad's rim and the pad's bosses spread the load; test by pulling (section 4).
- **Not drawn:** the pad is not in `assembly`, and `bdeck_fit_test` has no pillar.

---

## 6. Superseded: the untied pillow and the cord donut

Kept so that the reasoning is not lost. None of this is the race skirt.

- **P50 untied pillow** (19 × Ø32 on a 50 mm hexagonal grid, no pad, no ties; config
  `template_p50_blower.json`). The best of the untied designs. In the 3-D model it pressed 0.65 /
  0.58 / 1.65 N on the floor at 12.2 / 11 / 9.9 V with the bag at 666–712 Pa, close to the blower's
  shut-off at 9.9 V, so it had no pressure margin on a tired pack.
- **Why no untied pillow floats.** With the centre free, the film has to carry the weight at bag
  pressure over a disc of radius sqrt(W / (π p_b)), about 100 mm at 11 V. The weight over that disc
  is 853 Pa, which is the blower's shut-off pressure at 11 V (857 Pa). The film settles on the floor.
- **R12** (12 × Ø32 on r 110, untied): 0.59 / 0.95 / 1.58 N. Worse than P50 at 11 V.
- **Cord donut "S4"** (6 × Ø16.6 on r 80, four cords, the taped `wear_pad`): 0.95 / 1.67 / 2.79 N at
  9.9 / 11 / 12.2 V. Its holes were too small. The same tie idea with six bigger holes on r 95 (Ø25, then Ø28) is what
  became the race skirt, and the cords became printed pillars.
- **D250 pocket pad** (a rigid 250 mm air-caster disc): floated in the axisymmetric model only; needs
  a disc flat to 0.05 mm. A research build.
- **The two-hole skirt** (2 × Ø24, page 1 of `skirt_hole_template.pdf`): 18–26 N on the floor.

Sources: `stress/results/table.txt` (3-D runs), `tied_opt/results/` (the pad-height × bag-height
sweep), `axisym2/`, and for the superseded designs `shootout_com0/`, `pillow_3d`, `pillow_opt`,
`refute`, `donut_3d`. Those study folders are history and still describe the untied pillow.
