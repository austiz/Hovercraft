# Skirt dynamics and stability: B1 (as built), axisym2 top1-3, bench B2-B5

Run: `python skirt_cfd/dynamics/dynamics.py all --jobs 6` from the repo root (`--help` for options;
`ops` = operating points + partials, `analyze` = models, `mass` = mass properties only,
`--cases top1` filters by prefix). Wall time **23 s** on 6 processes (ops 21 s, analyze 2 s).
Outputs: `results/derivs.json` (operating points + frozen-pressure partials), `results/dynamics.json`
(everything below, per case), `results/dynamics_summary.txt` (one-line table),
`results/dynamics_time.png` (drop z, drop h_min, 1 N push, heave zeta vs fan lag).

## Candidates

| name | layout |
|---|---|
| B1 (as built) | pillow, 2 x D24 holes at (+-100, 0), pad D140 x 0.48 PLA, no tie |
| top1 | donut, 6 x D16.6 at r80, tie r30 / L25 |
| top2 | donut, 6 x D16.6 at r110, tie r49.5 / L25 |
| top3 | donut, 6 x D13.8 at r90, tie r65 / L12 |
| B2 / B3 / B4 / B5 | 6 x D16 r100 pillow / donut ties r49.5 L25 6 x D16 r80 / B1 at 2730 g / B3 at 1700 g |

All use pad D140 x 0.48, slack 60.4 mm. Operating points: 11.0 V / 2641 g (nominal), 9.9 V / 2730 g
(heavy, low battery), 12.2 V / 1700 g (light, fresh battery). COM (3.7, -1.7) mm.

## Method

1. **Operating point and partials from axisym2** (same solver, same configs as `axisym2/results`).
   Frozen-pressure re-solves at H +-0.4 mm, p_b +-2 %, p_c +-2 % give dF, dQ, dh_hole, dh_min,
   dV_bag, dV_cushion, dM_r with respect to each. Donut: p_b and p_c held. Pillow: p_b held and p_c
   from the hole law. Sealed: Q = 0.
   **Check:** the linear k_eq reproduces axisym2's k_eq in every case where both exist
   (2.73/2.72, 2.13/2.13, 3.48/3.48, 2.96/2.96, 4.08/4.08, 5.11/5.11, 2.97/2.98, 3.12/3.14 N/mm).
2. **Heave descriptor model** E x' = A x + B u.
   - Donut, 8 states: z, w, p_b, p_c, Q_fan, fan-pressure lag p_g, Q_hole, Q_land.
   - Pillow/sealed, 5 states: the leak is quasi-static.
   - Bag capacitance = membrane compliance dV_b/dp_b (about 1.2e-6 m3/Pa, which dominates)
     + air (V_b + 1.0 L ribs + 0.5 L scroll)/(1.4 p_atm). Cushion: V_c/(1.4 p_atm) + dV_c/dp_c.
   - Fan: the slope of the fan curve at the operating point (-22 to -36 Pa per L/s), the port loss,
     the duct inertance L_F = 112 kg/m4, and a first-order lag tau_f.
   - Hole: R_h and D_h numerically from axisym2's hole law, inertance rho * 0.85 d / A.
   - Land: lag tau_l = L_land / R_land, about 1 ms.
   - Eigenvalues from scipy `eig(A, E)`. Time response by exact matrix exponential, dt 0.2 ms.
3. **Pitch/roll**:
   - restoring K from the axisym2 ring stiffness, less W (z_G + 10.84 mm lip), z_G +-15 mm;
   - inertia from the `mass` box model;
   - damping from the land squeeze film, the land-lag negative term and LDPE hysteresis.
4. **Flutter**:
   - bag/cushion ratio;
   - hole gap h_h against d/4 (the flapper regime when it is below 1);
   - membrane tension-wave frequencies with T = p_b x 30 mm (range 0.5-2x);
   - Helmholtz; hole-jet shedding at St 0.2-0.6.
5. **Trim and drag**: tilt = moment / K_tilt; an exhaust side force from tilt; contact friction,
   Couette, momentum (rho Q U) and aero drag.

### Assumptions (all of them)

- **Mass**: 2641 g at (3.7, -1.7, 19.7) mm. I_pitch 0.0226, I_roll 0.0270, I_yaw 0.0451 kg m2
  from boxes taken from geometry_spec.json (tray 50 x 160 x 20 assumed). Inertia uncertainty +-20 %
  moves tilt frequencies by +-10 %.
- **Volumes**: ribs/duct 1.0 L, blower scroll 0.5 L (estimates; capacitance is membrane-dominated,
  so +-50 % changes the pneumatic mode by under 3 %).
