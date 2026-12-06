# Exports every printable part in hovercraft_parts.scad to the stl\ folder,
# the RS-550 backup build's parts to rs550\stl\, and the retired parts to
# archive\stl\ ($archived below).
# Run from this folder:   powershell -ExecutionPolicy Bypass -File export_stl.ps1

$out = Join-Path $PSScriptRoot "stl"

# openscad.com is the console build: it waits for the render and returns an
# exit code.  openscad.exe returns immediately, so it is only a fallback.
$exe = $null
foreach ($p in "$env:LOCALAPPDATA\Programs\OpenSCAD-Nightly\openscad.com",
               "C:\Program Files\OpenSCAD\openscad.com",
               "C:\Program Files\OpenSCAD (Nightly)\openscad.com",
               "C:\Program Files (x86)\OpenSCAD\openscad.com",
               "$env:USERPROFILE\Tools\openscad-2021.01\openscad.com") {
    if (Test-Path $p) { $exe = $p; break }
}
if (-not $exe) { $exe = (Get-Command openscad -ErrorAction SilentlyContinue).Source }
if (-not $exe) { Write-Error "OpenSCAD not found. Install it from https://openscad.org"; exit 1 }

New-Item -ItemType Directory -Force $out | Out-Null

# fan_tube / fan_guard are foam-board-deck-only now: the printed prop deck's
# quarters have the bottom guard built in and its duct is fan_duct.
$parts = "nozzle",
         "plates", "plate_zero", "plate_test",
         "nickel_tray", "tray_bar", "coin_bin", "bin_lid",
         "stick_stand", "templates", "wear_pad", "skirt_posts", "skirt_pad", "skirt_gauge",
         "deck_fit_test", "bdeck_fit_test",
         "bdeck_fl", "bdeck_fr", "bdeck_bl", "bdeck_br", "blower_cradle", "blower_cradle_low", "blower_guard",
         "tfan_cradle", "tfan_cradle_low", "tfan120_cradle", "tfan120_cradle_low", "tfan_guard", "tfan120_guard", "tfan120_adapter", "tfan_cards", "tfan_cards_b", "tfan_cards_c", "tfan_zero",
         "fan_cage", "fan_cage_hs390", "fan_duct",
         "deck_fl", "deck_fr", "deck_bl", "deck_br"

# the RS-550 + propeller backup build: these go to rs550\stl\, not stl\
$rs550 = "fan_cage", "fan_cage_hs390", "fan_duct",
         "deck_fl", "deck_fr", "deck_bl", "deck_br"
$out550 = Join-Path $PSScriptRoot "rs550\stl"
New-Item -ItemType Directory -Force $out550 | Out-Null

# archived 2026-12-05, when the low-profile cradles became the race build:
# the tall guarded cradles, the nozzle and its speed cards (the thrust fan
# replaced them), the 120 adapter (only for decks printed before then), the
# foam-board templates and the prop deck's fit test.  Still exported, into
# archive\stl\ (and the v1 nozzle set into archive\stl\v1\), not stl\
$archived = "blower_cradle", "tfan_cradle", "tfan120_cradle",
            "nozzle", "plates", "plate_zero", "plate_test",
            "tfan120_adapter", "templates", "deck_fit_test"
$outArc = Join-Path $PSScriptRoot "archive\stl"
New-Item -ItemType Directory -Force $outArc | Out-Null

# Windows PowerShell mangles quotes inside native arguments, so instead of
# -D PART="..." each part gets a one-line wrapper (the last assignment wins).
$failed = @()
foreach ($part in $parts) {
    $dir = if ($rs550 -contains $part) { $out550 } elseif ($archived -contains $part) { $outArc } else { $out }
    $file = Join-Path $dir "$part.stl"
    $wrap = Join-Path $PSScriptRoot "_export_$part.scad"
    Write-Host "Rendering $part ..."
    "include <hovercraft_parts.scad>`nPART = `"$part`";" | Set-Content -Encoding ascii $wrap
    $log = & $exe -o $file $wrap 2>&1 | Out-String
    # -cmatch: the nightly's harmless "Fontconfig error" must not count as ERROR
    $bad = ($LASTEXITCODE -ne 0) -or ($log -cmatch "ERROR|WARNING|not.*manifold")
    Remove-Item $wrap -ErrorAction SilentlyContinue
    if ($bad) { Write-Warning "$part`n$log"; $failed += $part }
}
if ($failed) { Write-Warning ("Problems with: " + ($failed -join ", ")) }

# the press-fit (v1) nozzle set, for comparison, into archive\stl\v1\
$v1 = Join-Path $outArc "v1"
New-Item -ItemType Directory -Force $v1 | Out-Null
foreach ($part in "nozzle", "plates", "plate_zero", "plate_test") {
    $file = Join-Path $v1 "$part.stl"
    $wrap = Join-Path $PSScriptRoot "_export_v1_$part.scad"
    Write-Host "Rendering v1 $part ..."
    "include <hovercraft_parts.scad>`nNOZZLE_V = 1;`nPART = `"$part`";" | Set-Content -Encoding ascii $wrap
    $log = & $exe -o $file $wrap 2>&1 | Out-String
    $bad = ($LASTEXITCODE -ne 0) -or ($log -cmatch "ERROR|WARNING|not.*manifold")
    Remove-Item $wrap -ErrorAction SilentlyContinue
    if ($bad) { Write-Warning "v1 $part`n$log"; $failed += "v1/$part" }
}

# the whole craft as one model, for looking at, not printing: the race
# build (blower) in stl\, the RS-550 backup in rs550\stl\
foreach ($m in @(@($out, 'FAN_TYPE = "blower";'), @($out550, 'FAN_TYPE = "prop";'))) {
    Write-Host "Rendering mockup_assembly into $($m[0]) (view only) ..."
    $wrap = Join-Path $PSScriptRoot "_export_mockup.scad"
    "include <hovercraft_parts.scad>`nPART = `"mockup`";`n$($m[1])" | Set-Content -Encoding ascii $wrap
    & $exe -o (Join-Path $m[0] "mockup_assembly.stl") $wrap 2>&1 | Out-Null
    Remove-Item $wrap -ErrorAction SilentlyContinue
}

Write-Host "Done. STLs are in $out, $out550 and $outArc  (print nickel_tray twice; mockup_assembly is view-only)"
