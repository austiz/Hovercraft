# Hovercraft — Science Olympiad Div B 2027

3D-printed parts for a competition hover racer (Bambu P1S, PLA). Everything is in one
parametric file, `hovercraft_parts.scad` (~2,800 lines), behind a `PART` selector.
Units mm, Z up, every part is drawn **in its print orientation**.

**Race build = the latest design (2026-12-05): the low-profile blower.** Lift from a Delta
BFB1212GH blower (`bdeck_*` + `blower_cradle_low` + `blower_guard`), thrust from a Wathai fan in a
low-profile cradle (`tfan_cradle_low` + `tfan_guard` for the 92 × 38, `tfan120_cradle_low` +
`tfan120_guard` for the 120 × 38: **size not decided**, the deck takes both, `TFAN` stays 92 until
it is) throttled by swiss-cheese cards (`tfan_cards`), one 12 V NiMH pack each.
`FAN_TYPE = "blower"` and `CRADLE_LOW = true` are the defaults, so `assembly`, `mockup`, the renders
and every `G_*` mass / `BAL` figure are this build: describe and measure it unless told otherwise.
Print `bdeck_fit_test` first. The RS-550 + propeller (`deck_*` + `fan_duct` + `fan_cage`) is the
**backup** lift fan, redrawn on 2026-12-05 to be built and raced against the blower: keep it
buildable, but describe the blower first. Its STLs and pictures are in `rs550/`.
Retired parts are in `archive/` (below).

## Where things are