- **Fan**: L_F = 1.2 x 0.15 m / 1.6e-3 m2 (assumed duct length and area). tau_f nominal 13.6 ms
  = one revolution at 4400 rpm (no data; Chung 1997 models fan inertia/lag, **from memory,
  unverified**). Swept 0-300 ms and L_F x0.5-2.
- **Land resistance**: R_land = 1.5 p_c/Q (laminar/entry mix, assumed).
- **Damping**: LDPE loss factor eta 0.05 (**unverified**). Squeeze film uses mu = 1.8e-5.
- **Exhaust side force from tilt**: factor 0.5-1, because the floor takes part of the shear (assumed).
- **Contact friction** mu 0.2-0.4 (PLA/LDPE on gym floor, assumed).
- **Chung's bag/cushion ratio rule**: roughly 1.2-1.5 for a stable bag skirt. Crowley's report of
  "side to side rocking and flutter" in plenum craft. Both **from memory, unverified**.
- The model is linear about each operating point. It was checked against frozen re-solves at +-2 mm
  (within 10 % on force). The drop sim is linear, so h_min below 0 means "contact" and
  does not give a contact depth.

## Results

### Heave

| case | heave f / zeta | slowest mode zeta | tau_f crit (unstable above) | drop 5 mm: h_min min / settle | 1 N push: sink static / peak / overshoot on release / t90 | force to land touch |
|---|---|---|---|---|---|---|
| top1 11.0 | 5.47 Hz / **0.23** | 0.166 (76 Hz) | none to 2.56 s | 0.385 mm / 0.38 s | 0.37 / 0.53 / 0.17 mm / 52 ms | 36 N |
| top1 9.9 | 4.89 / 0.35 | 0.148 | none | 0.366 / 0.26 s | 0.47 / 0.61 / 0.14 / 65 ms | 34 N |
| top1 12.2/1700 | 7.37 / 0.073 | 0.073 | 43 ms | 0.351 / 0.89 s | 0.29 / 0.51 / 0.23 / 35 ms | 30 N |
| top2 11.0 | 5.65 / **0.21** | 0.172 | none | 0.369 / 0.39 s | 0.34 / 0.51 / 0.17 / 50 ms | 39 N |
| top2 9.9 | 4.98 / 0.32 | 0.154 | none | 0.357 / 0.26 s | 0.44 / 0.58 / 0.14 / 62 ms | 36 N |
| top2 12.2/1700 | 7.98 / 0.055 | 0.055 | 40 ms | 0.286 / 1.08 s | 0.25 / 0.45 / 0.19 / 31 ms | 33 N |
| top3 11.0 | 6.12 / **0.18** | 0.180 | none | 0.330 / 0.43 s | 0.29 / 0.44 / 0.15 / 45 ms | 38 N |
| top3 9.9 | 5.30 / 0.30 | 0.167 | none | 0.339 / 0.31 s | 0.39 / 0.53 / 0.14 / 57 ms | 36 N |
| top3 12.2/1700 | 8.76 / **0.022** | 0.022 | **21 ms** | **0.102** / >1.5 s | 0.20 / 0.37 / 0.18 / 22 ms | 30 N |
| B1 12.2 | 4.91 / **0.036** | 0.026 (61 Hz) | **22 ms** | **-0.46 (holes shut)** / >1.5 s | 0.39 / 0.75 / 0.27 / 41 ms | 5.3 N |
| B1 11.0 (sealed) | 3.72 / 0.18 | **0.010** (61 Hz) | none | contact | 0.76 / 1.19 / 0.43 / 72 ms | - |
| B1 9.9 (sealed) | 3.46 / 0.28 | **0.008** (62 Hz) | none | contact | 0.92 / 1.29 / 0.37 / 84 ms | - |
| B2 12.2 | 5.40 / **0.008** | 0.008 | 15 ms | -0.43 | 0.31 / - | 6.4 N |
| B3 11.0 | 5.64 / 0.21 | 0.180 | none (12.2 V: none) | 0.382 / 0.39 s | 0.34 / 0.50 / 0.16 / 50 ms | 36 N |
| B4 12.2 | 4.76 / 0.046 | 0.021 | 26 ms | -0.44 | 0.41 / 0.76 / 0.37 / 43 ms | 4.6 N |
| B5 11.0 | 7.02 / 0.11 | 0.111 | 40 ms at 12.2 V | 0.379 / 0.59 s | 0.32 / 0.54 / 0.22 / 37 ms | 28 N |

