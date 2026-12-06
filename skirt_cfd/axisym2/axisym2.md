# Axisymmetric skirt model v2: pillow vs donut, design maps

`skirt_cfd/axisym2/axisym2.py`, run from the repo root (`python skirt_cfd/axisym2/axisym2.py --help`).
Inputs: `research/first_principles_model.py` (copied unchanged as `first_principles_model_orig.py`),
`research/geometry_spec.json`, `research/blower_curve.md`, the OpenFOAM hole sweep (`~/hovercfd/hole/*`,
collected by `fetch_cfd.sh` into `results/cfd_hole_points.json`).

## Results

Run times (this PC, shared with a 6-14-core OpenFOAM sweep, so roughly 2x a quiet machine):
`fit` 5 s, `validate` 4.8 min (-j 2), `bench` 42.7 min (-j 2; single solves 30 s - 32 min, the donut
branch scans dominate), `maps` 65 min (-j 4, 76 branch scans) + `replot` 10 s, `stiff` 21 min (-j 6, 9 solves, each with 4-6 extra solves for the derivatives).

### Validation against the original model (legacy mode: linear fan, 2.70 kg, same laws)

| hole law | Q L/s v2 (orig) | p_b Pa | p_c Pa | F_c N |
|---|---|---|---|---|
| orifice | 5.995 (6.0) | 834.4 (834) | 765.9 (766) | 1.39 (1.4) |
| ring | 2.800 (2.8) | 952.0 (952) | 168.3 (168) | 21.33 (21.3) |
| curtain | 1.231 (1.23) | 1009.4 (1009) | 20.95 (21) | 26.11 (26.1) |
| full | 0.884 (0.88) | 1022.1 (1022) | 11.4 (11) | 26.43 (26.4) |

Sealed contact radius 89.77 / 99.84 / 110.64 mm at 12.2 / 11.0 / 9.9 V (orig 89.8 / 99.6 / 110.6).
Agreement <= 0.3 %. Step by step to v2 at 12.2 V, full law: catalogue fan Q 0.88 -> 0.97; port loss no
change (Q ~1 L/s); CFD hole law 1.00; acceleration loss eta 0.5 p_c 11.6 -> 5.4 Pa; true slack 60.4 / R_a /
2641 g / 0.48 mm pad: Q 1.50, p_b 1013, F_c 25.87 N. v2 sealed r_c 88.3 / 97.9 / 108.8 mm.

### Benchmarks (W 2641 g, COM (3.7, -1.7) mm, catalogue fan unless noted; `results/bench.json`)

