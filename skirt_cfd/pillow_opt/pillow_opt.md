# Pillow-skirt optimiser (centre not tied), 2026-12-05

Question: can the taped pillow skirt (Delta BFB1212GH, 48 x 47 cm sheet, B1 = 2 x D24 holes at (+-100, 0),
PLA wear pad D140 x 0.48 mm) be tuned by holes, pad and slack so the craft floats at the worst
condition (9.9 V, 2730 g), or at least so the contact drag drops under the thrust margin (0.025-0.08 N)?
Topology stays: centre NOT tied. The donut tie (Phase 2) is the fallback.

Everything here is computed by the files in this folder unless it is marked **(unverified)**.

## Answer in four lines

1. **No membrane-only pillow floats.** Holes (any rings, round or oblong, bypass), plain pads up to D250 x
   10 mm, soft or stiff, and slack +-40 mm all leave the sheet on the floor at 9.9 V / 2730 g. Sealed
   contact force F_c is 16-27 N. With the most optimistic venting through the floor it is still 1.1 N or more.
2. **One untied design floats: a D250 rigid pad with a 3 mm deep recess (pocket) and a 10 mm land,** fed
   from the bag through the sheet holes. It works like a hydrostatic air-caster bearing. Gap under the land
   at 9.9 V / 2730 g is 0.241 mm (design A, 4 x D24 at r 75) or 0.215 mm (design B, the as-built
   2 x D24 at r 100). Drag is about 0.001 N, which is under 0.08 N.
3. The margin is thin. The pad lifts from rest only by a factor of 1.14 (it fails below 9.27 V at 2810 g
   total). The gap is only 0.02-0.04 mm over the 0.2 mm criterion. The land has to be flat to a few
   hundredths of a mm.
4. The donut tie (Phase 2: 0.38-0.49 mm at 9.9 V / 2730 g) has 1.6-2x the gap and needs no 250 mm
   printed disc. It remains the robust fallback. The air caster is the only way to keep the centre untied.

## Method

- `pillow_opt.py` wraps `../axisym2/axisym2.py` (imported, not edited). It keeps the 76 um tension-field
  membrane, the Reynolds + inertia film, the fan curve with port loss, the CFD hole law and the plan-size
  strips. It adds:
  - any number of round or oblong hole rings, each fed by its own local bag-to-film pressure difference;
  - a dead-end centre at unknown pressure p0;
  - rigid or soft pads up to 10 mm, with an optional recess (pocket) and feed holes;
  - bypass holes venting to ambient;
  - slack, mass and voltage sweeps.
- Unknowns at fixed fan flow Q are (ln(p_b - p0), ln T0, xi). The flow balance is then solved along
  the branch, and the lowest-Q root is taken, as in axisym2. That is the state reached when inflating
  from rest. A root is stable when the flow residual crosses from - to + with rising Q.
- Validation against axisym2 on B1 (validate run earlier in this session, not saved to a log): F_c about
  25 N, contact radius 108.6 mm vs axisym2's 108.8 mm.
- `caster.py` is a lumped air-caster model used to screen 360 pocket-pad cases fast:
  - pocket pressure p_r;
  - log pressure profile over the land;
  - land flow Q = pi h^3 p_li / (6 mu ln(r_p/r_r));
  - entrance loss 0.5 rho U^2;
  - feed holes on the CFD law;
  - fan curve.
- `vent3d.py` solves the 2-D Laplace field in the floor roughness under a contact disc for the real
  hole pattern (see the next section).
- `families.py` defines the cases. Every run used 4 worker processes. Results are in `results/`, and
  `report.py` builds `results/report.txt`, `results/all_cases.csv` and the figures.

## Three contact conventions

When the sheet is on the floor, the air pressure in the floor roughness under the contact disc is
unknown. It sets how much of the weight the floor carries.

| convention | interior pressure | B1 at 9.9 V / 2730 g | status |
|---|---|---|---|
| sealed (Phase 2 default) | p0 (the dead-end centre) | F_c 26.1 N | pessimistic |
| smeared vented (`vent_contact`) | p_b inside the outermost covered ring | F_c 0.03-0.12 N | **unphysical** for a few discrete holes: it smears 2 holes into a full ring |
| 3-D vented (`vent3d.py`) | Laplace field psi, 1 at holes, 0 at r_c | F_c 21.3 N | optimistic bound (assumes connected roughness and no leak) |

