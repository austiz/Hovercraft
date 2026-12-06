# Hover Racer — engineering check: the RS-550 + propeller backup

The **backup** lift fan: an RS-550 motor on a 5030 propeller in a printed
cage, on a one-piece duct screwed to the prop deck, over a guard that is
part of the deck's quarters
(`deck_fl` `deck_fr` `deck_bl` `deck_br`, `fan_duct`, `fan_cage`,
`fan_cage_hs390`).  Redrawn on 2026-12-05 so that both craft can be built
and raced against each other: until then the duct was printed on the
quarters, a quarter each (`DUCT_SPLIT = false` with `TIP_CLR = 4.5` still
draws that deck; this document calls it the legacy deck).  Its STLs are
in `rs550/stl/`, its pictures in `rs550/mockup/`; the code is in the one
`hovercraft_parts.scad` (the `PROP_PARTS` list, or `FAN_TYPE = "prop"`).

This was split out of the engineering check on 2026-12-05.  Section numbers
are the ones it had there, so a citation of "§8.1" or "§9.1a" still reads
the same; sections that are not about this build are left out.

- **Shared with the race build, not repeated here:** the rules (§4), the
  mass and pressure basis (§5.1, §5.2), the start line and balance
  (§5.5), the two packs (§8.5), the thrust fan (§8.8), the skirt lip and
  how the skirt is taped on (§9.1b) and the buffer review (§10).  They are
  in the root `ENGINEERING_CHECK.md`, the blower race build.
- **The nozzle and its speed cards** (retired 2026-12-05): `archive/NOZZLE.md`.

**What differs from the race build:**

- **Lift pack load.**  The RS-550 pulls 5–6 A from its 2 A pack, about
  3C, against the blower's 2–3.4 A (§8.5 below).