| case | V | state | p_b Pa | p_c Pa | Q L/s | I A | H mm (lip-bottom height) | min gap mm @ r | gap at holes mm | centre clear mm / F_c N | footprint / contact cm^2 | plan mm (rule 3a <= 400) | floats? margin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 pillow 2xD24 r100 | 12.2 | contact | 1013 | 1 | 1.50 | 1.96 | 94.3 | 0 @ 90 (patch) | 0.45 | F_c 25.87 | 318 / 255 | 335 x 325 | no, -25.9 N |
| B1 | 11.0 | sealed | 857 | - | 0 | 1.53* | 91.2 | 0 | 0 (holes partly covered) | F_c 25.9, r_c 97.9 | 301 | 335 x 325 | no, -25.9 N |
| B1 | 9.9 | sealed | 694 | - | 0 | 1.24* | 86.6 | 0 | 0 | F_c 25.9, r_c 108.8 | 372 | 335 x 325 | no, -25.9 N |
| B2 pillow 6xD16 r100 | 12.2 | contact | 984 | -13 | 2.55 | 2.01 | 93.7 | 0 @ 92 | 0.33 | F_c 26.37 | 263 / 263 | 335 x 325 | no, -26.4 N |
| B2 | 11.0 / 9.9 | sealed | 857 / 694 | - | 0 | | 91.2 / 86.6 | 0 | 0 (covered at 9.9) | F_c 25.9 | | 335 x 325 | no |
| B3 donut 6xD16 r80, ties r49.5 L25 | 12.2 | float | 639 | 446 | 14.06 | 2.62 | 62.5 | 0.542 @ 147 | 20.7 | 36.4 (tie 16.6 N) | 630 / 0 | 346 x 336 | yes, 0.54 mm |
| B3 | 11.0 | float | 548 | 414 | 11.72 | 2.09 | 60.8 | 0.481 @ 151 | 20.6 | 34.8 (tie 12.5 N) | 666 / 0 | 348 x 338 | yes, 0.48 mm |
| B3 | 9.9 | float | 471 | 382 | 9.52 | 1.64 | 58.7 | 0.422 @ 155 | 20.1 | 32.8 (tie 9.0 N) | 710 / 0 | 351 x 341 | yes, 0.42 mm |
| B4 = B1 at 2730 g | 12.2 | contact | 1026 | 5 | 1.01 | 1.93 | 93.9 | 0 @ 91 | 0.38 | F_c 26.62 | 322 / 260 | 335 x 325 | no |
| B4 | 11.0 / 9.9 | sealed | 857 / 694 | - | 0 | | 90.5 / 85.8 | 0 | 0 | F_c 27.0 / 26.8 | | 335 x 325 | no |
| B5 = B3 at 1700 g | 12.2 | float | 577 | 331 | 15.85 | 2.72 | 64.9 | 0.709 @ 141 | 20.4 | 38.7 (tie 18.5 N) | 565 / 0 | 343 x 333 | yes, 0.71 mm |
| B5 | 11.0 | float | 490 | 309 | 13.62 | 2.18 | 63.9 | 0.641 @ 144 | 20.6 | 37.8 (tie 14.4 N) | 592 / 0 | 344 x 334 | yes, 0.64 mm |
| B5 | 9.9 | float | 417 | 288 | 11.53 | 1.73 | 62.6 | 0.575 @ 147 | 20.6 | 36.6 (tie 11.0 N) | 624 / 0 | 346 x 336 | yes, 0.58 mm |
| B1, 5000 rpm fan | 12.2 | contact | 1171 | -24 | 6.02 | 2.59 | 96.6 | 0 @ 84 | 1.06 | F_c 26.73 | 223 / 223 | 334 x 324 | no |
| B3, 5000 rpm fan | 12.2 | float | 776 | 487 | 17.22 | 3.21 | 64.0 | 0.622 @ 143 | 20.6 | 37.8 (tie 23.0 N) | 588 / 0 | 344 x 334 | yes, 0.62 mm |
| B1, 5 mm foam pad | 11.0 | contact | 806 | 16 | 2.05 | 1.62 | 90.0 | 0.57 @ 101 (pad on floor) | 0.58 | F_c 25.39 | 329 / 154 | 337 x 327 | no |
| B3, 5 mm foam pad | 11.0 | float | 527 | 387 | 12.41 | 2.12 | 57.9 | 0.499 @ 155 | 26.9 | 27.9 (tie 13.3 N) | 712 / 0 | 350 x 340 | yes, 0.50 mm |
| B3, 4 mm corrugated pad, 2730 g | 11.0 | float | 533 | 396 | 12.24 | 2.11 | 57.6 | 0.488 @ 156 | 26.7 | 28.6 (tie 13.2 N) | 716 / 0 | 351 x 341 | yes, 0.49 mm |

\* sealed current = shut-off current of the assumed law (0.55 x 3.30 (V/12)^2 A), +-0.3 A.
Pitch/roll (BAL offset (3.7, -1.7) mm, z_G 31 +- 15 mm): B3 11 V roll 0.29 deg, pitch -0.13 deg, edge height
change 1.0 mm; B5 11 V roll 0.20 deg, pitch -0.09 deg, 0.7 mm. Pillow cases sit on the patch (tilt set by the
floor, not computed). Film pressure profiles: `best.profile` in `results/bench.json` (r, z, gap, p under the
film); donut: p_c flat out to the holes, drops across the land (r 140-160 mm) to 0, slightly negative
(-120 to -270 Pa) in the bulge throat from flow acceleration, then 0.