The 3-D correction is F_c,v3d = F_c,sealed - (p_b - p0) * integral of psi dA. It is exact inside the
model, because in contact-disc mode the membrane solution does not depend on how the contact load is
shared. Mean psi over the contact disc (r_c 110.5 mm, `results/vent3d_checks.txt`):

| holes | psi_mean, 3-D | smeared | relief at 694 Pa |
|---|---|---|---|
| B1 2 x D24 @100 | 0.180 | 0.999 | 4.8 N |
| B1 at 11 V (r_c 97.8) | 0.122 | 1.000 | 2.5 N |
| B1 at 12.2 V (r_c 89.9) | 0.042 | 1.000 | 0.7 N |
| 4 x D24 @100 | 0.346 | 0.999 | 9.2 N |
| 8 x D24 @90 | 0.642 | 0.924 | 17.1 N |
| 20-50-90 D20 | 0.530 | 0.907 | 14.1 N |
| 20-50-90 D8, about 110 holes | 0.705 | 0.857 | 18.8 N |

So the "vented" numbers from family F1v are thrown out. The F1 tables below show both the sealed value
and the 3-D vented value.

## Why an untied membrane pillow cannot float, and why edge holes are throttled

**The balance.** Cut the sheet at radius r and take the vertical balance of the disc inside it (untied
centre, no contact force inside r):

    2 pi r T sin(phi) = integral_0^r (1 - f)(p_b - p_floor + w) dA  >= 0

Here f is the open fraction and w is the sheet + pad weight per area.

- The right side is never negative while p_floor <= p_b. So the sheet never falls going outward, and
  its lowest point is the centre or the pad.
- A floating pillow therefore needs the floor pressure to be close to p_b over a footprint
  r_eq = sqrt(W / (pi p_b)). That is 112 mm at 9.9 V (p_b 694 Pa at shut-off), 98 mm at 11 V and 92 mm
  at 12.2 V.

**The sag budget.** For the sheet over that footprint to stand off the floor by h:

    sag ~ (p_b - p_floor) r^2 / (4 T) < h

- With T 30-80 N/m, r ~ 100 mm and h = 0.2 mm, this allows only a few Pa of pressure drop over the whole
  disc.
- A 0.2 mm film that drops only a few Pa over 100 mm carries about 1e-3 L/s (unverified order of
  magnitude). Nothing that leaves through the rim can be fed through such a film.
- So the film collapses onto the floor over most of the footprint, the holes inside it are covered, and
  the floor carries 14-27 N.

**Footprint ~ W / p_b, and edge holes.** Holes near r_eq are throttled, and adding them moves the
footprint out past them:

- A hole at r_h ~ r_eq discharges into the curtain where the sheet meets the floor. That gap is set by the
  sheet's slope, not by the hole.
- The flow lowers the film pressure, which pulls the sheet down onto the hole. In the CFD law, the curtain
  area pi d h shrinks with h.
- More hole area at the edge raises Q and lowers p_b, so r_eq grows and the contact edge moves out past
  the holes again. Example: rings 60-100-140 D20 pass 11.75 L/s, p_b falls to 411 Pa, r_eq becomes
  sqrt(W / (pi 411)) = 144 mm, and the computed contact radius is 139.6 mm. F_c is still 18.3 N sealed.
- Holes inside the footprint are covered. Holes outside it vent to ambient and only cost flow: they act as
  bypass holes.

**What changes with a rigid plate.** A rigid plate carries a pressure difference without sagging, which
breaks the sag budget:

- A recessed pad fed from the bag sits at nearly p_b over its whole area.
- Only its 10 mm land has to carry a film, and that film is the restrictor.
- This is a hydrostatic air-caster bearing, and it is the only untied geometry that floats here.
- A plain (unrecessed) rigid pad does not float. Its own film has the same sag/flow problem in reverse:
  the gap under a flat plate has to drop the whole p_b over a long path, so it closes.

## Family results (9.9 V / 2730 g; drag = mu x F_c)

