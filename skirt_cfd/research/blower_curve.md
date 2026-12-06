# Delta BFB1212GH: pressure-flow curve, voltage scaling, PWM

Research note for the skirt sim (2026-12-05). Nothing in the repo was changed.

## 1. Verdict

- **The repo's numbers are the BFB1212GH's, not only the BFB1224GH's.** Delta's
  catalogue table (BFB 120 x 120 x 32 mm series, p. 138) groups each speed grade.
  The 12 V, 24 V and 48 V rows of a grade (VH, SH, EH, GH) have their own voltage,
  current and power cells. The speed, airflow, pressure and noise cells are merged
  across the three rows and printed once, beside the middle (24 V) row. A plain
  text dump therefore puts "4400 / 1.710 / 60.39 / 104.00 / 4.094 / 65.0" on the
  BFB1224GH line, which is probably where the reviewer's suspicion came from. The
  BFB1212GH-A and the BFB1224GH-A have the same rated performance:
  **4400 rpm, 1.710 m³/min = 60.39 CFM = 28.5 L/s, 104.00 mmH2O = 4.094 inH2O = 1020 Pa.**
  Text positions extracted from the PDF confirm the merged cells (section 3).
- **The straight-line curve is wrong in shape, and conservative.** Delta's drawn GH
  curve is concave. It runs close to a chord down to about 16 L/s, then falls
  steeply. In the skirt's operating range (8 to 16 L/s) the real curve gives
  **+7 % to +23 % more pressure** than the repo's line. At 13 L/s and 12 V that is
  638 Pa against 554 Pa (+15 %). Use the table in section 5 instead of the line.
- **Caveat: the fan on the bench may not be the catalogue part.** The catalogue
  BFB1212GH-A R00/F00 has **3 leads** (red +, black −, and a third lead that is the
  tach output (F00) or the locked-rotor signal (R00)) and **no PWM input**. The
  repo describes a 4-wire unit (yellow +12 V, black −, blue PWM, tach). That matches
  reseller "server" listings at **3.96 A, 5000 rpm, 66 CFM**. Delta publishes no
  datasheet for that unit (unverified, section 6). If it really runs at 5000 rpm,
  every number below grows: pressure ×1.29 and flow ×1.14. **Measure it** (section 7).

## 2. Rated data (Delta catalogue, typical values at rated voltage)

The table measures speed and airflow in free air, and maximum pressure at zero
airflow. Weight is 295 g, with AWG #22 leads.