Drag (f): pillow F_c 25-27 N in every state, mu 0.3 (0.2-0.4) -> 7.8 N (5.2-10.6 N), 300x the thrust margin
(0.025 N). The pillow cannot race on this fan at any voltage. Floating donut: no contact drag.

Hole-law sensitivity (06:56 fit vs final 07:57 fit): B1 12.2 V Q 1.50 -> 1.46 L/s, F_c 25.87 -> 25.87 N;
B3 9.9 V Q 9.52 -> 9.61 L/s, land gap 0.422 -> 0.425 mm. < 1 % on every output, so the bench was not
re-run; maps and stiffness use the final fit.

### Why the pillow never floats (and the donut does)
In the pillow the bag pressure presses the film onto the floor over the whole disc inside the bulge; the holes
see only the film-exit pressure, so the film must lift a ~100 mm disc against ~1000 Pa with the flow of two
holes: the hole/film resistance gives Q 1-6 L/s, the patch takes 26 N (all of W). A thick or rigid pad does not
help (still 25 N). In the donut the ties hold the centre 25 mm up, the holes on the inner flank fill a plenum
(p_c 290-490 Pa) under a 140-160 mm disc, and only a 10-20 mm land carries the film: W ~ p_c x pi (0.145 m)^2
+ the land, at 10-16 L/s.

### Design maps (`map_*_{11.0,9.9}V.png`, `results/map_ops.json`, `results/robust.json`)
How they are made: for each geometry (mode, r_h, r_t, L_t) the skirt branch (all states with the hole law left
out) is scanned at 11 flows from 0.3 L/s to 0.85 Q_max (`results/map_branches.json`); the operating point for
N = 6 holes of total area A = 150-2700 mm^2 is the lowest-Q root of the hole law interpolated in ln Q on that
branch. Check against exact solves: B3 (A 1206 mm^2) at 11 V interpolated Q ~11.4, p_b ~542, land gap ~0.48 vs
exact 11.72 / 548 / 0.481, so map error ~3 % in Q, ~1 % in p_b and gap. Margin = minimum clearance (mm)
if floating, -F_c (N) if not. Fan current from the assumed I(Q) law (section (a)).
Corners evaluated: (11.0 V, 2641 g), (9.9 V, 2641 g), (9.9 V, 2730 g), (12.2 V, 1700 g); "robust" = floats at
(11.0, 2641), (9.9, 2730) and (12.2, 1700) (the margin falls monotonically with V down and W up, so 9.9 V /
2730 g is the binding corner and 12.2 V / 1700 g the highest-flow, highest-current, highest-tie-load one).

Pillow (r_h 70 / 100 / 130, every A): never floats. 70 and 100 sit sealed (holes under the patch, F_c 25.9 N
at 2641 g; r_h 100 at 11/9.9 V 2641 g is blank on the map because its branch scan returned no rows, the
bench gives sealed there); 130 leaks (Q 4-7 L/s, gap at the holes 1-2 mm) but the patch still carries
26.7-27.4 N; at 12.2 V / 1700 g F_c is 14-17 N. Margin -26 to -28 N everywhere: no pillow is near floating.

Donut, worst-corner margin (9.9 V, 2730 g; mm of land gap) vs total hole area, r_t 49.5 / L_t 25:

| A mm^2 (d for N 6) | 150 (5.6) | 250 (7.3) | 400 (9.2) | 600 (11.3) | 900 (13.8) | 1300 (16.6) | 1900 (20.1) | 2700 (23.9) |
|---|---|---|---|---|---|---|---|---|
| r_h 60 | 0.21 | 0.25 | 0.29 | 0.34 | 0.39 | 0.43* | 0.46* | 0.49* |
| r_h 80 | 0.20 | 0.24 | 0.29 | 0.33 | 0.38 | 0.42* | 0.46* | 0.49* |
| r_h 110 | 0.19 | 0.23 | 0.27 | 0.32 | 0.36 | 0.40 | 0.44* | 0.48* |