`results/report.txt` has the full tables. `results/all_cases.csv` has every case: 304 tags, of which 266
solved.

### F1: multi-ring perforation (122 cases: 8 ring sets x 4 areas x D8/D20 x pad70/no pad)

Floats: **0**. Solved 72 cases; 50 are unsolved, mostly D8 sets with many holes at large r.

| case | state | F_c sealed (N) | F_c 3-D vented (N) | drag at mu 0.05 / 0.2 / 0.3, sealed (N) | Q (L/s) | p_b (Pa) | I (A) |
|---|---|---|---|---|---|---|---|
| pad70, rings 30-60-90-120, D20, A 17593 mm2 | contact | 15.98 | 2.08 | 0.80 / 3.20 / 4.79 | 4.82 | 585 | 1.44 |
| no pad, 30-60-90, D20, A 14137 | sealed | 16.91 | 3.16 | 0.85 / 3.38 / 5.07 | 0.02 | 694 | 1.24 |
| pad70, 20-50-90, D20, A 12566 | sealed | 18.11 | 3.26 | 0.91 / 3.62 / 5.43 | 0.02 | 694 | 1.24 |
| pad70, 60-100-140, D20, A 18221 | sealed | 18.34 | 1.69 | 0.92 / 3.67 / 5.50 | 11.75 | 411 | 1.74 |
| pad70, 30-60-90-120, D8, A 8193 | sealed* | 22.40 | **1.11** | 1.12 / 4.48 / 6.72 | 6.91 | 536 | - |

\* "Sealed" with Q > 0.1 L/s means the low-Q points did not converge, so treat this row as uncertain.
The lowest 3-D-vented F_c (1.11 N) gives 0.056 / 0.22 / 0.33 N at mu 0.05 / 0.2 / 0.3. That is under 0.08 N
only at mu 0.05, only under the optimistic convention, and only on an uncertain solve. Figure:
`results/fig1_perforation_Fc.png`.

### F2: pads (a: plain, b: pocket, c: pocket variants)

**F2a, plain pads.** Floats: 0. Results:

| case | state | F_c sealed (N) | F_c 3-D vented (N) | drag at 0.05 / 0.2 / 0.3, sealed (N) | min gap (mm) |
|---|---|---|---|---|---|
| as built: rigid r_p 70, t 0.5 | sealed | 26.15 | 21.35 | 1.31 / 5.23 / 7.85 | 0 |
| no pad | sealed | 26.06 | 21.26 | 1.30 / 5.21 / 7.82 | 0 |
| rigid r_p 70, t 5 (and foam 5 mm) | contact | 11.11 (10.81) | same | 0.56 / 2.22 / 3.33 | 0.233 over part of the pad |
| rigid r_p 100, t 2-10 | contact | 26-27 | 23.5 | 1.3 / 5.2 / 7.8 | - |

Soft pads behave the same as rigid ones at 0.5-2 mm.

**F2b, pocket pads.** 96 cases: r_p 100-125, land 5/10/15, e 1/3, four feeds. 95 solved, 11 float, 24 are
airborne but under 0.2 mm.

- r_p 100: sealed, F_c 6.5-8.6 N.
- r_p 110: sealed, F_c 2.2-4.4 N.
- r_p 120: mostly 0.13-0.18 mm. Land 10 / e 3 / 4 x D24 reaches 0.250 mm.
- r_p 125: floats. Top rows:

| case | gap (mm) | Q (L/s) | p_b (Pa) | I (A) |
|---|---|---|---|---|
| r_p 125, land 10, e 3, 4 x D24 @75 | 0.284 (residual large) | 1.64 | 657 | 1.31 |
| r_p 125, land 15, e 3, 4 x D24 @75 | 0.277 (residual 0.6) | 1.98 | 650 | 1.32 |
| r_p 125, land 10, e 3, 12 x D10 | 0.267 | 1.41 | 663 | 1.30 |
| r_p 125, land 10, e 3, 2 x D24 @100 | 0.226 | 1.55 | 659 | 1.30 |
| r_p 125, land 15, e 3, 2 x D24 @100 | 0.223 | 1.61 | 658 | 1.30 |

