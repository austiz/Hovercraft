# Hover Racer — engineering check: the race build (blower)

How the printed parts and the bought parts go together, every fastener,
and the physics of lift, thrust and timing, worked through with numbers.
Companion to `hovercraft_parts.scad` (all dimensions below are that
file's parameters) and the 2027 Hovercraft B rules.

**This is the race build**, the latest design (2026-12-05): the Delta
BFB1212GH blower lifts it, standing in `blower_cradle_low` on the
`bdeck_*` quarters (§8.7); a Wathai thrust fan pushes it, in
`tfan_cradle_low` (92 × 38) or `tfan120_cradle_low` (120 × 38), **size not
decided** (§8.8); one 12 V NiMH pack each (§8.5); the tied-centre skirt
(six holes round the screwed-on `skirt_pad`: `skirt_cfd/SKIRT_SPEC.md`,
§5.2, §8.7, §9.3).  `FAN_TYPE = "blower"` and
`CRADLE_LOW = true` are the file's defaults, so `assembly` and every `G_*`
and `BAL` figure are this build.

The other two builds have their own documents:

- `rs550/ENGINEERING_CHECK.md`: the **RS-550 + propeller backup** (§1.1, §2, §5.3,
  §8.1–8.4, §8.6, the prop deck's §9, §9.1a, §9.2–9.4).
- `archive/NOZZLE.md`: the **nozzle and its speed cards**, retired 2026-12-05
  (§1.2's nozzle rows, §3, §3.1, §5.4, §9.1's pockets).

Section numbers are kept as they were before the split, so older
citations still land; a moved section leaves a one-line pointer here.
Everything was checked against the rules PDF and the component specs on
2026-10-02 and brought up to the race build on 2026-12-05.  Numbers
marked **measure** depend on the exact parts and must be confirmed with
calipers or on the bench.

---

## 1. How it goes together

Deck top is z = 0.  +Y is the front.

### 1.1 The fan stack

Moved: the RS-550 + propeller stack is the backup, `rs550/ENGINEERING_CHECK.md` §1.1.  The
race build's lift fan stands in its cradle on the deck (§8.7).

### 1.2 Everything else

| Part | Mounts by | Load on the joint |
|---|---|---|
| `blower_cradle_low`, `tfan_cradle_low` / `tfan120_cradle_low` | each base sits flat on the smooth skin and takes 4 × M4 × 10 into Ø10 deck columns (7 mm of thread for the blower's, 6.6 mm for the thrust fan's) | the fans slide into the cradles with no screws through them (§8.7, §8.8); the blower sits on foam strips that seal its outlet |
| swiss-cheese card | stands on the thrust cradle's base in its corner guides, flat against `tfan_guard`'s front plate (§8.8) | the fan's suction holds it to the guard; nothing else |
| `blower_guard`, `tfan_guard` | each drops into its cradle's scallop and hangs from a strap over its fan's top (§8.7, §8.8) | its own weight, as the fans; no screws |
| nickel trays, coin bin | hot glue or foam tape; walls 14 mm hold the rolls (rule 4g: no tape or glue on the nickels themselves) | 400 g per tray; the air cushion carries it from below |
| stick stand | glue the 46 × 36 base (32 wide neck at the edge); the arm hangs 20 mm past the deck edge | 10 g dowel. Cantilever moment ≈ 0 |
| dowel | 6.85 mm bore (prints ~6.6), 36 mm deep + M3 × 8 set screw from the back | any 1/4" dowel (6.0–6.35) drops in; the set screw pins it. A snug bore was a mistake: printed holes shrink and a true 6.35 dowel would not have fitted |
| switches | each 20 mm round rocker on its side, taped flat to the deck where its wires route best; wire runs taped down | no printed bracket (dropped 2026-11-07) |
| battery packs (two 12 V 2000 mAh NiMH bricks) | taped flat at `PACK_POS`, two duct or gaffer straps over each, clear of the label: rear right (lift fan), front left (thrust fan), labels up | straps peel off for impound; one pack per motor, never in series (§8.5) |

**Fasteners to buy: 8 × M4×10 (the two cradles' bases), ~35 cm of 3 mm
closed-cell foam tape (under the blower), 1 × M3×8 (the dowel's set
screw; no spade crimps: the rocker switches come with leads).**  The
printed deck's quarters need none: they lock with dovetails and glue.
Nothing goes through either fan.  The backup's motor and cage screws are
in `rs550/ENGINEERING_CHECK.md` §1.1.

---

## 2. Fan stack numbers

Moved: the propeller stack's numbers are in `rs550/ENGINEERING_CHECK.md` §2.

## 3. Speed card (nozzle v2)

Moved with the nozzle: `archive/NOZZLE.md` §3 and §3.1.  The race build's
throttle is the thrust fan's swiss-cheese card (§8.8).

---

## 4. Guards and the rules

| Rule | Design | Margin |
|---|---|---|
| 3f-i: 3/8" (9.525 mm) dowel must not touch a moving blade | the deck's blower port: 1.2 mm plates 7 mm apart (6.2 at the chamfered edge), so the outlet side passes.  The low cradles leave the blower's inlet (Ø80 scallop) and both thrust-fan faces (Ø88 scallops, Ø116 on the 120) open, and a stock wire grille does not fit (§8.7), so since 2026-12-05 each fan has a printed saddle guard: `blower_guard` (6.5 mm slots over the inlet) and `tfan_guard` / `tfan120_guard` (6.5 mm slots at the outlet, a honeycomb 6.5 mm across the flats at the inlet).  They are held by their own weight, like the fans | passes **in the model** (every opening `GRID_OPEN` 6.5, asserted ≤ 7); **not printed yet: try the 3/8" dowel on every face before the first power-up**, and check the guards cannot be lifted by the airflow or a bump |
| underneath | the port's plates; the skirt's six holes lead to the bag, not to a fan | – |
| 3a: 40 cm box, levitated | deck 330 × 320; the tied skirt's sheet (deck edge + 75) leaves 60.4 mm free below the ridge, and the simulations put the floating craft at **~358–363 × 349–353** (`skirt_cfd/SKIRT_SPEC.md` §4; nothing bench-tested); `SKIRT_OVER` = 30 is the safe-side bound the file checks, with the lip ridge's 1.6 mm a side → **393 × 383** | ~37 mm expected (simulated), 7 / 17 mm at the bound.  **Measure** the floating craft (§6 step 4) |
| 3a: height | dowel top 240 mm above the deck, deck top ~61–65 mm above the floor while floating (simulated: the lip 49–54 mm up, plus the deck's 10.8) → **~305 mm**; the blower's top is 125 mm above the deck | ~95 mm |
| 3e: dowel within 3 cm of the front edge | the *skirt* is the front edge.  Dowel axis 12 mm past the deck edge.  At the file's bound (`SKIRT_OVER` 30) the skirt front is 31.6 mm out → **19.6 mm** behind it; with the tied skirt's simulated front, 14.5–16.5 mm out, the dowel is **~3–4 mm** behind it | met either way |
| 3e: dowel top ≥ 20 cm above track; beams at 17 ± 2 | dowel top ~30 cm above the track (simulated ride height).  The blower stands from ~6 to ~19 cm above the track, across the beam band, but the dowel crosses first | ok; **check** with the timing gates if they are set up |
| 3f-ii: ≤ 12.0 V by label | 10 × 1.2 V NiMH = 12.0 | zero. Never mix in a 1.5 V cell |
| 6a: 45 cm track | craft ~358–363 wide expected (simulated; 393 at the bound), deck 330 | ~4.5 cm a side expected, ~2.9 at the bound; the deck cannot reach the rails |
| 4g: nickels unrestrained | 14 mm tray walls, no tape | 4 rolls + 2 × 20 loose = **MS 20, the maximum** |

---

## 5. Physics

### 5.1 Mass budget

The race build.  Printed masses are the slicer's (SUNLU PLA+,
PRINT_SETTINGS.md), the bought parts are the makers' figures since
2026-12-05 (they were estimates before, ~130 g too high in all), and the
skirt, wire, tape and dowel are still estimates: weigh the parts and
correct the `G_*` knobs.

| Item | g | Basis |
|---|---|---|
| Printed deck: four bdeck quarters + dovetail keys | 224 | `G_DECK`: sliced in PLA+ with the keys, the four skirt pillars and the layer under the engraved marks (top face down, §9); the backup prop deck is 210, plus its 55 g `fan_duct`; a 5 mm foam-board deck is 80 |
| Skirt (3 mil sheet, taped on) | 21 | `G_SKIRT`, estimate: 70 g/m² film, ~16 g for the cut sheet, + ~5 g of lip tape; its pad is the next row (the backup's taped pad is 9 g) |
| Tied skirt centre: `skirt_pad` + its screws | 19 | `G_SKPAD`: pad 13 sliced, 4 × M4 × 10 ~6 (2026-12-05; the pillars are in the deck's figure) |
| Lift fan: blower + cradle + guard + base screws + foam | 366 | blower 295.0 (Delta's sheet, §8.7), `blower_cradle_low` 44 and `blower_guard` 20 sliced (the archived tall cradle, guard built in, was 98), 4 × M4 × 10 ~6, foam strips ~1.  No screws through the blower |
| Thrust fan, cradle, guard, card, base screws | 229 | 92 fan 140 (Wathai's listings: 136 g US, 140 g UK; it was guessed at 190), `tfan_cradle_low` 41 and `tfan_guard` 20 sliced (the archived tall cradle 72), a swiss-cheese card ~22 (18–23 sliced: card 10 to card 1), 4 × M4 × 10 ~6 (§8.8).  The 120 fan instead: 390 + 54 + 33, so +276 |
| Two 12 V 2000 mAh NiMH packs | 510 | Tenergy 11606, "approx. 255 g" each on Tenergy's page (§8.5) |
| Two switches, wire, connectors | 40 | `G_SWITCH` 20 a side: switch with its leads ~12 (4.2 oz per 10), Nilight connector pair 4.5 (45.3 g per 10), ~3.5 of wire and tape |
| Other printed parts on the craft | 83 | sliced: two trays 47 + bars 5, bin + lid 19, stand 12 (no switch brackets) |
| Tape on the packs | 5 | four straps of duct or gaffer tape |
| Dowel | 10 | estimate |
| **Craft, empty** | **~1 507** | |
| Nickels, all of them | 1 004 | rule 5d: 200 × 5.000 g, + ~1 g for each of the four roll wrappers |
| **Craft, loaded** | **~2 511 g = 24.6 N** | `assembly`'s BAL line adds the `G_*` knobs to ~2 506 (no pack tape) |

The thrust fan's base screws, the filled-in nozzle slot and the cradle's
solid base added 13 g on 2026-11-07; taking the screws out of both fans
(they slide in, §8.7, §8.8) and the thrust cradle's bosses and 3 mm of
inlet plate with them took 39 g off again the same day, and printing the
blower deck top face down (§9) dropped its bridge scaffolding, 20 g
more.  On 2026-12-05 the low-profile cradles took another 85 g off, the
PLA+ re-slice put the deck at 216 g, and the untied P50 skirt dropped the
9 g wear pad; the tied skirt centre that replaced it the same day put
25 g back (four pillars on the
quarters, 6 g, and `skirt_pad` with its screws, 19 g).  The same day the
makers' weights replaced the estimates: the thrust fan 50 g lighter, the
packs 54 g, the skirt 14 g, the switches 10 g.  The finger guards put
40 g back (also 2026-12-05) and a swiss-cheese card is ~3 g more than a
shutter card.  The 2.73 kg used
below is now ~9 % heavy with the 92 mm
thrust fan: every lift margin it feeds is better than stated (the cushion
needs ~8 % less pressure), so the figures that use it stand as the safe
side.  The one place it runs the other way is the thrust fan's time
table (§8.8, t ∝ √m): the craft is ~4 % quicker than the table says, which
the calibration runs absorb.  With the 120 mm fan the craft is ~2.79 kg,
2 % over the figure used.

The first build (foam deck, nozzle, 10 loose AA cells in spring holders)
was 1 050 / 2 050 g.  The printed deck added ~135 g, the blower and its
low cradle ~45 g over the RS-550 stack, the thrust fan ~135 g net of the
nozzle and the two welded packs ~175 g net of the holders they replace:
about a fifth more weight, so a fifth more pressure (§5.2).  The
backup prop build comes to ~2.45 kg (heavier deck, lighter fan:
`rs550/ENGINEERING_CHECK.md` §5.1).

The printed parts are nearly a third of the empty craft (~426 of
~1 464 g); the bdeck quarters (224 g) and the two cradles (44 + 41 g) are
the heavy ones, all at 3 walls and 15 % infill already.


### 5.2 What pressure the bag needs

The cushion carries the weight, p = W / A, and the question is which A.
For the 2.73 kg loaded craft (§5.1):

- Over the deck only (0.33 × 0.32 m, 1056 cm²): **254 Pa**
- Over the deck plus the skirt's flat bottom round it, ~8 mm a side once
  the 5 mm crown is taken out (~1124 cm²): **~240 Pa**
- Over the whole puffed footprint (0.39 × 0.38 m): 181 Pa.  Optimistic:
  the bag's curved sides carry almost nothing.  `tools/motor_model.js`
  still prints 174–243 as its bounds (at its 2.63 kg); read its margins
  against the 243 column and take ~4 % off.

Call the threshold **~240–255 Pa** for a cushion spread over the deck.
At the ~2.51 kg the makers' weights give (§5.1) the three figures are
234 / ~219 / 166 Pa, so **~220–235 Pa**.
With the tied skirt centre (`skirt_cfd/SKIRT_SPEC.md`, §8.7) the sheet's
centre is screwed up to four pillars, 25 mm below the ribs, so the bag is
a ring round the Ø140 `skirt_pad`, and its six Ø28 holes on r 95 feed the
space inside the ring.  The simulated operating points, at the fan's
voltage (3-D sheet model with the earlier Ø25 holes, 2 730 g; nothing
bench-tested, and only the 9.9 V run converged; Ø28 at 11 V: 360–393 Pa):

| | 12.2 V (fresh) | 11 V | 9.9 V (tired) |
|---|---|---|---|
| Bag pressure | ~390 Pa | ~380–400 Pa | 356 Pa |
| Flow through the holes | 17.9 L/s | ~16.3–16.5 L/s | 13.7 L/s |
| Skirt pressing on the floor | ~0.5 N | 0.1–0.4 N | 0.13 N |

The two-hole skirt pressed 18–26 N on the floor.  The untied P50 pillow
(19 × Ø32, no pad) that replaced it for a day ran its bag at ~670–710 Pa
and pressed 0.6–1.7 N; it is superseded (§8.7).  The fan's
surplus does not become more lift, it becomes **ride height**: the leak
under the skirt grows until the pressure the fan holds at that flow is
back at the weight.  (With the two-hole skirt the bag sat ~170–320 Pa
above a ~240–255 Pa cushion, ~400–550 Pa tired to fresh: §8.7's history.)

### 5.3 What the fan can deliver

Moved: this was the propeller's operating point, `rs550/ENGINEERING_CHECK.md` §5.3.
The blower's is in §8.7.

### 5.4 Thrust, timing and the "magic number"

Moved with the nozzle: `archive/NOZZLE.md` §5.4.  The thrust fan has no magic
number (§8.8).


### 5.5 The start-line rule (4i) and why the dowel hangs over the edge

What the rules sheet says: the craft may start anywhere behind the start
line (4l); timing starts when the dowel crosses the start line (4m), and
it must cross within 3 s of launch or it is not a run (4i); a run is
incomplete if the craft stops moving for 3 s or does not finish within
2 × TT (4h); the start line is at least 45 cm from the track's end (6d).
So **the timed distance is fixed and the run-in is not**: speed gained
before the dowel crosses the line is free, and the 3 s window caps it.
From rest at acceleration a the dowel may start up to 4.5·a behind the
line: ~5 cm at TT 18 (a = 0.0114 m/s²), ~12 cm at TT 12, ~45 cm at TT 6.
Starting with the dowel on the line spends none of that; too far back and
the attempt does not count as a run (4i): reset and relaunch inside the
8 minutes, which costs clock, not one of the two scored runs.


What the craft does: measure with a ruler from the start line to the
dowel, **2.5 cm by default**.  The dowel then reaches the line in
**~2.1 s** at TT 18, inside the window, and the timed run is ~0.89× the
standing-start model because the craft is already moving.  4l wants the
craft fully behind the line: at the file's 30 mm bound the dowel is
19.6 mm behind the skirt front (§4) and the skirt starts ~5 mm back; with
the tied skirt (simulated) the dowel is ~3–4 mm behind the skirt front,
so the skirt starts ~2 cm behind the line.  Either way the 2.5 cm ruler
distance is the reference.  The ratio is the same at every TT, so it is
baked into the calibration chart as long as the start is repeated.  The
placement is worth about **1 pt per cm of spread** between calibration
and race, so **start every calibration run and every race run the same
way**.  Move further back only if the chart was made that way.  The
finish must come within 2 × TT (36 s at TT 18): a complete run is fine.

Balance: the craft only floats level if its centre of mass is near the
centre of the cushion.  The target is the centre of mass at **(0, 0) ±
1 mm**.  That figure was worked out for the untied P50 pillow (at the
present offset it tilted 0.26–0.29° and its contact with the floor
doubled); the tied skirt was not simulated with an off-centre load, so
the target stays (`skirt_cfd/SKIRT_SPEC.md`).  In the 3-D sheet model the
tied skirt touches the floor in four small patches near the corners, on
the left and right edges (model only; `skirt_cfd/stress`).  A sideways
offset loads one side's pair more than the other's (3.8 mm right put
0.23 / 0.34 N on the right pair against 0.05 / 0.11 N on the left) and
that steers the craft: left-right is the direction that matters most.

The layout of 2026-12-05 (the same on both decks) is built so the balance
does not depend on the weights being right:

- **Left-right by symmetry.**  Every mass is on the centreline (both
  fans, the coin bin, the stand) or is one of a mirrored pair: the trays
  at ±118, the switches, and the two packs at x = ±105.  Whatever the
  parts really weigh, the centre of mass stays on the centreline as long
  as the two packs weigh the same and each tray holds two rolls.
- **Front-back by the nickels.**  The lift fan is on centre and the packs
  sit on a diagonal, one at y −107.5 and one at +109.5, so they nearly
  cancel.  That leaves the thrust fan (229 g at the back) against the
  coin bin, which moved from 62 mm right of centre to the centreline at
  the front (`BIN_POS` (0, 98), between the stand and the lift fan) and
  now holds 2 × 20 loose nickels: 219 g that is known to the gram.  What
  is left over is taken up by the trays: the pair sits `TRAY_Y` 3 mm
  forward of the deck's centre (856 g, so 1 mm of tray is 0.34 mm of
  centre of mass).
- **Nothing taped sits on the skirt tape's lap**: the packs clear it by
  1.1–1.2 mm, the trays by 1.4, the bin by 20 (the `TAPE` line), so the
  skirt comes off without moving a trim weight.

`assembly` prints the result as the BAL line from the `G_*` mass knobs:
**(0, 0.1) mm at ~2 506 g** for the race build and (0, 0) at ~2 461 g for
the backup, and it now asserts both within `BAL_TARGET` (1 mm); every
other configuration is held to `BAL_MAX` (15 mm).  The tall archived
cradles read (0, −0.3) and the nozzle (0, 7.2).

**`TFAN = 120` has its own layout** (2026-12-05).  The big fan with its
cradle and guard is 505 g at the back, 276 g more than the 92, and its
156 mm base takes the room the rear pack stood in.  So the rear pack is
turned a quarter (`PACK_TURN`: 53.5 across, 73.5 fore-aft) and sits at
(107, −100), 1.5 mm clear of the tape's lap; the thrust switch moves
forward to y −62; and the trays go forward to `TRAY_Y` 34.5 to carry the
fan's extra moment (0.7 mm clear of the lap at their front corners).
BAL: **(0.2, 0) mm at ~2 782 g** on the blower deck, (0.2, −0.2) at
~2 737 g on the backup, both asserted to 1 mm (`tools/verify.ps1` runs
them).  The 0.2 mm to the right is the turned pack standing 2 mm further
out than the front one.  The tray and pack outlines on the deck move
with it, so the quarters are exported for one fan or the other; the wire
runs are not drawn for the 120.

Trim it on the bench: balance the loaded craft on a pencil (SKIRT_SPEC
§4), first along the centreline, then across it.

- Front-back: **slide the front pack along y** before re-taping it,
  ~1 mm of centre of mass per 10 mm of pack.  It has ~1 mm of room
  forward before the tape lap and ~20 mm back; if it wants to go further
  forward than that, move the rear pack forward instead.
- Left-right should need nothing.  If it does, the packs differ: swap
  them, or slide the front pack along x by the same 10 : 1 rule.
- Each nickel in the bin is worth ~0.2 mm forward.  **Shed nickels 20 at
  a time, 10 from each bin slot** (§6 step 3): that moves the centre of
  mass ~4 mm back, more than the packs can take back, so a shed load
  runs off target; emptying one slot only would add ~0.5 mm sideways as
  well.

The workshop's drift test (step 7) is the check on the track.

A third pack belongs in the impound box, charged, as the spare: on the
craft it is +255 g (+10 % cushion pressure) for no lift, which takes the
tired-pack margin of the two-hole skirt (§8.7) from about +39 % to about
+26 % (355 Pa against 255 × 1.10; the tied skirt was not simulated at
that weight), and there is no place for it that keeps the balance: either
free corner pulls the centre of mass ~10 mm sideways and ~10 mm fore or
aft, and the centreline is taken (stand, bin, both fans).  It earns a
place on the craft only if the lift pack runs hot (§8.5): then wire it in
parallel with the lift pack (still 12.0 V between any two points, 3f-ii;
charge the two together) and rework `PACK_POS` in `assembly` before
taping anything down.

At rest the craft stands on the four bosses of `skirt_pad`, 55 × 95 mm
apart under a 330 × 388 mm deck, so it rocks if a corner is pressed:
carry it and set it down level, and balance it on the pencil, not on its
feet.

### 5.6 Structural sanity

| Load path | Load | Capacity | Verdict |
|---|---|---|---|
| Cradle base screws, tension | each fan's weight sits on its base; the bag pushes on the blower's outlet (~0.8–1.0 N with the tied skirt, simulated; §8.7) | 4 × M4 × 10 per cradle, 6.6–7 mm into Ø10 columns, ~100 N pull-out each in PLA | fine |
| Printed deck skin, 0.84 mm (3 solid layers) over the rib cells | the tied skirt's ~400 Pa bag (simulated) on a 1 310 mm² cell ≈ 0.5 N; 1.4 N at shut-off (1 054 Pa) | ribs on every edge of every cell | fine; the cells are small enough that the skin barely bows (§9) |
| Printed deck seams | picking the craft up by one quarter | 11 dovetail keys + CA in every seam, plus the parts glued across the joints | fine; lift it by two opposite edges anyway |
| Stand arm (3 mm PLA cantilever, 20 mm) | 10 g dowel | – | fine; glue the base well because it also takes the wood-block push at launch (4l) |

The motor and cage rows are the backup's: `rs550/ENGINEERING_CHECK.md` §5.6.

---

## 6. What to measure and tune, in order

1. **Print `bdeck_fit_test`** and screw the real `blower_cradle_low` on:
   the dovetails (`DT_CLR`), the M4 pilots, the blower sliding in
   (§9.3 step 1).
2. **Bench the fans** on the deck, skirt off: blue (PWM) open, both run
   at full speed (§8.7, §8.8); feel round the blower cradle's foot for a
   draught (the foam seal, §8.7).  Balance the loaded craft on a pencil
   and trim the centre of mass to ± 1 mm with the packs (§5.5).
3. **Float test** with full nickels, by `skirt_cfd/SKIRT_SPEC.md` §4
   (manometer, footprint, ride height, drift, current).  If it will not
   lift the full load with fresh cells, take nickels out of the bin 20
   at a time, 10 from each slot (2 points a step, and the centre of mass
   moves ~4 mm back each time: §5.5).  If the skirt drags on a tired pack, open the six
   holes from Ø28 to Ø30, no further (SKIRT_SPEC).
4. **Measure the floating craft** in a 400 mm square taped on the floor,
   with the full nickel load aboard, once on fresh packs and once on tired
   ones (the bag is fullest with the most pressure, the craft sits lowest
   with the least: take the larger), and set `SKIRT_OVER` to the real
   overhang; re-open `assembly` and read the console.  The tied skirt's
   sheet leaves 60.4 mm free below the ridge, and the simulations put the
   floating craft at about **358–363 × 349–353 mm** with the deck top
   ~61–65 mm above the floor (SKIRT_SPEC §4), `SKIRT_OVER` ~13–15; the
   file's 30 mm is the safe side.  While it floats, also measure the dowel
   axis to the skirt's front face: rule 3e allows 30 mm behind it; with
   the tied skirt the dowel should be ~3–4 mm behind it (simulated),
   which `assembly` prints as its RULE 3e figure.
5. **Calibrate the swiss-cheese cards** (§8.8): time every card and plot it.
   There is no magic number for a fan; the nozzle's calibration is in
   `archive/NOZZLE.md`.

## 7. Where this deviates from the workshop page, and why

| Workshop | This design | Reason |
|---|---|---|
| 36 × 34 cm deck | 33 × 32, printed quarters | rule 3a measured while floating, skirt counts |
| 46 × 44 skirt | the 48 × 47 sheet trimmed to the deck edge + 75 mm | the tied skirt's sheet: ~358–363 × 349–353 floating (simulated) |
| propeller lift fan | Delta blower standing in a cradle | several times the pressure; the propeller is the backup (`rs550/ENGINEERING_CHECK.md`) |
| six 1-inch skirt holes round a wear pad | six Ø28 holes on r 95 round the Ø140 `skirt_pad`, which four M4 × 10 screw to pillars under the deck (the tied centre) | the same layout with the centre held up, simulated for the blower's curve (`skirt_cfd/SKIRT_SPEC.md`): ~0.1–0.5 N on the floor instead of the two-hole skirt's ~20.  Not bench-tested |
| stick "right at the front edge" (of the deck) | 12 mm past the deck edge | the skirt is the front edge |
| ~150 g of PLA | ~424 g on the craft, ~591 g with the spares and fit test | sliced |
| nozzle with speed plates | thrust fan with swiss-cheese cards (§8.8; shutter cards until 2026-12-05) | the nozzle could not push the loaded craft hard enough; a shutter card fed the fan from one side only |
| loose AA cells in holders | two welded 12 V packs, one per motor (§8.5) | 1–2.4 Ω of spring contacts was the first test's "no lift" |
| switch "through the deck" (implied) | taped on its side to the deck (a printed bracket until 2026-11-07) | foam cannot take an M12 panel nut, and a taped switch lets the wires route short |

The propeller rows (fan hole, motor mount, cage screws) are in
`rs550/ENGINEERING_CHECK.md` §7.

---

## 8. Motors and fans

The race build lifts with the blower (§8.7) and pushes with the thrust
fan (§8.8), each on its own pack (§8.5).  The RS-550 motor comparison
(three candidates, the test day, how to choose, the results sheet, the
HS390) is the backup's: `rs550/ENGINEERING_CHECK.md` §8.1–8.4 and §8.6.  Its
extra-weight test (§8.2 test 4) works the same on this build: add 100 g
bags until the craft no longer rises when pushed down gently.

### 8.1–8.4 Motor comparison

Moved: `rs550/ENGINEERING_CHECK.md` §8.1–8.4.


### 8.5 Batteries: two welded 12 V packs, one per motor

The AA spring holders are gone: 1–2.4 Ω through ~20 spring contacts was
the first test's "hot batteries, no lift" (RECOVERY_PLAN).  The craft now
carries two **12 V 2000 mAh NiMH packs** (Tenergy 11606, the ones
bought: 10 welded AA cells in shrink-wrap, at most 73.5 × 53.5 × 30.5 mm,
approx. 255 g, bare leads, rated **2 A continuous**; the YUTSUJO 2-pack,
Amazon B0D5MFVSRN, labelled ELXJAR, is the same kind of brick at
72.9 × 51.5 × 29.3 mm and 281.8 g), each taped flat, label up, at `PACK_POS`
(`PACK_SIZE`, `PACK_H`; each on its engraved outline, "LIFT PACK" at the
rear right and "THRUST PACK" at the front left, `DECK_MARKS`, back since
2026-12-05).  There is no printed holder: two
straps of duct or gaffer tape over each pack, across its width near each
end and ~4 cm down onto the deck each side, clear of the label.  Straps
over the top, not foam tape under it: the first build's foam-taped AA
holders were the shake-off risk (4j, anything falling off).  Press the
straps down hard and check them before every run.

The pack, from Tenergy's product page for the 11606 (weigh and measure
the real ones: a welded brick varies by a few grams and a millimetre):

| | Tenergy's page | Used where |
|---|---|---|
| Chemistry, voltage | NiMH, 12 V (10 × 1.2 V AA in series, welded) | rule 3f-ii check in `assembly` |
| Length × width | 73.5 × 53.5 mm, the maximum | `PACK_SIZE`, the `assembly` preview and its clearance asserts |
| Height | 30.5 mm, the maximum: two layers of five AA | `PACK_H` |
| Mass | **approx. 255 g** (9 oz) each | `G_PACK`, §5.1 mass budget, §5.5 balance.  The two must weigh the same for the left-right balance: weigh both |
| Label | on the large face, so it reads face up lying flat; check it says 12 V | rule 3f-ii, judge reads it at impound |
| Leads | red + and black −, bare | into one half of a Nilight 2-pin connector pair (wiring, below) |
| Capacity, rating | 2000 mAh; 2 A continuous | the rating bullet below |

The label warns the pack ships part-charged: charge both overnight before
the first bench test, or the first test measures a flat pack.

- **One pack per motor, never in series.**  The rear-right pack feeds the
  lift fan (the blower, or the backup RS-550) through the right switch; the front-left pack feeds the
  thrust fan through the left switch (`SWITCHES = 2`, one manual switch
  per motor, 3f-iii).  Each pack is a labelled 12.0 V unit, so no two
  points on the craft exceed 12.0 V by label (3f-ii).  Twenty cells in
  series would be 24 V and illegal; the two packs in parallel would be
  legal but would hand the fan's pack to the lift motor for nothing.
- **Charging and the voltage gate.**  NiMH self-discharges fastest in
  its first day, so the plan is one full charge on race morning, timed to
  finish just before impound; impound is the rest the packs need.  Gate
  each pack by open-circuit voltage after an hour's rest: **≥ 13.3 V
  races it, < 13.0 V takes the spare** (the blower's pressure moves
  ~1.7 % per 0.1 V).  Bench gate for the lift side, skirt on: **≥ ~11.3 V
  at the blower's leads** is healthy; below 10.8 V measure the current
  (2.2–3.4 A on the two-hole skirt, ~1.8–2.8 A simulated with the tied
  skirt; safe on
  the meter's 10 A range) and probe each element for
  a drop over 0.2 V (the switch under 0.05 V); a pack at ≤ 0.35 Ω passes
  (RECOVERY_PLAN, step 2).
- **Rating.**  1C = 2 A continuous.  The thrust fan draws 1.2 A: fine.
  The blower drew 2.2–3.4 A against the two-hole skirt (§8.7; Delta rates
  it 3.30 A / 39.6 W in free air, and the 3.96 A on its label is the most
  a unit in spec may draw), 1.1–1.7C: the lift pack runs warm, not hot.  With the tied
  skirt the simulations give ~2.8 / 2.3 / 1.8 A fresh / nominal / tired by
  the spec's current law, which is not verified: from 11 V up that is
  1.2–1.4C, over the pack's rating, so measure it (SKIRT_SPEC §4).
  The backup RS-550 pulls 5–6 A, about 3C: `rs550/ENGINEERING_CHECK.md` §8.5.  A race
  is 30 s of fan-on, so keep test sessions to a few minutes, let the lift
  pack cool between, and measure its resistance (RECOVERY_PLAN step 2,
  ≤ 0.35 Ω is the pass).  If it runs hot or sags past the gate, a 12 V
  pack rated 3 A or more is the upgrade; any 10 × AA brick tapes down in
  the same place.
- **Charging.**  A 12 V NiMH pack charger with bare-lead or JST output
  (0.5–1 A, delta-V cut-off), not a car charger and not the AA tray.
  Charge both the night before; a third pack is cheap insurance, since a
  tired lift pack is the first thing you will want to swap.  Let a pack
  rest ~10 minutes off the charger before it runs the blower: straight
  off charge ten cells can sit above 13.2 V under load, the top of
  Delta's operating range (§8.7).
- **Impound (2a).**  Peel the straps and the packs come off; the leads
  and switches stay on the craft.  Bring tape to strap them back down.  Labels face up so the judge reads "12V"
  without touching anything.
- **Wiring.**  Each pack's red lead → its switch → motor +; black lead →
  motor −, through a Nilight 2-pin connector pair at the pack.  The rocker
  switch comes with a red and a black lead and both are in the + line.
  16–18 AWG, lift run under 0.5 m, joins soldered and heat-shrunk.  Never let the two packs' leads
  meet: one black wire from each pack to its own motor, no shared ground
  bus.
- **Fan safety.**  The low cradles' finger guards are separate parts
  that lift off (`blower_guard`, `tfan_guard`; §4): never run a fan
  without its guard on.  Unplug the pack's Nilight connector before
  reaching near either fan or changing a card, and wear glasses on first
  power-up.  The propeller's spin test is the
  backup's (`rs550/ENGINEERING_CHECK.md` §8.5).

### 8.6 HS390

Moved: `rs550/ENGINEERING_CHECK.md` §8.6.


### 8.7 Blower: the race lift fan (`bdeck_*` + `blower_cradle_low`)

**The fan:** Delta BFB1212GH (also sold as BFB1212GH-6A21R): a 120 × 120 ×
32 mm centrifugal blower.  Delta's own specification sheets (BFB1212GH-A
and -AF00, the same ratings on both; read 2026-12-05):

| | Typical | Limit of spec |
|---|---|---|
| Voltage | 12 V rated | 5.5–13.2 V operating |
| Current, power (free air) | 3.30 A, 39.6 W | 3.96 A, 47.5 W maximum |
| Speed | 4 400 rpm | |
| Shut-off pressure | **1 020 Pa** (104.0 mmH2O) | 826 Pa minimum (−19 %) |
| Free-air flow | **60.4 CFM (28.5 L/s)** | 54.4 CFM (25.7 L/s) minimum (−10 %) |
| Mass | 295 g | ± 10 g |

Delta prints "DC12V 3.96A" on the label, so that label is the ordinary
fan, not a faster one.  Wires: the -A has two (red +, black −, #22); the
-AF00 adds a blue **tach output** (open collector, 5 mA max).  The
4-wire pinout some listings give (yellow +12 V, black −, blue PWM, tach)
is a server variant: count the wires and read the label on the one in
hand.

Delta's curve is **not** a straight line from shut-off to free air: it
bulges 13–23 % above one between 8 and 25 L/s.  Traced from the -A
sheet's chart at 12.0 V (± ~1 mmH2O):

| Flow, L/s | 0 | 5 | 10 | 13.3 | 15 | 16.7 | 18.3 | 20 | 23.3 | 25 | 28.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pressure, Pa | 1 008 | 893 | 769 | 653 | 594 | 510 | 429 | 348 | 210 | 143 | 0 |
| Straight line, Pa | 1 020 | 841 | 662 | 543 | 483 | 423 | 364 | 304 | 185 | 125 | 0 |

At another voltage the pressures scale with (V / 12)² and the flows with
V / 12.  Its air power peaks at ~8.8 W near 15 L/s, 22 % of the input.
The two-hole history table below was solved on the straight line, so its
middle columns are low by that 13–23 %.  The skirt study uses a fit to
the catalogue's smaller chart (`skirt_cfd/research/blower_curve.md`),
which is within 3 % of this curve up to 16 L/s and 5 / 8 / 18 % above it
at 17 / 18 / 20 L/s.  A propeller is the opposite kind of fan:
lots of flow, little pressure.  Its integrated driver IC is part of a
commercial fan, so rule 3b allows it like the RS-550's brushes.

**Layout:** the blower **stands on its outlet edge** at the deck's centre,
inlet facing the front, label facing the back.  Its 60 × 26.7 outlet is
then on its bottom edge, pointing straight down, and the jet goes through
a port in the cradle's base that flares from the opening to the deck's
61 × 29 port, without turning.  `blower_cradle_low` holds only the
blower's bottom third (`BLW_LOW_H` 40, so its centre of mass sits ~20 mm
above the walls): a 3 mm base with cheeks and end walls round it, inside
120.6 × 32.6 (0.3 mm clear of the blower on every face, `BLW_CLR`),
outside 123.8 × 42.  The front cheek is cut away in an **open Ø80
scallop** over the Ø76 inlet (`BLW_GUARD_ZONE`), and `blower_guard`
drops into it (below).  The cradle's top is 45.25 mm above the deck, the
blower's top 125.25.  The base sits flat on the smooth skin and is held
by **four M4 × 10** through ears on its front and back edges into Ø10
columns in the deck (7 mm of thread).  **Nothing goes through the
blower**: it slides straight down into the box and its weight holds it
on a bed of foam strips (below).  Its own three Ø4.3 holes are not used.
The wires leave through the open top.  The `assembly` BLOWER line checks
the port and its guard plates, the cradle's distance to the nozzle, bin
and tray outlines (42.7 / 40.6 / 29.1 mm), the base screws' length (7 mm
into the deck), and the foam's squeezed height (2.25 mm).  The tall
cradle it replaced on 2026-12-05 (`blower_cradle`, archived; `CRADLE_LOW
= false` draws it) held the whole blower and carried a guard window over
the inlet.

**The air path.**  The outlet is not the whole face.  It is an opening
60.0 ± 0.5 long and 26.7 wide in the bottom edge, starting 2 mm from the
corner with no screw hole, with a 3.3 mm wall on one side of it and a
2.0 mm wall on the other across the 32 mm (Delta's BFB1212GH-A drawing;
the 2 mm start is scaled off it, and the drawing does not say which wall
faces the inlet).  The first version laid the blower flat with a hood,
then an elbow, on the outlet: a 90° turn in the jet, worth about one
dynamic head (hood) or a quarter of one (elbow) at the 2-hole operating
point, where the jet leaves the opening at 10.4 m/s and q = ½ρv² ≈ 65 Pa.
Standing the blower up removes the turn altogether.  The deck's port is
the opening 0.5 mm bigger each way, plus the 0.65 mm the opening may sit
off centre (`BLW_STEP`, `BLW_OUT_SHIFT`: 61 × 29).  The cradle's port
is the opening itself (60 × 26.7) at the base's top face and flares to
the deck's port at its bottom face, so the jet meets no lip, only steps
down (a flare of at most 1.8 mm over the 3 mm base: under 45°, it prints).
Which face the 3.3 mm wall is on (`BLW_OUT_THICK`) moves the top of the
flare 0.65 mm to match; left at 0 it is centred, and the worst lip is the
0.65 plus 0.3 of play on one side.  An intermediate port, 58.4 × 23.8
drawn 0.8 mm inside the -A sheet's opening along its length and 1.45 mm
across it (87 % of the opening), stopped inside it: a flat lip the jet hit
head on, ~10 Pa with the jump back out into the deck's port.
The flare is ~1 Pa.

**The seal, with no screws.**  The blower sits on 3 mm closed-cell foam
tape, 3 mm wide (`BLW_FOAM`), laid as four strips on the base's top face:
one along the foot of each cheek, end to end (the base has 2.95 mm each
side of the port there); one across the end the port runs to, trimmed to
2 mm (2.3 mm between the port and the end wall); one across, hard against
the port's other end.  Together they are a closed ring round the port,
and they carry the blower's whole bottom edge, so it sits level: foam
under the outlet end alone would let it tip.  ~730 mm² of foam carries it.

| Load on the foam | N | Contact pressure on the foam | Against the air inside |
|---|---|---|---|
| Blower's weight (~295 g) | 2.89 down | | |
| Floating, fresh pack: bag ~510 Pa on the ~1 850 mm² inside the strips + jet (13 L/s, 8.1 m/s) | 0.94 + 0.13 up | **~2.5 kPa** (1.8 N net) | **~5×** the 510 Pa |
| Floating, tired pack: bag ~355 Pa + jet (9 L/s, 5.6 m/s) | 0.66 + 0.06 up | ~3.0 kPa (2.2 N net) | ~8× |
| No skirt holes at all (the worst real case): ~800 Pa, no flow | 1.5 up | ~1.9 kPa (1.4 N net) | ~2.4× |
| Outlet blocked solid: shut-off ~1 020–1 100 Pa | 1.9–2.0 up | ~1.2–1.4 kPa (0.9–1.0 N net) | ~1.1–1.3× |
| Floating on the tied skirt (simulated): bag ~360–400 Pa + jet (14–18 L/s, 8.5–11.2 m/s) | 0.7 + 0.1–0.2 up | ~2.6–2.9 kPa (1.9–2.1 N net) | ~7–8× |

The outlet opens straight into the bag, so it sees the bag's pressure
(§5.2), not the cushion's.  It never lifts, even at shut-off, and while
floating the foam is pressed 5–8 times harder than the air pushes to get
past it.  `BLW_GASKET` = 2.25 mm draws the foam squeezed a quarter, and
the weight alone will not do that to a firm tape: 1.8–2.9 N on ~730 mm²
is 2.5–4 kPa, and firm closed-cell sponge (neoprene, EPDM: ASTM D1056
grade 2A1) takes 14–35 kPa to go down a quarter (grade figures, not
measured on this tape).  On such a tape the blower sits ~0.5 mm higher
than drawn, which changes nothing else (the scallop leaves the inlet
open whatever the squeeze), but the seal is then four strips touching,
not pressed.  So use the softest tape to hand, the kind a fingertip
flattens (low-density PVC or open-cell weatherstrip), and do the
wet-finger check below.  The base itself sits flat on the skin and is
screwed down, so that joint does not leak either (a strip of clear tape
round the cradle's foot makes sure, PRINT_SETTINGS.md).  If the foam
were not touching at all, the only way out is the 0.3 mm gap between the
blower and the box, out of the open top and round to the inlet, where
the blower draws it back in: ~0.5 L/s.  Against the two-hole skirt's
9–13 L/s that was ~5 %; against the tied skirt's 14–18 L/s (simulated)
it is ~3 %.  With the foam pressed it is nil.
Check it on the bench: power the blower in the cradle on the deck, skirt
off, and feel round the foot of the box with a wet finger.  A draught
means a strip has a gap at a corner: press the ends together or add a
scrap.

**Not too tight for the air either.**  The port, its flare and the guard
plates are as above, and the scallop leaves the inlet open, so the blower
draws freely on its inlet face.  The box clears the blower's label side by
0.3 mm.

The port's guard is 1.2 mm plates, 6 mm deep, running across the craft
(so only the centre seam crosses them) on a 7.7 mm pitch: a 2.4 mm bar
on the centre seam and a 1.2 mm plate either side of it, leaving
openings of 5.9 and 6.2 mm (`GRID_OPEN` 6.5 is the most allowed).  They
block 17 % of the port.  The deck prints top face
down (§9), so the plates start on the bed at the **top** of the port and
their 0.4 mm chamfer (`GRID_CHAMF`) is on the **downstream** edge; the
jet meets a square edge and contracts round it: K ≈ 0.2, **~10 Pa** at
the two-hole skirt's 9.4 m/s through the port, ~12–20 Pa at the tied
skirt's simulated 14–18 L/s (scaled with the flow squared from 13 L/s).
(The chamfer upstream would be K ≈ 0.08, ~4 Pa; the tall cradle's guard
window added ~3 Pa.)  The whole air path is then the plates plus the
flare's ~1, **~11 Pa**, against ~25 with the cradle's old lip and square
plates, ~25 with the elbow and ~75 with the hood.  On the blower's line,
~25 Pa of path loss cost the bag ~11 Pa; 11 Pa costs ~5.  (That was the
two-hole skirt, where the holes set the bag pressure.  On the tied
skirt the craft's weight sets it, so a path loss costs flow instead:
~0.2 L/s, about 1 %, for every 10 Pa at 11 V.  A thick-grid estimate at
83 % free area puts K at 0.25–0.37, so the plates may cost up to ~20 Pa
at 17 L/s: still ~2 % of the flow.)  The guards are
not what limits the cushion: the skirt and the pack's voltage are.  The
port's dynamic head is dumped into the bag either way.

Prints: the cradle prints as installed, base on the bed.  The cheeks and
end walls rise 40 mm straight off it, the scallop open at the top: no
bridges, nothing needs support.  Each deck quarter is the plain 10.8 mm
deck with a 1.6 mm wall round the port from the lip bottom to the skin,
the guard plates flush with the top face, and a Ø10 column under each
ear.  It prints top face down (§9), so the skin and the guard plates
start on the bed.

**Operating point with the two-hole skirt (history, the race skirt until
2026-12-05):** solve the fan's straight line (above: 13–23 % low mid-curve) against the skirt holes (Ø24 each) plus
the nozzle's 22 mm card, Cd 0.62.  The card is gone (the thrust fan's
deck has no slot), so read this table as the floor; with the slot sealed
and the welded packs the two-hole column is about **510 / 430 / 355 Pa**
fresh / nominal / tired.  Computed on the old holder pack (13 / 12 / 11 V
open circuit through 0.25 / 0.35 / 0.50 Ω); the welded packs of §8.5 put
~7–10 % more pressure in every cell of the table.  Pressure ∝ V², flow ∝ V:

| Skirt holes | 0 | 1 | **2** | 3 | 4 | 6 |
|---|---|---|---|---|---|---|
| fresh (12.2 V at the fan, 3.4 A): Pa | 745 | 504 | **349** | 250 | 184 | 109 |
| nominal (11.0 V, 2.8 A): Pa | 613 | 415 | **288** | 206 | 152 | 90 |
| tired (9.9 V, 2.2 A): Pa | 493 | 333 | **231** | 165 | 122 | 72 |
| flow, nominal (L/s) | 7.5 | 13.6 | **17.4** | 19.9 | 21.6 | 23.5 |

The RS-550 deck gives 169–268 Pa at ~34–38 L/s.  With six holes the blower
falls below the ~240–255 Pa the loaded craft needs (§5.2).  Two holes on
a tired pack was ~355 Pa once the nozzle card's leak was gone, so the race
skirt had two holes until 2026-12-05: the bag ran at ~400–550 Pa over a
~240 Pa cushion and the skirt pressed 18–26 N on the floor.

**The tied skirt centre (2026-12-05, `skirt_cfd/SKIRT_SPEC.md`).**  Six
holes of Ø28 ± 0.5 (`SK_HOLE_D`) on r 95 (`SK_HOLE_R`), the first on the
craft's right, 60° apart, round the Ø140 `skirt_pad`.  The pad lies on
the outside of the sheet, and four M4 × 10 go through its bosses and the
sheet into the Ø12 pillars under the `bdeck_*` quarters (`SKP_DECK`, at
(±27.5, ±47.63)), which end `SKP_DROP` 25 mm below the ribs.  So the
sheet's centre is held up, the bag is a ring round it (a donut), and the
holes feed the space inside the ring.  The sheet is the deck edge +
75 mm, taped to the lip (§9.1b); `skirt_gauge` traces the holes.  No
cords, no tape patches.  **Simulated only, nothing bench-tested**: a 3-D
sheet model at 2 730 g, with four 25 mm cord ties standing in for the
pillars:

| Fan voltage | 12.2 V | 11 V | 9.9 V |
|---|---|---|---|
| Bag pressure | ~390 Pa | ~380–400 Pa | 356 Pa |
| Flow | 17.9 L/s | ~16.3–16.5 L/s | 13.7 L/s |
| Current (law not verified) | 2.8 A | ~2.3 A | 1.82 A |
| Skirt on the floor | ~0.5 N | 0.1–0.4 N | 0.13 N |
| Run converged | no | no | yes |

Shut-off is 1 054 Pa at 12.2 V, 857 at 11 V and 694 at 9.9 V.  The pad
flies 18–24 mm off the floor, each screw carries 0.8–2.0 N, and what
touches the floor is the skirt's corners.  Floating, the craft is
358–363 × 349–353 mm (rule 3a has ~37 mm) with the lip 49–54 mm above
the floor; at rest it stands on the pad's four bosses.  Keep the centre
of mass at (0, 0) ± 1 mm (§5.5).  The table is the first batch, run with Ø25 holes and an earlier tie layout.  At
the pillars' real positions (SKIRT_SPEC §3.1) Ø25 leaves 0.5–0.6 N on
the corners at every voltage at 2600 g and 1.3 N at 2730 g; Ø28 leaves
0.10–0.11 N at 11 V (360–393 Pa, 16.6–17.5 L/s, 2.3–2.4 A) and is no
worse at 9.9 or 12.2 V, where its runs did not balance.  So the holes
are Ø28 since 2026-12-05 (gauge and template too; they were Ø25).  Open
them to Ø30 only if it still drags: Ø30 is the largest that leaves 10 mm
of film to the pad's rim, and it was not run (Ø32, 9 mm from the rim,
left 0.02 N at 9.9 V).  The contact is
very sensitive to mass, so weigh the craft first.  The draw is ~1.8–2.8 A,
over the pack's 2 A rating from 11 V up (§8.5).  Two things the runs do
not cover, from a lumped check on the spec sheet's curve (2 463 g, six
Ø28 holes, Cd 0.62, the cushion's area taken from the runs, ~0.083 m²):
the traced curve gives ~1 L/s (5 %) less than the study's fit at every
voltage (14.3 / 17.3 / 20.5 L/s at 9.9 / 11 / 12.2 V against
15.0 / 18.3 / 21.7, with the bag at ~315–340 Pa), and a blower at the
bottom of Delta's spec (826 Pa, 54.4 CFM) gives at 11 V what a typical
one gives at 9.9 V (14.3 L/s) and 11.5 L/s at 9.9 V, below anything
simulated.  So the tired-pack case is the one to test on the bench.  The blower's top is
125 mm above the deck and the dowel's 240, so the craft stands ~305 mm
tall floating, inside rule 3a's 400.

The untied P50 pillow (19 × Ø32 on a 50 mm hex grid, no pad, no ties)
was the race skirt for part of 2026-12-05 and is superseded.  Its bag
sat at ~670–710 Pa, between a sealed and a vented state: on a tired pack
that is 666 Pa against a 694 Pa shut-off, so no pressure margin, and it
still pressed 0.6–1.7 N on the floor.  The tied centre is unproven too:
the pillars were modelled as cords, and not at `skp_nodes()` (the runs
at the real points gave no result); the 11 V and 12.2 V runs did not
converge; the at-rest stance and start-up were not modelled; and the
hole size and the current law stay open until the bench tests
(SKIRT_SPEC §4).

**Wires:** only + (red, or yellow on a 4-wire fan) and black − are
connected; tape off the ends of any others.  On Delta's -AF00 blue is
the tach output, and on the 4-wire server variants blue is the PWM
input, where open normally means full speed.  **Check it on the bench**
before the deck goes on: power it with the extra wires open and listen.
If it idles slow, it needs a PWM signal (25 kHz, 5 V logic).  Never tie
blue to +12 V: it would overload a tach output, and a PWM input is not
rated for it.

**Fit (from Delta's BFB1212GH-A drawing: the specification sheet's, and
catalogue p. 138):** 120 ± 1.0 square and 32 ± 0.5 thick.  The cradle's
inside is 120.6 × 32.6, so a blower at the top of its length tolerance
(121.0) would not go in: put calipers on yours before printing.  The
holes are Ø4.3 ± 0.2 on a 105 ± 0.3 square at
the three corners away from the outlet, and are assumed to run through
the full 32 mm (nothing goes through them now).  Stand the blower on
its outlet edge with the label towards you: the outlet should be at the
bottom **right** (`BLW_HAND = 1`; the drawing's view from the inlet side
has it top left).  If yours is at the bottom left, set `BLW_HAND = -1`
and the ports and scallop follow it.  The specification
sheet dimensions the inlet, Ø76.0 ± 0.5 (`BLW_INLET_D`; Delta's older
drawing says Ø74), and its centre, 55.0 from the far edge, so 5 mm off
the housing's middle, away from the outlet (`BLW_INLET_OFF`).  One
number is scaled off the drawing: the outlet starts 2 mm from the corner
(`BLW_OUT_END`: 2.0 on the side view, where 2.0 + 60 + 3.0 to the
impeller's centre line + the 55.0 = 120).  The cradle's port is the outlet's own
60 × 26.7 at the base's top face, so a millimetre out there shows as a
0.5 mm lip (the 0.3 mm of play already allows that much); the scallop is
open round the inlet, so an error there does not show.  If the blower is thicker or thinner than 32 mm, set
`BLW_H`: the cheeks follow it.

**First print (2026-11-03):** the blower would not go in.  The first
cradle left a 6.5 mm gap at the inlet and filled it with screw pads at the
three holes, flush with the inlet face (zero clearance): the blower jammed
on the pads, was loose front to back everywhere else, and the 71 × 29 port
showed round the real mouth.  The second cradle: flat plates 0.3 mm off both faces, no
pads; but its port (68 × 26) and window (Ø92) were still drawn round
guesses, a 74 mm mouth flush at the corner (74 is the older drawing's
inlet diameter) and a Ø90 inlet, so its port ran ~10 mm past the
outlet's far end.  Now both come from the -A drawing: the port is the
60 × 26.7 opening itself at the top of the base, flaring to the deck's
61 × 29 at its bottom, the window Ø80 on the Ø76 inlet.
The base, ears and deck pocket did not move, so printed bdeck quarters
still take it (their 71 × 29 port is bigger all round the new 61 × 29
one).  **Third change (2026-11-07):** no screws through the blower.  It
slides into the same 0.3 mm box and sits on foam strips (the seal, above).
**Fourth change (2026-12-05):** the low-profile cradle.  Same base, ears,
screws, port and foam; the walls stop at `BLW_LOW_H` 40 and the front
cheek is an open scallop, so it is 44 g against 98 and the inlet guard
window is gone.  The tall cradle is archived.
**Fifth change (2026-12-05):** `blower_guard`, the inlet's finger guard
for the low cradle (rule 3f-i).  A 4 mm plate (`BG_T`) with the tall
cradle's window in it, 6.5 mm slots between 1.6 mm bars; its round lower
end is Ø79.4 and drops into the Ø80 scallop (`BG_FIT` 0.3 a side).  A
40 × 2.4 mm strap runs from the plate's top over the blower, 1 mm clear
(`BG_TOP_CLR`), and ends in a 4 mm barb with a 45° underside down the
blower's back, so the plate cannot tip forward off the inlet.  It prints
plate down with the strap standing, 20 g, no supports, and there are no
screws: it goes on after the blower and lifts off.  Not printed yet: try
the 3/8" dowel through it, and see that the blower's suction pulls the
plate onto the cheek, not off it.

Sources: Delta's specification sheets
(delta-fan.com/Download/Spec/BFB1212GH-A.pdf and BFB1212GH-AF00.pdf:
ratings, limits, P-Q chart, drawing, label, lead wires); DigiKey
BFB1212GH-A listing; Delta BFB1212H manual (ManualsLib); the
BFB1212GH-6A21R reseller listings (IndiaMART, Amazon).


### 8.8 Thrust fan instead of the nozzle (`tfan_cradle_low` + `tfan_cards`)

**Why:** the nozzle is a bag-pressure orifice, F = 2·Cd·A·p (`archive/NOZZLE.md` §5.4): at
most ~0.2 N through the 30 mm card, ~0.1 N through a 22 mm one, and on
the track it did not push the craft hard enough.  So the thrust comes
from its own fan: a **Wathai 92 × 92 × 38 mm 12 V case fan** (4-pin PWM,
dual ball bearing; listing: 5800 rpm / 118 CFM / 14 W / 1.2 A at 100 %
(other listings of the same WDA9238B12V say 117 CFM / 12 W / 1.0 A: read
the hub label; the 1.2 A here is the conservative bound),
84 CFM at 50 %, 62 CFM at 30 %, 30 CFM at 15 %; eight Ø4.3 holes on an
82.5 mm square; 300 mm leads).  Its driver IC is inside a commercial fan,
so rule 3b allows it as it allows the blower's (§8.7); it is the second
of the two motors rule 3b permits, runs at 12 V (3f-ii), and has its own
switch and pack (§8.5; 3f-iii, one manual switch per motor).  Rule 3f-i:
the low cradle's faces are open Ø88 scallops (Ø116 on the 120), and
`tfan_guard` (`tfan120_guard`) fills both: see **The guard** below.  The
archived tall cradle had 6.5 mm slots on both faces.

**Layout** (knobs under `// --- thrust fan`): the fan stands on its edge,
axis along Y, **inlet to the front**, blowing straight back.  The cradle
sits `TF_FWD` (15 mm) forward of the old nozzle slot's centre
(`tf_centre_y()`), so its base clears the skirt tape's lap by 5.8 mm
(the `TAPE` line).  The deck has no slot (`THRUST = "fan"`).  The
128 × 64 base sits flat on the skin and screws down with four **M4 × 10**
into Ø10 deck columns, 6.6 mm of thread; the back quarters carry columns
for both fans, x = ±56.15 (92) and ±70.15 (120) at y = −103 ± 22
(`tf_deck_bolts()`).  The walls hold the fan's bottom third (`TF_LOW_H`
31, 40 for the 120): 96.6 × 49.5, the cradle's top 34.4 mm above the
deck, the fan's axis 49.4 and its top 95.4.  **Nothing goes through the
fan**: it slides straight down, 0.3 mm clear all round (`TF_CLR`).  Its
thrust (~0.34 N) pushes it forward onto the inlet face and its weight
(~1.9 N) holds it down; the cradle itself is screwed down.  (Before
2026-11-07 the cradle was held by its weight alone, ~3.1 N, over a slot
that bag pressure pushed up through; a knock lifted it and the slot then
leaked.)  The tall cradle it replaced on 2026-12-05 (`tfan_cradle`,
archived) held the whole fan behind slotted guard plates.

**The guard** (`tfan_guard`, `tfan120_guard`; 2026-12-05, not printed
yet).  Two 3 mm plates joined by a strap: a U that drops over the fan's
top, each plate's round lower end (Ø87.4) in the cradle's Ø88 scallop,
the strap 0.5 mm clear of the fan (`TG_TOP_CLR`) so the plates rest in
the scallops, 0.3 mm low.  No screws; 20 g (33 g for the 120).  The
**back plate** has the tall cradle's window, 6.5 mm slots between 1.6 mm
bars.  The **front plate** is a honeycomb: hexagonal cells 6.5 mm across
the flats with 1.2 mm walls (71 % open), on the same lattice as the
cards' holes and drawn 0.3 mm high so that, resting, the cells are on
the fan's axis.  A card lies flat against this plate (before, there was
nothing behind a card and air went round it), and each of its holes
looks into one cell: no wall of the guard ever covers part of a hole.
Slots would have put a bar across some holes and not others.  It prints
upside down, strap on the bed, plates standing: the cell tops are
3.75 mm bridges, no supports.  Check both faces with the 3/8" dowel.

**How much thrust:**  the fan has
its own pack (§8.5) and draws 1.2 A
through ~0.3 Ω, so it sees a full **12 V**: the listing's free air is
**56 L/s**.  But the guard's honeycomb (32 cm² open over the blades) is
an orifice in front of the inlet even with no card, so the no-card
operating point is ~29 L/s.  The jet leaves the 86 mm opening round a
38 mm hub (the blade annulus is ≈ 47 cm²; the jet taken as 80 % of it,
≈ 37 cm², for the slotted outlet guard): v ≈ 8 m/s,
**F = ρ·Q²/A ≈ 0.26 N** at a 250 Pa shut-off (0.18 at 150, 0.35 at 400),
against the ~0.02–0.21 N the 6–18 s targets need (`archive/NOZZLE.md` §5.4).  (The model
also prints the fan's free-air figure, 1.0 N: that is the fan
with no guard at all, not reachable on the craft.)  With no card it runs the
track in **~6.2 s** from a standing start, ~5.5 s with the run-in of
§5.5, so TT 6 is just inside its range and **every target needs a card**.
Sharing the lift motor's sagging pack instead, ~10.4 V, would make every
run ~15 % slower: flow ∝ V, pressure ∝ V².

**Throttle at the inlet, not the outlet.**  A plate with a hole over the
*outlet* barely slows the craft: the fan keeps pushing nearly the same
flow through a smaller hole, the jet speeds up, and F = ρ·Q²/A_hole
*rises*.  A card over the *inlet* starves the fan: Q drops while the jet
still leaves through the full outlet, so F ∝ Q² falls fast.  (Voltage
would do it too, but a BLDC fan cannot run slow enough and this one's
PWM input wants a 25 kHz logic signal; the rules do not allow a driver
anyway.)

**Swiss-cheese cards** (the user's design, 2026-12-05; they replace the
shutter cards).  A shutter card shut the inlet from one side and left a
window at the other, so each blade went from starved to fed once a turn.
A swiss-cheese card covers the whole inlet and lets the air in through
**90 round holes spread evenly over the blade annulus**, on a honeycomb
lattice centred on the fan's axis (pitch 7.7 mm, hole centres r 20.4 to
40.7; `tf_ch_pts()`).  Every card has the same holes in the same places;
**only their diameter changes**, 2 mm (`TF_CH_MIN`, below that a 0.4
nozzle's holes close up) to 6.5 mm (`TF_CH_MAX` = the guard's cell).
Bigger holes, more air, more thrust, faster.  The edge rows run up to
2 mm over the hub's edge and the opening's rim (`TF_CH_OVER`): holes kept
wholly inside the annulus, 60 of them, topped out at ~7.8 s and nothing
reached a 6 s target.  The card stands on the cradle's base in the corner
guides, against the guard's front plate.

**The cards are numbered 1 to 10** (the user's call, 2026-12-05: "even
scaling 1 through 10 to make timing and testing speed easy").  Card 1 has
the smallest holes and is the slowest, card 10 the biggest and the
fastest, and the hole sizes (`TF_CARD_SET`) are chosen so that **every
number up takes the same time off the run**: ~1.3 s a card in the model,
18 s for card 1 down to ~6 s for card 10.  A target time then reads
straight off the chart, and half-way between two cards' times means the
target is half-way between them.  The number is big on the face, over
the solid middle in front of the hub, where it faces the front of the
craft, and small on top of the head.  Both read the right way round on
the print (the head's did not on the shutter cards: it was drawn
un-mirrored on a face seen from behind, and the assembly preview had
hidden that by mirroring the whole card).  The 6 and the 9 have a bar
under them, because the head is read from either side of the craft and
each is the other upside down.

**The model** (`node tools/tfan_model.js`): the fan as a straight line
from its shut-off pressure to free air, the card's holes as one orifice
(Cd 0.62; for the edge rows only the part of a hole between the hub and
the guard's window counts), the operating point where the two meet,
F = ρ·Q²/A, t = √(2·s·m/F) with m = 2.73 kg (the loaded craft of §5.1
is ~8 % lighter, so ~4 % quicker), and the race start of §5.5, which
makes the timed run 0.89× the standing one.  The listing
gives no shut-off pressure; a 92 × 38 at 5800 rpm is typically 200–400 Pa
at 12 V, 150–300 at 10.4.  Timed runs, 12 V:

| Card | holes (mm) | open cm² | t at 150 Pa | **t at 250 Pa** | t at 400 Pa | plate |
|---|---|---|---|---|---|---|
| 1 | 3.28 | 7.6 | 22.8 s | **18.0 s** | 14.5 s | `tfan_cards` |
| 2 | 3.42 | 8.2 | 21.1 | **16.7** | 13.5 | `tfan_cards` |
| 3 | 3.58 | 9.0 | 19.4 | **15.4** | 12.5 | `tfan_cards` |
| 4 | 3.78 | 10.0 | 17.6 | **14.0** | 11.4 | `tfan_cards` |
| 5 | 4.01 | 11.2 | 15.9 | **12.7** | 10.4 | `tfan_cards_b` |
| 6 | 4.28 | 12.7 | 14.2 | **11.4** | 9.3 | `tfan_cards_b` |
| 7 | 4.62 | 14.7 | 12.5 | **10.1** | 8.3 | `tfan_cards_b` |
| 8 | 5.05 | 17.4 | 10.8 | **8.7** | 7.3 | `tfan_cards_b` |
| 9 | 5.64 | 21.5 | 9.1 | **7.4** | 6.2 | `tfan_cards_c` |
| 10 | 6.50 | 28.1 | 7.3 | **6.1** | 5.2 | `tfan_cards_c` |
| no card (the guard alone) | | 32.4 | 6.6 | **5.5** | 4.8 | |

Three things fall out of it.  First, the ten sizes are **even steps of
1.3 s** at 250 Pa (`--pick 10 --slow 18` chose them), and the steps stay
even if the fan is weaker or stronger than that: 1.7 s a card at 150 Pa,
1.0 s at 400.  What moves is where the ladder starts and ends: a weak fan
(150 Pa) runs 23 s down to 7.3 s and leaves the fastest targets to the
guard alone, a strong one (400 Pa) 14.5 s down to 5.2 s and has no card
for the slowest targets.  The steps in hole size are not even: the slow
cards differ by 0.15 mm, the fast ones by 0.9.
**Re-spacing from track times:** time at least a slow, a middle and a
fast card (and no card), then
`node tools/tfan_model.js --m 2.51 --fit 1:18.4,4:14.9,7:10.6,10:6.9,none:6.0`
(card:seconds).  It fits the fan's shut-off pressure and how much smaller
than drawn the holes printed to those times, shows what each of the ten
cards should then do, and prints a new `TF_CARD_SET` line with even
steps from 18 s down to 6 s (or to what the biggest hole can do; `--slow`
and `--fast` change the ends).  Paste the line into the .scad, re-export
the three plates and reprint.  Tried on made-up times from a 180 Pa fan
with holes 0.15 mm small, it found 180 Pa and 0.14 mm.
Second, the
sensitivitySecond, the
sensitivity is about **t ∝ 1/d^1.6**, so 0.1 mm of hole moves a 12 s run
by ~0.45 s (and an 18 s run by ~0.9 s), and printed holes come out
0.1–0.3 mm small: the times will
be slower than the table, every card must be printed with the same
settings, and the calibration below is
not optional.  Third, **there is no magic number for a fan**: the nozzle's
d × t = constant came from thrust ∝ bag pressure ∝ weight (`archive/NOZZLE.md` §5.4, point 2),
and a fan's thrust does not care what the craft weighs.  Loaded or empty,
a card gives a *different* time (t ∝ √m), and a tired pack gives a
slower one (Q ∝ V, so t ∝ 1/V: a 10 % sag is 10 % slower).  Calibrate
with the competition load and fresh cells, from the race start position
(§5.5), and keep the pack topped up.

What the model leaves out: the guard's cell walls behind a card (a hole
of 6.5 mm exactly fills its cell, and the card has ±0.25 mm of side play
in its guides, so card 10 can lose a sliver of each hole), the loss
where the edge rows' air turns in behind the hub and the rim, and any
leak round the card.  All of it is in the track times.

**Calibration** (a chart made with shutter cards or in the tall cradle does not carry over):

1. Bench: power the fan with blue (PWM) **open** and listen for full
   speed (some 4-wire fans idle with it open; this one is sold as
   running at 100 % with PWM unconnected).  Never tie blue to 12 V.
   Check the airflow arrow: it must point at the outlet plate.
2. Drift test with `tfan_zero` in the guide, full load: the craft must
   not creep.  If it does, check the centre of mass first (§5.5), then that the
   cradle's base sits flat on the skin with its four screws snug and the
   card lies flat on the guard.
3. Cards 1, 4, 7 and 10 and no card first (then all ten), twice each,
   full load, fresh cells, from the
   race start position (§5.5: ruler from the start line to the dowel,
   2.5 cm): record t.  Plot t against the card's number: the aim is a
   straight line from ~18 s at card 1 to ~6 s at card 10.  Fresh and
   tired cells differ, so note the pack voltage too.
4. If the line is bent, or its ends are not where you want them, give the
   times to `tfan_model.js --fit` (above), paste the `TF_CARD_SET` line
   it prints into the .scad, re-export and reprint the three plates, and
   run them again.  Write the result on a card,
   laminate it and put it in the impound box: rule 2a, the chart must be
   impounded to be used.  The nozzle's magic-number chart is retired.

**Run 2 from run 1:** the nozzle's d₂ = d₁·t₁/TT does not transfer (it
assumed thrust ∝ weight).  With the fan, run 1 on the chart's card for TT
took t₁; for run 2 take the card whose *chart* time is **TT × (TT ÷ t₁)**:
ran 10 % slow, pick the card the chart says is 10 % faster.  Same start
position both runs.

**Mass and lift:** the fan is 140 g by the listing (weigh it),
`tfan_cradle_low` 41 g, `tfan_guard` 20 g,
a card ~22 g and ~6 g of base screws: 229 g against the 75 g nozzle and
card, so about **+155 g on the craft** (the 120: 505 g, ~+430).  With the two
12 V packs (§8.5) the loaded craft is ~2.51 kg (~2.79 with the 120,
§5.1), and the fan costs the lift nothing because it has its own pack.
On the two-hole skirt the blower made ~510 / 430 / 355 Pa on a fresh /
nominal / tired welded pack against ~255 Pa needed: **+100 % margin
fresh, +69 % nominal, +39 % tired**.  On the tied skirt the bag runs at
~360–400 Pa, simulated (§5.2, §8.7).  The RS-550 + propeller deck is the one that feels it:
`rs550/ENGINEERING_CHECK.md` §8.1.  The thrust acts 49 mm above the deck, a pitch
moment of ~0.02 N·m at most: nothing.

**Wiring:** red +12 V and black − to the **left switch and the front-left
pack**, its own supply (§8.5): the fan runs at a full 12 V whatever the
lift motor does to the other pack, and `tools/tfan_model.js` defaults to
`--v 12` (use `--v 10.4` only if the two are ever put on one pack).  At
12 V every card runs ~14 % faster than it would at the lift pack's
~10.4 V (time ∝ 1/V): card 6 models 11.4 s, not 13.2.
`TF_CARD_SET` stays a bracket until timed.  Yellow (tach) and blue
(PWM) stay open: tape their ends.  Check
the pinout on your fan's label; Wathai's 4-pin header is the PC
standard (black −, yellow or red +12, green tach, blue PWM) but colours
vary.  Cut the header off and crimp the two power leads.

**Fit risks (from the listing, not a drawing):** frame 92 × 38
(`TF_SIZE`, `TF_D`, with 0.3 mm a side of clearance), opening 86.  A
frame bigger than 92.6 or thicker than 38.6 will not go in.  The user's
fan slid in and sat without play (2026-11-07).  Nothing goes through its
corner holes, so their spacing does not matter.


**The 120 mm option (`tfan120_cradle_low`, size not decided).**  A Wathai
12038 in the same kind of cradle: a 156 × 64 base on the back quarters'
outer columns (x = ±70.15), walls `TF_LOW_H` 40, an open Ø116 scallop on
each face with `tfan120_guard` in them, +276 g on the craft against the
92.  `TFAN = 120` sizes `tfan_card` (118 mm wide cards, 162 holes on the
same lattice), the guard and `assembly`, which has its own layout for it
(§5.5: rear pack turned, trays forward).  Its thrust and hole sizes are
not modelled: `tfan_model.js` is the 92's.  Back
quarters printed before 2026-12-05 have only the 92's columns:
`tfan120_adapter` (archived) bridges them.

Sources: the Amazon listing for the Wathai 9238 12 V PWM fan (specs
above); fan-curve shape from comparable 92 × 38 server fans (Delta
FFB0912EHE, Sanyo Denki 9GA0912); orifice and jet physics as in §5.

## 9. Printed blower deck (`bdeck_*`, PART 11)

Four printed quarters replace the 5 mm foam board: 330 × 320 mm with
bowed sides (`deck_edge_2d()`, §9.1b), a 10 mm skirt lip round the
underside, the blower port at the centre and Ø10 columns for the two
cradles' screws.  The top skin is flat (2026-11-07: `DECK_SOCKETS`
off): nothing goes through it except the port and the M4
pilots, and the parts sit on it.  Since 2026-12-05 it is engraved as a
map (`DECK_MARKS`): a 1 mm outline just outside each part's footprint
with its name (BLOWER, THRUST / FAN 92, LIFT PACK, THRUST PACK, LIFT SW,
THRUST SW, NICKEL TRAY, COIN BIN, STICK STAND), each quarter's name,
FRONT with an arrow, and a 5 mm trim scale beside the front pack.
Nothing is marked in the outer ≈ 18.5 mm (`tape_lap()`), where the skirt
tape laps on, and the tape's inner edge has no line (`TAPE_MARK` is off:
the dashed line was taken off on 2026-12-05).  All of it is
one layer deep (0.2 mm, a gap in the first layer on the bed) with a
layer added underneath, so the skin under a mark is 0.92 mm (measured),
and all of it is strokes about 1 mm wide: nothing for the second layer to
bridge.  The marks show where the parts go; they hold nothing.  No screws: the quarters lock
together with vertical dovetails.  The prop deck is the backup's,
`rs550/ENGINEERING_CHECK.md` §9.

