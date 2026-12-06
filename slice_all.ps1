# Slices every printable part for a Bambu Lab P1S (0.4 nozzle) with
# SUNLU PLA+ 2.0 (AMS slot 4) at 0.28 mm layers, applying the per-part settings from
# PRINT_SETTINGS.md.  Output: sliced\<part>.3mf (open in Bambu Studio or
# send from Bambu Handy; each contains its plate_1.gcode).
#
#   powershell -ExecutionPolicy Bypass -File slice_all.ps1 [-Only part1,part2] [-BedType "Cool Plate"]
#
# The filament is Bambu's own SUNLU PLA+ 2.0 system preset (the "X1C" one
# lists the P1S 0.4): 220 C, 55 C bed, 22 mm3/s, 1.21 g/cm3, flow ratio 1.0.
# -Filament "Bambu PLA Basic @BBL P1S 0.4 nozzle" slices for the old spool.
#
# Needs: Bambu Studio installed, node.exe on the PATH, the STLs already
# exported by export_stl.ps1.

param(
    [string[]] $Only = @(),
    [string] $BedType = "Textured PEI Plate",
    [string] $Machine  = "Bambu Lab P1S 0.4 nozzle",
    [string] $Process  = "0.28mm Extra Draft @BBL X1C",     # X1C profiles are the P1S defaults
    [string] $Filament = "SUNLU PLA+ 2.0 @BBL X1C"          # Bambu's preset; covers the P1S 0.4
)

$Only = @($Only | ForEach-Object { $_ -split "," } | Where-Object { $_ })   # "-Only a,b" via -File arrives as one string
$exe = "C:\Program Files\Bambu Studio\bambu-studio.exe"
if (-not (Test-Path $exe)) { Write-Error "Bambu Studio not found at $exe"; exit 1 }
$root    = $PSScriptRoot
$presets = Join-Path $root "sliced\presets"
$out     = Join-Path $root "sliced"
New-Item -ItemType Directory -Force $presets | Out-Null

