# Hovercraft — Science Olympiad Div B 2027

3D-printed parts for a competition hover racer (Bambu P1S, PLA). Everything is in one
parametric file, `hovercraft_parts.scad` (~2,800 lines), behind a `PART` selector.
Units mm, Z up, every part is drawn **in its print orientation**.

**Race build:** lift from a Delta BFB1212GH blower (`bdeck_*` + `blower_cradle`), thrust from
the Wathai fan (`tfan_cradle`), one 12 V NiMH pack each. The RS-550 + propeller (`deck_*` +
`fan_cage`) is the **backup** lift fan: keep it buildable, but describe the blower first.

## Where things are

| Path | What |
|---|---|
| `hovercraft_parts.scad` | header comment (part list, hardware, build order, rule notes) → knobs by section (`// ------- <name>` lines; grep these, line numbers drift) → helper modules → one module per part → `assembly()` (rule checks) → `PART` dispatch chain at the very bottom |
| `stl/`, `stl/v1/` | committed exports. **Regenerate after any geometry change** (`export_stl.ps1`) |
| `PRINT_SETTINGS.md` | per-part slicing table (walls, infill, brim, supports, g, time) |
| `ENGINEERING_CHECK.md` | math and slicer behaviour (~1,400 lines: grep it, don't read the whole thing). §10 is the 2026-11-07 buffer review: what was kept, what was rejected and why, so don't re-derive those |
| `RECOVERY_PLAN.md` | bench triage after the first failed test (screws, hot batteries, no lift) |
| `RESEARCH.md` | background research |
| `TEAM_AEOLUS.md` | team spirit, not engineering: the craft's name (Aeolus), dance, song + guitar chords, uniforms |
| `tools/motor_model.js` | `node tools/motor_model.js [--rpm N]`: fan motor / lift model |
| `tools/tfan_model.js` | `node tools/tfan_model.js [--v 10.4] [--pmax 250]`: thrust-fan throttle model, shutter card height → run time |
| `tools/verify.ps1` | one-command verify: part lists, `assembly` rules, every part's asserts; `-Stl a,b` / `-Stl all` adds mesh checks (calls `check_parts.js`, `mesh_check.js`) |
| `tools/render_mockup.ps1` | re-renders the `mockup/` PNGs: 01–08 the prop build (isos, top, side, both fans, underside, pack + switch), 09–14 the blower build (`FAN_TYPE = "blower"`: isos, top, side, blower, underside). `-Only 01_iso_front,06_thrust_fan_closeup` for some. Re-run after a change you want to show |
| `SCAD_PRACTICES.md` | researched OpenSCAD / FDM / AI-CAD practices and how this repo compares |
| `*.pdf`, `Hover Racer Workshop.html` | the rules and the source workshop. Big: search them, don't load them whole |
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

`assembly` (rule-check echo, not printable) · `mockup` (view-only STL, never print) ·
`fan_cage` `fan_cage_hs390` · `nozzle` (= v1 or v2 by `NOZZLE_V`) `nozzle_v1` `nozzle_v2` ·
`plate` (`PLATE_TIME`) `plates` (`PLATE_BATCH`) `plate_zero` `plate_test` · `nickel_tray` `tray_bar` `coin_bin` `bin_lid` · `stick_stand`
`switch_bracket` (×2, `SWITCHES`) · `bdeck_fl` `bdeck_fr`
`bdeck_bl` `bdeck_br` `bdeck` `blower_cradle` (**the race lift fan**: a Delta BFB1212GH standing on its
outlet edge in a printed cradle, blowing straight down through a port in the deck; these PART
names set `BLOWER`, and `FAN_TYPE = "blower"` sets it for `assembly`/`deck`) ·
`deck_fl` `deck_fr` `deck_bl` `deck_br` `deck` (preview of all four) (**backup**: the RS-550 +
propeller deck, with `fan_cage`) · `deck_fit_test` (fits both decks) ·
`tfan_cradle` `tfan_card` (`TF_CARD_H`) `tfan_cards` (`TF_CARD_SET`) `tfan_zero`
(thrust fan **instead of the nozzle**: a Wathai 92 × 38 mm 12 V case fan on edge in a cradle that
drops into the nozzle's own pocket, throttled by inlet shutter cards; `THRUST = "fan"` (default)
shows it in `assembly`, `"nozzle"` shows the old nozzle) ·
`templates` `wear_pad` ·
`fan_tube` `fan_guard` (**foam-board deck only**: the printed quarters have the duct and
guard built in, and these two are not exported any more)

Fit knobs, all per side: `SOCK_FIT` (deck pockets), `DT_CLR` (deck dovetail keys; the
quarters have no screws and no jigsaw tabs), `PLATE_FIT`. Tune them by printing
`deck_fit_test` first.

## Verify after every geometry change

1. Render the changed part and look at it (MCP `render`, or a cross-section). Before
   looking, write down what must be true of it; then check each item with `measure`,
   not by eyeballing the picture.
2. Run `powershell -ExecutionPolicy Bypass -File tools\verify.ps1 -Stl <changed parts>`
   (~5 s plus about 1 s a part). It prints the `assembly` `RULE` / `FIT` / `DUCT` / `BAL` lines,
   fires every `assert`, checks the part lists agree, and checks each rendered mesh:
   manifold, fits the bed, sits at Z = 0. A failed assert is a design error. Don't
   loosen the assert to get past it.
3. Re-export the affected STLs (`powershell -ExecutionPolicy Bypass -File export_stl.ps1`
   does them all, ~minutes, and also writes `stl\v1\` and `mockup_assembly.stl`).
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
- Deck quarters print top face up with **no brim, no auto supports**: the guard grid is
  their first 3 mm on the bed (a brim webs it shut), and full-depth ribs, one-line
  half-ribs and a band ring carry the bridged skin (worst span ~24 mm). Nothing to snap
  out. Only nozzle v1 needs supports.
- STLs are pre-oriented: never tell anyone to rotate them in the slicer (moving them around on the bed is fine).
- Print `nickel_tray`, `tray_bar` and `switch_bracket` ×2. No card racks, chart plates, wire clips
  or battery holders: a rubber band, a laminated paper chart in the impound box, and tape.
- **Batteries**: two 12 V 2000 mAh NiMH packs (10 × AA bricks, `PACK_SIZE`/`PACK_H`/`PACK_POS`),
  one per motor through its own switch. **Never in series** (rule 3f-ii: 12.0 V max between any two
  points, by label; lithium is banned), labels face up. No printed holder: each pack is taped down on
  its engraved box with straps that peel off at impound. The two packs are the craft's only movable
  masses, so `PACK_POS` is where they balance the thrust fan and the coin bin (`assembly` prints the
  centre of mass as the `BAL` line from the `G_*` mass knobs). The packs are rated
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