| Piece | Where | Print size (mm) | Sliced g (SUNLU PLA+) |
|---|---|---|---|
| `bdeck_fit_test` | – | 188 × 74 × 10.8 | 24.4 (54 min) |
| `bdeck_fl` | front left | 170 × 165 × 35.8 | 54.8 |
| `bdeck_fr` | front right | 170 × 165 × 35.8 | 54.2 |
| `bdeck_bl` | back left | 170 × 165 × 35.8 | 57.7 |
| `bdeck_br` | back right | 170 × 165 × 35.8 | 57.8 |

≈ 224 g the set with keys and marks, 1 h 29 – 1 h 41 a quarter (PRINT_SETTINGS.md).
The 35.8 mm is one Ø12 pillar on each quarter's underside, 25 mm past the
ribs (`SKP_DECK`, 2026-12-05): the tied skirt centre's pad screws into
their ends.  Without them a quarter is 10.8 mm tall, 1.4 g and 8 min less.

**The blower deck (`bdeck_*`, the race deck) prints top face DOWN**
(`DECK_TOP_DOWN`, 2026-11-07): `deck_quarter()` turns it over about X, so
the top face is on the bed and the skin is the print's first three
layers, **solid, not bridged**: 0.20 bottom surface, 0.48 solid infill,
0.76 top surface, each a full sheet (sliced G-code: no Bridge feature
below z = 10).  Airtight by construction, and the top face comes out
bed-flat.  Everything else rises from the skin: grid, seam and band ribs,
the lip wall (its 45° chamfer and ridge print last, at the top: 0.4 mm
steps, no support), the port wall, the screw columns (their 1 mm M4 pilot
caps are the only bridges, at the top) and the dovetail blocks.  The
port's guard plates moved to the **top** of the port (z −6 … 0 installed)
so they start full width on the bed; their 0.4 chamfer is now on the
downstream edge.  The half-ribs, side-band ties and rib feet only existed
to carry a bridged skin and hold thin ribs to the bed, so the flipped
quarters leave them off (`deck_grid_2d(down)`): 52.1–53.8 g and
1 h 09 – 1 h 13 each in PLA Basic instead of 58.9–60.6 g and 1 h 22 –
1 h 27 (the PLA+ figures are the table's).  Print
height 10.84; nothing under 0.84 thick; `bdeck_fit_test` prints the same way.  The
prop deck prints the same way since 2026-12-05, when its duct became a
separate part (`fan_duct`); only the legacy deck with the duct built into
the quarters cannot flip (`rs550/ENGINEERING_CHECK.md` §9).


### 9.1 The sockets

Off since 2026-11-07 (`DECK_SOCKETS = false`): the skin is smooth and the
parts sit on it.  The pocket design is kept with the nozzle,
`archive/NOZZLE.md` §9.1, because the code still builds it when the knob is
true.


### 9.1b The skirt lip

**As built (2026-11-07): the skirt is taped on.**  Round the underside of
the deck's edge runs a 10 mm wall, 1.35 mm (3 lines) thick, with a 1.6 mm
ridge along its bottom edge pointing outward, like a bucket rim turned
down.  Deck upside down, lay the skirt sheet over it (cut from
`skirt_cut_template.pdf`: the deck edge + 75 mm, R85 corners, §9.3), wrap
each side up the wall and over the ridge, and run 30 mm tape round the
wall: 11.5 mm up the wall and lapping 18.5 mm onto the deck's top face
(no line there: the outlines and labels stop where the lap ends).  30 mm is 60 mm Tuck Tape
21908 slit in half, or the 1.88" Tyvek tape slit to 30; not packing or
duct tape.  The ridge is a hook under the tape, so the bag's pull cannot
slide the sheet down the wall, and the tape is the seal.  The R85
corners lie flat without folding.  Let the taped skirt rest 24–72 h
before impound (SKIRT_SPEC).  The centre is screwed up before the lip is
taped: `skirt_pad` on the outside of the sheet, four M4 × 10 through it
and the sheet into the quarters' pillars (§8.7, §9.3).  A spare skirt is
a second sheet with its six holes and four screw points cut, and a swap
is: take out the pad's four screws, strip the tape, screw the pad
through the new sheet, tape it on.  Carry the tape and a screwdriver.  The backup's six-hole skirt is `rs550/ENGINEERING_CHECK.md` §9.3.

**The cap (designed, the alternative):** shock cord runs in a taped hem
round the edge of the plastic, like a shower cap or a bowl cover, and the
cap snaps over the same lip.  The hem cord sits above the ridge and
clamps the plastic to the wall all the way round, which both holds it and
seals it: on by stretching it over the lip, off by peeling one corner over
the ridge, ten seconds, no tape.  The lip geometry (`LIP_*`, `SKIRT_HEM`)
is sized for it and is unchanged, so the cap can be made later without
reprinting anything.  The rest of this section is the cap's design.

**How far it puffs.**  The tied skirt's sheet is the deck edge + 75 mm:
1.6 to the ridge, 13 up the wall and **60.4 mm free** below the ridge.
With the centre held up 25 mm below the ribs the bag is lower and wider
than the untied P50 pillow was (~341 × 332, deck top 95–97 mm up): the
simulations put the floating craft at about **358–363 × 349–353 mm** with
the deck top ~61–65 mm above the floor (SKIRT_SPEC §4; not
bench-tested).  The old 48 × 47 cm sheet, untied, left more free and
puffed to ~370 × 360.  The file's `SKIRT_OVER` =
30 (393 × 383) is the safe-side bound for the rule 3a check; measure the
real puff (§6, step 4) and set it.

**Why the deck's sides are bowed (`LIP_CROWN` = 5 mm).**  A tensioned cord
only presses where it curves: pressure = tension ÷ radius.  On a straight
side the radius is infinite and the cord presses on **nothing**, so only
the 1.6 mm ridge would keep it on.  The inflated bag pulls the hem outward
at about 11–12 N/m with the tied skirt (12–17 with the two-hole skirt; below), and a hand-tight cord (~20 N) across a 33 cm
straight side would bow out about as far as the ridge is tall.  That is
marginal.  So the printed deck's sides are parabolas: each side's middle is on
the 330 × 320 line and its ends (the corners) are 5 mm in.  The cord then
presses 8·T·c/L² ≈ 8 × 20 × 0.005 / 0.33² ≈ **7 N/m** on every side,
over half of the bag's pull before any friction; the ridge carries the rest,
and the strip of tape over the hem (below) is worth putting on.  Rule 3a is unchanged (the middles set the size).  The
band, rib zone and lip all follow the bowed edge, and every part on the
deck still clears it (checked: only the stick stand, which overhangs the
front middle by design, reaches past the lip).  The deck loses ~4 % of
its area at the corners.

```
   deck edge, section            (legacy prop deck, printed as installed:
   ─────────────┐  skin           the ridge is the FIRST layer, a built-in
                │ 10 mm wall      adhesion foot all round the part, and
     plastic ──►│                 the chamfer above it recedes inward at
     cord ────► ◯│                45°.  Both decks now, top face down: the
                                 chamfer widens out at 45° and the ridge
                                 is the last 1.2 mm.  No support either way)
              ▄▄▄┘ ridge 1.6 out    ← plastic wraps under here
```

- **Cord**: 1/8" or 3/16" shock cord ("bungee cord by the foot" at any
  hardware store), 5 ft, with a cord lock from the same shelf.
  The lip height and ridge are sized so the 3/16" fits with the plastic.
- **Plastic**: cut it **48 × 47 cm**: the 43 × 42 skirt (10 cm bigger
  than the deck each way, as before, plus the wrap over the lip) and a
  2 cm hem (`SKIRT_HEM`) each side.  Cut a 2 × 2 cm square out of each
  corner so the hems fold flat.
- **Making the cap (once, ~15 min)**: lay the sheet flat, lay the cord
  along one edge, fold 2 cm of plastic over it and tape the flap down its
  whole length with packing tape (a ruler along the fold keeps it
  straight).  Keep the channel loose: the cord must slide in it, because
  that is what gathers the corners.  Do all four sides; the cord crosses
  each corner notch bare.  Bring both ends out at **one corner**, through
  the cord lock (the corners have the most room inside the rule 3a box),
  and knot the tails.  Write FRONT on the hem.
- **First fit**: cap on with the cord slack, pull the cord lock until the
  hem is hand-tight against the wall, and leave it there.  From then on the
  cap just stretches on and off, and the lock stays put.
- **Tension**: the bag's pull on the skirt is small (bag pressure × depth
  ≈ 360–400 Pa with the tied skirt (§5.2, simulated) × 0.03 m ≈ 11–12 N
  per metre of edge; 12–17 with the two-hole skirt); the bowed
  sides turn a hand-tight cord into an equal ~7 N/m clamp everywhere
  (above) and the ridge takes the rest.  Put a strip of tape over the hem
  on race day.  (The old engraved
  tape groove is gone: a 0.28 relief on a bridged underside would print as
  mush; the tape goes round the lip wall instead, above.)