| Path | What |
|---|---|
| `hovercraft_parts.scad` | header comment (part list, hardware, build order, rule notes) → knobs by section (`// ------- <name>` lines; grep these, line numbers drift) → helper modules → one module per part → `assembly()` (rule checks) → `PART` dispatch chain at the very bottom |
| `stl/` | committed exports of the race build. **Regenerate after any geometry change** (`export_stl.ps1`) |
| `archive/stl/` | retired parts (2026-12-05), `$archived` in `export_stl.ps1`: the tall guarded cradles (`blower_cradle`, `tfan_cradle`, `tfan120_cradle`), the nozzle and its cards (`nozzle`, `plates`, `plate_zero`, `plate_test`; the v1 set in `archive/stl/v1/`), `tfan120_adapter`, `templates` and the prop deck's `deck_fit_test`. Still in the .scad, exported, sliced and verified; don't print them for the race build |
| `rs550/` | the archived RS-550 + propeller backup build: `rs550/stl/` (`deck_*`, `fan_duct`, `fan_cage`, `fan_cage_hs390`, its own `mockup_assembly.stl`), `rs550/mockup/` (its pictures) and the motor's listing photo. Still exported, sliced and verified like the rest; the code stays in the one .scad |
| `mockup/` | pictures of the race build (blower lift, thrust fan), from `tools/render_mockup.ps1`; `09_deck_marks.png` is the bare deck from above with its engraved outlines and labels painted black, `10_thrust_inlet.png` the thrust fan's inlet with a card on the guard, `11_thrust_cards.png` the ten throttle cards side by side |
| `PRINT_SETTINGS.md` | per-part slicing table (walls, infill, brim, supports, g, time) |
| `ENGINEERING_CHECK.md` | the race build's (blower) math and slicer behaviour, plus what both builds share: rules, mass, start line, batteries, skirt lip (~1,150 lines: grep it, don't read the whole thing). Section numbers are kept from before the split; a moved section leaves a one-line pointer. §10 is the 2026-11-07 buffer review: what was kept, what was rejected and why, so don't re-derive those |
| `rs550/ENGINEERING_CHECK.md` | the RS-550 + propeller backup's engineering check: fan stack, motor comparison and test day, HS390, the prop deck's print and thin-spot audit, its six-hole skirt. Same section numbers |
| `archive/NOZZLE.md` | the retired nozzle and its speed cards: mounting, card design, v1 vs v2, thrust and the magic number, the deck's pocket design (`DECK_SOCKETS`) |
| `RECOVERY_PLAN.md` | bench triage after the first failed test (screws, hot batteries, no lift) |
| `RESEARCH.md` | background research |
| `SCAD_PRACTICES.md` | researched OpenSCAD / FDM / AI-CAD practices and how this repo compares |
| `TEAM_AEOLUS.md` | team spirit, not engineering: the craft's name (Aeolus), dance, song + guitar chords, uniforms |
| `skirt_cut_template.pdf` | **the race build's skirt**: the tied centre (6 × Ø28 on r 95 round the screwed-on Ø140 `skirt_pad`, its four screw points, no patches, cut = deck edge + 75 mm), full size on 6 tiled Letter pages + a map and a notes page. Made from `skirt_cfd/template_tied_blower.json` |
| `rs550/skirt_cut_template.pdf` | the RS-550 backup's skirt: 6 × Ø25 at r 100 round the Ø140 wear pad, 40 mm tape patches, R95 corners. Made from `rs550/skirt_template_rs550.json` |
| `skirt_cfd/` | the skirt study (OpenFOAM in WSL, `tools/cfd/`): `SKIRT_SPEC.md` (the tied-centre spec, bench tests) and `final_skirt.json`; `tied_opt/` is the pad-height × bag-height sweep, `stress/` the per-build 3-D runs. The untied P50 pillow (`template_p50_blower.json`) is **superseded**. Blower build only; no study was run for the RS-550 skirt |
| `skirt_hole_template.pdf` | older hole-only template: page 1 the blower's **superseded** 2 × Ø24 skirt, page 2 the RS-550's six holes (still valid, drops round the pad) |
| `tools/verify.ps1` | one-command verify: part lists, `assembly` rules for five builds (race, RS-550 backup, legacy duct, and both with `TFAN = 120`), every part's asserts; `-Stl a,b` / `-Stl all` adds mesh checks (calls `check_parts.js`, `mesh_check.js`) |
| `tools/render_mockup.ps1` | re-renders the pictures: `mockup/` 01–11 the race build (`FAN_TYPE = "blower"`: isos, top, side, blower, thrust fan, underside, pack + switch, deck marks, thrust inlet, card plate), `rs550/mockup/` 01–07 the RS-550 backup (`FAN_TYPE = "prop"`: isos, top, side, fan, underside, deck marks). `-Only 01_iso_front,06_thrust_fan_closeup` for some (matching names in both folders). Re-run after a change you want to show |
| `tools/motor_model.js` | `node tools/motor_model.js [--rpm N]`: fan motor / lift model |
| `tools/tfan_model.js` | `node tools/tfan_model.js [--v 10.4] [--pmax 250] [--pick 10] [--fit 1:18.4,4:14.9,10:6.9]`: thrust-fan throttle model, swiss-cheese card hole size → run time. `--pick n [--slow 18] [--fast 6]` prints a `TF_CARD_SET` line of n hole sizes with even time steps; `--fit card:seconds,...` (`none` = no card) fits the fan's shut-off pressure and the holes' print shrink to measured track times and prints the re-spaced `TF_CARD_SET`; `--shutter` is the old shutter cards. Its lattice and `CARD_SET` are copies of the .scad's `TF_CH_*` / `TF_CARD_SET`: change both |
| `tools/skirt_template.js` | `node tools/skirt_template.js`: writes `skirt_hole_template.pdf`, the actual-size paper template for the skirt holes (page 1 the superseded 2-hole blower skirt, page 2 propeller), its centre cut-out from `WEAR_PAD_D`. Re-run if the pad or the holes change |
| `tools/skirt_cut_template.js` | `node tools/skirt_cut_template.js --config <json> [--out <pdf>]`: the full-size cut template (outline, ridge line, deck edge, holes, tiles with crosshairs, steps and checks). Race build: `--config skirt_cfd/template_tied_blower.json` (`pad_fix: "screws"` draws the pad's screw points from `skp_nodes()` and checks the holes against `SK_HOLE_*`); backup: `--config rs550/skirt_template_rs550.json --out rs550/skirt_cut_template.pdf`. Reads the deck from the .scad and asserts the layout; `skirt_cfd/template_config.example.json` lists the keys. Re-run both if the deck edge, lip or holes change |
| `tools/skirt_layout.py` | `python tools/skirt_layout.py` (needs matplotlib): writes `skirt_layout.png`, the one-page picture of the race build's tied-centre skirt (sheet cut, `skirt_pad` and its four screws, the six holes, a floating section, the simulated figures at 9.9 / 11 / 12.2 V, build steps). Not actual size; sizes come from the .scad and `skirt_cfd/template_tied_blower.json` (asserted equal), the floating figures and film shape from `skirt_cfd/tied_opt/results`. Re-run if the deck edge, lip, pad, pillars or holes change, or the sweep is re-run |
| `tools/flatten_preset.js` | used by `slice_all.ps1`: resolves a Bambu Studio system preset's inherit chain into one flat JSON the slicer CLI can load |
| `reference/` | the 2027 rules PDF and the source workshop (`Hover Racer Workshop.html`). Big: search them, don't load them whole |
| `sliced/`, `_*.scad`, `*.3mf` | gitignored output and scratch |

## Toolchain (Windows)

- OpenSCAD nightly (Manifold): `%LOCALAPPDATA%\Programs\OpenSCAD-Nightly\`.
  `openscad.com` is the console build (waits, returns exit code; use it headless),
  `openscad.exe` is the GUI.
- **MCP `openscad`** (`.mcp.json`): `render` (PNG), `measure`, `validate`, `check`,
  `export_model`. Use it first when you want to look at a part. `MCP_ALLOWED_PATHS` is
  the repo root only, so put scratch wrappers in the repo as `_*.scad` (gitignored), not in temp.
- Bambu Studio: `C:\Program Files\Bambu Studio\bambu-studio.exe` (path hard-coded in
  `slice_all.ps1`; also needs `node` on PATH). After export, slice what changed with
  `powershell -ExecutionPolicy Bypass -File slice_all.ps1 -Only deck_fl,deck_fr` and take
  g/time from `sliced\summary.json`. Don't estimate them.
  Filament: SUNLU PLA+ 2.0 (black) in AMS slot 4, Bambu's system preset
  `SUNLU PLA+ 2.0 @BBL X1C` (it lists the P1S 0.4; 220 °C, 22 mm³/s, 1.21 g/cm³).
  `tools/flatten_preset.js` looks in brand subfolders and user presets, and falls back to the
  install's `resources\profiles\BBL` when Studio's `%APPDATA%` system cache is missing.

### Headless render (CLI fallback)

PowerShell mangles `-D PART="..."`. Use a one-line wrapper (the last assignment wins):

```powershell
"include <hovercraft_parts.scad>`nPART = `"wear_pad`";" | Set-Content -Encoding ascii _peek.scad
& "$env:LOCALAPPDATA\Programs\OpenSCAD-Nightly\openscad.com" -o _peek.png --imgsize=1024,768 _peek.scad
# STL: -o stl\wear_pad.stl    camera: --camera=0,0,0,55,0,25,500    other knobs: add `nNOZZLE_V = 1;
Remove-Item _peek.scad
```

Failure = nonzero exit or a **case-sensitive** match on `ERROR|WARNING|not.*manifold`.
The nightly's `Fontconfig error` line is harmless.

## PART values

**The race build (latest design):**

- `assembly` (rule-check echo, not printable) · `mockup` (view-only STL, never print)
- `bdeck_fit_test` (**print first**: the race deck's blower port with the cradle's four pilots,
  the thrust-fan columns for both fans, an outer and a back-edge key pair;
  top face down; screw the real `blower_cradle_low` on and slide the blower in)
- `bdeck_fl` `bdeck_fr` `bdeck_bl` `bdeck_br` `bdeck` (preview of all four) `blower_cradle_low`
  (**the race lift fan**: a Delta BFB1212GH standing on its outlet edge in a low-profile cradle,
  only its bottom third (`BLW_LOW_H` 40) held, blowing straight down through a port in the deck; it
  slides in, no screws through it, and its weight seals it on foam strips. These PART names set
  `BLOWER`, and so does `FAN_TYPE = "blower"` (the default) for every shared part; the `PROP_PARTS`
  list stays prop whatever `FAN_TYPE` says)
- `tfan_cradle_low` (92 mm) `tfan120_cradle_low` (120 mm) `tfan_card` (`TF_CARD_N`) `tfan_cards`
  (cards 1–4) `tfan_cards_b` (5–8) `tfan_cards_c` (9, 10) `tfan_zero` (thrust fan **instead of the
  nozzle**: a Wathai 92 × 38 or 12038
  case fan on edge in a cradle that sits flat on the skin and screws down with 4 × M4 × 10 (the
  fan slides in, no screws through it), bottom third held (`TF_LOW_H`), throttled by a
  **swiss-cheese card** standing in the corner guides (the user's design, 2026-12-05; the shutter
  cards are gone). Every card covers the whole inlet and has the same 90 round holes over the
  blade annulus (`tf_ch_pts()`, a honeycomb lattice of pitch `TF_CH_MAX + TF_CH_WEB` centred on
  the fan's axis, `TF_CH_OVER` past the hub and the rim); only the hole diameter changes
  (`TF_CH_MIN` 2 to `TF_CH_MAX` 6.5 = `GRID_OPEN`), and bigger holes are faster. **The cards are numbered 1 to 10** (the user's call, 2026-12-05:
  "even scaling 1 through 10 to make timing and testing speed easy"; don't go back to hole-size
  numbers): card n has `TF_CARD_SET[n - 1]` mm holes, 1 the slowest, 10 the fastest, and the
  sizes are chosen so each number up takes the same time off the run (1.3 s a card in the model,
  18 s down to ~6 s; ~5.5 s with no card). The number is engraved on the face (it faces the
  front) and on top of the head; the head's text is mirrored in the model on purpose, so it
  reads the right way round on the print, and the 6 and the 9 carry a bar underneath. Model
  only: the fan's pressure curve is unknown. When track times come in, run
  `tfan_model.js --fit` with them and paste the `TF_CARD_SET` line it prints (asserted
  strictly increasing), then re-export the three plates.
  The back quarters have columns for **both** fans
  (`tf_deck_bolts()`). `TFAN = 120` sizes `tfan_card`, the guard and `assembly` (its layout is
  under Balance below). The cradles sit `TF_FWD` (15 mm) forward of the old slot centre
  (`tf_centre_y()`), clear of the skirt tape; the prop deck takes a little less (`tf_fwd()`,
  13.8: the card guide is held `TF_CAGE_MIN` off the cage ring and the base's front edge
  `TF_DUCT_CLR` off `fan_duct`'s foot, so the base's back edge is 4.6 mm clear of the tape lap.
  Only the legacy built-in duct stops it at 7.5, ≤ `TAPE_PROP_SHORT` onto the lap).
  `THRUST = "fan"` (default) leaves the deck's slot solid)
- `nickel_tray` `tray_bar` `coin_bin` `bin_lid` · `stick_stand` · `wear_pad` (backup skirt only:
  the race build's tied centre uses `skirt_pad` instead). Since 2026-12-05 the bin has two 41 mm
  slots for 20 loose nickels each (the fifth roll, unwrapped; no half-roll slot), is 45.8 mm deep
  and sits on the centreline in front of the lift fan on both decks (`BIN_POS` (0, 98); only the
  legacy built-in-duct deck keeps it at (62, 94))
- `skirt_pad` `skirt_gauge` `skirt_posts` (the **tied skirt centre**: the race build's skirt,
  blower deck only, new 2026-12-05, simulated only; the untied P50 pillow is superseded. Each `bdeck_*` quarter has a Ø12 pillar on its underside
  (`SKP_DECK`, `skp_deck_add()` / `skp_deck_cuts()`) on the rib crossing nearest the centre
  (`skp_nodes()`, (±27.5, ±47.63)), ending `SKP_DROP` 25 mm below the ribs with an M4 pilot, so
  the quarters are 35.8 mm tall. Four M4 × 10 go through the pad's bosses and the sheet into the
  pillars (the pilot is `SKP_PILOT` 20 mm deep, so an M4 × 16 rescues a worn thread); the gauge locates on the pad's centre peg and a boss and traces the six air holes
  (`SK_HOLE_D` 28 at `SK_HOLE_R` 95; Ø25 until 2026-12-05, when the 3-D skirt runs showed it
  dragging. Ø30 is the only later size: the largest that stays 10 mm off the pad's rim). `skirt_posts` (press-on posts, same end height) is only
  for a quarter printed without its pillar. No cords, buttons or rib anchors. The pad's bosses are the
  craft's feet at rest; `SKPAD_GLIDE` (off, untested) adds pockets for PTFE furniture glides.
  `G_SKPAD` (19 g) is in the `BAL` line, but the pad is not drawn in `assembly` and
  `bdeck_fit_test` has no pillar. `SKIRT_SPEC.md`, `final_skirt.json` and
  `skirt_cut_template.pdf` describe this skirt)
- `blower_guard` `tfan_guard` (92 mm) `tfan120_guard` (120 mm) (**the low cradles' finger
  guards**, rule 3f-i, new 2026-12-05, nothing printed yet. A stock wire grille does not fit: the
  fans' lower holes and the grille rims sit inside the cheeks. Each guard is a saddle: a plate
  whose round lower end drops into the cradle's scallop, hung from a strap over the fan's top.
  No screws, the cradles are unchanged, and the guard lifts off like the fan. `blower_guard` is
  one 4 mm plate of `GRID_OPEN` slots with a barbed strap down the blower's back; `tfan_guard`
  is a U with a plate on each face: slots at the outlet, and at the inlet a honeycomb
  (`tf_guard_comb_2d()`, cells `GRID_OPEN` across the flats) on the cards' own lattice, so a card
  lies flat on it with each hole in front of one cell. The plate rests `BG_FIT` low in its
  scallop; the cells are drawn that much high so they end up on the fan's axis. Changing
  `TF_CH_MAX` or `TF_CH_WEB` means reprinting the guard and every card. The blower inlet and both
  thrust-fan faces still have to pass the 3/8" dowel check on the printed parts)

**Backup (RS-550 + propeller, STLs in `rs550/stl/`):** `deck_fl` `deck_fr` `deck_bl` `deck_br`
`deck` (preview) · `fan_duct` · `fan_cage` `fan_cage_hs390`.
Since 2026-12-05 the duct is its own part (`DUCT_SPLIT = true`): the quarters print top face
down like the blower deck, with the bottom guard flush with the top face, a short stub wall
round the bore underneath and four Ø10 columns with M4 pilots on the diagonals. `fan_duct` (one
piece, no seams: bore `TUBE_BORE` 132, `TUBE_H` 50, a foot ring, four ears, six M3 nut-trap
lugs) screws down onto the skin with 4 × M4 × 10 and its foot is taped; `fan_cage` bolts onto
its lugs. The duct goes on **before** the cage (the cage rim covers the ear screws), and the
propeller goes in from above with the cage off. `TIP_CLR` is 2.5 mm (was 4.5): measure the
propeller before printing, because the bore, the deck's columns and the cage all follow it,
so a change means reprinting the quarters, the duct and the cage. `DUCT_SPLIT = false` with
`TIP_CLR = 4.5` is the legacy deck with the duct built into the quarters (top face up,
`$deckLegacy` in `slice_all.ps1`); `verify.ps1` still runs its `assembly`.

**Archived (still render; export to `archive/stl/`):** `blower_cradle` `tfan_cradle`
`tfan120_cradle` (the tall cradles, guards built in; `CRADLE_LOW = false` shows them) ·
`tfan120_adapter` (for back quarters printed before 2026-12-05) · `deck_fit_test` (the prop
deck's) · `nozzle` (= v1 or v2 by `NOZZLE_V`) `nozzle_v1` `nozzle_v2` `plate` (`PLATE_TIME`)
`plates` (`PLATE_BATCH`) `plate_zero` `plate_test` (`THRUST = "nozzle"` shows the nozzle and
cuts the slot; it sits on `slot_centre()`) · `templates` · `fan_tube` `fan_guard`
(**foam-board deck only**, not exported at all).

Fit knobs, all per side: `DT_CLR` (deck dovetail keys; the quarters have no screws and no
jigsaw tabs), `PLATE_FIT`, and `SOCK_FIT` (deck pockets, only with `DECK_SOCKETS`). Tune
`DT_CLR` by printing `bdeck_fit_test` first.

**Flat skin (2026-11-07):** `DECK_SOCKETS = false`. No pockets: nothing goes through the deck's
top face except the blower port and the cradles' M4 pilots; parts sit on the flat skin
(`sock_d()` is 0). Anything that **locates** a part gets **added on top** of the skin, not cut
into it. The pocket code stays (true brings it back).
**Marks and labels (asked for on 2026-12-05, `DECK_MARKS = true`):** the top face is the craft's
map, engraved one layer deep (`tape_mark_d()`: `FIRST_LAYER_H` on the top-down decks) with a
layer added under every mark, so the skin keeps 3 layers. `deck_marks_2d()` draws a 1 mm outline
just **outside** each footprint (`deck_mark_boxes()`: both packs, both switches, trays, bin,
stand, thrust base; plus `blw_foot_2d()` or `fan_duct`'s foot ring and ears) and the labels
(`deck_labels()`: BLOWER, THRUST / FAN 92, LIFT PACK, THRUST PACK, LIFT SW, THRUST SW, NICKEL /
TRAY, COIN / BIN, STICK / STAND, FL FR BL BR, FRONT + arrow, TRIM + a 5 mm tick
scale beside the front pack). Strokes only, no filled shapes; a label never crosses a joint (one
that would is split, a word each side); everything is clipped at the skirt tape's lap. The thrust
outline and "FAN 92" follow `TFAN`. `assembly` asserts every label is on one quarter, inside
the tape's lap, clear of the other labels and outlines, and prints a `MARKS` line. The marks
show where; they hold nothing. The legacy built-in-duct deck gets none (`deck_marks()`).
`DECK_MARK_SHOW = true` paints them black for a picture (`mockup/09_deck_marks.png`,
`rs550/mockup/07_deck_marks.png`); never export with it on. Moving a part moves its mark, so
the quarters, `bdeck_fit_test` and the pictures need re-exporting.
**No tape line (`TAPE_MARK = false`):** the user had the dashed line where the skirt tape's
inner edge goes, and its "TAPE TO HERE" label, taken off the deck on 2026-12-05, so don't put
either back unless asked. The code stays (true engraves a dashed 1 mm line with solid "L"s at
the corners). The tape still laps `tape_lap()` ≈ 18.5 mm onto the top face (`SKIRT_TAPE_W` 30,
i.e. 60 mm Tuck Tape slit in half, less `tape_wall_run()` 11.5 up the lip), and the outlines and
labels stop there.
`assembly` asserts the screwed cradles clear the lap by `TAPE_CLR` and prints a `TAPE` line for the
taped-down parts.

## Verify after every geometry change

1. Render the changed part and look at it (MCP `render`, or a cross-section). Before
   looking, write down what must be true of it; then check each item with `measure`,
   not by eyeballing the picture.
2. Run `powershell -ExecutionPolicy Bypass -File tools\verify.ps1 -Stl <changed parts>`
   (~5 s plus about 1 s a part). It prints the `assembly` `RULE` / `FIT` / `DUCT` / `TAPE` / `MARKS` / `BAL` lines,
   fires every `assert`, checks the part lists agree, and checks each rendered mesh:
   manifold, fits the bed, sits at Z = 0. A failed assert is a design error. Don't
   loosen the assert to get past it.
3. Re-export the affected STLs (`powershell -ExecutionPolicy Bypass -File export_stl.ps1`
   does them all, ~minutes: the RS-550 backup parts go to `rs550\stl\`, the `$archived` ones
   to `archive\stl\` (the v1 set to `archive\stl\v1\`), and it writes a `mockup_assembly.stl`
   for each build).
4. If print settings, mass or time change, update `PRINT_SETTINGS.md` (and
   `slice_all.ps1`'s per-part table).

## Adding or renaming a part: touch all of these

module in the .scad → dispatch line at the bottom → PART list in the .scad header →
`$parts` in `export_stl.ps1` → `$parts` table in `slice_all.ps1` → row in
`PRINT_SETTINGS.md` → PART list above. `node tools/check_parts.js` reports any it misses.

## Hard constraints (rules and physics; don't trade these away)

- **Rule 3a**: the craft must fit a 40 × 40 × 40 cm box *while floating*, skirt puffed out.
- **Finger safety**: cage/guard openings `GRID_OPEN` ≤ 7 mm (a 9.5 mm dowel must not reach the blades).
- (Backup prop build) RS-550 shaft is short: nothing goes between the motor and the cage hub. Motor screws M3 × 6 max (longer ones hit the windings).
- Horizontal printed holes come out 0.3–0.5 mm small. Use `M3_TAP_H` for a horizontal self-tap hole. The other `M3_*` sizes are for vertical holes. (This is what made the first build's seam screws so hard to drive.)
- **Both decks'** quarters (`bdeck_*`, and `deck_*` since the duct was split off) print **top
  face down** (`DECK_TOP_DOWN`, `deck_top_down()`): the skin is the first three layers, solid on
  the bed, no bridges; the blower port's guard plates and the prop deck's guard grid sit at the
  top face so they start on the bed; no brim (it would web them shut), no supports.
  The half-ribs, side-band ties and rib feet are left off them (bridge scaffolding only).
- Only the **legacy** prop deck (`DUCT_SPLIT = false`, duct built into the quarters) can't flip
  (the duct rises 50 mm above the top face): it prints top face up with **no brim, no auto
  supports**: the guard grid is its first 3 mm on the bed, and full-depth ribs, one-line
  half-ribs, a band ring and side-band ties carry the bridged skin; with the bridge direction
  forced to 90 (`$deckLegacy` in `slice_all.ps1`) the worst span is 22.9 mm (measured). The skin
  is 3 layers (`FIRST_LAYER_H` 0.2, `LAYER_H` 0.28; asserted). Nothing to snap
  out. Only nozzle v1 needs supports.
- STLs are pre-oriented: never tell anyone to rotate them in the slicer (moving them around on the bed is fine).
- Print `nickel_tray` and `tray_bar`. No card racks, chart plates, wire clips, battery holders
  or switch brackets: a rubber band, a laminated paper chart in the impound box, and tape (the
  20 mm round rocker switches lie on their sides, taped down, and the wire runs are taped; a
  Nilight 2-pin connector pair at each pack lets it unplug. `assembly` draws the switches, the
  connectors and one way to run the wires: preview only, sizes not measured).
- **Batteries**: two 12 V 2000 mAh NiMH packs (10 × AA bricks, `PACK_SIZE`/`PACK_H`/`PACK_POS`),
  one per motor through its own switch. **Never in series** (rule 3f-ii: 12.0 V max between any two
  points, by label; lithium is banned), labels face up. No printed holder: each pack is taped down at
  `PACK_POS` with straps that peel off at impound. The packs are Tenergy 11606 (approx. 255 g,
  73.5 × 53.5 × 30.5 max).
- **Balance** (layout of 2026-12-05, the same on both decks): every mass is on the centreline or in
  a mirrored pair, so left-right balance does not depend on the weights; the packs sit on a
  diagonal ((105, −107.5) rear right, (−105, 109.5) front left) and the 40 loose nickels in the
  centreline bin balance the thrust fan. The `G_*` knobs are the makers' weights and the sliced
  weights (skirt, wire, tape, dowel and the RS-550 are still estimates). `assembly` prints the
  centre of mass as the `BAL` line (race build (0, 0.1) mm at ~2506 g, backup (0, 0) at ~2461 g,
  guards and a card included)
  and asserts both race builds within `BAL_TARGET` (1 mm), everything else within `BAL_MAX` (15).
  Keep the symmetry when moving anything; trim front-back by sliding the front pack along y
  (10 mm ≈ 1 mm). The nickel trays' centre (`TRAY_Y`, 3 mm forward of the deck's) is the
  design-time trim: it took up the guards' weight. **`TFAN = 120` has a layout since 2026-12-05**:
  the rear pack is turned a quarter (`PACK_TURN`, `pack_size(i)`) and sits at (107, −100), the
  thrust switch moves to y −62 and the trays to `TRAY_Y` 34.5; `BAL` (0.2, 0) at ~2782 g (backup
  (0.2, −0.2) at ~2737 g), both asserted to 1 mm. Its wire runs are not drawn. Switching `TFAN`
  moves the tray and pack marks, so the quarters must be re-exported for that fan.
  Details: `ENGINEERING_CHECK.md` §5.5. The packs are rated
  2 A continuous: the blower draws 2.2–3.4 A against the skirt, the thrust fan 1.2 A, the backup
  RS-550 5–6 A. Details: `ENGINEERING_CHECK.md` §8.5.
- The skirt is **taped on**: the 48 × 47 cm sheet wraps up the deck's 10 mm lip wall and
  over its ridge, and tape round the wall holds and seals it. The shock-cord cap of
  `ENGINEERING_CHECK.md` §9.1b is the designed alternative (same lip, nothing reprinted), not
  what is built.

## SCAD conventions (match the existing file)

- Every dimension is a commented top-level UPPER_CASE knob in its section. No magic numbers.
  Comments explain *why* (print behaviour, rule, failure seen), in plain sentences.
- Resolution comes from `$fa = 2; $fs = 0.5;`. Don't scatter `$fn`. Overlap cuts by `EPS` (0.02).
- 2D profiles are `*_2d()` modules and get extruded later. Deck geometry is built in installed
  coordinates (`*_installed`, `*_full`) and then split into quarters.
- The printed deck's edge is `deck_edge_2d()`, **not** `rrect([DECK_X, DECK_Y], ...)`: its
  sides bow out by `LIP_CROWN` (5 mm), sized so a skirt cap's hem cord would press on every
  side (a cord on a straight side presses on nothing); the taped skirt keeps the same edge.
  Anything that follows the edge uses it.
  Only the foam-board `deck_preview` stays a plain rectangle.
- Keep the header comment, build order and hardware list in sync when behaviour changes.
  The header is the user-facing manual.

## Git

Commit messages are short and lead with the part: `wear_pad: two layers`,
`Printed deck: engraved skirt tape line on the underside`. Commit the regenerated STLs
in the same commit as the geometry change.
