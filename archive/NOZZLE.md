# The nozzle and its speed cards (retired)

**Retired 2026-12-05.**  The nozzle (`nozzle`, `nozzle_v1`, `nozzle_v2`)
and its speed plates and cards (`plate`, `plates`, `plate_zero`,
`plate_test`) were the craft's thrust before the thrust fan.  On the track
the nozzle did not push the craft hard enough, so a fan on its own pack
replaced it (`ENGINEERING_CHECK.md` §8.8).  Their STLs are in
`archive/stl/` (the v1 set in `archive/stl/v1/`).  The code is still in
`hovercraft_parts.scad` and still renders them: `THRUST = "nozzle"` draws
the nozzle and cuts the deck's slot, and `NOZZLE_V` picks v1 or v2.  Do not
print them for the race build.

These are the parts of the engineering check that were only about the
nozzle, moved here when it was split by build.  Each keeps the section
number it had there, so a citation of "§3" or "§5.4" still reads the same.
The nozzle and a card weighed ~70 g (`G_NOZZLE`).  The race build is
`ENGINEERING_CHECK.md`; the RS-550 + propeller backup is
`rs550/ENGINEERING_CHECK.md`.

---

## 1.2 How it mounted (the nozzle's rows of the parts table)

| Part | Mounts by | Load on the joint |
|---|---|---|
| nozzle | glued over the slot, 10 mm flange all round | bag pressure × slot area ≈ 240 Pa × 3000 mm² = **0.7 N** lifting it. Trivial, but the joint must be **airtight**. |
| speed card | drops into the guide on the nozzle's back wall; hangs from its T head (§3) | 0.4 N pressing it against the guide plate, which is what seals it |

---

## 3. Speed card (nozzle v2)

```
  side view, back of the nozzle          front view of a card
        roof ─────┐
   box  │         │ wall                    ┌──────────────┐  T head 74 × 6 × 8,
   240  │   ·     │┊│ card  ┃ guide plate   │     "12"     │  number cut in the top
   Pa   │   ·     │┊│  2 mm ┃ 2.4 mm        └──┬────────┬──┘
        │  exit   │┊│       ┃                  │        │  body 60 wide, 56.5 tall
        │  Ø46 ───┼┊┼─ hole ┃ Ø46              │   ◯    │  hole on the exit axis
        │         │┊│       ┃                  │        │
   floor└─────────┴─┴───────┸────             └────────┘  0.5 mm above the floor
                    0.5 mm clearance slot, open at the top
```

- The card hangs from its head on top of the guide.  The head is the datum,
  so every card sits at the same height and its hole is always inside the
  46 mm exit.  Height tolerance is irrelevant to the orifice area.
- Bag pressure pushes the card against the guide's outer plate with
  p × A_exit = 240 Pa × π × 23² mm² = **0.40 N**.  That contact, around the
  exit, is the seal.  It gets tighter the harder the fan works, and it does
  not depend on how the card was printed.
- The only leak path is the 0.5 mm slot clearance up to the mouth under the
  head: ~30 mm² if the head seals nothing, ~2–5 mm² with the head sitting flat
  on the guide top.  Either way it is the **same for every card**, so the
  calibration absorbs it.  Variation card to card is ±0.05 mm of thickness ≈
  ±3 mm², against ±8 mm² for the press fit, with no wear over time.  A strip
  of 2 mm foam under the head takes it to zero if you want.
- Nothing to tune.  The slot is deliberately loose (`CARD_CLEAR` 0.5): if a
  card does not drop in under its own weight, the slot is too tight, not the
  card too loose.
- The "0" card is a true zero for the drift test.
- Hole sizes round to 0.1 mm (`plate_hole`).  Whole-mm rounding was 7 % of
  the slow cards' area and merged 17 s with 17.5 s.
- Cards up to 42 mm fit the 46 mm exit, which covers a 6 s card for any
  magic number up to 252; §5.4 shows the real range is about 10–34 mm.  A
  card is ~10 g vs 18 g for a plate.

### 3.1 v1 vs v2, and how to decide between them