- **Stiffness**: the lip turns the 40 mm edge band into an L-section.
  Before it, the band was the floppiest part of the deck.
- **The lip is cut at each quarter seam** and the cord spans the gaps.
  Rule 3a: the ridge adds 1.6 mm each side, so the craft with skirt is
  393.2 × 383.2 (the assembly echo includes it).
- Mass: ~21 g.

### 9.1a Thin-spot audit

The prop deck's own rows (guard, stub wall, duct columns, `fan_duct`),
and the legacy deck's audit (printed as installed, bridged skin, bridge
direction 90), are `rs550/ENGINEERING_CHECK.md` §9.1a.  The blower deck prints top face
down: its skin and band are the first three layers, solid on the bed,
the half-ribs, ties and rib feet are left off, and its thinnest feature
is the 0.84 skin, asserted ≥ 3 layers.  The 1 mm deck marks are one layer
deep (`FIRST_LAYER_H`) with a layer added under them.


### 9.2 How it is built

- **Skin**: 0.84 mm, the first three layers on the bed, solid.  A 40 mm
  band round the edge is outside the grid (the edge dovetail keys are in
  it).
- **Ribs**: 0.9 × 10 mm triangle grid, closed by a rim round every edge
  of the rib zone; no half-ribs, side-band ties or rib feet (they only
  carried a bridged skin).  A 1.6 mm wall runs round the port from the
  lip bottom to the skin.
