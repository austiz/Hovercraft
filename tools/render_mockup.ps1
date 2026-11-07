# Re-renders the mockup\ pictures from the "assembly" in hovercraft_parts.scad.
# Run from the repo root:   powershell -ExecutionPolicy Bypass -File tools\render_mockup.ps1
#   -Only 01_iso_front,08_pack_switch    render just those
#
# The pictures show whatever the file's knobs say (FAN_TYPE, THRUST,
# DECK_PRINTED), so re-run this after a change you want to show.  "assembly"
# draws the see-through skirt; the underside view uses "mockup" (no skirt) so
# the deck's guard grid shows.  The 09-14 views are the blower build: their
# last column is extra knob lines for the wrapper (FAN_TYPE = "blower").  Cameras are eye x,y,z then centre x,y,z, in the
# installed frame: deck top at z = 0, +y is the front.
param([string[]]$Only)
# powershell -File hands "a,b" over as one string: split it.
$Only = @($Only | ForEach-Object { $_ -split ',' } | Where-Object { $_ })

$root = Split-Path $PSScriptRoot -Parent
$exe = "$env:LOCALAPPDATA\Programs\OpenSCAD-Nightly\openscad.com"
if (-not (Test-Path $exe)) { $exe = (Get-Command openscad -ErrorAction SilentlyContinue).Source }
if (-not $exe) { Write-Error "OpenSCAD not found"; exit 1 }
$out = Join-Path $root "mockup"
New-Item -ItemType Directory -Force $out | Out-Null

#        name                    PART        camera (eye ; centre)             size       projection  extra knobs
$views = @(
    @("01_iso_front",          "assembly", "500,640,500,0,-10,20",            "1920,1440", "p"),
    @("02_iso_rear",           "assembly", "-500,-640,500,0,10,20",           "1920,1440", "p"),
    @("03_top",                "assembly", "0,0,900,0,0,0",                   "1920,1440", "o"),
    @("04_side",               "assembly", "900,0,60,0,0,60",                 "1920,1080", "o"),
    @("05_fan_closeup",        "assembly", "170,220,340,0,0,60",              "1600,1200", "p"),
    @("06_thrust_fan_closeup", "assembly", "300,-330,230,0,-118,50",          "1600,1200", "p"),
    @("07_underside",          "mockup",   "260,420,-650,0,0,0",              "1600,1200", "p"),
    @("08_pack_switch",        "assembly", "340,10,210,110,-100,20",          "1600,1200", "p"),
    @("09_blower_iso_front",   "assembly", "500,640,500,0,-10,40",            "1920,1440", "p", 'FAN_TYPE = "blower";'),
    @("10_blower_iso_rear",    "assembly", "-500,-640,500,0,10,40",           "1920,1440", "p", 'FAN_TYPE = "blower";'),
    @("11_blower_top",         "assembly", "0,0,900,0,0,0",                   "1920,1440", "o", 'FAN_TYPE = "blower";'),
    @("12_blower_side",        "assembly", "900,0,80,0,0,80",                 "1920,1080", "o", 'FAN_TYPE = "blower";'),
    @("13_blower_closeup",     "assembly", "230,300,360,0,0,70",              "1600,1200", "p", 'FAN_TYPE = "blower";'),
    @("14_blower_underside",   "mockup",   "260,420,-650,0,0,0",              "1600,1200", "p", 'FAN_TYPE = "blower";')
)

$wrap = Join-Path $root "_render_mockup.scad"
$fail = 0
foreach ($v in $views) {
    $name, $part, $cam, $size, $proj, $extra = $v
    if ($Only.Count -and ($Only -notcontains $name)) { continue }
    "include <hovercraft_parts.scad>`nPART = `"$part`";`n$extra" | Set-Content -Encoding ascii $wrap
    $png = Join-Path $out "$name.png"
    Write-Host "Rendering $name ..."
    # Each flag goes over as one quoted string.
    $argv = @("-o", $png, "--imgsize=$size", "--camera=$cam", "--projection=$proj", $wrap)
    $log = & $exe @argv 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0 -or $log -cmatch "ERROR|WARNING") {
        Write-Host $log; $fail++
    }
}
Remove-Item $wrap -ErrorAction SilentlyContinue
if ($fail) { Write-Error "$fail view(s) failed"; exit 1 }
Write-Host "Done. Pictures are in $out"