| Model | V rated | V operating | A | W | rpm | m³/min | CFM | L/s | mmH2O | inH2O | Pa | dB(A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **BFB1212GH-A** R00/F00 | 12 | 5.5–13.2 | 3.30 | 39.60 | 4400 | 1.710 | 60.39 | 28.50 | 104.00 | 4.094 | 1019.9 | 65.0 |
| BFB1224GH-A R00/F00 | 24 | 14.0–27.6 | 1.60 | 38.40 | 4400 | 1.710 | 60.39 | 28.50 | 104.00 | 4.094 | 1019.9 | 65.0 |
| BFB1248GH-A R00/F00 | 48 | 24.0–53.0 | 0.80 | 38.40 | 4400 | 1.710 | 60.39 | 28.50 | 104.00 | 4.094 | 1019.9 | 65.0 |
| BFB1212EH-A | 12 | 5.5–13.0 | 2.37 | 28.44 | 4000 | 1.553 | 54.85 | 25.88 | 88.51 | 3.485 | 868.0 | 62.0 |
| BFB1212SH-A | 12 | 5.5–13.0 | 1.75 | 21.00 | 3600 | 1.406 | 49.67 | 23.43 | 69.95 | 2.754 | 686.0 | 59.5 |
| BFB1212VH-A | 12 | 5.5–13.8 | 1.47 | 17.64 | 3100 | 1.203 | 42.47 | 20.05 | 46.94 | 1.848 | 460.3 | 57.0 |

The non-A BFB1212/24X pages (pp. 136–137, 230 g) stop at the VH grade (3100 rpm,
1.120 m³/min = 39.55 CFM, 33.00 mmH2O). That is where a search snippet's
"BFB1212GH ... 1.120 m³/min, 33 mmH2O" came from. **No non-A BFB1212GH is
listed**: the catalogue GH exists only as -A.

Unit conversions: 1 mmH2O = 9.80665 Pa; 1 m³/min = 16.667 L/s.

## 3. How the numbers were extracted (reproducible)

- The PDF is the Delta catalogue section "BFB 120 x 120 x 32 MM SERIES",
  pp. 136–138, as re-hosted by ChipDip (source 1). A second copy, an older edition
  with the same GH numbers on its p. 117, is source 2. Arrow's `bfb12xx-a.pdf`
  (source 3) timed out.
- **Table:** the text positions on p. 138 (PDF points) put the GH group's
  4400 / 1.710 / 60.39 / 104.00 / 4.094 / 65.0 at y = 144.3. That is the
  BFB1224GH row, between BFB1212GH (y = 155.9) and BFB1248GH (y = 132.6). Every
  grade follows the same pattern: VH sits at y = 249.4 between 261.1 and 237.7, and
  so on. The cells are merged; they do not belong to the 24 V model alone.
- **Curve:** p. 138's "P & Q CURVE (AT RATED VOLTAGE), BFB1212/24/48X-A" is vector
  art, so it was read from the path geometry, not from a picture.
  - Chart frame x = 265.4 to 354.9 pt (0 to 2.0 m³/min). Gridlines every 17.9 pt
    (0.4 m³/min) check this.
  - Chart frame y = 372.0 to 465.9 pt (0 to 120 mmH2O). Gridlines every 15.6 pt
    (20 mmH2O) check this.
  - The four curves are 0.85 pt polylines.
  - The GH polyline has 7 vertices. Its raw end points are 1.722 m³/min and
    103.5 mmH2O, against 1.710 and 104.00 in the table: within 0.7 %. The values
    below are rescaled so that the end points equal the table's.
  - Reading precision is about ±0.2 pt, which is ±0.005 m³/min and ±0.3 mmH2O.

Raw GH vertices (Q in m³/min, p in mmH2O):
(0.001, 103.52), (0.960, 56.23), (1.136, 46.45), (1.282, 37.69),
(1.420, 26.55), (1.592, 9.88), (1.722, 0.01).

**Shape is shared across grades.** p/p_max at Q/Q_max = 0, 0.1, ..., 1.0:

| grade | 0 | .1 | .2 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VH | 1 | .922 | .845 | .754 | .650 | .542 | .459 | .350 | .233 | .121 | 0 |
| SH | 1 | .930 | .851 | .751 | .626 | .521 | .448 | .370 | .265 | .135 | 0 |
| EH | 1 | .922 | .840 | .757 | .672 | .555 | .462 | .365 | .251 | .121 | 0 |
| GH | 1 | .919 | .837 | .755 | .673 | .591 | .504 | .408 | .289 | .135 | 0 |
| repo line | 1 | .9 | .8 | .7 | .6 | .5 | .4 | .3 | .2 | .1 | 0 |

The GH curve has no drawn vertex between 0 and 16 L/s. The VH curve has 12
vertices. Below Q/Q_max ≈ 0.45 the four grades agree within ±0.02, so that chord
is a fair reading of the shape, not a drafting shortcut.

**Fit for code:** with x = Q/Q_max,

p/p_max = 1 − 0.7567·x − 0.2514·x^3.736   (largest error 0.017 against the GH polyline, 0 ≤ x ≤ 1)

## 4. Voltage scaling

**Fan (affinity) laws**, fixed wheel and fixed air density:

- Q ∝ N, p ∝ N², shaft power ∝ N³ (source 9).
- Engineering ToolBox's example: +10 % speed gives +10 % flow, +21 % head and
  +33 % power.
- These laws are approximations. They assume the efficiency stays constant.

**Speed against voltage, brushless DC fan:** "to a first order, speed and current
are directly proportional to the DC voltage applied" (Analog Devices; source 8).
Maxim AN809 adds that real fans only approximate that line above the start
voltage, which is 3–5 V for a 12 V fan. Delta rates this blower for 5.5–13.2 V, so
12.2, 11.0 and 9.9 V are all inside the rated range.

Two checks on N ∝ V:

1. **Winding drop (my model, unverified).**
   - Model: V = k_e·N + R·I, with I ∝ N² (because P ∝ N³), fitted to 3.3 A at 12 V.
   - R between 0.25 and 0.5 Ω is a guess; nobody publishes it.
   - Result: N/N₀ = 1.015 / 0.922–0.926 / 0.835–0.843 at 12.2 / 11.0 / 9.9 V,
     against V/12 = 1.017 / 0.917 / 0.825.
   - So with this drop the speed falls slower than the voltage: +0.6 to +2.2 %
     at the low end, which is +1 to +4 % in pressure.
2. **Across the catalogue grades** (same housing and wheel, different windings):
   - Free flow goes as N^1.00: 1.203 → 1.710 for 3100 → 4400 rpm, against
     1.419 predicted. Fan laws hold for flow.
   - Shut-off pressure goes as N^2.27, not N²: 46.94 → 104.0, a ratio of 2.216,
     against 2.015 for N².
   - If one fan behaved like that between voltages, its pressure at 9.9 V would be
     about 5 % below the V² value.

These two effects pull in opposite directions and are about the same size.
**Use Q ∝ V and p ∝ V². The band is about ±5 % on pressure at 9.9 V and ±2 % at 11 V.**

**Current.** Free air is the maximum-power point for this kind of blower. Power ∝ N³
gives I ≈ 3.30·(V/12)², which is 3.41 / 2.77 / 2.25 A free air at
12.2 / 11.0 / 9.9 V. That matches the repo's "3.4 / 2.8 / 2.2 A". At the skirt's
operating point, about 45 % of free flow, the draw is lower. Delta publishes no
power–flow curve.

## 5. P-Q table, ready to code (catalogue BFB1212GH-A, 4400 rpm at 12 V)

The scaling is s = V/12, with Q·s and p·s². Interpolate linearly between points,
or use the fit in section 3 with p_max = 1020·s² Pa and Q_max = 28.5·s L/s.

| V at fan | Q (L/s) → | 0 | pt2 | pt3 | pt4 | pt5 | pt6 | free |
|---|---|---|---|---|---|---|---|---|
| 12.0 (rated) | Q | 0 | 15.90 | 18.80 | 21.21 | 23.50 | 26.36 | 28.50 |
| | p (Pa) | 1020 | 554 | 458 | 371 | 262 | 97 | 0 |
| **12.2 fresh** | Q | 0 | 16.16 | 19.11 | 21.57 | 23.89 | 26.80 | 28.97 |
| | p (Pa) | 1054 | 573 | 473 | 384 | 270 | 101 | 0 |
| **11.0 nominal** | Q | 0 | 14.57 | 17.23 | 19.45 | 21.54 | 24.16 | 26.12 |
| | p (Pa) | 857 | 466 | 385 | 312 | 220 | 82 | 0 |
| **9.9 tired** | Q | 0 | 13.11 | 15.51 | 17.50 | 19.39 | 21.75 | 23.51 |
| | p (Pa) | 694 | 377 | 311 | 253 | 178 | 66 | 0 |

Python:

```python
BFB_Q12 = [0.0, 15.90, 18.80, 21.21, 23.50, 26.36, 28.50]   # L/s at 12.0 V
BFB_P12 = [1020, 554, 458, 371, 262, 97, 0]                   # Pa  at 12.0 V
def blower_p(Q, V):            # Pa available at the outlet, Q in L/s
    s = V / 12.0
    return np.interp(Q / s, BFB_Q12, BFB_P12, right=0.0) * s * s
```

Catalogue curve against the repo's straight line, Pa:

| Q (L/s) | 8 | 10 | 12 | 13 | 14 | 16 |
|---|---|---|---|---|---|---|
| 12.2 V curve / line | 815 / 763 | 756 / 690 | 696 / 617 | 666 / 581 | 636 / 544 | 577 / 472 |
| 11.0 V curve / line | 642 / 594 | 588 / 528 | 534 / 463 | 507 / 430 | 480 / 397 | 422 / 332 |
| 9.9 V curve / line | 500 / 457 | 452 / 398 | 403 / 339 | 379 / 310 | 352 / 280 | 297 / 221 |

**Sensitivity: the 4-wire "5000 rpm" unit (unverified).** Multiply the 12 V row by
k = 5000/4400. Q·k gives 32.4 L/s free, and p·k² gives 1317 Pa at shut-off. The
listing's own "66 CFM" is 31.1 L/s, and is not consistent with that. Treat it as
an upper bound until it is measured. Subtract the repo's ~8 Pa guarded-path loss
from p in any case.

## 6. PWM input

- **Catalogue part (-A R00/F00): there is no PWM input.** It has three leads. The
  third is tach (F00) or the locked-rotor signal (R00). Mouser lists -AF00 as
  "3x Lead Wires, Lock Rotor Sensor, Tachometer" (source 5), and DigiKey's
  -AF00 title says "3 Wire Leads" (source 4).
  - On Delta's F00 fans the **blue** lead is the tach output, which needs a pull-up
    (source 10, about the Delta BFB0712HH). If the bench fan is really 3-wire, its
    blue lead is not PWM. Leaving it open is still correct.
- **4-wire unit:** I found no Delta document. On fans that follow Intel's 4-wire
  spec, **open = full speed**:
  - "If no control signal is present the fan shall operate at maximum RPM."
  - The PWM target is 25 kHz (21–28 kHz), V_IL ≤ 0.8 V, and the pin's own
    open-circuit voltage is at most 5.25 V (Intel, rev 1.2, §2.4 and §3.3;
    source 7).
  - San Ace says an open control lead gives the same speed as 100 % duty, "may
    vary by model" (source 6).
  - **Conclusion: probably full speed when open, but not confirmed for this
    model.** Keep the repo's bench check: power it with blue open, then confirm
    the rpm. Never tie the lead to +12 V: the spec allows only 5.25 V there.

## 7. Bench check that settles the open question (recommended)

Seal the outlet into a small box and run a clear tube from the box to a water
U-tube. The expected shut-off head is the catalogue fan's **104 mm H2O at 12.0 V**,
scaled by (V/12)²:

| V | catalogue fan | 5000 rpm unit |
|---|---|---|
| 12.2 | 107 mm | 139 mm |
| 11.0 | 87 mm | 113 mm |
| 9.9 | 71 mm | 92 mm |

Also read the rpm from the tach: 2 pulses per revolution on Intel-spec fans. The
head and the rpm together fix p_max and N. The shape table in section 3 and
Q_max ∝ N then give the whole curve.

## Sources

1. Delta Electronics catalogue, "BFB 120 x 120 x 32 MM SERIES", pp. 136–138, with
   the p. 138 table and the P&Q curve for BFB1212/24/48X-A, re-hosted by ChipDip:
   https://static.chipdip.ru/lib/840/DOC028840368.pdf. Downloaded, then the table
   and the vector curve were parsed.
2. The same catalogue, older edition (pp. 115–117), on archive.org:
   https://archive.org/download/manualsonline-id-47b46bb2-668c-485d-88d6-8bd787fd06d2/47b46bb2-668c-485d-88d6-8bd787fd06d2.pdf.
   Same GH figures (1.710 / 60.39 / 104.00 / 4.094 / 65.0).
3. Arrow `bfb12xx-a.pdf`:
   https://static6.arrow.com/aropdfconversion/b164ba9bf5a60aaa00c54d05be37d81a01813faf/bfb12xx-a.pdf.
   Not retrieved (timeout). A search snippet showed the same merged-cell text,
   "BFB1224GH ... 4400 1.710 60.39 104.00 4.094 65.0".
4. DigiKey BFB1212GH-AF00:
   https://www.digikey.com/en/products/detail/delta-electronics/BFB1212GH-AF00/2560507.
   Returned 403. Its search snippet gives "12VDC ... 60.4 CFM (1.69 m³/min) 3 Wire
   Leads" and a static pressure of 4.094 inH2O.
5. Mouser and Octopart BFB1212GH-AF00 (search snippets):
   https://www.mouser.com/en/ProductDetail/Delta-Electronics/BFB1212GH-AF00?qs=%2FW4LtXOBxKtYAncDoiW3Hg%3D%3D
   and https://octopart.com/part/delta/BFB1212GH-AF00. They give "4400 RPM",
   "3x Lead Wires, Lock Rotor Sensor, Tachometer", and Octopart a current rating of
   3.96 A.
6. San Ace (Sanyo Denki) PWM technical material:
   https://products.sanyodenki.com/info/sanace/en/technical_material/pwm.html.
   Control lead open gives the same speed as 100 % duty, "may vary by model".
7. Intel, "4-Wire PWM Controlled Fans Specification", rev 1.2, July 2004, §2.4 and
   §3.3: https://www.mikrocontroller.net/attachment/670442/4-Wire_PWM_Controlled_Fans.pdf.
   Downloaded and read. Covers open = max rpm, 25 kHz, V_IL 0.8 V and V_max 5.25 V.
8. Analog Devices, "Fanspeed regulators":
   https://www.analog.com/en/resources/technical-articles/fanspeed-regulators.html.
   Search snippet: speed and current are first-order proportional to DC voltage.
   Maxim AN809 ("Rev Up Your Fan-Speed Control Designs"):
   https://www.analog.com/en/resources/technical-articles/rev-up-your-fanspeed-control-designs.html.
   Only approximately linear; start at 3–5 V.
9. Engineering ToolBox, fan affinity laws:
   https://www.engineeringtoolbox.com/fan-affinity-laws-d_196.html. Covers
   q ∝ n, p ∝ n² and P ∝ n³, and the +10 % → +10/+21/+33 % example.
10. All About Circuits thread about the Delta BFB0712HH-AF00:
    https://forum.allaboutcircuits.com/threads/help-powering-a-delta-pwm-fan.138009/.
    "Blue F00 output (needs pull-up to see signal)".
11. Reseller 4-wire listings (unverified, titles only):
    https://www.amazon.com/clp/B09LSTCGBQ ("BFB1212GH 120x120x32mm 12V 3.96A 5000RPM
    66CFM 4-Wire") and https://www.99go.com/item/delta-bfb1212gh-12v-3-96a-server-inverter-blower-fan.
    No listing for the suffix "-6A21R" was found.
