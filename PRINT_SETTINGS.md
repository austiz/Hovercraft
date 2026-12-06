# Print settings

SUNLU PLA+ 2.0 black in AMS slot 4 (Bambu's own "SUNLU PLA+ 2.0 @BBL X1C"
preset, which covers the P1S: 220 °C, 55 °C bed, 22 mm³/s), 0.4 mm nozzle, Bambu
"0.28mm Extra Draft": 0.28 mm layers on a 0.20 mm
first layer for everything (`slice_all.ps1` sets both for every part, and
the .scad is drawn to that grid: `FIRST_LAYER_H`, `LAYER_H`).  Anything
that holds air over a bridge (the deck skin, the band, the cradle bases)
is at least 3 layers, 0.84 mm: the bridge layer is porous, the two over it
close it.  Every STL is already
oriented the way it prints: import it, do not rotate it.  All sizes are
millimetres at 1:1; nothing needs scaling.

Grams and times are Bambu Studio's, from `slice_all.ps1` on the P1S
(`sliced\summary.json`), for all the copies listed.  The two foam-board
parts are not sliced: their numbers are rough.  The table was sliced with
Bambu PLA Basic.  PLA+ 2.0 is about 2 % lighter (1.21 g/cm³ vs 1.24) and
prints in about the same time (2026-12-05: bdeck_fl 51.5 g 1 h 12 vs 52.5 g;
tfan_cradle 71.6 g 2 h 20 vs 73.1 g 2 h 18).  Run `slice_all.ps1` for any
part's exact PLA+ figure.