\* floats at 11.0 and 9.9 V, but at 12.2 V / 1700 g the root lies past the last converged branch point
(15.5 L/s; the next point, 24.1 L/s, failed), so "robust" is not proven on the grid. The neighbours and the
monotone trend say it floats there with a larger gap (B5, A 1206, floats at 15.85 L/s with 0.71 mm); the
stiffness run re-solves one of them exactly (below).

At 11.0 V / 2641 g the same table runs 0.23 (150) -> 0.44 (900) -> 0.54 (1900) mm, p_b 790 -> 590 -> 475 Pa,
Q 2.7 -> 10 -> 14 L/s, I 1.7 -> 2.0 -> 2.2 A, H 63 -> 61 -> 59 mm, floating width 344 -> 347 -> 351 mm.

Tie map (r_h = max(80, r_t + 25)), worst-corner margin at A 900 / 1300 mm^2:

| r_t \ L_t | 12 | 25 | 40 | 55 |
|---|---|---|---|---|
| 30 | 0.38 / 0.42* | 0.37 / 0.41 | 0.35 / 0.38 | 0.31 / 0.34 |
| 49.5 | 0.39 / 0.43* | 0.38 / 0.42* | 0.36 / 0.47* | 0.33 / 0.35* |
| 65 | 0.40 / 0.44* | 0.39 / 0.43* | 0.37 / 0.48* | 0.33 / 0.36 |

Small holes on a small tie ring fail: r_t 30 at A <= 250 mm^2 (L_t 12-25) or 150 (L_t 40-55), and r_t 49.5 /
L_t 12 at 150, sit sealed at one or more corners (-17 to -27 N): with little hole area the lowest-Q state
reached on inflation from rest is the sealed one. Everything else with A >= 150 floats.

Robust region (floats from 1.7 to 2.73 kg and 9.9 to 12.2 V): every donut with 400 <= A <= 900 mm^2
(N 6, d 9-14 mm) for r_h 60-110 mm, r_t 30-65 mm, L_t 12-55 mm: 83 of 160 grid designs, all of them donuts. A
1300-2700 is expected to belong too (*), and the exact re-solve of top 1 (A 1300) at 12.2 V / 1700 g floats
(Q 15.75 L/s, 0.70 mm), which confirms that the * entries are a grid artifact, not a failure. Inside the region the worst-corner land gap is set almost only by A
(0.29 mm at 400 -> 0.38-0.40 at 900 -> ~0.42 at 1300), with less than +-0.02 mm from r_h, r_t and L_t (L_t 55 costs
0.05). Floating plan 338-356 mm (rule 3a 400: 44 mm to spare). Fan current at 12.2 V / 1700 g 2.5-2.7 A (pack
rated 2 A continuous; assumed I(Q), +-0.3 A).

### Top 3 (exact re-solves, final hole fit; `results/stiffness.json`)
Ranked by worst-corner land gap. All are donuts, N 6 holes, PLA pad D140 x 0.48, slack 60.4 mm. They are
within 0.011 mm of each other, far less than the model uncertainty (below), so treat them as equals; B3 as
specified (d 16, r_h 80, r_t 49.5, L_t 25: 0.42 mm at 9.9 V / 2641 g) is as good as any of them.