- **Deck joints — no screws.**  Every joint is held by **vertical dovetail
  keys** (`DT_*`): a solid 10 × 10 mm block straddling the joint, with a
  tail on one quarter and its socket on the other, cut straight through
  the block **and the skin**.  Because every layer has the same outline, a
  quarter goes on only one way — **lowered straight down** onto its
  neighbour — and once in, the joint cannot pull apart sideways.  Eleven
  keys, at the prop deck's places: the inner four on r 73 (`DT_DUCT_R`,
  deck depth on both decks; only the legacy duct ran them up its seams), the middle four (y = 100, y = −91,
  x = ±118) and the three edge keys (`DT_EDGE_IN`, 9 mm in), band-skin
  deep.  Owners alternate, so every quarter has both tails and sockets.
  The 1.6 × 10 mm seam ribs run along each inner edge and sit back to
  back; they are glued.  The centre joint's front end has no free band
  (the stick stand sits there), so it has no edge key; the stand, glued
  across it, ties it instead.
- **Assembly order is free**: lower front-right onto front-left,
  back-right onto back-left, then the front pair onto the back pair.  All
  joints slide vertically, so the last quarter can always go in.
- **Strength**: a PLA tail with a 4 mm neck, 10 mm tall, takes a few
  hundred newtons in tension before it shears.  The glue does the sealing
  and stops the keys working loose; the keys carry the load.