B2 at 11.0 and 9.9 V is sealed and identical to B1 there, because a sealed state does not depend on the
holes. **B4 11.0 V failed**: the sealed solve's H partial would not converge at +-0.4 mm. Bracket it with
B1 11.0 (sealed, zeta 0.18 / 0.010) and B4 9.9 (sealed, zeta 0.29 / 0.008); expect zeta of about 0.2 and a
61 Hz duct mode at zeta about 0.01.

**Uncertainty.** Heave zeta is about +-30 % from R_land, the fan slope and tau_f.
- Fan lag: at 11 V, top1 keeps zeta > 0.05 up to tau_f 50 ms and about 0.01 at 300 ms.
- Hole resistance, x0.25 / x0.5 / x1 / x2 / x4 R_h:
  - top1 11 V: zeta 0.14 / 0.18 / 0.23 / 0.28 / 0.32;
  - top3 12.2 V/1700: 0.006 / 0.014 / 0.022 / 0.029 / 0.033.

  More hole resistance means more damping, which is Chung's trend.

**What the judge sees on the rule 3c push.**
- Donuts: a 1 N press sinks the deck 0.2-0.5 mm, the land gap closes only 0.01-0.02 mm, and the
  deck springs back in 20-65 ms with a 0.13-0.23 mm overshoot. The land touches the floor only
  at 28-39 N, so the craft visibly keeps floating.
- B1: sinks 0.4-0.9 mm, and it already rests on the pad (F_c 25.9 N), so there is nothing to see.

### Pitch / roll (all candidates)

| | pitch f | roll f | zeta band [land-lag lower bound, + LDPE upper] | K_net (z_G -15/0/+15) |
|---|---|---|---|---|
| top1 11.0 | 4.58 | 4.19 | -0.015 .. +0.005 | 19.1 / 18.7 / 18.3 N m/rad |
| top2 11.0 | 4.68 | 4.29 | -0.014 .. +0.005 | 19.9 / 19.6 / 19.2 |
| top3 11.0 | 4.87 | 4.45 | -0.015 .. +0.005 | 21.5 / 21.1 / 20.7 |
| any, 12.2/1700 | 5.4-6.3 | | -0.03 .. +0.005 | |
| B1 | 3.2-4.1 | | 0 .. +0.006 (on the pad) | 10-15 |

The tilt is statically stable: K_net is more than 15x the W*z_G term. Dynamically it is
**neutral within the model's uncertainty**. The bag and cushion are shared, so tilt couples to no
first-order pressure change, and only the squeeze film and hysteresis damp it. Expect a
4-6 Hz side-to-side rock that is slow to die. This is the Crowley symptom.
- Mitigation: trim the COM to centre, and add a soft damper (foam strip or felt contact) at the lip.
- Speculative, not modelled: divide the plenum into halves.

### Bounce / flutter

| case | p_b/p_c (Chung) | h_hole/(d/4) (flapper if < 1) | min at drop | fan slope Pa/(L/s) | pneumatic mode | membrane hole-to-land span | bulge arc | Helmholtz | jet shedding |
|---|---|---|---|---|---|---|---|---|---|
| top1 11.0 | 1.27 | 4.0 | 4.0 | -29 | 76 Hz, zeta 0.17 | 76 (53-107) Hz | 100 (70-141) | 605 | 170-510 |
| top2 11.0 | 1.36 | **2.1** | 1.8 | -29 | 78, 0.17 | 144 (102-204) | 101 | 568 | 190-570 |
| top2 12.2/1700 | 1.89 | **1.6** | **0.95** | -34 | 80, 0.22 | 215 | 106 | 575 | 270-800 |
| top3 11.0 | 1.49 | 7.0 | 7.0 | -29 | 84, 0.18 | 86 (61-122) | 101 | 454 | 255-765 |
| top3 12.2/1700 | 2.10 | 6.7 | 5.8 | -34 | 85, 0.23 | 110 | 106 | 458 | 340-1010 |
| B3 11.0 | 1.32 | 5.2 | 5.1 | -30 | 79, 0.18 | 73 | 99 | 555 | 185-555 |
| B1 12.2 | - | **0.08** | holes shut | -28 | **61, 0.026** | 162 | 135 | - | - |
| B1 11/9.9 sealed | - | 0 | - | -25/-22 | **61, 0.008-0.010** | 70-78 | 112-124 | - | - |

Notes on the table:
- The fan slope is negative everywhere, so the fan is statically stable and there is no surge.
- The film's minimum pressure is -106 to -194 Pa. That is a Bernoulli suction at the land, and it
  sets the reed-like pull-down.