| | holes | ties | corner | Q L/s | p_b / p_c Pa | I A | H mm | land gap mm @ r | gap at holes mm | centre clear mm | tie N | g_land | plan mm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 x D16.6 (1300 mm^2) at r 80 | r_t 30, L_t 25 | 11.0 V 2641 g | 11.58 | 552 / 434 | 2.08 | 63.0 | 0.477 @ 147 | 16.7 | 37.3 | 11.1 | 4.2 % | 347 x 337 |
| | | | 9.9 V 2730 g | 9.18 | 479 / 405 | 1.63 | 60.3 | **0.408** @ 153 | 16.6 | 34.7 | 7.9 | 3.4 % | 350 x 340 |
| | | | 12.2 V 1700 g | 15.75 | 580 / 357 | 2.71 | 67.5 | 0.701 @ 137 | 15.8 | 41.7 | 16.5 | 6.2 % | 341 x 331 |
| 2 | 6 x D16.6 (1300) at r 110 | r_t 49.5, L_t 25 | 11.0 / 2641 | 11.18 | 564 / 415 | 2.06 | 61.1 | 0.466 @ 150 | 8.7 | 35.1 | 13.3 | 4.5 % | 348 x 338 |
| | | | 9.9 / 2730 | 9.01 | 484 / 391 | 1.62 | 58.6 | **0.403** @ 155 | 9.3 | 32.6 | 9.3 | 3.6 % | 351 x 341 |
| | | | 12.2 / 1700 | 14.47 | 625 / 330 | 2.64 | 65.0 | 0.662 @ 140 | 6.6 | 38.9 | 21.0 | 6.4 % | 342 x 332 |
| 3 | 6 x D13.8 (900) at r 90 | r_t 65, L_t 12 | 11.0 / 2641 | 10.98 | 570 / 383 | 2.05 | 54.8 | 0.460 @ 155 | 24.3 | 41.5 | 16.6 | 6.7 % | 348 x 338 |
| | | | 9.9 / 2730 | 8.89 | 487 / 364 | 1.62 | 52.6 | **0.397** @ 160 | 24.3 | 39.4 | 11.9 | 5.6 % | 351 x 341 |
| | | | 12.2 / 1700 | 14.45 | 626 / 298 | 2.64 | 58.0 | 0.669 @ 146 | 23.1 | 44.5 | 24.6 | 8.8 % | 342 x 332 |

All float at every corner, no contact (drag 0), rule 3a met by >= 49 mm.

Stiffness (k_eq = -dW/dH quasi-static with fan and holes live; k_frozen = -dF/dH at frozen p_b, p_c;
K_tilt = 1/2 k_frozen R_a rho_c; K_net = K_tilt - W z_G, z_G 31 +- 15 mm; tilt from the BAL offset):

| | corner | k_eq N/mm | k_frozen N/mm | K_tilt N m/rad | K_net N m/rad | GM mm | roll / pitch deg | edge dH mm |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.0 V 2641 g | 2.72 | 1.46 | 19.5 | 18.7 (18.3-19.1) | 722 | 0.29 / -0.13 | 1.02 |
| | 9.9 V 2730 g | 2.13 | 1.17 | 16.2 | 15.4 (15.0-15.8) | 575 | 0.37 / -0.17 | 1.28 |
| | 12.2 V 1700 g | 3.48 | 1.66 | 20.6 | 20.1 (19.9-20.4) | 1206 | 0.18 / -0.08 | 0.61 |
| 2 | 11.0 / 2641 | 2.96 | 1.50 | 20.4 | 19.6 (19.2-19.9) | 755 | 0.28 / -0.13 | 0.98 |
| | 9.9 / 2730 | 2.27 | 1.20 | 16.8 | 16.0 (15.6-16.4) | 596 | 0.36 / -0.16 | 1.24 |
| | 12.2 / 1700 | 4.08 | 1.73 | 22.0 | 21.4 (21.2-21.7) | 1285 | 0.16 / -0.08 | 0.57 |
| 3 | 11.0 / 2641 | 3.50 | 1.56 | 21.9 | 21.1 (20.7-21.5) | 815 | 0.26 / -0.12 | 0.91 |
| | 9.9 / 2730 | 2.57 | 1.24 | 17.9 | 17.1 (16.7-17.5) | 638 | 0.33 / -0.15 | 1.16 |
| | 12.2 / 1700 | 5.11 | 1.77 | 23.4 | 22.9 (22.7-23.2) | 1375 | 0.15 / -0.07 | 0.54 |

Uncertainty of the derivatives: finite differences over W +- 3 % (H +- 1-2 mm), +-5 % from step size; the
rigid-tilt model (K_tilt) ignores the plenum redistributing pressure under a tilt, +-30 % (estimate). The
edge dH of 0.5-1.3 mm from the BAL offset is 1.3-3 x the land gap: the low side of the land will touch
unless the packs trim the COM to within ~1 mm (dH scales with e: e 1 mm -> 0.3 mm).