# ---- per-part process overrides.  Keys are Bambu Studio setting names.
# every part: the layer grid the .scad is drawn to (FIRST_LAYER_H, LAYER_H)
# and the classic wall generator the rib widths were checked with.  Merged
# under each part's own overrides.
$common = @{ layer_height = "0.28"; initial_layer_print_height = "0.2"; wall_generator = "classic" }
# LEGACY prop deck only (DUCT_SPLIT = false in the .scad: the duct built into
# the quarters).  Not used by any row below: put it back on the deck_* rows
# if you export that deck.  Quarters print as installed, duct up, with the
# integral 2.4 mm duct wall — 3 walls so it slices as solid perimeters.  No brim:
# MANDATORY — the guard grid is the first layers, on the bed, and a brim
# would web its openings shut (the lip ridge is the adhesion foot anyway).
# Thick bridges: the whole skin and the socket floors are bridges now.
# Bridge angle 90 (0 = auto): the bridge lines run along Y, so over the grid
# they span one X rib or half-rib to the next (~24 mm) and in the side bands
# one tie to the next.  The auto angle left 100-154 mm free spans in the band.
# Thin-wall detection: the 0.45 half-ribs print as one line, not a collapsed,
# over-extruded double wall.
# NO auto support: the ribs and half-ribs carry the skin; the grid is on the bed.
$deckLegacy = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; thick_bridges = "1"; bridge_angle = "90"; detect_thin_wall = "1"; enable_support = "0" }
# BOTH decks (the blower's bdeck_* and, since the duct became its own part,
# the prop's deck_*): quarters print TOP FACE DOWN (DECK_TOP_DOWN),
# the skin is the first three layers, solid on the bed: no bridges, so no
# bridge settings.  No brim: the port's guard plates (the prop deck's guard
# grid) start on the bed and a brim would web them shut (the whole skin is
# on the bed anyway).
# No support: the ribs, lip, columns and keys all rise from the skin.
$bdeck = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" }
$parts = [ordered]@{
    # part            = @{ stl = <path under stl\, or rs550\stl\... / archive\stl\... from the repo root>;  copies; overrides }
    # (fan_tube / fan_guard are foam-board only: the prop deck's guard is in
    # its quarters, its duct is fan_duct)
    fan_cage       = @{ stl = "rs550\stl\fan_cage.stl";        copies = 1; o = @{ wall_loops = "4"; sparse_infill_density = "40%"; brim_type = "outer_only"; brim_width = "4" } }
    # the prop deck's duct: foot ring down, a 1.6 mm wall (two lines each way,
    # solid), the foot is its adhesion: no brim, no supports (the lug cones
    # are 45 degrees)
    fan_duct       = @{ stl = "rs550\stl\fan_duct.stl";        copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    # only if you fly the HS390: the same cage, hub drilled for its motor
    fan_cage_hs390 = @{ stl = "rs550\stl\fan_cage_hs390.stl";  copies = 1; o = @{ wall_loops = "4"; sparse_infill_density = "40%"; brim_type = "outer_only"; brim_width = "4" } }
    # thick bridges: the box roof and the flange are bridges that hold air
    nozzle       = @{ stl = "archive\stl\nozzle.stl";          copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; thick_bridges = "1"; enable_support = "0" } }
    # 100% infill: leave the pattern alone, the slicer makes it solid anyway
    plates         = @{ stl = "archive\stl\plates.stl";          copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    plate_test     = @{ stl = "archive\stl\plate_test.stl";      copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    plate_zero     = @{ stl = "archive\stl\plate_zero.stl";      copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    # the two nickel trays, one each side
    nickel_tray    = @{ stl = "nickel_tray.stl";     copies = 2; o = @{ wall_loops = "3"; sparse_infill_density = "15%" } }
    # bars print on their side: layers run through the snap legs, so the
    # flex loads the plastic in-plane.  Two trays + one spare.
    tray_bar       = @{ stl = "tray_bar.stl";        copies = 3; o = @{ wall_loops = "3"; sparse_infill_density = "15%" } }
    coin_bin       = @{ stl = "coin_bin.stl";        copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%" } }
    bin_lid        = @{ stl = "bin_lid.stl";         copies = 2; o = @{ wall_loops = "3"; sparse_infill_density = "15%" } }   # one + a spare
    stick_stand    = @{ stl = "stick_stand.stl";     copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "20%" } }
    templates      = @{ stl = "archive\stl\templates.stl";       copies = 1; o = @{ wall_loops = "2"; sparse_infill_density = "15%" } }
    # four: pads abrade on plywood tracks, spares go in the impound box
    wear_pad       = @{ stl = "wear_pad.stl";        copies = 4; o = @{ wall_loops = "2"; sparse_infill_density = "15%" } }   # 2 layers: all skin anyway
    # the tied skirt centre (blower deck): four posts on one plate, foot down,
    # near solid (each takes a self-tapped M4 up its foot); the pad flat face
    # down, bosses up; the gauge flat.  No brim, no supports
    skirt_posts    = @{ stl = "skirt_posts.stl";     copies = 1; o = @{ wall_loops = "4"; sparse_infill_density = "40%"; brim_type = "no_brim"; enable_support = "0" } }
    skirt_pad      = @{ stl = "skirt_pad.stl";       copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "40%"; brim_type = "no_brim"; enable_support = "0" } }
    skirt_gauge    = @{ stl = "skirt_gauge.stl";     copies = 1; o = @{ wall_loops = "2"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    # the RS-550 backup deck's quarters (its fit test is archived): top face
    # down like the blower's, the guard grid on the bed
    deck_fit_test  = @{ stl = "archive\stl\deck_fit_test.stl"; copies = 1; o = $bdeck }
    deck_fl        = @{ stl = "rs550\stl\deck_fl.stl"; copies = 1; o = $bdeck }
    deck_fr        = @{ stl = "rs550\stl\deck_fr.stl"; copies = 1; o = $bdeck }
    deck_bl        = @{ stl = "rs550\stl\deck_bl.stl"; copies = 1; o = $bdeck }
    deck_br        = @{ stl = "rs550\stl\deck_br.stl"; copies = 1; o = $bdeck }
    # the blower deck (Delta BFB1212GH instead of the propeller): top face
    # down, skin on the bed, the port's guard plates start on the bed too.
    # Print bdeck_fit_test first: the port coupon takes the real
    # blower_cradle_low, the key pairs tune DT_CLR.  The cradles print base
    # down (as installed): no brim, no supports
    bdeck_fit_test = @{ stl = "bdeck_fit_test.stl"; copies = 1; o = $bdeck }
    bdeck_fl       = @{ stl = "bdeck_fl.stl";     copies = 1; o = $bdeck }
    bdeck_fr       = @{ stl = "bdeck_fr.stl";     copies = 1; o = $bdeck }
    bdeck_bl       = @{ stl = "bdeck_bl.stl";     copies = 1; o = $bdeck }
    bdeck_br       = @{ stl = "bdeck_br.stl";     copies = 1; o = $bdeck }
    blower_cradle  = @{ stl = "archive\stl\blower_cradle.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    blower_cradle_low = @{ stl = "blower_cradle_low.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    # the thrust fan instead of the nozzle (Wathai 92 x 38 case fan in a
    # cradle on the nozzle's pocket).  Cradle base down, no brim, no
    # supports; the shutter cards like the speed cards: solid, same
    # settings for every card
    tfan_cradle    = @{ stl = "archive\stl\tfan_cradle.stl";  copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    tfan_cradle_low = @{ stl = "tfan_cradle_low.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    tfan120_cradle = @{ stl = "archive\stl\tfan120_cradle.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    tfan120_cradle_low = @{ stl = "tfan120_cradle_low.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    tfan120_adapter = @{ stl = "archive\stl\tfan120_adapter.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; brim_type = "no_brim"; enable_support = "0" } }
    blower_guard   = @{ stl = "blower_guard.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag"; brim_type = "no_brim"; enable_support = "0" } }
    tfan_guard     = @{ stl = "tfan_guard.stl";   copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag"; brim_type = "no_brim"; enable_support = "0" } }
    tfan120_guard  = @{ stl = "tfan120_guard.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag"; brim_type = "no_brim"; enable_support = "0" } }
    tfan_cards     = @{ stl = "tfan_cards.stl";   copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    tfan_cards_b   = @{ stl = "tfan_cards_b.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    tfan_cards_c   = @{ stl = "tfan_cards_c.stl"; copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    tfan_zero      = @{ stl = "tfan_zero.stl";    copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    # the press-fit v1 nozzle set, for the comparison (needs supports
    # everywhere, but not under bridges: its bridges span clean on their own)
    v1_nozzle      = @{ stl = "archive\stl\v1\nozzle.stl";       copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "15%"; enable_support = "1"; support_type = "normal(auto)"; support_on_build_plate_only = "0"; support_threshold_angle = "40"; bridge_no_support = "1" } }
    v1_plates      = @{ stl = "archive\stl\v1\plates.stl";       copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    v1_plate_test  = @{ stl = "archive\stl\v1\plate_test.stl";   copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
    v1_plate_zero  = @{ stl = "archive\stl\v1\plate_zero.stl";   copies = 1; o = @{ wall_loops = "3"; sparse_infill_density = "100%"; sparse_infill_pattern = "zig-zag" } }
}

# ---- flatten the machine and filament presets once
$flat = Join-Path $root "tools\flatten_preset.js"
$mach = Join-Path $presets "machine.json"
$fila = Join-Path $presets "filament.json"
& node $flat machine  $Machine  $mach system
& node $flat filament $Filament $fila system
if ($LASTEXITCODE -ne 0) { Write-Error "preset flattening failed"; exit 1 }

$results = @()
foreach ($name in $parts.Keys) {
    if ($Only.Count -gt 0 -and $Only -notcontains $name) { continue }
    $p    = $parts[$name]
    # the RS-550 backup parts are in rs550\stl\, the retired ones in archive\stl\ (paths from the repo root)
    $stl  = if ($p.stl -like "rs550\*" -or $p.stl -like "archive\*") { Join-Path $root $p.stl } else { Join-Path $root ("stl\" + $p.stl) }
    if (-not (Test-Path $stl)) { Write-Warning "$name`: $stl missing (run export_stl.ps1)"; continue }
    $proc = Join-Path $presets "process_$name.json"
    $ovf  = Join-Path $presets "overrides_$name.json"
    $ov   = $common.Clone(); foreach ($k in $p.o.Keys) { $ov[$k] = $p.o[$k] }; $ov["name"] = "hover $name 0.28"
    ConvertTo-Json $ov | Set-Content -Encoding ascii $ovf
    & node $flat process $Process $proc User $ovf
    if (-not (Test-Path $proc)) { Write-Host "  FAILED: process preset not written"; continue }

    $dir  = Join-Path $out "_$name"
    if (Test-Path $dir) { Remove-Item $dir -Recurse -Force }
    New-Item -ItemType Directory -Force $dir | Out-Null
    $inputs = @(); for ($i = 0; $i -lt $p.copies; $i++) { $inputs += "`"$stl`"" }
    # --arrange 1 always: the STLs are centred on the origin, so without it
    # the slicer sees an object hanging off the plate
    $args = @("--debug", "1",
              "--load-settings", "`"$mach;$proc`"",
              "--load-filaments", "`"$fila`"",
              "--curr-bed-type", "`"$BedType`"",
              "--arrange", "1", "--slice", "0",
              "--export-3mf", "$name.3mf", "--outputdir", "`"$dir`"") + $inputs
    Write-Host ("Slicing {0,-15}" -f $name) -NoNewline
    $run = Start-Process -FilePath $exe -ArgumentList $args -Wait -PassThru -NoNewWindow `
            -RedirectStandardOutput "$dir\out.txt" -RedirectStandardError "$dir\err.txt"
    $r = Get-Content "$dir\result.json" -Raw | ConvertFrom-Json
    if ($run.ExitCode -ne 0 -or -not (Test-Path "$dir\plate_1.gcode")) {
        Write-Host "  FAILED: $($r.error_string)"
        $results += [pscustomobject]@{ part = $name; status = "FAILED: " + $r.error_string }
        continue
    }
    # sum every plate (four wear pads need two)
    $secs = 0; $gsum = 0.0; $plates = 0
    foreach ($pg in Get-ChildItem "$dir\plate_*.gcode") {
        $g = Get-Content $pg.FullName -TotalCount 40
        $t = ($g | Select-String 'total estimated time: (.+)$').Matches[0].Groups[1].Value
        foreach ($u in @(@('d', 86400), @('h', 3600), @('m', 60), @('s', 1))) {
            if ($t -match "(\d+)$($u[0])") { $secs += [int]$Matches[1] * $u[1] }
        }
        $gsum += [double](($g | Select-String 'total filament weight \[g\] : (.+)$').Matches[0].Groups[1].Value)
        $plates++
    }
    $ts   = [TimeSpan]::FromSeconds($secs)
    $time = "{0}h {1:d2}m {2:d2}s" -f [int][math]::Floor($ts.TotalHours), $ts.Minutes, $ts.Seconds
    $gram = "{0:f2}" -f $gsum
    Move-Item "$dir\$name.3mf" (Join-Path $out "$name.3mf") -Force
    Remove-Item $dir -Recurse -Force
    Write-Host ("  {0,10}  {1,6} g" -f $time, $gram)
    $results += [pscustomobject]@{ part = $name; copies = $p.copies; plates = $plates; time = $time; grams = $gram; status = "ok" }
}
$results | Format-Table -AutoSize | Out-String | Write-Host
$results | ConvertTo-Json | Set-Content (Join-Path $out "summary.json")
Write-Host "3MF files are in $out"