**Buzz risk.**
- **B1: high.**
  - The holes sit on the floor (gap 0.45 mm against d/4 = 6 mm), which is a nozzle-flapper valve.
  - The 61 Hz duct/bag mode has zeta 0.008-0.026 and goes unstable with fan lag over 22 ms.
  - The 5 mm drop slams the holes shut.
- **top2: medium.** Its holes are close to the floor (ratio 2.1), and that ratio falls to 0.95 in a
  drop at 12.2 V/1700 g.
- **top1, top3: low-medium.** The membrane hole-to-land span (53-122 Hz) overlaps the 76-85 Hz
  pneumatic mode. Only that mode's zeta of 0.17-0.18 stands between them and coupling, which the
  model cannot resolve. A light, fresh-battery craft (12.2 V/1700 g) cuts the heave zeta to
  0.02-0.07.

**Cheap fixes.**
1. Add a bypass: 2-4 Ø4-6 mm holes in the bag wall away from the floor. They keep Q > 0 when the
   holes close, which removes the sealed and flapper state. Each Ø5 mm hole passes about 0.34 L/s at
   500 Pa with Cd 0.6, about 3 % of Q.
2. Make the holes oblong: an ellipse 14 x 20 mm with the long axis radial has the same area as
   D16.6 (220 vs 216 mm2). Its short width sets the flapper scale, so h/(d/4) rises 16.6/14 =
   1.19x. This estimate does not model how the slot shapes the jet.
3. Raise R_h (smaller or more holes): zeta rises roughly as R_h^0.3.
4. Keep the craft heavy (do not race at 1700 g) or limit the voltage at 12.2 V.

### Static trim (11.0 V / 2641 g)

| case | BAL tilt (x / y) | low-side h_min at BAL | +-10 mm COM: tilt / low h_min | COM offset to touch down | 0.34 N thrust pitch (accel / steady) |
|---|---|---|---|---|---|
| top1 | 0.29 / 0.13 deg | 0.384 mm | 0.79 deg / 0.227 mm | **19 mm** | 0.03 / 0.13 deg |
| top2 | 0.28 / 0.13 | 0.362 | 0.76 / 0.185 | 16.6 mm | 0.03 / 0.12 |
| top3 | 0.26 / 0.12 | 0.344 | 0.70 / **0.147** | 14.7 mm | 0.03 / 0.11 |
| B3 | 0.29 / 0.13 | 0.382 | 0.78 / 0.210 | 17.6 mm | 0.03 / 0.12 |
| B1 12.2 | 0.38 / 0.17 | 0.197 | 1.0 / **-0.24 (touches)** | **6.5 mm** | 0.04 / 0.21 |

- At 9.9 V/2730 g the touch-down offset is 14.0-18.3 mm. At 12.2 V/1700 g it is 17-22 mm.
- **No side touches down for the donuts at +-10 mm.** B1 touches beyond 6.5 mm.
- Thrust pitch is negligible: the front land gap falls 0.04 mm at most.

**Exhaust side force from tilt** (factor 1; halve it for the lower bound): 0.015 N per mrad.
| | side force |
|---|---|
| BAL x | 0.079-0.092 N |
| BAL y | 0.036-0.042 N |
| +-10 mm | 0.21-0.25 N |

The BAL x force alone is **3x the 0.025 N thrust margin**. It pushes toward the low (heavy) side,
which is the same as floating on a 3.0-3.5 mm/m slope.
- **Trim matters more than any skirt choice.** One pack (282 g) moved D shifts the COM by
  0.107 D, so null the BAL by moving one pack about 35 mm in -x and 16 mm in +y.
- Residual +-2 mm of COM still gives +-0.04 N.

### Drag (floating donuts, U = 0.1 / 0.3 / 0.5 m/s)

| term | mN |
|---|---|
| Couette (land film) | 0.05-0.2 |
| momentum rho Q U | 1.4 / 4.2 / 6.9 |
| aero (Cd 1, 0.06 m2) | 0.4 / 3.4 / 9.0 |
| **total** | **1.9 / 7.8 / 16** |

- Floor slope that equals the 0.025 N margin: **0.97 mm/m (0.055 deg)**. On a steeper slope
  the craft drifts with the fan off, or stalls going uphill at low throttle.
- B1 (not floating): contact drag **5.2-10.4 N** against at most 0.34 N of thrust. It does not move.

## Files

- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/dynamics.py`
- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/dynamics.md`
- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/results/derivs.json`
- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/results/dynamics.json`
- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/results/dynamics_summary.txt`
- `C:/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft/skirt_cfd/dynamics/results/dynamics_time.png`