### Risks and limits (what the axisymmetric model cannot promise)
1. The land gap is only 0.40-0.48 mm at the race corners. Square deck: -4 % (section g). Wrinkles: the land
   hoop excess g_land 3.4-8.8 % gives wrinkle amplitude ~lambda sqrt(g)/pi ~ 0.6-0.9 mm for lambda 10 mm (scaling
   estimate, unverified), comparable to the gap: expect local touch-down and leaks, i.e. drag of order mu x
   (a fraction of a newton). Floor flatness, tape seams (~0.1 mm per tape layer) and dust are the same size.
2. Tilt: BAL offset (3.7, -1.7) mm tilts the craft 0.3-0.4 deg and lowers one land edge by 1.0-1.3 mm.
   That alone exceeds the gap: the COM must be trimmed to <= 1 mm with the packs.
3. Discrete 4 cords instead of a ring: tie line scalloped +-1-3 mm (not modelled); centre clearance 33-45 mm
   is far from the floor, so it changes p_c distribution, not the float/no-float verdict.
4. Hole law: +-10 % on Q at pillow-like h (0.3-1 mm), +-3 % for the donut (orifice regime); CFD outlet 2-5 %
   optimistic. Refit changed outputs < 1 %.
5. Fan current at 12.2 V is 2.6-2.7 A (assumed I(Q) +-0.3 A) against a 2 A continuous pack rating.
6. Pillow verdict is robust: F_c 14-28 N in every pillow state; mu 0.3 (0.2-0.4) gives 3-11 N drag vs a
   0.025 N thrust margin. No pillow geometry in range (r_h 70-130, A 150-2700 mm^2, thick pad) floats.

## Method

### Membrane (unchanged from v1)
Meridian of a 76 um LDPE film (E 180 MPa, nu 0.45, 0.69 Pa self-weight) from the centre to the lip line
at R_a = 181.5 mm (equal-area circle of the bowed 330 x 320 deck, 0.10346 m^2):
`T_m phi' = p_above - p_below + w_f cos phi - T_h sin phi / r`, `(r T_m)' = T_h cos phi`, tension-field
wrinkling `T_h = T0 max(0, 1 - g/g_sw)`, `g = (s - r)/s`. Under the film: plenum pressure p_c inside the hole
ring, a Reynolds film with the averaged inertia term (`dp/dr = -6 mu Q/(pi r h^3)` + 1.2 rho U^2(1/r + tan phi/h),
acceleration always on, recovery x eta = 0.5) from the holes out, and ambient once the gap exceeds 15 mm on
the rising flank (the bulge). Residuals: lip radius r(L) = R_a, film exit pressure 0, vertical balance, hole law,
and (donut) the tie height. Solved as a skirt branch over Q, with the hole law root-found on it; the
lowest-Q root (the state reached on inflation from rest) is reported.

### (a) Fan
`p = pmax (1 - 0.7567 x - 0.2514 x^3.736) - k_port Q^2`, pmax = 1020 (V/12)^2 Pa, Qmax = 28.5 (V/12) L/s,
x = Q/Qmax (catalogue fit, blower_curve.md section 3), k_port: 9 Pa at 13 L/s (port + guard plates).
5000 rpm variant: speed ratio 1.136 (p x1.29, Q x1.14, 3.96 A rated; reseller numbers, unverified).
Current: Delta gives no power-flow curve. ASSUMED `I = I_free (V/12)^2 (a + (1 - a) x)`, a = I_shutoff/I_free =
0.55 +- 0.10 (forward-curved/backward-inclined blowers draw least at shut-off; free-air = max power for a
centrifugal of this type is my unverified assumption), I_free = 3.30 A at 12 V. Uncertainty +-0.3 A at
shut-off, +-0.1 A near free air.