- **The port**: its guard plates run across the craft, so only the
  centre seam crosses them; each quarter carries its part of the port
  wall.

```
  plan view of a dovetail key (every layer, skin included, is the same)

          quarter A  │  quarter B
        ┌────────────┼────────────┐
        │        ╲▔▔▔│            │   10 × 10 block straddling the joint;
        │  tail ► ▏  │            │   A's tail (4 neck, 6 tip, 3 deep)
        │        ╱▁▁▁│            │   sits in B's socket, 0.2 clear all
        └────────────┼────────────┘   round.  Goes together only by
                     │                lowering A straight down onto B.
```

### 9.3 Build order

1. **Print `bdeck_fit_test`** (54 min, top face down) and screw the real
   `blower_cradle_low` onto it.  Drive the four M4 × 10 into the pilots
   (they should self-tap snug without splitting the columns) and slide
   the blower in: it should drop in with ~0.3 mm all round.  Lower each
   key pair onto each other: the dovetail should slide all the way down
   by hand with no wobble (too tight: `DT_CLR` **up** 0.05; wobbly:
   **down** 0.05).  Check the thrust-fan columns for both fans.
   Reprint the coupon, not the quarters.
2. **Print** the four quarters **top face down, no brim, no support** (a
   brim would web the port shut; the STLs are already the right way up).
   Hold each quarter up to a bright light: no pinholes in the skin.