The near-threshold "sealed" pocket states have F_c 0.01-1.4 N with residual 1. These pads sit right at
lift-off: p_b x A_eff is about W, and F_c changes by 0.049 N per Pa of p_b. They are knife-edge, not
designs.

**Lumped screen.** `caster_screen.json` has 360 cases. Best gap: 0.250 mm at r_p 125, land 8-15, e 3,
4 x D24 at 0.6 r_p. The lumped model agrees with the full model within 0.01 mm at 9.9 V (0.250 vs 0.241;
0.222 vs 0.215). Figure: `results/fig2_caster_gap.png`. The gap grows steeply with diameter, and D240 does
not float.

**F2c, variants of design A.** All solved variants float:

| variant | gap (mm) | Q (L/s) | W total (g) |
|---|---|---|---|
| sandwich 3 mm | 0.241 | 3.15 | 2810 |
| sandwich 5 mm | 0.241 | 3.02 | 2829 |
| sandwich 10 mm | 0.226 | 2.56 | 2874 |
| solid PLA 3 mm (residual 0.3) | 0.243 | 2.42 | 2903 |
| foam 5 mm (0.20 kg/m2) | 0.255 | 3.50 | 2731 |
| D260, outside the brief | 0.272 | 4.27 | 2818 |
| D280, outside the brief and the bed | 0.313 | 6.12 | 2833 |

Sandwich 2 mm did not solve. D260 and D280 do not fit the 256 mm P1S bed in one piece.

### F3: slack +-40 mm (on A and B)

No effect on the caster:

- A: 0.240 / 0.245 / 0.241 mm at slack 20 / 40 / 60 mm. A at 80 and 100 mm did not solve.
- B: 0.215 mm at every slack from 20 to 100 mm.
- Plan grows from 333 x 323 mm (slack 20) to 359 x 349 mm (slack 100).

Slack only shapes the bag; the land film sets the gap.

### F4: bypass and oblong holes

**Bypass holes in the bag wall** (on A and B) take pressure away from the pocket:

- A 4 x D4: still floats at 0.243 mm.
- B 4 x D4, 4 x D6, 8 x D4: 0.199 / 0.189 / 0.176 mm, under the criterion.
- 16 x D4 and 8 x D6: p_b drops to 594-605 Pa, below what the pad needs, and the land sits on the floor
  with F_c 0.20 / 0.67 N. That is drag 0.010 / 0.040 / 0.060 N and 0.034 / 0.13 / 0.20 N.
- 16 x D6: F_c 4.69 N.

The 0.20 N case is under 0.08 N at every mu, but it is the same knife-edge as above (0.049 N per Pa), so it
is not a design. A 4 x D6 and A 8 x D4 did not solve.

**Oblong holes replacing B1** (as-built pad, 40-80 mm long, radial or tangential): all stay on the floor,
F_c 23.3-26.1 N sealed. Best: 4 x 60 x 24 radial, 23.26 N, drag 1.16 / 4.65 / 6.98 N.

### F5: mass and voltage (design A and design B; full model)

W is the craft mass on the as-built basis. Total mass = W + 80 g net pad (89.5 g sandwich minus 9.15 g
as-built pad).