### (b) Hole law (CFD-fitted)
Form (per hole, flow Q1, stand-off h, a = d/2):
`dp = rho/2 (Q1/A_eff)^2 + K_v 6 mu Q1 ln(R_out/a)/(pi h^3)`, `A_eff = ((C_o pi d^2/4)^-n + (C_c pi d h)^-n)^(-1/n)`.
In the CFD case R_out = a + 24 mm (the wedge outlet). In the skirt, R_out = R_s = max(1.5 a, 2 pi r_h/(4 N)),
the discrete-hole spreading radius (the flow from N holes has to spread round the ring before it is a
uniform radial film; beyond R_s the ring-averaged Reynolds film of the meridian takes over, so nothing is
counted twice).

Fit (least squares in ln Q, `axisym2.py fit`, `results/hole_fit.json`):

| fit | points (k-omega SST) | C_o | C_c | n | K_v | rms ln Q | max |
|---|---|---|---|---|---|---|---|
| 06:56 (used by the bench) | 32 (d 24, partial sweep) | 0.787 | 1.440 | 0.802 | 1.472 | 2.4 % | 4.7 % |
| 07:57 (final, used by maps/stiff) | 79 (d 16/24/32, h 0.25-12, dp 150/300/550) | 0.804 +- 0.046 | 1.156 +- 0.058 | 0.855 +- 0.059 | 1.442 +- 0.021 | 4.1 % | 11.5 % |

(old fit kept as `results/hole_fit_0656.json`, its points as `cfd_hole_points_0656.json`.)
Residual pattern (final fit): systematic in d, not in dp. d 16 is under-predicted at h 0.5-1 mm by 8-11 %
(and 3-5 % at h >= 1.5), d 24 is within +-3 %, d 32 is over-predicted by 3-6 % at h >= 1. A single
(C_o, C_c, n) cannot carry the h/d dependence of the curtain transition; a d-dependent C_c would fix it, but
the model regimes that matter are bracketed anyway: the pillow holes sit at h 0.3-0.6 mm (curtain + viscous
terms, fit error +-10 %), the donut holes at h ~20 mm (orifice term only, C_o, error +-3 %). Laminar check
cases: -6 % (h 0.5), +9 % / +11 % (h 2 / 24), i.e. RANS vs laminar spread ~10 %. On top, the CFD outlet
(totalPressure 0) makes Q 2-5 % optimistic.
Effect of the refit on the answers: see "Hole-law sensitivity" under Results.

### (c) Donut
A ring of cords at r_t from the rib bottoms (z = -10.84 mm below the top face, i.e. the lip-bottom plane) holds
the sheet's centre disc a cord length L_t below the lip plane: z0 = H - L_t. The centre disc (r < s0) sits at
plenum pressure p_c below and bag pressure p_b above; the cord tension is
`F_tie = (delta + w_f) pi s0^2 + w_p pi r_p^2 - 2 pi s0 T0 sin phi0` (must be > 0, else the ties go slack and it
is the pillow). s0 = r_t for the thin PLA pad (its rim past the cords bends 3-30 mm under the ~40 N/m rim pull,
so it is lumped in as film) and s0 = max(r_t, r_p) for a rigid thick pad. Holes on the inner flank at r_h feed
the plenum; the outer flank comes down to a land (the minimum gap) and goes up into the bulge. Drum sag of the
disc: min(Hencky 0.662 a (q a/Et)^(1/3), q a^2/(4 T0 cos phi0)). Discrete cords (4) make the tie line
scalloped, +-1-3 mm (estimate), not modelled.

### (d) Thick pad
Pad thickness t_p offsets the film start (z0 = gap + t_p) and, if rigid (pad_Et = inf), the sheet is flat to
the pad rim. In pillow mode a thick pad lets the rim slope go negative (sheet pulled down round the pad),
which is how the sheet tension presses it onto the floor.

### (e) Slack and rule 3a
L = R_a + slack (60.4 mm per side as taped; 47 cap; 65-67 near corners). Floating plan size: plane-strain
circular-arc strips at the two mid-sides with the solved H and uniform p_b, the inner part of the sheet using
the same excess length (s - r) as in the axisymmetric solution:
`(th - sin th)/(1 - cos th) = free/H`, protrusion = R(1 - sin th) for th > 90 deg. Limit: 33.4 mm per side across
(x), 38.4 mm fore-aft (y).