The printed v1 socket came out with a good fit, so both are in play.  Set
`NOZZLE_V` to pick; the export script writes the v1 set to `archive\stl\v1\` (archived 2026-12-05).

| | v1 press-fit plate | v2 drop-in card |
|---|---|---|
| What makes the seal | the fit of a Ø50 boss in the seat | bag pressure pressing the card on the guide plate |
| Depends on the printer | yes: 0.1 mm changes the leak by ~16 mm² | no: the slot is 0.5 mm loose on purpose |
| Plate-to-plate variation | ±8 mm² of leak for ±0.05 mm of boss | ±3 mm² |
| Wear | PLA on PLA, loosens over a season | none, nothing rubs |
| Swap time, 8-minute window | push/pull, needs a firm grip | drop in, 2 s |
| Can it come out mid-run | if loose, yes (construction penalty) | no, gravity + pressure hold it |
| Supports to print | nozzle: yes, everywhere | none |
| Orifice weight | 18 g | 10 g |
| Printed so far | nozzle + plates, fit is good | nozzle rendered, not printed |

**Test to settle it** (same day, same battery state, nickels aboard):

1. Print the v2 nozzle, `plate_test` and `plate_zero` only (not the full
   set).  Glue nothing yet: tape the v2 nozzle over the slot for the test.
2. With each nozzle, run the 22 mm orifice 5 times over the 185 cm track
   and write down the times.  Then the 15 mm one 5 times.
3. Compare the **spread** (max − min) of each set, not the average.  The
   average is what calibration fixes; the spread is what loses points.  A
   spread of 0.3 s at TT = 12 is 1 point of Time Score; 1 s is 3.3 points.
4. Pull the orifice out and put it back between runs, so the test includes
   the thing that actually varies.
5. Drift test with both "0" orifices: the craft should sit still.  If one
   creeps backwards, that nozzle leaks.

Whichever has the smaller spread is the one to glue down.  If they tie,
v2's advantages are the ones that show up later (wear, a different print
batch, a cold gym), so tie goes to v2.

## 5. Physics (the nozzle's part)

### 5.4 Thrust, timing and the "magic number"

The nozzle is an orifice fed by bag pressure.  Jet speed v = √(2p/ρ), mass
flow ρ·Cd·A·v, so thrust **F = 2·Cd·A·p**.  With m = 2.05 kg, s = 1.85 m
(rule 6d), from rest: t = √(2s/a), a = F/m.

At 243 Pa:

| Plate hole | Thrust | Accel | Run time | d × t |
|---|---|---|---|---|
| 10 mm | 0.024 N | 0.0115 m/s² | 17.9 s | 179 |
| 13 mm | 0.040 N | 0.0195 | 13.8 s | 179 |
| 22 mm | 0.114 N | 0.056 | 8.1 s | 179 |
| 30 mm | 0.213 N | 0.104 | 6.0 s | 179 |

Three things fall out of this:

1. **t ∝ 1/d** exactly, so the workshop's "hole = magic ÷ time" is the right
   law, and the magic number is a real constant of the craft (d × t).
2. **The magic number does not depend on mass.**  F ∝ p ∝ W/A_cushion and
   a = F/m, so the mass cancels: magic = √(4·s·A_cushion / (π·Cd·g)).
   Loaded or empty, the same plate gives the same time.  (It does depend on
   bag-to-cushion pressure ratio, which is why it must be calibrated, not
   computed: this estimate gives ~180–200, the workshop's example craft was
   242.)
3. **Range**: TT 6 s needs ~30–34 mm, TT 18 s needs ~10–11 mm.  All inside
   the 48 mm socket through-hole with room to spare.

Air drag is negligible: at the fastest run (avg 0.3 m/s) it is ~0.002 N
against 0.2 N of thrust.

---

## 9. The deck's pockets

### 9.1 The sockets

**Off since 2026-11-07 (`DECK_SOCKETS = false`, `DECK_MARKS = false`).**  The
reprint starts from a smooth top skin: nothing is cut into it except the
blower port and the cradles' M4 pilots, and the parts sit on the flat skin
(`sock_d()` = 0, so the cradles' fan heights are 1.5 mm higher than with
pockets).  Whatever locates the trays, bin and stand gets added on top of
the skin instead.  What follows is the pocket design, kept because the code
still builds it when the knob is true.

The fan tube and fan guard no longer have pockets — they are part of the
prop deck's quarters (`rs550/ENGINEERING_CHECK.md` §1.1).  The remaining pockets are recesses in the top surface.
The deck prints top face up, so every pocket floor is skin: **bridged**
10 mm above the bed across the rib cells, like the rest of the skin, with
the pocket walls and rims printed upward from it.

| Part | Pocket | Notes |
|---|---|---|
| nozzle / tfan_cradle | its 128 × 64 flange outline, 1.5 deep; the flange (2.4 mm) sits 0.9 proud | **Thrust fan** (`THRUST = "fan"`, the build): a solid floor and four Ø10 columns with M4 pilots under the cradle's end flanges.  **Nozzle** (`THRUST = "nozzle"`): the floor goes down to the slot, and a 1.35 mm **lip** stands round it, 0.3 inside the nozzle's own slot edge.  The deck slot is 96.7 × 26.7 mm (2 580 mm², still 1.5× the 46 mm exit); the speed cards are calibrated with it in place, so nothing changes |
| nickel trays (2) | 53 × 91, 1.5 deep | six **pegs** (Ø 11.2, flush with the deck top) stand up through the trays' 12 mm floor holes |
| coin bin | 53 × 55, 1.5 deep | |
| stick stand | 46 × 32 plate + a 32 wide neck out through the front edge, 1.5 deep | the deck keeps a 4 × 7 mm **shoulder** each side of the neck: the stand's wide plate stops on it, so the stand cannot slide forward off the deck (it used to be held by glue alone) |

- **Fit — the direction flipped.**  The pocket walls used to be first-layer
  features, squeezed tight by elephant's foot; now they are top-surface
  features and come out at or slightly **over** size.  If a part rattles in
  its coupon, tune `SOCK_FIT` **down** (expect ~0.1); never pre-tighten
  without the coupon.  The
  dovetails (`DT_CLR`, 0.05 per side after two fit tests) are cut the same way through every
  layer; tune them on the duct-seam coupon pair.
- **Rim**: 2.4 mm of solid at deck-top height round every pocket.
- **Floors are 3 layers (0.84 mm) — and so is the whole skin now.**  Every
  skin layer starts with a bridge layer, which has gaps between its lines;
  two more layers over the bridge close it.  Hold every quarter up to a
  bright light before assembly; any patch that glows through gets a strip
  of packing tape on the underside, inside the bag, where it costs nothing.
- **Airtightness**: the duct needs no sealing at all — it is the same piece
  of plastic as the deck.  The nozzle pocket still locates a separate part,
  and a press fit is not a seal: run a bead of hot glue or silicone round
  the inside of the pocket before pressing the nozzle in.
- The two outer side-joint keys (x = ±118) run up through the tray
  pockets, between the pegs: the dovetail outline shows in the pocket
  floor and the tray covers it.
- What a pocket pad adds is only its rim and pegs; the old fan ring
  (+15 g) is gone with the part it held.