| design | V | W (g) | gap (mm) | Q (L/s) | p_b (Pa) | pocket p0 (Pa) | I (A) | plan (mm) |
|---|---|---|---|---|---|---|---|---|
| A | 12.2 | 1700 | 0.426 | 12.99 | 674 | 373 | 2.56 | 336 x 326 |
| A | 12.2 | 2641 | 0.350 | 10.04 | 768 | 583 | 2.41 | 337 x 327 |
| A | 12.2 | 2730 | 0.343 | 9.73 | 777 | 602 | 2.39 | 337 x 327 |
| A | 11.0 | 1700 | 0.405 | 10.61 | 580 | 377 | 2.03 | 336 x 326 |
| A | 11.0 | 2641 | 0.316 | 7.01 | 679 | 587 | 1.86 | 338 x 328 |
| A | 11.0 | 2730 | 0.307 | 6.63 | 689 | 607 | 1.84 | 338 x 328 |
| A | 9.9 | 1700 | 0.379 | 8.20 | 504 | 381 | 1.59 | 337 x 327 |
| A | 9.9 | 2641 | 0.257 | 3.61 | 613 | 588 | 1.39 | 339 x 329 |
| A | 9.9 | 2730 | **0.241** | 3.15 | 623 | 605 | 1.37 | 339 x 329 |
| B | 12.2 | 1700 | 0.376 | 7.88 | 832 | 378 | 2.29 | 335 x 325 |
| B | 12.2 | 2641 | 0.306 | 6.25 | 879 | 585 | 2.21 | 336 x 326 |
| B | 12.2 | 2730 | 0.300 | 6.09 | 884 | 605 | 2.20 | 336 x 326 |
| B | 11.0 | 1700 | 0.356 | 6.50 | 692 | 380 | 1.84 | 336 x 326 |
| B | 11.0 | 2641 | 0.276 | 4.51 | 744 | 588 | 1.74 | 337 x 327 |
| B | 11.0 | 2730 | 0.269 | 4.29 | 749 | 607 | 1.73 | 337 x 327 |
| B | 9.9 | 1700 | 0.330 | 5.10 | 578 | 383 | 1.45 | 336 x 326 |
| B | 9.9 | 2641 | 0.228 | 2.47 | 639 | 590 | 1.34 | 338 x 328 |
| B | 9.9 | 2730 | **0.215** | 2.14 | 646 | 609 | 1.33 | 339 x 329 |

All 18 cases float. The plan stays within 339 x 329 mm, inside the 40 cm box. Above 9.9 V the lumped model
gives larger gaps than the full model (A at 12.2 V / 2730 g: 0.486 vs 0.343 mm). The full model is the
number of record. Figure: `results/fig3_best_profiles.png`.

**Load stiffness (lumped, 9.9 V):**

- dh/dW is -0.028 mm/N for A and -0.020 mm/N for B.
- At 3000 g craft (3080 g total), both drop under 0.2 mm (0.162 and 0.152 mm).
- Lift-off from rest needs p_so x A_eff > W, with A_eff = pi r_r^2 plus the land under a linear profile.
  The factor is 1.14 at 9.9 V / 2810 g total and 1.04 at 3080 g.
- Since p_so ~ V^2, the pad lifts only above 9.9 / sqrt(1.14) = **9.27 V** at 2810 g total.

## Best design

**Design A, "D250 pocket pad":**

- **Pad.** Rigid disc, D250 (r_p 125 mm), 3 mm PLA sandwich: 0.6 mm solid skins, 15 % core, 1.82 kg/m2,
  89.5 g.
- **Land and pocket.** A 10 mm wide land ring (r 115-125 mm) stands 3 mm proud of the pad's underside.
  The pocket inside it (r < 115 mm) is 3 mm deep.
- **Feed.** 4 x D24 holes at r 75 mm, through the sheet and the pad.
- **Sheet.** Taped round the lip as now. Slack as built (60.4 mm, "slack" in the model). Centre not tied.
- **Mass.** Pad +80 g net.

**Design B** is the same pad with the feed through the as-built B1 holes (2 x D24 at r 100 mm). Those holes
already lie inside the pocket (100 < 115 mm), so B needs no new sheet holes. Adding A's four holes to the
as-built sheet would give six feed holes. That case is not solved; it should fall at or above A, because the
gap is feed-limited in the lumped model **(unverified)**.

Performance at the craft's 2730 g (2810 g with the pad):

| | 12.2 V | 11.0 V | 9.9 V |
|---|---|---|---|
| A gap (mm) | 0.343 | 0.307 | 0.241 |
| A Q (L/s) / p_b (Pa) / I (A) | 9.73 / 777 / 2.39 | 6.63 / 689 / 1.84 | 3.15 / 623 / 1.37 |
| B gap (mm) | 0.300 | 0.269 | 0.215 |
| B Q (L/s) / p_b (Pa) / I (A) | 6.09 / 884 / 2.20 | 4.29 / 749 / 1.73 | 2.14 / 646 / 1.33 |
| F_c (N) | 0 | 0 | 0 |

**Floating drag (Couette estimate at 1 m/s):**