3. **Dry-fit — no glue yet.**  On a flat table, top side up: hold
   front-left still and **lower front-right straight down** onto it until
   the skins are flush.  Same for the back pair.  Then lower the front
   half onto the back half.  If a key binds, do not force it: a light
   scrape of the tail's sides with a knife fixes one key; if they all
   bind, raise `DT_CLR`.
4. **Glue, in place.**  Wick **thin CA** into every dovetail and down
   every seam from the top: it runs into the 0.05 mm gaps by itself.
   Press the deck flat on the table while it cures.
5. **Tape every deck joint underneath** with clear packing tape, keeping
   it out of the port.  The underside is the lid of the air cushion: a
   leak here is lift lost.
6. **Skirt sheet.**  Print `skirt_cut_template.pdf`
   (`node tools/skirt_cut_template.js --config skirt_cfd/template_tied_blower.json`)
   at actual size and cut the **3 mil LLDPE** sheet to it: the deck edge
   + 75 mm, R85 corners (R89 if cut by hand), FRONT marked.  The template
   also marks the pad, its four screw points and the six air holes.
7. **Skirt holes and the tied centre — do not skip this.**  Sheet still
   flat: cut 6 × Ø28 ± 0.5 at the template's marks (r 95) with an OLFA
   circle cutter set to 14 mm radius, and prick the four screw points.
   Lay `skirt_pad` on the outside face over its outline, arrow to the
   front, and tape its rim down with clear packing tape.  No tape
   patches.  (Without the template, `skirt_gauge` on the pad's centre peg
   traces the same six holes.  The untied P50 skirt's 19 holes and
   `skirt_hole_template.pdf` page 1, the two-hole blower skirt, are
   superseded.)  These holes are where the cushion air escapes under the
   craft: **a bag with no holes inflates but lifts nothing**, which is
   exactly what a first build that skips this step does.  Then deck
   upside down, sheet over it, the pad over the four pillars: drive an
   M4 × 10 through each boss and the sheet into its pillar (snug, it
   self-taps).  Last, wrap the sheet up the wall and over the ridge and
   tape it with 30 mm tape (18.5 mm onto the top face), in SKIRT_SPEC's taping
   order (§9.1b).  Run a finger round the wall: tape over plastic over
   the ridge everywhere, no loose edge for the bag to lift.