- **Skirt.**  Six ~Ø25 mm holes (the workshop's "1-inch") on a 100 mm
  radius round the 14 cm wear pad, and the pad stays.  The race build's
  tied-centre skirt (six Ø28 holes on r 95 round `skirt_pad`, which four
  M4 × 10 screw to pillars under the `bdeck_*` quarters;
  `skirt_cfd/SKIRT_SPEC.md`) was simulated for the blower's curve and
  does not apply: the prop deck has no pillars and no `skirt_pad`, and a
  propeller makes about a third of the pressure at three times the flow.  There is no skirt study
  for this build; the six holes are the workshop's.  Cut it from
  `rs550/skirt_cut_template.pdf`
  (`node tools/skirt_cut_template.js --config rs550/skirt_template_rs550.json --out rs550/skirt_cut_template.pdf`).
- **Deck print.**  The same as the race deck now: the quarters print
  **top face down**, skin solid on the bed, no brim, no supports (§9).
  Only the legacy deck prints top face up with a bridged skin (§9.1a).
- **One more part and one more joint.**  `fan_duct` sits dry on the skin
  on 4 × M4 × 10 and is taped round its foot (§1.1).
- **Thrust cradle position.**  The thrust fan's cradle sits `tf_fwd()` =
  13.8 mm forward of the old slot centre here, not `TF_FWD` 15: its card
  guide is held `TF_CAGE_MIN` (2 mm) off the cage ring and its base's
  front edge 0.6 mm off the duct's foot.  The base's back edge is 4.6 mm
  clear of the skirt tape's lap (5.8 on the race deck).  On the legacy
  deck the duct's back seam key stopped it at 7.5, 1.7 mm onto the lap.

---

## 1. How it goes together

Deck top is z = 0.  +Y is the front.

### 1.1 The fan stack (centre of the deck)

Printed deck (the default): the bottom guard is **part of the deck
quarters**, flush with the top face, and the duct is `fan_duct`, one
printed piece screwed down onto the skin over it — fan, straight 132 mm
duct, guard grid, bag.  The cage bolts onto the duct.

```
            RS-550 motor can  (z 56 → 113)
   ──────── motor face sits on the cage HUB (z 56)
   ████     fan_cage hub, 6 mm thick, 44 mm dia (z 50 → 56)
   ╭─   ─╮  fan_cage bellmouth, R 12 flare from the bore (r 66) to r 78,
            2 mm shell, 45° underside (z 54 → 66)
   ═══════  fan_cage rings + rim, 4 mm thick (z 50 → 54), 160 mm dia
   ║     ║  fan_duct, 132 mm bore, 1.6 mm wall (z 0 → 50), ONE PIECE, six
   ║  ▬  ║    lugs at its top; propeller 127 mm, top at z 46, bottom at z 39
   ▟     ▙  fan_duct's foot ring (out to r 71.6, 3 mm thick) and four ears
            on the diagonals: 4 × M4 × 10 into the deck's columns, taped round
   ▓▓▓▓▓▓▓  deck skin (z 0 → −0.84), ribs below to −10.84
   ═══════  guard grid in the deck's bore, flush with the top face
            (z 0 → −3; the bed when printing), no nubs; a 2.4 mm stub wall
            rings the bore under it to −10.84; bag below
```

Why the duct is its own part:

- **The quarters can flip.**  With 50 mm of duct standing on the top face
  they had to print as installed, the whole skin a bridge.  Without it
  they print top face down like the race deck: the skin is three solid
  layers on the bed and the bridge scaffolding is gone.  Sliced, the four
  quarters went from 326 g to 208 g (210 g since the engraved marks).
- **The bore is round and has no seams.**  Four glued arcs needed a gel CA
  bead down each seam and could sit a little out of round; one closed hoop
  cannot.  That is what lets the tip gap come down from 4.5 to 2.5 mm
  (§2, §5.3).
- **The thrust cradle clears the skirt tape** (the top of this document).
- **The cost** is one dry joint, the foot on the skin.  The air under the
  propeller is at bag pressure, so that joint is taped all the way round,
  like the cradles' bases.  The duct weighs 55 g and its screws 6.

Foam-board deck instead: separate `fan_tube` (glued over a 130 mm hole,
z 0 → 50) and `fan_guard` (glued under it, nubs down) — the old stack.

| Joint (printed deck) | How | Count | Check |
|---|---|---|---|
| Duct → deck | the foot ring sits flat on the skin round the bore; M4 × 10 down through the four ears (r 72.4, on the diagonals, so one in each quarter) self-tap into Ø10 columns that run from the skin to the bed plane, 7 mm of thread; ~45 cm of clear tape round the foot | 4 screws | snug, not tight (PLA threads).  The joint is dry: the tape is the seal.  One screw per quarter, so the duct also ties the four quarters together at the centre.  Legacy deck: no such joint, four dovetailed and glued duct seams instead |
| Guard | printed into the quarters; a 2.4 mm spoke lies along each half-axis, so each quarter carries a 1.2 mm half-bar and joined seams make full bars | – | worst assembled opening 6.5 + 0.2 misalignment = 6.7 ≤ 7 mm (probe rule) |

| Joint | How | Count | Check |
|---|---|---|---|
| Motor → cage hub | M3 × 6 socket-head from **below**, through the hub into the motor's own threaded holes (25 mm apart). Heads sit in 6.5 × 3 mm counterbores, flush with the hub underside. | 2 | 6 − 3 (plate under head) = **3 mm into the motor**. Mabuchi datasheet: max 4 mm, or the screw hits the windings. 6 mm, never longer. |
| Cage → duct | M3 × 10 down through the cage rim into an **M3 nut trapped in the top of each lug** (the cage covers the nut, so it cannot fall out) | 6 + 6 nuts | 10 − 4 (rim) − 2.6 (nut) = 3.4 mm spare in the lug's clearance hole. Steel threads: the cage comes off for every prop change without wearing anything; self-tapped PLA would strip after a few cycles. Lugs and cage holes are generated from `LUG_N`/`LUG_R`, so they cannot mis-align. |
| Tube → deck (FOAM ONLY) | Hot glue or silicone, all the way round the 14 mm wide flange ring (r 68 → 82) | – | Any gap here leaks bag pressure. Bead inside and out. The printed deck has no such joint. |
| Guard → deck underside (FOAM ONLY) | Hot glue round the 10 mm overlap ring (r 65 → 75) | – | Nubs face the skirt so the bag cannot seal flat against the grid. Printed deck: no nubs; its guard is printed in and the fan's flow blows the plastic off it. |
| Propeller → motor | Collet adapter on the 3.17 mm shaft, prop on its 5 mm stub. **Thrust pushes the adapter onto the shaft**, the safe direction. | – | **measure** shaft protrusion and `PROP_DROP` (§2). |

Build order (forced by geometry: the propeller hangs under the cage and
the guard grid is under the bore, so it can only go in from above, with
the cage; and the cage's rim covers the duct's ear screws, so the duct
goes on first):

1. Assemble the deck (§9.3): lower the quarters onto each other (the
   dovetails), thin CA, tape underneath.
2. Screw `fan_duct` down, 4 × M4 × 10, and tape round its foot.
3. Screw the motor to the cage hub (2 × M3 × 6).
4. Fit adapter and prop under the cage.
5. Lower the cage-motor-prop onto the duct, 6 × M3 × 10.  Turn the
   propeller by hand: the tips must clear the wall all the way round.
   (Foam deck: glue tube and guard on and let them cure before 5.)

**Fasteners to buy for this build: 4 × M4×10 (duct to deck), 2 × M3×6
(motor to hub), 6 × M3×10 and 6 × M3 nuts (cage to the duct lugs).**  (Flying the HS390 instead:
2 × M2.5×5 in place of the 2 × M3×6, §8.6.)  The rest, the thrust cradle's
4 × M4×10 and the dowel's M3×8 set screw, are the race build's (root
§1.2); this build has no blower and no foam strips.  The quarters need
nothing between them: they lock with dovetails and glue.  Nothing goes through either
fan.

### 1.2 Everything else

As the race build (root §1.2): trays, bin, stand, dowel, thrust cradle,
switches and packs mount the same way on this deck.

---

## 2. Fan stack numbers

| Item | Value | Where it comes from |
|---|---|---|
| Motor face height | z = 56 | `TUBE_H` 50 + `HUB_T` 6 |
| Cage underside (rings) | z = 50 | `TUBE_H` |
| Prop hub top | z = 46 | face − `PROP_DROP` (10) |
| **Blade-to-cage clearance** | **4 mm** | `PROP_DROP` − `HUB_T` |
| Prop bottom | z = 39 | 7 mm hub |
| Prop to deck | 39 mm | |
| **Prop tip to duct wall** | **2.5 mm** | (132 − 127)/2, `TIP_CLR`.  4.5 on the legacy deck (136 bore) |
| Prop over the deck hole | 1.5 mm inside the 130 mm hole | was 3.5 mm *outside* a 120 mm hole |
| Adapter back end | Ø12, inside the Ø14.5 hub bore | clears the counterbored heads (inner edge r = 9.25) |
| Screw heads | flush, inside counterbores | nothing hangs below z = 50 |

`PROP_DROP` is the one number that depends on the exact adapter.  Generic
collet adapters put the prop seat ~8 mm below the back face and the back face
~2 mm below the motor face (it sits on the boss) → 10 mm.  **Measure it**: put
the adapter and prop on the motor, measure motor face to the top of the prop
hub.  If it comes out 8, the clearance is 2 mm: either live with it (it is
still a guard-compliant, non-touching fit) or set `HUB_T = 5` and use M3 × 5.

`TIP_CLR` is the other number to check against the real parts.  2.5 mm
allows for what can add up between the propeller and the wall: ~0.2 mm of
play in the cage's six screw holes, the motor's seat on the hub and the
propeller's own run-out, about 1.2 mm in all.  **Measure the propeller
across its tips before printing anything**: the drawing assumes 127 mm.
Over 128, raise `TIP_CLR`, and re-export the quarters, `fan_duct` and
`fan_cage` together: the deck's bore and its four columns and the cage's
bolt circle all follow `TUBE_BORE`, so a duct of one bore does not fit a
deck of another.  If a tip rubs on the finished craft, loosen the six
cage screws and shift the cage within its play first.

Why no separate motor-mount plate: RS-550 shafts protrude only 7.5–12.5 mm.
Every millimetre of plate between the motor and the cage lifts the prop one
millimetre toward the cage.  The original design had 11 mm of plate and the
prop touching the cage.

---

## 4. Rules

As the race build (root §4).  The guard row for this build: every
opening in the cage and the deck's guard grid is a 6.5 mm wide ring slot
(the cage's outermost slot is a 1.9 mm sliver at the 132 bore), the
hub vent windows 6.5 mm radial under the motor can, so a 9.5 mm rod
cannot reach the propeller (3f-i); worst assembled opening at a quarter
seam 6.7 ≤ 7 mm (§9.4).  The cage top is ~113 mm above the deck.

---

## 5. Physics

### 5.1 Mass

The loaded backup build is **~2.47 kg**, against ~2.51 kg for the race
build with the 92 mm thrust fan and its tied skirt centre (root §5.1;
both dropped ~130 g on 2026-12-05, when the makers' weights replaced the
estimates for the thrust fan, the packs, the switches and the skirt, and
both gained the thrust fan's 20 g guard the same day):
since the duct was split off, the two craft weigh the same to within
45 g.  Where it differs: the prop deck is 210 g sliced in PLA+ 2.0
with its keys (the bdeck 224 g with its four skirt pillars, plus 19 g
for `skirt_pad` and its screws), `fan_duct` 55 g and its four screws 6, the RS-550 stack
~293 g (motor ~220, prop and adapter ~15, `fan_cage` 58) against the
blower, its low cradle and its guard's ~366 g, and the skirt keeps its 9 g wear
pad.  The rest is the same: skirt 21, thrust fan 229 (`tfan_guard` and a
swiss-cheese card included), packs 510, switches
and wire 40, other printed parts 83, tape 5, dowel 10, nickels 1 004.
(With the duct built into the quarters it is ~60 g more: quarters 326,
cage 61.)  `tools/motor_model.js` still uses `RACE_KG = 2.63`, so its
margins (§8.1) are now about 7 % on the safe side for this build.

The layout and the balance are the race build's (root §5.5): the same
`PACK_POS`, the coin bin on the centreline at `BIN_POS` (0, 98) with
3.5 mm to `fan_duct`'s foot and 3.1 mm to the stand, and `assembly`'s BAL
line reads (0, 0) at ~2 461 g (it leaves out the wear pad and the pack
tape), asserted within 1 mm.  Only the legacy deck with the duct built
in keeps the bin at (62, 94): its seam key runs down the centreline where
the bin would sit.

### 5.3 What the fan can deliver

5030 propeller, Cₜ ≈ 0.10, Cₚ ≈ 0.045 (typical 5 × 3 data):

| | 17 000 rpm (fresh cells) | 15 000 rpm (tired cells) |
|---|---|---|
| Static thrust | 2.6 N (260 g) | 2.0 N |
| Shaft power | 41 W | 28 W |
| Tip speed | 113 m/s | 100 m/s |
| Disk loading (free air) | 202 Pa | 157 Pa |
| Est. stall pressure (~1.8 × disk loading) | 364 Pa | 283 Pa |
| Free-air flow | 0.115 m³/s | 0.101 m³/s |

Operating point with six ~Ø25 mm skirt holes (the workshop's "1-inch";
modelled as Ø24, well inside the ±30 %) plus a 22 mm nozzle hole (orifice
Cd 0.62; fan curve taken as a straight line from free flow to stall).
The nozzle is retired: with the thrust fan the deck has no slot, so that
leak is gone and the bag runs a little higher than this table, which is
also what `tools/motor_model.js` is anchored to (243 Pa at 17 000 rpm):

| | 17 000 rpm | 15 000 rpm |
|---|---|---|
| Flow | 0.038 m³/s | 0.034 m³/s |
| **Bag pressure** | **243 Pa** | **189 Pa** |
| Needed | ~240–255 Pa | ~240–255 Pa |

(The need is the root doc's §5.2, ~240–255 Pa at 2.73 kg; this build is
~2.58 kg, §5.1, ~5 % lighter.)  So at
17 000 rpm it is on the threshold with fresh cells and short of it with
tired ones, which is why §8.1 shows motor A marginal and the extra-weight
test (§8.2, test 4) decides it.  That is the
single most important number in the design and is why:

- the tip gap came down from 4.5 to 2.5 mm (2026-12-05).  The ring
  between the tips and the wall is where air under the propeller goes
  back up instead of into the bag: 1 860 mm² at 4.5 mm, nearly two thirds
  of the six skirt holes together, 1 020 mm² at 2.5.  The numbers in the
  tables above were worked out for the 4.5 mm gap and are **not**
  re-derived; a gain of the order of 10 % in bag pressure is an estimate
  from the smaller ring, not a measurement.  The test day (§8.2) and the
  race against the blower craft are what measure it,
- the deck hole went to 13 cm (prop tips over foam were wasting ~10–15 %),
- the guards are 67 % open rings (1.6 mm rings, 2.4 mm spokes, top edges
  chamfered 0.4; loss through the cage ≈ 10 Pa, the old 45 % mesh was
  ≈ 25 Pa),
- the cage carries a bellmouth (R 12 ≈ 0.09 D) above the blades: a
  sharp-edged inlet separates at the rim and starves the blade tips, where
  most of the thrust is made,
- every printed part was slimmed,
- the workshop's advice "fresh batteries or take weight off" is right.  The
  cheapest weight to drop is 20 nickels from the bin (2 points of 20).

The skirt holes set the balance: bigger holes → more flow, lower pressure
(craft sits lower, bounces less); smaller → higher pressure, less lift margin
used.  Step 2d of the workshop tunes this empirically, which is correct.

Electrical: the welded pack is ~0.3 Ω with its leads (§8.5 and the root
doc's §8.5; the old spring
holders were 1–2.4 Ω, which is why the first test did not lift).  At 5.4 A
that drops 1.6 V, so the motor sees ~10.9 V.  The RS-550 is 22 000 rpm/12 V
no-load; loaded at ~11 V it runs about 16–18 000 rpm, the two columns above.
Capacity 2000 mAh → ~20 min of running at this 3C draw; a competition run
is ~30 s.  Stall surge: the pack cannot push more than ~40 A, inside the
30 A switch's short-time capability.

### 5.6 Structural sanity

| Load path | Load | Capacity | Verdict |
|---|---|---|---|
| Motor screws, tension | 2.6 N thrust pulls the motor up off the hub | 2 × M3 in steel ≫ | fine |
| Cage lug screws, tension | motor + cage (0.3 kg) + 2.6 N | 6 × ~100 N pull-out in PLA | fine |
| Cage rings, 1.6 × 4 mm | motor weight + vibration | the 8 spokes (still 2.4 × 4) carry it to the rim; the rings only tie the spokes | fine; 4 walls/40 % infill as the header says |
| Tube flange glue | bag pressure acts on the deck, not the tube | – | airtightness is the only requirement |
| Deck (5 mm foam) | 2 kg spread, cushion pushes back from below | – | fine; it is a pressure vessel lid, not a beam |
| Duct ear screws | motor + cage + duct (~0.35 kg), the fan's 2.6 N, and whatever a hand does to the cage | 4 × M4 self-tapped 7 mm into Ø10 PLA columns, as the cradles' bases | fine; do not lift the craft by the cage |
| Printed deck skin, 0.84 mm (3 solid layers) over 55 mm triangle cells | ~250 Pa on one cell ≈ 0.3 N | ribs on every edge of every cell | fine; the cells are small enough that the skin barely bows (§9) |
| Printed deck seams | picking the craft up by one quarter | 11 dovetail keys, all deck depth, + CA in every seam; the duct's four screws tie the quarters at the centre | fine; lift it by two opposite edges anyway |

The stand arm and the thrust cradle's screws are the race build's (root §5.6).

---

## 6. What to measure and tune, in order

1. **Shaft and `PROP_DROP`** before printing the cage.  (§2)
2. **Measure the propeller across its tips** (127 mm drawn, `TIP_CLR`
   2.5, §2), then **print `bdeck_fit_test`**: its key pairs and columns
   settle the fits for both decks (§9.3 steps 0–1).
3. **The test day** (§8.2) with the motor you will race: rpm, voltage at
   the motor, the extra-weight test, heat.
4. **Float test** with full nickels.  If it will not lift the full load
   with fresh cells, take nickels out of the bin 20 at a time, 10 from each
   slot (root §5.5: the centre of mass moves ~4 mm back each time).
5. **Measure the floating craft** and **calibrate the swiss-cheese cards** as
   for the race build (root §6 steps 4–5, §8.8).  A propeller pushes
   more flow at less pressure than the blower, so the ride height and
   the puff differ: measure them on this build, do not reuse the blower's.

## 7. Where this deviates from the workshop page, and why

| Workshop | This build | Reason |
|---|---|---|
| 12 cm fan hole | 13 cm | prop is 12.7 cm |
| motor on a mount plate | motor bolted to the cage hub | shaft too short for a plate |
| self-tapped cage screws | nuts trapped in the lugs | the cage comes off for every prop change |
| six 1-inch skirt holes round the pad | the same, on a 100 mm radius, pad kept | the workshop's skirt suits a propeller; the race build's tied centre (pillars and `skirt_pad`) is for the blower deck |

The rest of the table (deck and skirt size, stick position, cards,
packs, switch) is the race build's (root §7).

---

## 8. Motors: three candidates and how to choose

The race build lifts with the blower (root §8.7).  This section chooses a
motor for the backup propeller deck, if it is ever needed.

All three are brushed motors on the same 5030 propeller and 10 × AA NiMH
pack, so all three are legal.  (Rule 3b allows up to two motors, brushed
**or brushless**, and permits integrated circuits that come built into a
commercial motor.  What it bans is a *separate* electronic speed
controller between the battery and the motor — and a hobby brushless
motor cannot run without one, which is why brushed motors are the
practical choice here, not because brushless is illegal.)

| | A: RS-550 22k (workshop) | B: RS-550 40k, 12 V | C: smaller original |
|---|---|---|---|
| Rated | 12 V, 22 000 rpm no-load | 12 V, 40 000 rpm no-load | **unknown: measure** (modelled as a typical RS-380 class, 12 V ~18 000 rpm) |
| Fits the printed cage hub | yes (35.8 mm can, 2 × M3 at 25 mm) | same RS-550 frame: **check** screw spacing and shaft length | **probably not**: smaller cans use different screw spacing (often M2.5). The hub is generated from `MOTOR_BOLTS`, `MOTOR_BOSS_D` and the screw size, so a matching cage is a parameter change once it is measured |

A fourth option, the **HS390** (a 390-size motor), has its own cage,
`fan_cage_hs390`: §8.6.

### 8.1 Predicted performance

From `node tools/motor_model.js` (motor + propeller + pack resistance
solved together).  Lift margin is how far the bag pressure exceeds what
the model's 2.63 kg loaded craft needs (174–243 Pa; this build is
~2.45 kg, §5.1, and the root doc's §5.2 band of ~240–255 Pa is for
2.73 kg; thrust fan and two packs aboard); "floats up to" is the total craft mass it could still
lift.  All numbers are ±30 %, and the pack rows are guesses until a pack
is measured (§8.5).

**Nominal pack (12.5 V open circuit through 0.30 Ω):**

| | A 22k | B 40k | C small (assumed) |
|---|---|---|---|
| Propeller speed | 16 900 rpm | 20 400 rpm | 12 900 rpm |
| Current | 5.4 A | **14.2 A** | 2.6 A |
| Voltage left at the motor | 10.9 V | **8.2 V** | 11.7 V |
| Bag pressure | 241 Pa | 350 Pa | 140 Pa |
| **Lift margin** | −1 … +39 % | **+44 … +101 %** | **−42 … −20 %** |
| Floats up to | 2.6–3.6 kg | 3.8–5.3 kg | 1.5–2.1 kg |
| Heat in the pack | 9 W | **60 W** | 2 W |
| Fan-on time per charge | ~20 min | **~8 min** | ~41 min |
| Propeller tip speed | 107 m/s | 126 m/s | 82 m/s |

**Fresh pack (13.5 V, 0.25 Ω):** A +18 … +64 %, B +76 … +146 %.
**Tired, warm pack (11.5 V, 0.40 Ω):** A drops to −20 … +12 % (may not
float the full load), B to +8 … +51 %, C to −52 … −33 %.

What that means:

- **A (workshop motor)** floats the full load on a fresh pack and is
  marginal on a tired one: race on a freshly charged pack, and if the
  extra-weight test (§8.2) comes up short, drop the loose nickels first
  (§6).  Gentle on the pack: ~3C, 9 W of heat.
- **B (40k)** has by far the most lift and keeps floating on a tired pack.
  You will not see 40 000 rpm: the motor wants ~7C from a pack rated for
  1C, so roughly half the battery's energy becomes heat in the cells, and
  the pack will be hot after a minute.  The pack is its bottleneck; a
  3 A-rated pack would help it more than anything on the craft.
- **C (smaller)**, if it really is an RS-380 class motor, is likely too weak
  to lift the full nickel load on a 5-inch propeller.  It might float the
  craft empty or with a partial load.  This is the least certain row:
  measure it before ruling it out.

With the nozzle the run time scaled with propeller speed, so each motor
needed its own hole set.  With the thrust fan on its own pack the lift
motor no longer drives the craft along: it sets the ride height, and the
card chart is the thrust fan's.  Ride height still changes how
often the skirt touches, so **calibrate the cards on the lift motor you
race**.  B drains its pack about 2.5× faster than A and sags with it, so
its ride height falls more across a session.

### 8.2 The test day

Do all of this with one set of freshly charged cells per motor, the same
propeller, the same skirt and the full nickel load.  Write the numbers in
the table in §8.4.

**Tools:** a phone with a free audio spectrum app (Spectroid on Android,
"Spectrum Analyzer" on iPhone), a multimeter, a kitchen scale, a timer,
and ~1 kg of extra weight in 100 g bags (coins or rice in zip bags).

1. **Fit check (motor off).**  Does it bolt to the cage hub?  Measure the
   screw spacing, can diameter and how far the shaft sticks out past the
   face.  Fit adapter and prop; measure motor face to the top of the prop
   hub (`PROP_DROP`).  Spin it by hand: nothing may touch the cage.
2. **Propeller speed (fan on, craft floating).**  Hold the phone 30 cm
   from the fan.  The spectrum shows a tall peak at the **blade-pass
   frequency**; for a 2-blade prop, **rpm = peak Hz × 30**.  (633 Hz →
   19 000 rpm.)  Then run `node tools/motor_model.js --rpm <your rpm>` to
   turn it into bag pressure and lift margin.
3. **Voltage at the motor (fan on).**  Multimeter across the motor's two
   terminals.  Compare with the pack voltage with the fan off.  A big gap
   (more than ~3 V) means high current and a hot pack.
4. **Extra-weight test (the real lift margin).**  With the full nickel
   load aboard, add 100 g bags spread evenly until the craft no longer
   rises when you push it down gently (the rule 3c check).  Lift margin =
   (heaviest load that still floats ÷ race load) − 1.  Repeat after
   5 minutes of fan-on time to see the tired-battery margin.
5. **Heat check.**  After one minute of fan-on, touch the packs, the
   wires and the motor can.  A pack you cannot hold a finger on for
   5 seconds is being pushed well past its 2 A rating: measure its
   resistance (RECOVERY_PLAN step 2) and let it cool before the next run.
   A motor too hot to touch after a minute is overloaded.
6. **Repeatability.**  Five runs on one swiss-cheese card (`tfan_cards`),
   reseating it between runs.  Record each time; the **spread** (max − min) is what
   costs Time Score.
7. **Drift over a session.**  Keep going with the same cells: 10 more runs
   at one-minute intervals.  Plot time against run number.  A steady creep
   is battery sag; a motor with less creep is easier to race.
8. **Endurance.**  Total fan-on minutes until the craft no longer floats
   the full load.  Must comfortably exceed a competition (2 runs plus
   setup, ~3 minutes of fan time).

### 8.3 How to choose

Rank the motors in this order; the first test that separates them decides:

1. **Floats the full load on cells that have done 5 minutes** (test 4,
   repeated).  A motor that fails this loses 20 points of Mass Score or
   doesn't run at all.  Want at least +20 % margin on tired cells.
2. **Smallest run-time spread** (test 6).  1 s of spread at TT 12 is
   ~3.3 points of Time Score.
3. **Least drift over 10 runs** (test 7).
4. **Pack and motor stay touchable** (test 5).

If B wins on lift but its pack cooks, buy a higher-rate pack (3 A or
more; any 10 × AA brick fits the frame) rather than dropping the motor:
lift margin is worth more than battery efficiency.

### 8.4 Results sheet

| Test | A 22k | B 40k | C small |
|---|---|---|---|
| Rated V / no-load rpm (label) | 12 V / 22 000 | 12 V / 40 000 | |
| Fits hub? screw spacing / shaft length | | | |
| `PROP_DROP` (mm) | | | |
| Prop rpm, fresh cells (Hz × 30) | | | |
| Pack V off / motor V on | | | |
| Heaviest load that floats, fresh (kg) | | | |
| … after 5 min fan-on (kg) | | | |
| Pack after 1 min (ok / hot) | | | |
| 5 runs, one card: times | | | |
| Spread (s) | | | |
| Drift over 10 runs (s) | | | |
| Fan-on minutes until it won't float | | | |
| **Pick** | | | |

### 8.5 Batteries

The packs, their gate, charging, impound and wiring are the race build's
(root §8.5): two 12 V 2000 mAh NiMH packs, one per motor, never in
series.  What differs here is the lift pack's load.

- **Rating.**  1C = 2 A continuous.  The RS-550 pulls 5–6 A, about 3C:
  the cells warm at ~10 W and sag more than a bench supply would (the
  blower draws 2–3.4 A).  `tools/motor_model.js` models the pack as
  13.5 / 12.5 / 11.5 V open circuit through 0.25 / 0.30 / 0.40 Ω (fresh /
  nominal / tired-and-warm): guesses until measured.  A race is 30 s of
  fan-on, so keep test sessions to a few minutes, let the lift pack cool
  between, and measure its resistance (RECOVERY_PLAN step 2, ≤ 0.35 Ω is
  the pass).  If it runs hot or sags past the gate, a 12 V pack rated 3 A
  or more is the upgrade; any 10 × AA brick tapes down in the same place.
  Motor B wants ~7C (§8.1): its pack is its bottleneck.
- **Bench check.**  At 5.4 A the ~0.3 Ω pack drops ~1.6 V, so expect
  ~10.9 V at the motor (§5.3); the race build's ≥ 11.3 V gate is for the
  blower's lower current.
- Propeller safety scales with speed: do the workshop's one-minute spin
  test with each motor, wear glasses, and keep everyone out of the plane
  of the propeller on first power-up.

### 8.6 HS390: its own cage (`fan_cage_hs390`, PART 2b)

The HS390 (390 size: 12 V, 22 000 rpm no-load, Ø28 × ~38 mm can, 2.3 mm
shaft, ~101 g) cannot use the RS-550 cage: its can covers the hub's two M3
holes (25 mm apart), and a plate under it would lift the propeller into the
cage (§2).  So it gets its own cage: the same grid, rim and lug holes, so it
drops onto the same fan_tube with the same 6 × M3 × 10, and only the hub
differs.  Its face sits on the hub at z = 56, exactly where the RS-550's
does, so the propeller clearance is still `PROP_DROP − HUB_T`.

| Hub feature | RS-550 cage | HS390 cage |
|---|---|---|
| Motor screws | 2 × M3 × 6, 25 mm apart | 2 × **M2.5 × 5**, **16 mm** apart |
| Counterbore | 6.5 × 3 mm, 3 mm under the head | 5 × 3.5 mm, 2.5 mm under the head, so 2.5 mm into the motor |
| Boss bore | 14.5 mm | 11.5 mm (the counterbores open into it slightly; the heads still sit fully on the plate) |
| Vent windows | ±16°, out to r 15.75 | ±12°, out to r 13, under the Ø28 can |

The hole pattern is the Mabuchi RS-385 datasheet's (two M2.6 × 0.45 tapped
holes on 16 mm centres).  HS390 listings don't give it.  **Measure before
printing:** screw spacing (`HS_BOLTS`), thread (M2.5 screws run in M2.6
holes, same 0.45 pitch; buy M2.6 × 5 if you can), boss diameter
(`HS_BOSS_D`; it must drop into the bore), and how far the shaft sticks out.
Listings give 6 to 11 mm for the shaft.

**Buy:** 2 × M2.5 × 5 (or M2.6 × 5) socket head, and a **2.3 mm** collet
propeller adapter (the MECCANIXITY one is 3.17 mm; 2.3 mm adapters are sold
for 380-size motors).  With it fitted, measure `PROP_DROP` again.

**Predicted performance** (`node tools/motor_model.js`, row D, with the
craft 119 g lighter than the model's 2.63 kg, 2.51 kg; R is a guess for a
390-size motor, so ±30 % like the rest; re-run 2026-12-05):

| Battery | Prop rpm | Current | Bag Pa | Lift margin |
|---|---|---|---|---|
| fresh | 14 750 | 3.8 A | 183 | −21 … +10 % |
| nominal | 13 760 | 3.3 A | 159 | **−31 … −4 %** |
| tired | 12 650 | 2.9 A | 135 | −42 … −19 % |

That puts it **between motors A and C**.  It is easy on the batteries
(~32 min of fan per charge), but it probably won't float the full nickel
load, even on fresh cells.  Run the §8.2 fit check and extra-weight test (test 4)
before racing on it: if it floats the full load after 5 minutes of fan-on
with margin to spare, it is a fair pick.  With the thrust fan the
cards are the thrust fan's chart; calibrate them on this motor anyway
(§8.1: ride height).

### 8.7 The blower (the race build)

The blower is the race lift fan: root §8.7.  For comparison, the RS-550
deck with six holes gives 169–268 Pa in the bag at ~34–38 L/s; the
blower makes several times the pressure at a third of the flow or less,
so its skirt is a different design (the tied centre, root §5.2, §8.7).  The cage top is ~113 mm above the deck; the blower's top is
~125.

### 8.8 Thrust fan

As the race build (root §8.8), on the same pack and switch arrangement.
Only its position differs: `tf_fwd()` = 13.8 mm forward of the old slot
centre on this deck (the header of this doc), and the back quarters
carry columns for both the 92 and the 120 fan.  With motor A the extra
weight bites: +18…64 % fresh, −1…+39 % nominal, −20…+12 % tired (§8.1).
If it will not lift the full nickel load on a fresh pack, take 20
nickels out of the bin at a time, 10 from each slot (§6, step 4).

---

## 9. Printed prop deck (`deck_*` + `fan_duct`, PART 11)

Four printed quarters, the same 330 × 320 mm outline as the race build's
deck (bowed sides, `deck_edge_2d()`, root §9.1b), with the bottom guard
**part of the quarters** and the duct a separate one-piece part,
`fan_duct`, screwed down onto the skin (§1.1).  The two glue flanges that
leaked on the first build do not exist; the one joint that replaces them
is screwed and taped.  The skin is smooth
(`DECK_SOCKETS = false` since 2026-11-07): nothing is cut into the top
face except the bore, the duct's and the thrust cradle's M4 pilots and the
engraved deck marks, and the trays, bin and stand
sit on the skin.  The pocket design is in `archive/NOZZLE.md` §9.1.  No
screws between the quarters: they lock together with vertical dovetails.

| Piece | Where | Print size (mm) | Sliced g (SUNLU PLA+ 2.0) | Time |
|---|---|---|---|---|
| `deck_fit_test` | – (archived, `archive/stl/`; optional) | 74 × 99 × 10.8 | 8.9 | 25 min |
| `deck_fl` | front left | 170 × 165 × 10.8 | 51.2 | 1 h 26 |
| `deck_fr` | front right | 170 × 165 × 10.8 | 50.8 | 1 h 20 |
| `deck_bl` | back left | 170 × 165 × 10.8 | 54.1 | 1 h 28 |
| `deck_br` | back right | 170 × 165 × 10.8 | 54.3 | 1 h 34 |
| `fan_duct` | on the skin, centre | 156 × 143 × 50 | 54.6 | 1 h 13 |
| `fan_cage` | on the duct | 160 × 160 × 15.7 | 58.1 | 1 h 28 |

≈ 210 g the four quarters, ≈ 323 g with the duct and cage, ~8½ h in all
(PRINT_SETTINGS.md, `sliced\summary.json`).  The legacy deck's quarters
were 79–84 g and about two hours each: 387 g and ~9¼ h with its cage.

Each quarter fits the P1S bed (256 × 256) and prints **top face down**
(`DECK_TOP_DOWN`), exactly as the race deck's quarters do (root §9): the
skin is the first three layers, solid on the bed; the ribs, the lip, the
bore's stub wall, the screw columns and the keys rise from it; the lip's
45° chamfer and ridge print last.  Print height 10.84 mm.  The guard grid
is flush with the top face, so it is on the bed too and needs no support;
slicer auto-support stays OFF and brim stays OFF — a brim would web the
grid openings shut.  Nothing to snap out.  `fan_duct` prints foot down,
no supports, no brim.

### 9.1a Thin-spot audit (0.20 first layer, then 0.28)

The slicer prints a layer where the model is solid at the layer's middle,
so a feature's real thickness is a whole number of layers.  Printed top
face down, the prop deck is the race deck with a round bore, and the root
document's audit (§9.1a there) covers its skin, band, lip, ribs, seam
ribs, keys and thrust columns.  What is this build's own:

| Feature | Model | Printed | Note |
|---|---|---|---|
| main skin, edge band | 0.84 | **3 layers** | solid on the bed, no bridge; asserted ≥ 3 layers |
| guard grid rings | 1.6 wide × 3 thick, edges chamfered 0.4 | 4 lines / 11 layers | flush with the top face, so the first layers on the bed; spokes stay 2.4.  Seven 6.5 mm slots; the hub disc is 18.6 mm (`guard_hub_d()`) so that the outermost slot ends on the bore wall and no ledge sits under the blade tips |
| guard half-bars at the seams | 1.2 per quarter | 3 lines | joined pairs make 2.4 bars; worst assembled opening 6.7 ≤ 7 mm (probe rule) |
| bore stub wall | 2.4 (r 66 → 68.4), skin to the lip's bottom | 6 lines | solid; closes the rib cells off from the bore |
| duct screw columns | Ø10 round a Ø3.4 pilot, skin to the lip's bottom | solid | the 1 mm cap over each pilot, at the top of the print, is the only bridge on the quarter (Ø3.4) |
| `fan_duct` wall | 1.6 | 4 lines | a closed hoop: solid, airtight by construction |
| `fan_duct` foot ring and ears | 3 thick; the ring 4 mm wide beyond the wall, the ears Ø12 | 0.2 + 10 layers | on the bed; the M4 heads sit on the ears |
| `fan_duct` lugs and fins | Ø12 lugs on 2.4 mm fins that lean out from the foot | fins 6 lines | the fin carries each lug's cone, so nothing overhangs past 45°; the nut pocket opens upward |

**Legacy deck (`DUCT_SPLIT = false`) only.**  Printed as installed, the
skin sits 10 mm up and every one of its layers is bridged.  Its thin
features, checked on the same grid:

| Feature | Model | Printed | Note |
|---|---|---|---|
| main skin | 0.84 | **3 layers** | all bridged across the rib cells; the first is a bridge layer with gaps, the next two close it.  Light-test every quarter |
| edge band | 0.84 | 3 | a rib ring at mid-band (`DECK_BAND_RING`, 20 mm in) splits the 40 mm band into two ~19 mm bridges across it (thick bridges ON); in the two side bands, ties along X (`DECK_BAND_TIES`) cut the bridges along it (below) |
| under the marks | 0.84 − 0.28 + a strip | 3 | the legacy deck gets no part outlines or labels (`deck_marks()` is false for it; they are on the top-down decks since 2026-12-05), and no tape line either while `TAPE_MARK` is off (2026-12-05); with it on, the line takes the top layer and a strip under it puts one back |
| skirt lip wall | 1.35 wide | 3 lines | 10 mm tall; the 1.6 × 1.2 ridge is the first layer on the bed |
| pocket floors (all) | 0.84 | **3** | only with `DECK_SOCKETS` (off since 2026-11-07); same bridged skin (`SOCK_FLOOR`, asserted ≥ 3 layers) |
| duct wall | 2.4 | 6 lines | 3 wall loops each side: solid, airtight by construction |
| guard grid rings | 1.6 wide × 3 thick, top edges chamfered 0.4 | 4 lines / 11 layers | the first layers, on the bed; spokes stay 2.4 |
| guard half-bars at the seams | 1.2 per quarter | 3 lines | joined pairs make 2.4 bars; worst assembled opening 6.7 ≤ 7 mm (probe rule) |
| rims, lips, slot lip | 2.34 tall; 2.4 / 1.35 wide | 9 | 5 / 3 lines wide; the slot lip only with the nozzle (`THRUST = "nozzle"`), the pocket rims only with `DECK_SOCKETS` |
| tray pegs | Ø11.2 × 1.5 | 6 | only with `DECK_SOCKETS`; on the top surface |
| grid ribs | 0.9 wide × 10 tall (on the grid, asserted) | 2 lines (classic: two 0.42 outer lines + gap fill) | a two-layer foot (`DECK_RIB_FOOT_H` = 0.48), drawn 0.4 wider each side, anchors them to the bed |
| half-ribs | 0.45 wide × 10 tall | **1 line** | along X through the middle of every cell, cutting the skin's worst bridge from ~46 to ~24 mm; same foot (1.25 wide).  Needs `detect_thin_wall` (slice_all sets it for the decks): without it the classic generator prints a collapsed, over-extruded double loop.  Scaffolding for the skin, not structure: a sagged or broken one costs nothing once the skin is on |
| side-band ties | 0.9 wide × 10 tall | 2 lines | in line with the X ribs and half-ribs (every 23.8 mm), lip wall to rim, only in the two side bands; same foot |
| seam ribs | 1.6 wide × 10 tall | 4 lines (classic) | lip to lip, band included, so the seam skin's edge is never an overhang; same foot |
| dovetail sockets | 1.8 mm walls round the tail | 4 lines | 10 × 10 blocks, bed up; the tail neck is 4 mm |
| edge dovetail keys | 10 × 10 blocks | 4 lines round the socket | in the band, 9 mm in from the edge; band-skin deep |

Nothing on the deck is thinner than three layers.  The only one-line
walls are the half-ribs, which only have to hold the skin up while it
bridges.

**Bridge direction (2026-11-07 printability pass).**  The ribs only cut the
spans if the bridge lines cross them.  Bambu's auto angle picks one
direction for the whole skin layer, and on these quarters it ran the lines
along the side bands: 100–154 mm free spans.  slice_all.ps1 now forces
`bridge_angle = 90` for the decks (lines along Y), so over the grid a
line runs from one X rib or half-rib to the next, and in the side bands
from one tie to the next; the front and back bands span edge to ring
across their width.  Checked in the G-code of all eight quarters
(each bridge line at z 10.28 against the extrusion at z 10.00 under
it, arcs included): the longest free span is **22.9 mm** on every
quarter, none over 26 mm (deck_fit_test 21.6); the skin is bridge 10.28,
solid 10.56, top 10.84 everywhere, and no quarter has an overhang wall.
Masses changed by under 0.1 g.  The .scad asserts `DECK_SKIN`,
`DECK_BAND_SKIN` and `SOCK_FLOOR` ≥ 3 × `LAYER_H` and `DECK_RIB_H` on the
layer grid.

### 9.2 How it is built

```
  section through a joint (deck as installed; it prints the other way up)

   skin 0.84 (3 solid layers)    band 0.84 (3 layers), 40 mm wide, one rib ring
  ════════════════╤╤══════════════════════════  ← edge dovetail keys lock
       ┃     ┃    ││    ┃     ┃                    the band across the joint
       ┃grid ┃    ││    ┃     ┃  grid ribs 0.9 × 10, 55 mm triangles,
       ┃     ┃    ││    ┃     ┃  down to the lip's bottom
                  ││  seam ribs 1.6 × 10, back to back, glued

  plan view of a dovetail key (every layer, skin included, is the same)

          quarter A  │  quarter B
        ┌────────────┼────────────┐
        │        ╲▔▔▔│            │   10 × 10 block straddling the joint;
        │  tail ► ▏  │            │   A's tail (4 neck, 6 tip, 3 deep)
        │        ╱▁▁▁│            │   sits in B's socket, 0.2 clear all
        └────────────┼────────────┘   round.  Goes together only by
                     │                lowering A straight down onto B.
```

- **Skin**: 0.84 mm (3 × 0.28 over the 0.20 first layer's grid, solid on
  the bed).  A 40 mm band round the edge
  is outside the grid (the edge dovetail keys are in it).  (The legacy
  deck bridges the skin, and carries a rib ring at mid-band, one-line
  half-ribs and side-band ties to keep each bridge short: §9.1a.)
- **Ribs**: 0.9 × 10 mm triangle grid (two 0.45 lines), closed by a rim
  round every edge of the rib zone.  The
  grid runs all the way in to the bore's stub wall (r 66 → 68.4).  The thrust
  fan build has no slot (the ribs run under solid skin); with
  `THRUST = "nozzle"` the slot is cut and has no ribs round it.
- **Duct columns**: four Ø10 columns on the diagonals at r 72.4, one in
  each quarter, skin to the lip's bottom, with M4 pilots open at the top
  face.  They follow the bore (`FD_SCREW_R`), unlike the keys.
- **Deck joints — no screws.**  The first deck's seam screws sat under
  the deck between the ribs, where a driver could barely reach them, and
  the horizontal holes printed small.  They are gone.  Every joint is now
  held by **vertical dovetail keys** (`DT_*`): a solid 10 × 10 mm block
  straddling the joint, with a tail on one quarter and its socket on the
  other, cut straight through the block **and the skin**.  Because every
  layer has the same outline, a quarter goes on only one way — **lowered
  straight down** onto its neighbour — and once in, the joint cannot pull
  apart sideways.  Nothing to reach underneath, no ribs in the way, no
  hardware.  Eleven keys, the race deck's, at the same places.  The inner
  four sit just outside the bore (centre r = 73, `DT_DUCT_R`, a fixed
  number so the two decks share it) and are deck depth, as are
  the middle four (y = 100, y = −91, x = ±118); the three
  edge keys (`DT_EDGE_IN`: 9 mm in from the edge at both ends of the side
  joint and the back end of the centre joint, where the side bows out by
  the lip crown) are band-skin deep and keep the edge band in line, which
  the jigsaw tabs used to do.  Owners alternate, so every quarter has
  both tails and sockets.  The 1.6 × 10 mm seam ribs still run along each
  inner edge and sit back to back; they are glued.  The centre joint's
  front end has no free band (the stick stand sits there), so it has no
  edge key; the stand, glued across it, ties it instead.  (On the legacy
  deck the inner four keys run up the duct to z = 48 and hold its seams.)
- **Assembly order is free**: lower front-right onto front-left, back-right
  onto back-left, then the front pair onto the back pair.  All joints
  slide vertically, so the last quarter can always go in.
- **Strength**: a PLA tail with a 4 mm neck, 10 mm tall, takes
  a few hundred newtons in tension before it shears.  The glue does the
  sealing and stops the keys working loose;
  the keys carry the load.  Picking the craft up by one quarter is fine.
- **The duct**: one piece, so it has no seams to glue and cannot go out of
  round.  Its foot ring sits on the skin over the guard's solid rim, its
  four ears screw into the columns, and tape round the foot seals it
  (§1.1).  Its foot covers the top of the inner four keys, which are
  flush with the skin.
- **Splices**: the parts glued across the joints (stand, both trays) tie
  them further once everything is in.  (With `DECK_SOCKETS` their pockets
  did; the parts-in-pockets fit was checked by intersecting the deck with
  every part seated in its pocket: empty.)

### 9.3 Build order

0. **Measure the propeller across its tips.**  127 mm is drawn, with
   2.5 mm round it.  Over 128: raise `TIP_CLR` and re-export the quarters,
   `fan_duct` and `fan_cage` before printing any of them (§2).
1. **Print `bdeck_fit_test`** (the race deck's, 24 g): its key pairs
   settle `DT_CLR` for both decks (too tight: **up** 0.05; wobbly:
   **down** 0.05) and its columns the M4 fit.  `deck_fit_test` (archived,
   9 g) adds one of the duct's columns with its piece of the guard, if
   you want to drive a screw into that first.  Reprint the coupon, not
   the quarters.
2. **Print** the four quarters **top face down, no brim, no auto support**
   (the STLs are already the right way up), then `fan_duct` and
   `fan_cage`.  Nothing to snap out.  Hold each quarter up to a bright
   light: no pinholes in the skin.  Drop an M3 nut into each of the
   duct's six lug pockets.
3. **Dry-fit — no glue yet.**  On a flat table, top side up: hold
   front-left still and **lower front-right straight down** onto it until
   the skins are flush.  Same for the back pair.  Then lower the front
   half onto the back half.  No tools, nothing underneath to reach.  If a
   key binds, do not force it: a light scrape of the tail's sides with a
   knife fixes one key; if they all bind, raise `DT_CLR`.  Set `fan_duct`
   on the skin: its four ears must sit over the four pilots.
4. **Glue, in place.**  With the deck assembled and pressed flat on the
   table, wick **thin CA** into every dovetail and down every seam from
   the top: it runs into the 0.05 mm gaps by itself.  No gel CA anywhere:
   the duct has no seams.
5. **Tape every deck joint underneath** with clear packing tape.  The
   underside is the lid of the air cushion: a leak here is lift lost.
6. **Duct on.**  Drive 4 × M4 × 10 down through the ears into the deck's
   columns, snug, not tight, then run clear tape all the way round the
   foot, half on the foot ring and half on the skin.  The cage is still
   off: its rim would cover these screws.
7. **Skirt on** (taped, root §9.1b), cut from `rs550/skirt_cut_template.pdf`
   (`node tools/skirt_cut_template.js --config rs550/skirt_template_rs550.json --out rs550/skirt_cut_template.pdf`),
   FRONT mark forward.  Deck upside down; wrap the back edge up the wall
   and over the ridge and tape it round the wall, lapping onto the tape
   mark; then both sides, then the front, pulling the sheet flat as you
   go.  Run a finger round the wall: tape over plastic over the ridge
   everywhere, no loose edge for the bag to lift.
8. **Wear pad and skirt holes — do not skip this.**  Still upside down,
   skirt on: tape the 14 cm wear pad to the centre of the bag's outside
   face (chamfered edge toward the track), packing tape over its face
   onto the plastic.  Then cut **six ~Ø25 mm holes** on a 100 mm radius
   round it, never under the pad, each through a ~40 mm patch of clear
   packing tape (the workshop's own step: the tape stops a hole tearing
   into a rip).  The cut template marks them; page 2 of
   `skirt_hole_template.pdf` (`node tools/skirt_template.js`) is the same
   ring on its own, its centre cut out to the pad so it drops round it.
   These holes are where the cushion air escapes under the craft: **a bag
   with no holes inflates but lifts nothing** (§5.3), which is exactly
   what a first build that skips this step does.
9. Flip it.  **Set the thrust cradle (`tfan_cradle_low`, or the 120) on
   the skin at its columns, `tf_fwd()` 13.8 mm forward of the old slot
   centre, inlet to the front, and drive 4 × M4 × 10 into the deck
   columns, snug, not tight.**  No glue: it comes out for service.  Slide
   the thrust fan in (root §8.8).  Motor onto the cage, prop on, cage
   onto the duct's six lugs, and turn the propeller by hand (§1.1).
   Tape the packs and switches down (root
   §8.5); trays, bin and stand glued or foam-taped onto the skin.

### 9.4 Checks

| Check | How | If it fails |
|---|---|---|
| Fit | `bdeck_fit_test` (or `deck_fit_test`), before the quarters | dovetail too tight → `DT_CLR` **up** 0.05, wobbly → **down** 0.05 |
| Skin airtight | hold each quarter up to a bright light before assembly: no pinholes (three solid layers on the bed, so there should be none) | tape the spot underneath, inside the bag |
| Duct joint airtight | fan on, craft floating: run a damp finger round the duct's foot | press the tape down, or another turn of tape |
| Tip clearance | turn the propeller by hand with the cage screwed on: about 2.5 mm to the wall all round, nothing touching | loosen the six cage screws, shift the cage within their play, retighten; if a tip still rubs, raise `TIP_CLR` and reprint the quarters, duct and cage (§2) |
| Deck joints airtight | float the craft and run a damp finger along the seams; the fan note changes if a joint is open | more tape underneath |
| Probe rule | a 7 mm dowel must not pass any guard opening, probing the assembled deck from below — worst case is a half-bar pair at a seam (6.7 mm with 0.2 misalignment) | check at the dry fit: lift the quarter and lower it again; after gluing, a strip of tape across the gap underneath |
| Startup inflation | craft on the track, fan on: the bag must inflate and the craft lift within ~2 s.  The guard has no nubs (the fan's flow blows the plastic off it), so watch that the plastic does not suck flat onto the grid | check the six skirt holes exist; if the plastic seals on the grid, add four hot-glue dots (~4 mm) on the grid's underside as standoffs |
| Flat | the assembled deck lies flat on a table with no rocking | check during the dry fit; glue with the deck pressed flat on the table |
| Size | 330 × 320 mm assembled; measure the floating craft in a 400 mm square (rule 3a) | the propeller's lower bag pressure puffs the sheet less than the blower's |
