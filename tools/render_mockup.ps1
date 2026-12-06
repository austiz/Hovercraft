# Re-renders the mockup pictures from the "assembly" in hovercraft_parts.scad:
# mockup\ is the race build (FAN_TYPE = "blower"), rs550\mockup\ the RS-550 +
# propeller backup build (FAN_TYPE = "prop"), archived with its STLs.
# Run from the repo root:   powershell -ExecutionPolicy Bypass -File tools\render_mockup.ps1
#   -Only 01_iso_front,08_pack_switch    render just those (in both folders)
#
# The pictures show whatever the file's knobs say (THRUST, DECK_PRINTED, ...)
# plus each view's last column, extra knob lines for the wrapper; re-run this
# after a change you want to show.  "assembly" draws the see-through skirt;
# the underside views use "mockup" (no skirt) so the deck's port or guard grid
# shows.  Cameras are eye x,y,z then centre x,y,z, in the installed frame:
# deck top at z = 0, +y is the front.
param([string[]]$Only)
# powershell -File hands "a,b" over as one string: split it.
$Only = @($Only | ForEach-Object { $_ -split ',' } | Where-Object { $_ })

$root = Split-Path $PSScriptRoot -Parent
$exe = "$env:LOCALAPPDATA\Programs\OpenSCAD-Nightly\openscad.com"
if (-not (Test-Path $exe)) { $exe = (Get-Command openscad -ErrorAction SilentlyContinue).Source }
if (-not $exe) { Write-Error "OpenSCAD not found"; exit 1 }
$race = Join-Path $root "mockup"
$r550 = Join-Path $root "rs550\mockup"
New-Item -ItemType Directory -Force $race, $r550 | Out-Null
$B = 'FAN_TYPE = "blower";'
$P = 'FAN_TYPE = "prop";'

#        folder  name                    PART        camera (eye ; centre)             size       projection  extra knobs
$views = @(
    # the race build: Delta blower lift, Wathai thrust fan
    @($race, "01_iso_front",          "assembly", "500,640,500,0,-10,40",            "1920,1440", "p", $B),
    @($race, "02_iso_rear",           "assembly", "-500,-640,500,0,10,40",           "1920,1440", "p", $B),
    @($race, "03_top",                "assembly", "0,0,900,0,0,0",                   "1920,1440", "o", $B),
    @($race, "04_side",               "assembly", "900,0,80,0,0,80",                 "1920,1080", "o", $B),
    @($race, "05_blower_closeup",     "assembly", "230,300,360,0,0,70",              "1600,1200", "p", $B),
    @($race, "06_thrust_fan_closeup", "assembly", "300,-315,230,0,-103,50",         "1600,1200", "p", $B),
    @($race, "07_underside",          "mockup",   "260,420,-650,0,0,0",              "1600,1200", "p", $B),
    @($race, "08_pack_switch",        "assembly", "340,10,210,110,-100,20",          "1600,1200", "p", $B),
    # the bare deck from above with its engraved marks and labels painted black (DECK_MARK_SHOW)
    @($race, "09_deck_marks",         "bdeck",    "0,0,900,0,0,0",                   "1800,1700", "o", $B + "`nDECK_MARK_SHOW = true;"),
    # the thrust fan's inlet side (tfan_guard's honeycomb with card TF_CARD_N on it), and all ten cards side by side (they print on three plates)
    @($race, "10_thrust_inlet",       "assembly", "300,150,260,0,-95,45",            "1600,1200", "p", $B),
    @($race, "11_thrust_cards",       "tfan_cards", "267,-3,620,267,-3,0",           "2000,800",  "o", $B + "`nTF_CARD_PLATE = 10;`nTF_CARD_COLS = 5;"),
    # the RS-550 + propeller backup build (archived)
    @($r550, "01_iso_front",          "assembly", "500,640,500,0,-10,20",            "1920,1440", "p", $P),
    @($r550, "02_iso_rear",           "assembly", "-500,-640,500,0,10,20",           "1920,1440", "p", $P),
    @($r550, "03_top",                "assembly", "0,0,900,0,0,0",                   "1920,1440", "o", $P),
    @($r550, "04_side",               "assembly", "900,0,60,0,0,60",                 "1920,1080", "o", $P),
    @($r550, "05_fan_closeup",        "assembly", "170,220,340,0,0,60",              "1600,1200", "p", $P),
    @($r550, "06_underside",          "mockup",   "260,420,-650,0,0,0",              "1600,1200", "p", $P),
    @($r550, "07_deck_marks",         "deck",     "0,0,900,0,0,0",                   "1800,1700", "o", $P + "`nDECK_MARK_SHOW = true;")
)

$wrap = Join-Path $root "_render_mockup.scad"
$fail = 0
foreach ($v in $views) {
    $out, $name, $part, $cam, $size, $proj, $extra = $v
    if ($Only.Count -and ($Only -notcontains $name)) { continue }
    "include <hovercraft_parts.scad>`nPART = `"$part`";`n$extra" | Set-Content -Encoding ascii $wrap
    $png = Join-Path $out "$name.png"
    Write-Host ("Rendering " + $out.Substring($root.Length + 1) + "\$name ...")
    # Each flag goes over as one quoted string.
    $argv = @("-o", $png, "--imgsize=$size", "--camera=$cam", "--projection=$proj", $wrap)
    $log = & $exe @argv 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0 -or $log -cmatch "ERROR|WARNING") {
        Write-Host $log; $fail++
    }
}
Remove-Item $wrap -ErrorAction SilentlyContinue
if ($fail) { Write-Error "$fail view(s) failed"; exit 1 }
Write-Host "Done. Pictures are in $race and $r550"