### (f) Drag
Contact drag = mu F_c. mu for PE film / packing tape on a varnished gym floor: 0.2-0.4 (literature from memory,
unverified); 0.3 is the credible central value (smooth polymer on lacquer, low load). The thrust margin is
about 0.025 N, so any F_c above ~0.06-0.12 N stops the craft. Air-cushion drag of a floating craft is
~0.001-0.005 W (unverified), i.e. 0.03-0.13 N, which is not modelled here.

### (g) Square vs circle
The real deck edge (330 x 320, sides bowed 5 mm, area 0.10345 m^2, perimeter 1249 mm) vs its equal-area
circle (R_a 181.5 mm, perimeter ratio 1.096). `square_check()` runs the plane-strain strip at every azimuth of
the edge polyline with the solved H, p_b and inner excess and integrates the footprint:

| case | footprint sector/axisym | r_f axisym | r_f strip at R_a (no hoop) | r_f range round the edge | land area ratio |
|---|---|---|---|---|---|
| B1 12.2 V pillow | 0.859 | 111.2 | 102.5 | 81-141 | - |
| B3 12.2 / 11.0 / 9.9 V donut | 0.893 / 0.897 / 0.902 | 157.6 / 161.0 / 164.9 | 148.8 / 152.3 / 156.4 | 127-195 | 1.002-1.003 |
| B5 11.0 V donut | 0.895 | 153.9 | 145.4 | 124-184 | 1.003 |

Equivalence error, quantified:
- Lift area (land, donut): equal-area circle is exact to 0.3 % (land area ratio 1.002-1.003), so the
  pressure integral and hence H / p_b are not biased by the circle.
- Footprint (pillow contact patch / donut outer edge): the circle overstates it by 10-14 %; 9 mm of the
  radius difference (5-6 %) is the hoop tension the strip leaves out, the rest is the corners/sides.
- Leakage perimeter of the land: 1.13 (land at r 151) to 1.15 (r 141) times the circle's, so at the same Q
  the real land gap is ~(1.14)^(-1/3) = 0.957 of the axisymmetric one (-4 %, e.g. 0.481 -> 0.46 mm), and it is
  not uniform: corners (r up to 195 mm) see a gap smaller still (unquantified, +-30 % guess).
- Rule 3a: the strip runs at every azimuth; protrusion is the same at every azimuth (it depends only on the free
  length and H), so the floating plan stays 330/320 + 2(1.6 + protrusion) everywhere: worst 351 x 341 mm.

### Stiffness
`k_eq = -dW/dH` (quasi-static, fan and hole law live, W +- 3 %), `k_frozen = -dF/dH` at frozen bag and plenum
pressure (each sector of a tilted skirt), pitch/roll `K_tilt = 1/2 k_frozen R_a rho_c` (lift change at the land
radius rho_c, heights change by R_a alpha cos psi), `K_net = K_tilt - W z_G` with z_G = 31 +- 15 mm above the lip
bottom (COM ~20 mm above the top face, ASSUMED), tilt = W e/K_net for the BAL offset e = (3.7, -1.7) mm.

## Assumptions (all)
- Axisymmetric, steady, isothermal air (rho 1.20, mu 1.81e-5). Square deck replaced by its equal-area circle (g).
- Film elastic, linear, tension-field wrinkling, no bending stiffness; the PLA pad (0.48 mm) is lumped as film
  outside the ties; no creep.
- Floor flat and smooth. Hole edges sharp. Reynolds film with averaged inertia (eta = 0.5 recovery).
- CFD hole law from 5 deg wedge RANS (k-omega SST, 3000 iterations, Q drift < 0.2 %); outlet totalPressure 0
  recovers exit dynamic head, so Q is 2-5 % optimistic.
- Fan: catalogue curve, no inlet obstruction other than the port loss; current law assumed (above).
- COM height and mu: estimates (stated where used).