8. Flip it.  **Set both low cradles on the skin over their columns
   (`blower_cradle_low` at the centre, `tfan_cradle_low` or the 120 at the
   back, inlet to the front) and drive 4 × M4 × 10 into each, snug, not
   tight.**  No glue: they come out for service.  Then the foam strips and
   the fans, which slide into their cradles with no screws (§8.7, §8.8;
   the header's build orders).  Tape the packs at `PACK_POS` and the
   switches down (§8.5); trays, bin and stand glued or foam-taped onto the
   skin.  Trim the centre of mass on a pencil (§5.5).

### 9.4 Checks

| Check | How | If it fails |
|---|---|---|
| Fit | `bdeck_fit_test`, before the quarters | dovetail too tight → `DT_CLR` **up** 0.05, wobbly → **down** 0.05; a pilot that splits its column → drill it out a little |
| Skin airtight | hold each quarter up to a bright light before assembly: no pinholes (the skin is solid, so expect none) | tape the spot underneath, inside the bag |
| Deck joints airtight | float the craft and run a damp finger along the seams; the fan note changes if a joint is open | more tape underneath |
| Blower seal | bench, skirt off: a wet finger round the cradle's foot (§8.7) | press the foam strips' ends together or add a scrap |
| Bag and footprint | `skirt_cfd/SKIRT_SPEC.md` §4: manometer, footprint, ride height, drift and current against the spec's figures (simulated: bag ~360–480 Pa, deck top ~61–70 mm, ~1.8–2.8 A) | if it drags on a tired pack, open the six holes from Ø28 to Ø30, no further |
| Startup inflation | craft on the track, fan on: the bag must inflate and the craft lift within ~2 s | check the six holes are cut and the tape lap is sealed |
| Flat | the assembled deck lies flat on a table with no rocking | check during the dry fit; glue with the deck pressed flat on the table |
| Size | 330 × 320 mm assembled; ~358–363 × 349–353 floating expected (simulated; 393.2 × 383.2 at `SKIRT_OVER` = 30) | rule 3a margin is there, ±1 mm is irrelevant |
| Finger guard | the 3/8" dowel at the blower inlet and both thrust-fan faces, with `blower_guard` and `tfan_guard` on | 6.5 mm openings in the model (§4); **try it on the printed guards**, and that neither guard lifts off in a run |


## 10. Buffer and efficiency review (2026-11-07)

A pass over the race build looking for lift margin, time-score margin and
a simpler procedure, each idea checked against the rules sheet, the
datasheets and the models by independent reviewers.  What survived is
folded into the sections above; this is the list, so nobody re-derives
the rejected ones.

**Kept (free, procedure only):**

1. **Charge on race morning, gate by voltage** (§8.5).  One full charge
   timed to end just before impound; ≥ 13.3 V open circuit races,
   < 13.0 V takes the spare.  About 1.7 % of pressure per 0.1 V.
2. **The start position is a score lever** (§5.5).  Timing starts at
   the dowel, the craft may start anywhere behind the line, and the 3 s
   window of rule 4i allows a run-in of up to 4.5·a.  Worth ~1 pt per cm
   of spread, so calibrate and race from the same ruler-measured
   position.
3. **Run-2 rule for the fan** (§8.8): the card whose chart time is
   TT × (TT ÷ t₁).  The nozzle's d₂ rule assumed thrust ∝ weight and
   does not apply.
4. **Two skirt holes, then open them** (§8.7).  With the slot sealed the
   blower has ~+39 % pressure margin on a tired pack; that surplus is
   ride height, and the way to spend it is to open the two holes toward
   Ø28, not to cut more.
5. **Measure the puff in a 400 mm square, fresh and tired** (§6 step 4,
   §9.1b).  The sheet bounds the puff at ~17–20 mm; expect ~370 × 360
   floating, so rule 3a has ~28 mm in hand and the file's 30 mm is safe.
6. **Bench voltage gate for the blower** (§8.5; RECOVERY_PLAN step 2):
   ≥ ~11.3 V at the blower's leads with the skirt on is healthy.


**Superseded since (2026-12-05):** the untied P50 skirt replaced item 4
(two holes opened toward Ø28), and the tied centre replaced P50 the same
day: six holes on r 95 (Ø25 at first, Ø28 since) round `skirt_pad`, screwed to the deck's four
pillars (§5.2, §8.7; simulated only).  Item 5's ~370 × 360 is now
~358–363 × 349–353, simulated (§9.1b).  The low cradles took 85 g off the craft and removed
the fans' guards; `blower_guard` and `tfan_guard` put them back the same day
for 40 g (§4).  The shutter cards gave way to the swiss-cheese cards, and
the thrust-fan model is theirs now (§8.8).  The manometer rejected below is back: the float
test reads the bag pressure with one (SKIRT_SPEC §4, §6 step 3).

**Corrections made in this pass:** the blower is rated 3.30 A / 39.6 W
(3.96 A is Delta's maximum for a unit and the figure on its label, §8.7) and weighs ~295 g (Delta's sheet for the
VH/SH/EH/GH family; the 230 g some listings quote is the lower-power
L/M/H/HH family's sheet, a different fan); `G_DECK` is 227 g from the sliced bdeck set
(the prop deck is 309; 232 / 314 since the slot was filled in); the §8.7 table still carries the retired nozzle
card's leak, so the race build runs ~510 / 430 / 355 Pa, not
370 / 315 / 250; the thrust fan's 1.0 N / 3.1 s was the fan without its
window (0.34 N / 5.5 s open) and its table was at 2.2 kg (now 2.73);
the §5.1 budget counted the cage and left out the blower, so the race
build is ~2.73 kg, not 2.63, and the pressure threshold is ~240–255 Pa
(the 174 Pa puffed-footprint bound is optimistic); the start-line
paragraph assumed the skirt on the line, which 4l does not allow (fully
behind it: the default is now 2.5 cm line-to-dowel), and ignored the
run-in.

**Skirt attachment (same day):** the skirt is taped to the lip wall, not
the shock-cord cap (§9.1b, §9.3 step 6); the lip geometry is unchanged.

**Checked by a second, independent pass (35 agents, same day):** 30
findings against this review, 27 confirmed and fixed above: rule numbers
(4g, 4j), the start position (4l), the third-pack margin, the §5.3 need
row, the §4 puff row, the port history in §8.7, the jet-area wording and
the 10.4 V leftovers in §8.8, the bag-versus-cushion wording in §5.2 /
§8.7 / §9.1b (the cushion sits at the weight, the bag ~170–320 Pa above
it), the Delta 230 g explanation, and the stale comments in the .scad
header and knobs.  Rejected: the puff-bound rounding, the G_DECK key
double-count and the six-hole sentence.

**Slicer only, not applied:** both cradles at 2 walls instead of 3 save
about 16 g and 14 min.  It was safe while the fan screws clamped through
the plates; since the fans slide in (2026-11-07) the walls carry them
alone, and 16 g is 0.6 % of the craft: keep 3.

**Rejected, and why:**

- *A bigger deck* (more cushion area): the last lever, after the puff is
  measured and the holes opened; both the quarters and the sheet change.
- *Lighter packs, a third pack aboard, packs in parallel*: the 2 A cells
  are already at their limit; a third pack is +255 g for no lift and has
  no spot that keeps the balance (§5.5); parallel only if the lift pack runs hot.
- *A thinner 92 × 25 thrust fan*: cannot reach TT 6.  *Lower ribs, cheek
  window changes, thinner trays, nylon screws*: grams, not margin.
- *Gaskets, a manometer, a parallel bus, rail trim*: complexity for
  nothing measurable.
- *Shedding nickels for lift*: only on the day, 20 at a time from the
  bin, 10 from each slot (§6 step 3); never tape them (rule 4g).

**Closed 2026-12-05:** the shutter set topped out at 50 mm, ~7.3 s
timed, and TT 6 had no card.  The ten swiss-cheese cards run from 18 s to
~6.1 s in the model, in even steps, and no card gives ~5.5 s (§8.8).  **Still open:** all
of that is the model; nothing is printed or timed.