| Part | Qty | Walls | Infill | Supports | Sits on the bed | Size (mm) | ~g | ~time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| fan_tube | **0** (foam deck only) | 3 | 15 % | none | flange | 164 × 164 × 50 | ~85 | ~4 h | **Only for the foam-board deck** — the printed prop deck's duct is `fan_duct` (below). Brim 3–5 mm: a big flat ring likes to lift at the edge. The nut pockets on the lug tops must come out clean; check a nut drops in before assembly. |
| fan_cage | 1 | **4** | **40 %** | none | flat, hub up | 160 × 160 × 15.7 | 58.1 (PLA+ 2.0) | 1 h 28 (PLA+ 2.0) | **Backup prop deck only** (the race build's blower needs no cage). Carries the motor and is the safety guard. It bolts onto `fan_duct`'s six lugs with M3 × 10 into trapped nuts. Ø160 since 2026-12-05 (it follows the Ø132 bore; a Ø164 cage printed before does not fit the new duct). The bellmouth ring on top needs no support (45° underside, open to the outside); the six holes through it are driver access to the lug screws. Counterbores are on the bed side; the 3.3 mm hole above each is a short bridge, fine. 4 mm outer brim (slice_all sets it): a 160 mm disc likes to lift at the edge. |
| fan_cage_hs390 | 1 | **4** | **40 %** | none | flat, hub up | 160 × 160 × 15.7 | 58.3 (PLA+ 2.0) | 1 h 28 (PLA+ 2.0) | **Only if you fly the HS390** (rs550/ENGINEERING_CHECK §8.6): the same cage with its hub drilled for 2 × M2.5 at 16 mm. Measure your motor's screw spacing first and set `HS_BOLTS`. |
| fan_guard | **0** (foam deck only) | 3 | 15 % | none | flat, nubs up | 150 × 150 × 7 | ~28 | ~1½ h | **Only for the foam-board deck** — the printed deck quarters have the guard grid built in. |
| nickel_tray | **2** | 3 | 15 % | none | flat | 53 × 91 × 16 | 46.6 (both) | 1 h (both) | Now with snap-dimple recesses in the outer walls for the tray_bar. |
| tray_bar | **3** (2 + spare) | 3 | 15 % | none | **on its side** (as exported) | 57 × 25 × 10 | 7.7 (three) | 18 min (three) | Snap bridge over each tray's rolls: a 22.5 mm roll pivots out over the 14 mm wall at ~9.5° of tilt; the bar caps the rise at ~3 mm (rule 4j: anything off the craft is ×0.8, and fallen nickels stop scoring). Layers run through the snap legs — do not re-orient. |
| coin_bin | 1 | 3 | 15 % | none | flat | 53 × 47 × 16 | 13.8 (PLA+ 2.0) | 24 min (PLA+ 2.0) | **Two 41 mm slots, 20 loose nickels on edge in each** (20 coins + 2 mm play; since 2026-12-05 the half roll is unwrapped too), four Ø10 floor bores, snap dimples for the lid. At 45.8 mm deep it fits on the centreline of both decks, between the lift fan and the stand (`BIN_POS`), where its 40 nickels balance the thrust fan. A bin printed before (54.8 mm deep, one 50 mm slot) still fits the blower deck at the same spot, 4 mm further back; only the RS-550 deck needs the short one. |
| bin_lid | **2** (1 + spare) | 3 | 15 % | none | plate down, legs up (as exported) | 59 × 46 × 21 | 11.0 (both; PLA+ 2.0) | 25 min (both; PLA+ 2.0) | Fits the 45.8 mm bin only (reprint it with the bin). Windowed snap lid over both bin slots: no window passes a nickel, the supervisor counts cargo through them or pops the lid in two seconds. |
| stick_stand | 1 | 3 | 20 % | none | base | 46 × 56 × 38 | 12.3 | 25 min | The base narrows to a 32 mm neck where it crosses the deck edge. The deck skin is smooth now, so nothing stops it sliding yet: glue it, until a locating layer goes on top of the skin. The set-screw hole is a horizontal 2.9 mm hole (prints ~2.6, a normal M3 tap fit); run an M3 screw through it once to clear it. |
| wear_pad | **backup skirt only**: 4 (1 + spares) | 2 | 15 % (all skin) | none | flat, chamfer down | 140 × 140 × 0.5 | 36.6 (four, two plates of two) | 56 min (four) | **RS-550 backup skirt only**: the race build's tied centre uses `skirt_pad` instead (below). The foot on the outside of the bag, taped on. Two layers, like a milk jug; the chamfered edge goes toward the track. Pads abrade fast on plywood/rough tracks (the MI/PA states lesson) — spares ride the impound box. |
| skirt_posts | **only if needed**: 1 plate (four posts) | **4** | **40 %** | none | **foot down** (as exported) | 54 × 54 × 31 | 17.4 (four; PLA+ 2.0) | 0 h 38 (four; PLA+ 2.0) | **Only for a bdeck quarter printed without its skirt pillar** (before 2026-12-05). The quarters now carry the pillars themselves (see their row), so a new deck does not need this plate. For an old quarter, one post stands in for the missing pillar: its six-finger head presses onto the rib crossing nearest the centre (27.5 mm off the centre seam, on the first rib row out), 6 mm of rib in a 1.1 mm slot (`SKP_SLOT_W`, 0.1 per side), with a drop of CA. Its foot ends at the same height as a pillar (25 mm below the ribs, `SKP_DROP`) and takes the same M4 × 10 in the same 20 mm pilot, so one pad fits a deck with both. The press fit is not bench-tested, and the pad's screws pull on it every time the craft is lifted by its skirt: glue it (CA into the slot), don't rely on the press fit. No brim, no supports. |
| skirt_pad | 1 (+ spare) | 3 | 40 % | none | **flat face down, bosses up** (as exported) | 140 × 140 × 4.6 | 12.9 (PLA+ 2.0) | 0 h 24 (PLA+ 2.0) | **The tied skirt centre, blower deck** (new 2026-12-05; simulated, not bench-tested). On the outside of the sheet: `wear_pad`'s disc with a Ø16 boss under each screw (the washer; the heads sit in the counterbores), a centre peg and two index discs. *Optional, untested:* `SKPAD_GLIDE = true` gives Ø23 bosses with a 1 mm pocket for a 20 mm (3/4") self-adhesive PTFE furniture glide (pad ~17 g, 0 h 29; then pan or button-head screws); the exported STL is the plain pad. Flat face against the sheet, raised arrow to the craft's front. **4 × M4 × 10** go through the bosses and the sheet into the four pillars under the quarters (snug: they self-tap, ~8.7 mm into the pillar). Its four holes are the marking template for the screws. At rest the craft stands on the four bosses; in flight the flat pad was 20.2–24.4 mm off the floor in every tied simulation (the bosses leave ~16 mm of that; with glides ~11 mm; asserted ≥ 5 mm). Tape its rim to the sheet. |
| skirt_gauge | 1 | 2 | 15 % (all skin) | none | flat | 116 × 30 × 1.2 | 2.9 (PLA+ 2.0) | 0 h 11 (PLA+ 2.0) | Drops over the pad's centre peg and one boss or disc (print it with the same `SKPAD_GLIDE` as the pad: its boss hole follows the boss); trace inside its ring for an air hole, six times round. Drawn for 6 × Ø28 at r 95 (`SK_HOLE_D`, `SK_HOLE_R`): if the hole size changes, re-export and reprint it (a hole can be cut bigger later, not smaller). |

| **Printed deck, backup** (the RS-550 prop deck, redrawn 2026-12-05 with its duct as a separate part; rs550/ENGINEERING_CHECK §9). Its fit test, `deck_fit_test`, is archived: `bdeck_fit_test` settles the keys and columns for both decks | | | | | | | | | |
| deck_fl, deck_fr, deck_bl, deck_br | 1 each | **3** | 15 % | **NONE — auto support OFF** | **top face DOWN** (as exported; `DECK_TOP_DOWN`), like the blower deck | 170 × 165 × 10.8 | 51–54 each (fl 51.2 / fr 50.8 / bl 54.1 / br 54.3; PLA+ 2.0) | 1 h 20 – 1 h 34 each (PLA+ 2.0) | **The blower deck's quarters with a round bore instead of the port**, and the same settings (slice_all's `$bdeck`). The top face carries the same engraved outlines and labels (`DECK_MARKS`; the duct's foot ring and ears instead of the cradle's outline). The skin is the first three layers, solid on the bed: no bridge in it, airtight by construction. **The bottom guard is built in, flush with the top face**: seven 6.5 mm ring slots, 3 mm thick, the outermost ending on the Ø132 bore wall; it starts on the bed, so **no brim** (a brim would web it shut). Under it a 2.4 mm stub wall rings the bore to deck depth. **Four Ø10 columns with M4 pilots** stand on the diagonals (r 72.4), one per quarter, for `fan_duct`'s ears; the 1 mm caps over the pilots are the only bridges, at the very top. No half-ribs, band ties or rib feet (they only carried a bridged skin). The back quarters have both thrust fans' screw columns (inner pair x ± 56 for the 92, outer pair x ± 70 for the 120), 13.8 mm forward of the old slot centre (the cage ring and the duct's foot stop the cradle there), so the cradle's base ends 4.6 mm short of the skirt tape's lap (18.5 mm in from the edge; as on the blower deck, no line is engraved there). **No screws between quarters, no jigsaw tabs**: 11 vertical dovetail keys, all deck depth; lower each quarter straight down onto its neighbour, then wick thin CA in. After printing, hold the quarter up to a light and probe the grid with a pencil (~7 mm): nothing may reach through (rule: a 3/8" dowel must not reach the prop). **Measure the propeller across its tips before printing**: the bore, these columns and the cage are drawn for a 127 mm propeller with 2.5 mm round it (`TIP_CLR`); over 128 mm, raise `TIP_CLR` and re-export the quarters, `fan_duct` and `fan_cage` together. (The legacy deck with the duct built into the quarters, `DUCT_SPLIT = false`, printed top face up at 170 × 165 × 61, 79–84 g and ~2 h each with slice_all's `$deckLegacy` bridge settings.) |
| fan_duct | 1 | 3 | 15 % | none | **foot down** (as exported) | 156 × 143 × 50 | 54.6 (PLA+ 2.0) | 1 h 13 (PLA+ 2.0) | **The propeller's shroud, one piece** (new 2026-12-05; before, the duct was printed in four pieces as part of the quarters). Ø132 bore, 1.6 mm wall, 50 mm tall: round and seamless, which is what lets the propeller run 2.5 mm off the wall instead of 4.5. A foot ring (to r 71.6) sits flat on the skin round the deck's guard, and four ears on the diagonals take **4 × M4 × 10** down into the deck's columns (snug: they self-tap, 7 mm into the deck). Six lugs at the top (0° + 60° steps, clear of the ears) have pockets for M3 nuts; check a nut drops into each before assembly. The lugs' leaning fins print without supports. **No supports, no brim.** Screw it down **before** the cage goes on (the cage's rim covers the ear screws), then run ~45 cm of clear tape round the foot: the joint is dry, and it is where duct air could get out sideways. Measure the propeller first (see the quarters' row). |
| **Blower deck: the race deck, the latest design** (Delta BFB1212GH in the low-profile cradle; ENGINEERING_CHECK §8.7) | | | | | | | | | |
| bdeck_fit_test | 1 | 3 | 15 % | **none** | **top face DOWN** (as exported), like the quarters | 188 × 74 × 10.8 | 24.4 (PLA+ 2.0) | 0 h 54 (PLA+ 2.0) | **Print this, and `blower_cradle_low`, before the quarters.** Two coupons cut from the real race deck plus four key halves. **Port coupon**: the blower port with its guard plates and the four Ø10 columns with M4 pilots under the cradle's ears. Screw the real `blower_cradle_low` on with 4 × M4 × 10 (snug: they self-tap), check its port lines up with the deck's with no lip, then stick on the foam strips and slide the blower in (0.3 mm all round: no binding, no rattle). **Column coupon**: the back-left screw columns for both thrust fans (the 92's and the 120's). Drive an M4 × 10 into each column: snug, no splitting. **Key pairs**: both halves of an outer dovetail key and of the back edge key (with the lip). Lower one half straight down onto the other: it should go in by hand with no wobble. Too tight → raise `DT_CLR` 0.05; wobbly → lower it. Then re-export and print the quarters. **The coupons carry a sample of the deck's engraved marks** (the cradle's outline and BLOWER on the port coupon, a corner of the thrust fan's outline on the other): check the letters are readable and the lines are clean before printing the quarters. Same settings as the quarters (`$bdeck`): no brim, no supports. |
| bdeck_fl, bdeck_fr, bdeck_bl, bdeck_br | 1 each | **3** | 15 % | **NONE — auto support OFF** | **top face DOWN** (as exported; `DECK_TOP_DOWN`) | 170 × 165 × 35.8 | 54–58 each (fl 54.8 / fr 54.2 / bl 57.7 / br 57.8; PLA+ 2.0) | 1 h 29 – 1 h 41 each (PLA+ 2.0) | **The skin is the first three layers, solid on the bed** (0.20 bottom, 0.48 solid, 0.76 top: no bridges in it, so it is airtight by construction and the top face comes out bed-flat). **The top face is the craft's map** (`DECK_MARKS`, 2026-12-05): a 1 mm outline and a label for every part, the quarter's name and FRONT, engraved one layer deep (gaps in the first layer) with a layer added under each mark, so the skin stays three layers; it costs ~0.6 g and ~12 min a quarter. Leave the slicer's first-layer settings alone; nothing to fill or paint. Everything rises from it: ribs, lip (its 45° chamfer and ridge print last, at the top), port wall, screw columns (the 1 mm caps over their M4 pilots are the only bridges, at the very top) and the dovetail keys. **One Ø12 pillar per quarter stands 25 mm above the ribs** (`SKP_DECK`, 2026-12-05; it is why the print is 35.8 mm tall): the tied skirt centre's `skirt_pad` screws into the M4 pilot in its end, which is flared to Ø16. The pilot is 20 mm deep (`SKP_PILOT`), twice what the M4 × 10 uses: the pad comes off at every skirt change, and when a thread wears out an M4 × 16 bites fresh plastic further up. It is on the rib crossing nearest the craft's centre and prints without support; it is the last thing printed, alone, so let the quarter cool on the bed before pulling it. **No brim** — the port's guard plates sit at the top of the port and start on the bed; a brim would web the port shut. No bridge settings needed (slice_all's `$bdeck`). The half-ribs, side-band ties and rib feet of the prop deck are left off: they only carried a bridged skin. Every key and the lip are the same, and the skin is smooth; the duct and round guard are replaced by a 61 × 29 port straight through the centre (the blower's 60 × 26.7 outlet, 0.5 mm bigger each way and allowing for its off-centre walls) (1.6 mm wall round it, 1.2 × 6 guard plates 7 mm apart across it, flush with the top face, their downstream edges chamfered 0.4), and four Ø10 screw columns with M4 pilots under its ears. The back quarters have no nozzle slot: the skin under the thrust fan cradle is solid, with eight more Ø10 columns, four for each thrust fan (inner pair x ± 56 for the 92, outer pair x ± 70 for the 120, both 15 mm forward of the old slot centre), so either cradle screws straight down. The outer 18.5 mm, where the skirt tape laps on, is left bare: no line marks the tape's edge (`TAPE_MARK` off, 2026-12-05). Print `bdeck_fit_test` first. |
| blower_cradle_low | 1 | 3 | 15 % | none | **base down** (as exported) | 124 × 62 × 45 | 43.8 | 0 h 52 | **The race cradle** (since 2026-12-05; the tall `blower_cradle` is archived). The tall one's base, port, ears and M4 × 10 screws, same foam strips, but the walls stop 40 mm up the blower (`BLW_LOW_H`, a third of it) and the front cheek is an open Ø80 scallop round the inlet: nothing of the cradle in front of it. Solid end walls. No supports, no brim. **Its finger guard is `blower_guard`** (next row; a stock 120 mm wire grille does not fit: the blower's lower mounting hole and the grille's rim sit inside the cheek, 0.3 mm off the face). |
| blower_guard | 1 | 3 | **100 %** | none | **plate down** (as exported), the strap standing | 79 × 103 × 43 | 20.2 (PLA+ 2.0) | 0 h 35 (PLA+ 2.0) | **The blower inlet's finger guard** (rule 3f-i; new 2026-12-05, not yet printed). A 4 mm plate of 6.5 mm slots whose round lower end drops into the cradle's Ø80 scallop, on a strap that goes over the blower's top and hooks down its back with a 45° barb. No screws: it lifts off like the blower. Put it on after the blower is in, and check with the 3/8" dowel that nothing reaches the wheel. No supports, no brim. |
| **Thrust fan** (low-profile cradles; instead of the nozzle and its cards: Wathai 92 × 38 or 120 × 38 case fan, not decided yet, the deck takes both; ENGINEERING_CHECK §8.8) | | | | | | | | | |
| tfan_cradle_low | 1 | 3 | 15 % | none | **base down** (as exported) | 128 × 64 × 34 | 40.5 | 0 h 54 | **The race thrust cradle for the 92 mm fan** (since 2026-12-05; the tall `tfan_cradle` is archived). It sits on the skin 15 mm forward of where the nozzle stood, its back edge 5.8 mm short of the skirt tape's lap, and four M4 × 10 screw it down through its end flanges into the back quarters' inner pair of columns (x ± 56). The fan slides straight down, 0.3 mm clear: no screws through it. The box is 31 mm tall (`TF_LOW_H`, a third of the fan) and both faces are open Ø88 scallops: only the frame's two bottom corners are held. The card guide is what is left of it at the two front corners: a swiss-cheese card stands in it on the base, flat against `tfan_guard`'s front plate, and covers the whole inlet. No supports, no brim. **Its finger guards are `tfan_guard`** (below): a stock 92 mm grille's rim and the fan's two lower holes sit inside the cheeks |
| tfan120_cradle_low | 1 | 3 | 15 % | none | **base down** (as exported) | 156 × 64 × 43 | 54.0 | 1 h 09 | **The race thrust cradle for the 120 mm fan, a Wathai 12038** (as `tfan_cradle_low`; the tall `tfan120_cradle` is archived): the box is 40 mm tall, a third of the fan, both faces open Ø116 scallops, a card stands in the corner guides (cards are 118 wide: `TFAN = 120` with `tfan_card`). Its base is 156 × 64 with its own four M4 × 10 (x ± 70.15, y ± 22): the back quarters' outer pair of columns. The fan's opening and hub are scaled off the listing photo: measure the fan first. Its finger guards are `tfan120_guard`. No supports, no brim |
| tfan_guard | 1 | 3 | **100 %** | none | **strap down** (as exported: upside down), both plates standing | 87 × 45 × 93 | 20.5 (PLA+ 2.0) | 1 h 08 (PLA+ 2.0) | **The 92 mm thrust fan's finger guards, both faces in one part** (rule 3f-i; new 2026-12-05, not yet printed). Two 3 mm plates joined by a strap: a U that drops over the fan's top, each plate's round lower end in the cradle's Ø88 scallop. The back plate has 6.5 mm slots; the front one is a honeycomb, 6.5 mm across each cell with 1.2 mm walls, on the same lattice as the cards' holes, so a card lies flat on it with every hole in front of its own cell. No screws. The cell tops are 3.75 mm bridges and the slot ends 6.5 mm ones: no supports, no brim. Check both faces with the 3/8" dowel. |
| tfan120_guard | 1 | 3 | **100 %** | none | strap down, as `tfan_guard` | 115 × 45 × 121 | 32.5 (PLA+ 2.0) | 1 h 45 (PLA+ 2.0) | `tfan_guard` for the 120 mm fan (Ø116 scallops). Print it only with `tfan120_cradle_low`. |
| tfan_cards | 1 batch (cards 1–4) | 3 | **100 %** | none | lying flat, head up, numbers up | 214 × 198 × 8 | 90.5 (four, ~23 each; PLA+ 2.0) | 2 h 44 (PLA+ 2.0) | **The swiss-cheese throttle cards, numbered 1 to 10** over three plates: 1 is the slowest, 10 the fastest, and each number up takes the same time off the run (~1.3 s in the model, 18 s down to ~6 s). Every card has the same 90 round holes over the fan's blades, one in front of each cell of the guard's honeycomb; only the hole size changes (`TF_CARD_SET`: 3.28 mm on card 1 to 6.5 mm on card 10). The number is engraved big on the face (it faces the front with the card in) and small on top of the head, both the right way round; the 6 and the 9 have a bar under them. **Same settings and orientation for every card**: 0.1 mm of hole is ~0.2–1 s, and the slicer's hole compensation has to be the same on all of them. Most of the time is the 360 small holes. After the first track test, `node tools/tfan_model.js --fit` re-spaces the sizes from your times: reprint all three plates then. |
| tfan_cards_b | 1 batch (cards 5–8) | 3 | **100 %** | none | as `tfan_cards` | 214 × 198 × 8 | 84.9 (four; PLA+ 2.0) | 2 h 42 (PLA+ 2.0) | Cards 5, 6, 7, 8. |
| tfan_cards_c | 1 batch (cards 9, 10) | 3 | **100 %** | none | as `tfan_cards` | 214 × 96 × 8 | 36.6 (two; PLA+ 2.0) | 1 h 20 (PLA+ 2.0) | Cards 9 and 10, the fastest two. |
| tfan_zero | 1 | 3 | 100 % | none | flat | 104 × 96 × 8 | 24.5 (PLA+ 2.0) | 0 h 30 (PLA+ 2.0) | No holes: shuts the inlet for the drift test. Its label is "0". |