- Land: mu U / h over 7.5e-3 m2 gives 0.56 mN for A and 0.63 mN for B.
- Pocket at 3.24 mm gives 0.23 mN.
- Total is about **0.8-0.9 mN**, against the 0.025-0.08 N thrust margin. Air drag of the hull is not
  included.

Compared with the as-built skirt at 9.9 V / 2730 g:

- As built: F_c 26.15 N sealed (21.35 N with 3-D venting), drag 1.3-7.8 N, and 1.24 A at the sealed
  point.
- A: 1.37 A at 9.9 V and 2.39 A at 12.2 V (model).

## Caveats and things to check on the bench

- **Lift-off margin is x1.14.** The pad must lift with its land sealed on the floor at the fan's shut-off
  pressure. Floor leakage under the land, a seam, or a pack sagging below about 9.3 V means it never
  lifts. In that state F_c = W - p_so A_eff, about 0 to 4 N.
- **Flatness.** The 0.21-0.24 mm gap needs the land flat and co-planar to roughly 0.05 mm across 250 mm
  **(unverified tolerance)**. It should print land-face down on the bed. Warp of a D250 x 3 mm PLA disc
  is a real risk **(unverified)**.
- **Bed size.** D250 fits the P1S's 256 x 256 mm bed with 3 mm to spare. Printability is not checked.
- **Land ring mass is not modelled.** About 28 g if printed solid (computed from the volume). At
  -0.028 mm/N that costs about 0.008 mm of gap (estimate).
- **Pad stiffness (unverified estimates).** The 3 mm sandwich is about D 6 N m, so it sags about 0.02 mm
  under the 40 Pa feed drop. Plain 5 mm foam sags about 0.6 mm and is not rigid enough, although the F2c
  foam5 case treats it as rigid. Paper-faced foam-core board, about 0.2-0.3 kg/m2 and D about 5.6 N m, is
  a possible light pad.
- **Tilt.** The pad is gimballed by the membrane. A single-pocket caster is self-righting in tilt, because
  the narrow side's land pressure rises. This was not modelled (qualitative).
- **Floor.** Bumps and gaps larger than the 0.2 mm land gap (tape, floor joints) will touch momentarily.
- **Current.** Comes from axisym2's fan model. The 2.2-2.4 A at 12.2 V is above the packs' 2 A continuous
  rating (AGENTS.md). The as-built sealed skirt draws less, because it passes almost no flow.
- **Membrane.** The model inherits axisym2's 76 um film. The brief's sheet is 0.15 mm. The sheet weight
  term is about 1 Pa against 600 Pa, and bending is neglected in both **(unverified effect, expected
  small)**.
- **Solver.** Some floating cases carry a large flow residual (0.3-3). They are branch noise, so those
  rows are less reliable. The designs of record have residuals of 4e-2 (A) and 3e-4 (B) at 9.9 V / 2730 g.
  50 F1 cases, 21 F1v cases and 5 post cases did not solve.

## Donut fallback

Phase 2's tied donut (not re-run here; numbers read from Phase 2) floats at 0.38-0.49 mm at 9.9 V /
2730 g:

- That is 1.6-2.3x the caster's gap.
- It has no lift-off threshold from a sealed land.
- It needs no flat 250 mm part.

If the caster fails its bench checks (lift-off at 9.9 V with full mass, gap at least 0.2 mm under a feeler
or by a smoke test), tie the centre.

## Files

| file | what |
|---|---|
| `pillow_opt.py` | full model (wraps axisym2) and `run` with 4 workers |
| `families.py` | case lists F1-F5 and reruns |
| `caster.py` | lumped air-caster screen (`python caster.py`) and the V x W grid (`python caster.py vw`) |
| `vent3d.py` | 3-D vented-interface correction |
| `report.py` | tables, CSV and figures |
| `results/fam12*.json`, `results/fam_post*.json` (+ `.log`) | full-model runs |
| `results/caster_screen.json`, `results/caster_vw.json` | lumped runs |
| `results/best_designs.json` | designs A and B |
| `results/all_cases.csv`, `results/report.txt`, `results/vent3d_checks.txt` | collected numbers |
| `results/fig1_perforation_Fc.png`, `fig2_caster_gap.png`, `fig3_best_profiles.png` | figures |