**Do not print** `mockup_assembly.stl`: it is the whole craft as one view-only
model (`stl/` has the race build, `rs550/stl/` the RS-550 backup).

The RS-550 backup build's STLs (`fan_duct`, `fan_cage`, `fan_cage_hs390`,
`deck_fl` … `deck_br`) are in `rs550/stl/`, not `stl/`.

## Archived parts

Retired on 2026-12-05, when the low-profile cradles became the race build.
They still render from the .scad, and `export_stl.ps1` writes them to
`archive\stl\` (the v1 nozzle set to `archive\stl\v1\`), not `stl\`;
`slice_all.ps1` still slices them.  Figures as they were (PLA Basic).

| Part | Qty | Walls | Infill | Supports | Sits on the bed | Size (mm) | ~g | ~time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| nozzle (v2, card guide) `archive\stl\nozzle.stl` | 1 | 3 | 15 % | none | flange | 128 × 64 × 64 | 69.8 | 1 h 24 | The 46 mm exit has a 45° roof so it prints without supports. The card guide channel is open at the top. Thick bridges on: the box roof and the flange are bridges that hold air. |
| plates = cards (v2) `archive\stl\plates.stl` | 1 batch | 3 | **100 %** | none | lying flat, head up | 154 × 200 × 8 | 63.7 | 1 h 20 | **Same settings and orientation for every card, always.** Consistency between cards is what makes the speed calibration repeatable. Needs a 220 mm bed; on a 180 mm bed set `PLATE_BATCH` to 4 cards (2 × 2). |
| plate_test (v2) | 1 | 3 | 100 % | none | flat | 154 × 132 × 8 | 34.0 | 45 min | Print first and check all three drop freely into the guide. |
| plate_zero (v2) | 1 | 3 | 100 % | none | flat | 74 × 63 × 8 | 12.4 | 19 min | The no-hole card for the drift test. |
| **v1 set, press-fit** `archive\stl\v1\` | | | | | | | | | The alternative being compared on the track. |
| nozzle (v1) | 1 | 3 | 15 % | **everywhere** (or painted on the socket bore and box roof) | flange | 128 × 64 × 64 | 72.4 | 1 h 36 | The roof of the 50 mm seat is the sealing surface and sits above solid floor, so "touching build plate" supports never reach it. No support under bridges (`bridge_no_support`): they span clean on their own. |
| plates (v1) | 1 batch | 3 | **100 %** | none | flange down | 192 × 158 × 6 | 75.9 | 1 h 30 | Same settings for every plate: the boss diameter is the seal. |
| plate_test / plate_zero (v1) | 1 each | 3 | 100 % | none | flange down | 192 × 76 × 6, 60 × 76 × 6 | 44.8 / 18.2 | 53 / 22 min | All three plates should push in with the same firm feel. |
| templates | 1 | 2 | 15 % | none | flat | 144 × 194 × 2 | 11.7 | 22 min | Optional. Trace the inside edges. |
| deck_fit_test | 1 | 3 | 15 % | **none** | top face DOWN (as exported) | 74 × 99 × 10.8 | 8.9 (PLA+ 2.0) | 25 min (PLA+ 2.0) | The backup prop deck's coupons, **optional**: its keys and thrust columns are the blower deck's, so `bdeck_fit_test` already settles `DT_CLR` and the M4 fit for both decks. One of `fan_duct`'s screw columns with its piece of the bore wall and guard (drive an M4 × 10 in: snug, no splitting; probe the guard slots with a pencil), an outer dovetail key pair, the back edge key pair with the lip, and one thrust-fan screw column. All print top face down on their own skin, same settings as the quarters. (With `DECK_SOCKETS` on it adds the tray and stand pocket coupons; with `DUCT_SPLIT = false`, the old duct seam, top face up, 88 × 99 × 61.) |
| blower_cradle | 1 | 3 | 15 % | none | **base down** (as exported) | 124 × 62 × 125 | 97.6 | 1 h 55 | The box the blower stands in, on its outlet edge, 0.3 mm clear of it all round (as `tfan_cradle`): a 3 mm base with a port that is the blower's 60 × 26.7 outlet at its top face and flares to the deck's 61 × 29 port at its bottom (no lip in the jet; the flare is under 45°), four screw ears, a 7.8 mm front plate with a Ø80 slotted window over the Ø76 inlet (5 mm off centre, as the inlet is), a plain 1.6 mm back cheek, 1.6 mm end walls, its top ~124 mm above the deck. Nothing inside the box and no screws through the blower: it slides straight down and its weight holds it on four strips of 3 mm foam tape that ring the port on the base's top face (ENGINEERING_CHECK §8.7). Plates rise straight off the base; the slots are 6.5 mm bridges: **no supports, no brim**. Hardware: 4 × M4 × 10 (ears into the deck), ~35 cm of 3 × 3 mm closed-cell foam tape, ~40 cm of clear tape round the base's foot (it sits dry on the skin: that joint is where duct air could get out sideways). |
| tfan_cradle | 1 | 3 | 15 % | none | **base down** (as exported) | 128 × 64 × 95 | 73.1 | 2 h 18 | The fan stands on its edge in it, inlet to the front. The base is the nozzle's flange outline; it sits flat on the smooth skin 15 mm forward of where the nozzle stood (7.5 on the prop deck, where the duct's seam key stops it), its back edge 5.8 mm short of the skirt tape's lap (on the prop deck 1.7 mm over it: stop the tape at the cradle there), and four M4 × 10 screw it down through its end flanges into the deck's inner pair of columns. The skin there is solid (no slot) and the base is flat underneath. Plates and 2 mm end walls rise straight off the base; the slotted guard windows are 6.5 mm bridges, the end-wall windows have 45° gable tops (no flat bridge): **no supports, no brim**. The 3.4 mm base prints as 3.28 (a bridge and three layers over it). The card guide on the inlet face is open at the top. The fan slides straight down into it, 0.3 mm clear all round: no screws through the fan. Hardware: 4 × M4 × 10 down through the base. |
| tfan120_cradle | 1 | 3 | 15 % | none | **base down** (as exported) | 156 × 64 × 123 | 103.0 | 3 h 25 | **`tfan_cradle` for the big thrust fan, a Wathai 12038 (120 × 120 × 38, 5300 rpm, 230 CFM).** Same design: slotted Ø116 guard windows on both faces, the card guide on the inlet face (cards are 118 wide: `TFAN = 120` with `tfan_card`), the fan slides in 0.3 mm clear. Its base is 156 × 64, wider than the nozzle's flange, with its own four M4 × 10 positions (x ± 70.15, y ± 22): the back quarters printed since 2026-12-05 have those columns (the outer pair) next to the 92's, so it screws straight down. The fan's opening (Ø114) and hub are scaled off the listing photo: measure the fan first. No supports, no brim |
| tfan120_adapter | 1 | 3 | 15 % | none | **flat, counterbores up** (as exported) | 156 × 64 × 7.2 | 37.1 | 0 h 46 | **Only for back quarters printed before 2026-12-05** (the newer ones have the 120's columns: skip it). **Puts either 120 cradle on a deck printed for the 92 mm fan: no reprint.** A 7.2 mm plate, the 120 cradle's base outline. Four M4 × 10 go down through its counterbores into the deck's existing columns (x ± 56.15, y ± 22; 7.2 mm into the deck); then the cradle sits on it and its four M4 × 10 self-tap into the plate's pilot holes (x ± 70.15), stopping 0.6 mm short of the deck. The deck screws end up under the cradle: fit the plate first. It raises the fan 7.2 mm. No supports, no brim |

## Totals

- On the craft (race build, the latest design): four bdeck quarters,
  blower_cradle_low + blower_guard, tfan_cradle_low + tfan_guard and one card, 2 trays + bars, bin + lid, skirt_pad,
  stand.  The battery packs, the two switches and the wire runs are taped
  down; no clips, no holders.
  Backup prop build: the deck_* quarters (guard built in), fan_duct and
  fan_cage instead of the bdeck quarters and cradle.  Foam-board craft
  instead: fan_tube and fan_guard are separate glued-on parts (≈ 348 g printed).
- Whole race set (bdeck quarters, both low cradles and their two guards,
  ten cards + tfan_zero, trays + bars, bin + lids, stand, skirt_pad + spare,
  skirt_gauge) ≈ **706 g** sliced, plus
  bdeck_fit_test (24 g in PLA+); ~467 g of it rides on the craft (the
  tall cradles, guards built in, were 45 g more than the low ones with theirs; the
  backup's four wear pads are another 37 g).  With the
  120 mm fan instead: +25.5 g (tfan120_cradle_low 54.0 g, tfan120_guard 32.5 g).  The backup
  prop deck, duct and cage are another ~323 g (PLA+ 2.0).
  No racks and no chart plates: a rubber band holds the cards in the
  impound box and the calibration chart is a laminated sheet in the same
  box (rule 2a only asks that it be impounded).
- Blower deck (the race deck): four bdeck quarters ≈ **224 g** +
  blower_cradle_low 44 g + blower_guard 20 g ≈ **288 g**, ~7¾ h in all, against ≈ 323 g for
  the prop deck, duct and cage.  Add the blower itself (weigh it), 4 × M4 × 10, ~35 cm of
  3 mm foam tape and ~40 cm of clear tape; no screws through the blower.  No RS-550, prop or cage hardware.  The deck notes below
  (no screws, CA, tape for the skirt) apply to it too, without the gel CA.
- Prop deck (backup), to race against the blower: four quarters ≈
  **210 g** (guard and dovetail keys included; 5 h 48) + fan_duct 55 g
  (1 h 13) + fan_cage 58 g (1 h 28) ≈ **323 g**, ~8½ h in all on the P1S
  (PLA+ 2.0).  With the duct built into the quarters it was 387 g and
  ~9¼ h.  The optional fit test is 9 g / 25 min.  No
  breakaway support: every gram flies.  Hardware: **no
  screws** between the quarters (dovetail keys), thin CA for the
  dovetails and seams (no gel CA: the duct has no seams now), 4 × M4 × 10
  for the duct's ears, 6 × M3 × 10 + nuts for the cage, 2 × M3 × 6 for the
  motor, ~45 cm of clear tape round the duct's foot, and
  tape for the skirt (5 ft of 3/16" shock cord with a cord lock only
  if you make the cap of ENGINEERING_CHECK §9.1b instead).
  Every other part sits on the skin as on the race deck.
- Thrust fan instead of the nozzle: tfan_cradle_low 40.5 g + tfan_guard
  20.5 g (the 120's 54.0 + 32.5 g) + one card ~21 g (18–23) on the craft replace the 70 g nozzle and its
  5 g card; the 92 fan itself is 140 g by Wathai's listing (weigh it) and the four M4 × 10
  base screws ~6 g, so about **+155 g on the craft** (ENGINEERING_CHECK §8.8: the bag needs
  ~12 % more lift: the blower deck has that margin to spare, the RS-550
  deck on tired cells may not; drop loose nickels first if it will not
  float).  The
  ten cards and the zero card ≈ 237 g in the impound box, under a
  rubber band; the nozzle's cards and test cards are not printed.
- Bed: everything fits 220 × 220 (the card plates are 214 × 198).  The deck quarters are 170 × 165 × 10.8; the 160 mm cage and the
  156 mm duct need at least 180.

## Settings that matter and why

- **Cards at 100 % infill, identical settings**: the card hole is the
  orifice that sets run time.  Infill does not change the hole, but
  consistency of thickness and hole edge does; the calibration (workshop
  step 8) absorbs anything that is the same for every card.
- **Cage at 4 walls / 40 %**: a 220 g motor shaking at 17 000 rpm sits on
  the 44 mm hub, and the whole disc is the top safety guard.
- **Both decks top face down**: the skin is the first three layers, solid
  on the bed, so there is no bridge to make airtight; the flip also took the
  bridge scaffolding off (half-ribs, ties, rib feet): 27 g and 53 min less
  over the four blower quarters.  The prop deck could not flip while its
  duct rose 50 mm above the top face; with the duct split off as
  `fan_duct` (2026-12-05) it flips too, and deck + duct came out 63 g
  lighter (208 + 55 against 326, before the engraved marks added 2 g).
- **Deck quarters at 3 walls, no brim, no auto support**: a brim would web
  the guard grid (prop) or the port's guard plates (blower) shut, both on
  the bed; auto support would fill the rib cells for nothing.
- **Legacy prop deck only (`DUCT_SPLIT = false`): bridges at 90°, 3
  layers** (slice_all's `$deckLegacy`; no row uses it now).  Forcing the
  bridge direction makes every skin bridge line cross the X ribs,
  half-ribs and band ties, so no free span is over ~23 mm; two solid
  layers over the bridge make the skin airtight.  The auto angle picks
  one direction for the whole skin and left 100–154 mm spans in the side
  bands.
- **Layer grid**: every height that matters (rib tops, skin, card
  thickness, base tops) is a whole number of 0.28 layers over the 0.20
  first layer, or is noted where it is not (CARD_T prints 1.88, TF_BASE
  3.28).  The .scad asserts the deck skin, band skin and pocket floors are
  3 layers and the rib height is on the grid.
- **No supports anywhere** (nozzle v2 was designed around that; the old
  nozzle_v1 needed supports everywhere, which is one of the reasons it was
  replaced).
- **Brim**: fan_cage always gets a 4 mm outer brim (slice_all sets it);
  the foam-board fan_tube gets one if your adhesion is marginal (remove it
  cleanly from the flange: it is the glue face).  The decks, fan_duct and
  both cradles never do.
- Slicer "elephant's foot" compensation stays at the profile default
  (0.15): the card slot, the counterbores and the deck's rib feet are
  first-layer features, and the feet are drawn wider to keep their width through it.

## Which parts to reprint if you printed the first batch

Reprinting everything (the plan from 2026-11-07): print the whole race set
listed above, bdeck_fit_test and blower_cradle_low first, and skip this table.  It is for
upgrading a craft part by part.

| Printed before | Now | Reprint? |
|---|---|---|
| nozzle, plates (press-fit, v1) | the nozzle is archived (`archive\stl\`, v1 in `archive\stl\v1\`): the thrust fan replaced it | keep them as the fallback; print nothing new for the nozzle |
| fan_tube (self-tapped lugs) | nut traps in the lugs | optional: the old one works until the PLA threads wear; the new one survives unlimited cage removals |
| stick_stand (6.5 mm bore) | 6.85 mm bore | only if your dowel does not fit |
| deck quarters (3.4 mm seam holes) | no seam screws at all: vertical dovetail keys; stick_stand set screw 2.6 → 2.9 | a glued-up first-batch deck: no, drill its seam holes 3.5 mm (9/64") if a screw binds. New quarters: yes, the dovetails need all four from the new file. Run an M3 through the stand's hole once |
| deck quarters + separate fan_tube/fan_guard | duct and guard **built into** the quarters, printed as installed | **yes, if you want the integrated base**: all four quarters (a glued-up first-batch deck keeps working with its glued-on tube and guard — the old parts stay in the file for it) |
| fan_cage | hub windows narrowed; lug bolt circle re-phased 15° off the deck seams (tube and duct match) | recommended (see rs550/ENGINEERING_CHECK §1.1).  **Mandatory with the integrated deck**: a first-batch cage's bolt holes sit at the old 0° angles and miss the new lugs |
| deck_* with the duct built in (printed top face up), Ø164 fan_cage | duct split off as `fan_duct`, quarters top face down, tip gap 4.5 → 2.5 mm (bore Ø136 → Ø132), cage Ø160 | **yes, for the blower-vs-RS-550 comparison**: all four quarters, `fan_duct` and `fan_cage` together (the bore, the deck's columns and the cage's bolt circle move as one). A glued-up deck with the built-in duct keeps working with its own Ø164 cage |
| fan_guard | 150 mm for the 13 cm hole | foam deck: with the 13 cm hole, yes.  Printed deck: not printed at all |
| nickel_tray ×2, coin_bin | snap dimples for the retainers; both bin slots 41 mm (2026-12-05: 45.8 mm deep, was 54.8) + floor bores | **yes** (~3 h total): the first-batch parts have no dimple recesses, so the bars and lid have nothing to click into. Tray footprints unchanged; a 54.8 mm bin with dimples can stay on the blower deck (its lid with it). The smooth deck has no pockets for them: they sit on the skin until a locating layer is added on top |
| deck quarters | — | the front quarters **no**; the back quarters **yes** with the thrust fan (next row): they lost the nozzle slot and gained the cradle's four screw columns |
| nozzle, plates, plate_test, plate_zero | **thrust fan** (`tfan_cradle_low` + `tfan_guard`, or `tfan120_cradle_low` + `tfan120_guard`; `tfan_cards` / `tfan_zero`) in the nozzle's place | **yes, if the nozzle's jet is too weak** (it was): print the cradle, its guard and the cards and buy the fan and 4 × M4 × 10 (nothing goes through the fan: it slides in). The cradle sits 15 mm forward of where the nozzle stood. The back quarters have no slot and screw columns for both the 92 and the 120 fan: reprint bdeck_bl and bdeck_br with it (back quarters printed before 2026-12-05 take the 120 only through the archived `tfan120_adapter`, and have no skirt tape mark). Keep the nozzle set as the fallback (`THRUST = "nozzle"` cuts the slot again) |
| aa4_mount ×2, aa2_tray, aa2_fences (AA spring holders) | **pack_mount ×2**: snap frames for two welded 12 V 2000 mAh packs, one per motor | **yes**: the spring holders were the first test's dead battery (RECOVERY_PLAN). The frames glue on; a first-batch deck has the old AA marks engraved, so place them by `PACK_POS` (rear right beside the switch, front left where the 2×AA tray was) instead |
| plate_rack, rack_aux, tfan_rack, chart_plate ×2, wire_clips | nothing: a rubber band round the cards, a laminated paper chart in the impound box, tape on the wire runs | no: if you printed them they still work; they are just not needed |
| pack_mount ×2 | nothing: each pack is taped flat, label up, at `PACK_POS` (two duct or gaffer straps over it, clear of the label) | no: frames already glued on still work, so leave them; otherwise don't print them |
| switch_bracket ×2, the back quarters' switch pockets | nothing: each 20 mm round rocker switch lies on its side, taped flat where its wires route best, with the wire runs taped down | no: brackets already glued on still work. The back quarters lost the two pockets (plain skin now), so reprint them only if you are reprinting them anyway |
| everything else | unchanged | no |
