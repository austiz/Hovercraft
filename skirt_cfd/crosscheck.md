# Skirt simulations: cross-check (2026-12-05)

> **2026-12-05: superseded in part.** The race skirt is the tied centre held by the deck's four pillars
> and `skirt_pad` with 4 × M4 × 10 (six Ø28 holes on r 95; Ø25 until the 3-D runs of 2026-12-05). The tie points, cords, buttons and tape tabs
> this study refers to are superseded. `skirt_cfd/SKIRT_SPEC.md` is the spec. This file is kept unchanged
> below as the study record.

Scope: the seven folders under `skirt_cfd/` (sheet3d_a, sheet3d_b, axisym2, cfd_axi, cfd_3d,
dynamics, build). Agents' reports were not trusted. I read the code and the results JSON
and reran each quick validation that takes under 5 minutes. No repo file was edited. My
scratch scripts and rerun logs are in the session scratchpad (`xc\tab_a.py`, `tab_ax.py`,
`holelaw.py`, `peek.py`, `*_rerun.log`).

Shared constants checked in every model: the BFB1212GH-A fan curve
p = 1020 s²(1 − 0.757x − 0.251x^3.74) − 9 Pa·(Q/13 L/s)², with s = V/12 and
x = Q/(28.5 L/s · s). I recomputed it by hand at each model's reported operating point
(sheet3d_a B1 12.2 V 872 Pa at 6.45 L/s; sheet3d_b 916 Pa at 4.97 L/s; cfd_axi B3
535.6 Pa at 11.9 L/s; axisym2 B3 11 V 548 Pa at 11.7 L/s). All lie on the curve within
1 %. Pressures are static gauge, in Pa, everywhere. No model uses kinematic pressure, and
no model has a mm/m slip (heights and pressures agree across models).

## 1. Comparison table (11.0 V, 2641 g unless stated)

F_c is the floor contact force; W = 25.9 N (2641 g) or 26.8 N (2730 g).

| Case | Model | p_b Pa | Q L/s | F_c N | min land gap mm | footprint / contact | plan mm | floats |
|---|---|---|---|---|---|---|---|---|
| B1 12.2 V | axisym2 | 1013 | 1.50 (rerun 1.46) | 25.9 (= W) | 0.45 at r 100 | 318 / 255 cm² | 335 × 325 | no |
| B1 12.2 V | sheet3d_a | 872 | 6.45 | 18–19 | 0 (contact) | ring + pad | 340–358 | no |
| B1 12.2 V | sheet3d_b (h 5) | 916 | 4.97 | 21.6 (h 7: 18.0) | 0 | pad 16.1 N | similar | no |
| B1 11 V | axisym2 | sealed | 0 | 25.9 | 0, r_c 97.9 | sealed disc | — | no |
| B1 11 V | sheet3d_a (rerun = stored) | — | 3.55 | 18.1 | 0 | — | — | no |
| B1 11 V | sheet3d_b | 797 (h 7: 794) | 2.39 (h 7: 2.54) | 17.4 (h 7: 14.4) | 0 | — | — | no |
| B1 11 V | cfd_axi one-way | 772 | 3.36 | pad 0.72, not an equilibrium (resid 0.17) | slot 0.27 | — | — | no (pad touches) |
| B1 9.9 V | axisym2 / first_principles | sealed | 0 | 25.9 / 26.8 | r_c 108.8 / 110.6 | — | — | no |
| B2 12.2 V | axisym2 | 984 | 2.55 | 26.4 | 0.34 | — | 335 × 325 | no |
| B2 | sheet3d_a, b | — | below B1 | 10–35 % below B1 | 0 | — | — | no |
| B3 12.2 V | axisym2 | 639 | 14.06 | 0 | 0.54 at r 147 | 0 | 346 × 336 | yes |
| B3 11 V | axisym2 | 548 | 11.72 | 0 | 0.48 at r 151 | 0 | ~348 | yes |
| B3 11 V | cfd_axi two-way kωSST | 536 | 11.91 | 0 | 0.55 at r 157 | 0 | 343 | yes |
| B3 11 V | sheet3d_a (rerun = stored) | ~329 plenum | 12.86 | 2.46 (corner crescents) | 0 at 4 corners | 66–77 cm² | ~350 | no (marginal) |
| B3 11 V | sheet3d_b | similar | similar | 1.5–2.3, **unconverged** | 0 at 4 corners | similar map | — | no (marginal) |
| B3 9.9 V | axisym2 | 471 | 9.52 | 0 | 0.42 (2730 g rerun: 0.41) | 0 | 351 × 341 | yes |
| B4 | axisym2 | — | 1.01 at 12.2 V | 26.6–27.0 | 0 | — | — | no |
| B5 12.2 V | axisym2 | 577 | 15.85 | 0 | 0.71 | 0 | — | yes |
| B5 12.2 V | sheet3d_a | — | 15.8–21.7 bistable, **unconverged** | — | — | — | — | uncertain |
| B5 11 / 9.9 V | axisym2 | 490 / 417 | 13.6 / 11.5 | 0 | 0.64 / 0.58 | 0 | — | yes |

Plan size is 325–358 mm in every model and every case, under the 400 mm limit of rule 3a,
with at least 42 mm to spare (±10 mm model spread).

## 2. Disagreements over 20 %: cause and which model to believe

1. **B1 contact force (axisym2 25.9 N against 14–22 N in 3-D, 0.7 N in cfd_axi).**
   The cause is the contact treatment. In axisym2's `sealed_state` the region inside the
   contact ring has zero film pressure, so F_c = W. The 3-D film solvers let the dead-end
   region inside the hole ring settle at a conductance-weighted mean of the hole rim
   pressures, so part of W rides on film. That is more physical, so I believe the 3-D
   models. cfd_axi uses a continuous slot ring that pressurises the whole land. Its one-way
   state has a residual of 0.17, its two-way coupling collapses the land, and so it is not an
   equilibrium. None of this changes the verdict: the thrust margin (about 0.025 N, from the
   dynamics folder) needs F_c below about 0.08 N, and every model is two orders of
   magnitude above that.
2. **B1 flow (1.5 against 5–6.5 L/s at 12.2 V).** The cause is the COM tilt (0.6–0.8°
   right-down in 3-D), which lifts the holes on one side (rim gaps 1.67 against 0.51 mm in
   sheet3d_a), together with the square geometry. An axisymmetric model cannot tilt.
   I believe the 3-D models. The verdict does not depend on Q.
3. **B3 float verdict (floats in both axisymmetric models; four corner crescents of about
   2 N in both 3-D models).** The cause is inextensibility on a square sheet. The 480 × 470
   sheet has 95.5 mm of free length on the diagonal and 60.4 mm at mid-side. The
   axisymmetric models assume constant slack, which amounts to a sheet with trimmed corners.
   The two 3-D codes were written independently (explicit dynamic relaxation and implicit
   Newton) and produce near-identical contact maps, so I believe them **for the sheet as
   cut**. The axisymmetric pair agree with each other within 15 % on gap, Q and p_b, so
   they are credible **for a constant-slack sheet**.
4. **COM tilt effect on the land gap.** axisym2.md says the BAL offset lowers one land edge
   by 1.0–1.3 mm, more than the gap. That figure is the geometric drop of a rigid deck and
   ignores the restoring film stiffness. The dynamics sector model gives a low-side gap of
   0.38 mm at the BAL tilt (0.29°/0.13°), and the 3-D maps show near-symmetric corner
   contact. I believe dynamics: the tilt is modest, but trim it anyway (see item 7 in §5).
5. **Valve instability.** cfd_3d's local FSI gives a stable valve (gain −0.5 to +0.08).
   cfd_axi shows the land collapsing globally. dynamics rates flapper buzz as a high risk
   for B1. These are consistent: the whole land seals without any local slam.
6. **Hole laws.** I tested them against the 81-case kωSST sweep (`research/hole_sweep.json`):

   | Law | rms error | max error | Note |
   |---|---|---|---|
   | axisym2 blended fit | 4.0 % | 11 % | worst at d 16, h 0.5–1, reading low |
   | research n = 2 fit | 7.8 % | 15 % | |
   | cfd_3d bracket, no viscous term | 53 % overall, 18.7 % for h ≥ 0.5 | +579 % at h 0.25 | intended only for film solvers that resolve the film downstream |

   Under 3-D contact the effective coefficient is K3_seat × C_c ≈ 0.67, which matches the
   axisymmetric curtain Cd. So the sheet solvers' C_c values (0.58–0.87, applied with the
   local rim pressure) carry no 1/K3 bias.

## 3. Bugs and reporting errors found

- **cfd_axi:** the report says "2.73 kg = 26.8 N", but the B3 JSON has W_N 25.908, which
  is the 2641 g default in `membrane_axi.py`. Its B3 is the nominal-mass case. Also, the
  "mismatch" numbers in `fsi_driver.calibrate()` are the size of the applied correction
  (clipped to ±0.5 p_b), not a residual inconsistency.
- **sheet3d_a:** the vertical force closes to only 0.942–0.969 W in pillow mode, so about
  1.2 N is missing in B1 at 12.2 V. The likely cause is that the hole-footprint areas are
  left out of the floor sum. Donut mode closes to 0.987 W. B5 at 12.2 V is unconverged
  (root residual 54 Pa), and the report says so honestly. No verdict changes.
- **sheet3d_b:**
  - Contact force and pitch are mesh-dependent by about 20 % (my h = 7 rerun gives 18.0 N
    against 21.6 N at 12.2 V, and 14.4 N against 17.4 N at 11 V).
  - The h = 3.5 mesh did not converge.
  - B3 and B5 end in a 2-cycle and are unconverged.
  - The log shows inner "stalled" and "maxit" steps even where the outer solve converged.
  - Its reported `roll_deg_right_up` is −θy, a different convention from sheet3d_a's roll
    (q1, front up), so the tilt columns of the two cannot be compared directly.
- **axisym2:** the `validate` and `bench` CLI commands overwrite the stored results files.
  I used `one` instead. The tilt claim is covered in §2, item 4.
- **dynamics:** B4 at 11 V failed. The trim table treats B1 at 12.2 V as floating. The
  model is linearised from axisym2, so it is not independent evidence.
- **build:** the B3 tie points at (±35, ±35) are not buildable: the front pair is 1.0 mm
  from the ear columns at (±36, 29.1). Use E1 (±13.75, ±47.63), r 49.6.
- Fan curve, pressure type and load signs: correct in every model.

## 4. My reruns

| Model | Case | Result | Stored |
|---|---|---|---|
| sheet3d_a | B1 11 V | Q 3.545, F_c 18.06 N | identical |
| sheet3d_a | B3 11 V | Q 12.862, F_c 2.46 N | identical |
| sheet3d_b, h 7 | B1 11 V | p_b 794, Q 2.54, F_c 14.4 N | h 5: 797, 2.39, 17.4 N |
| axisym2 `one` | B1 11 V | sealed, r_c 97.9 | identical |
| axisym2 `one` | B1 12.2 V | Q 1.46, F_c 25.87 | 1.50, 25.87 |
| axisym2 `one` | B2 12.2 V | Q 2.49, F_c 26.31 | 2.55, 26.37 |
| axisym2 `one` | B3 9.9 V, 2730 g | floats, h_min 0.414, Q 9.42 | — |
| first_principles (straight-line fan) | sealed states | r_c 89.8 / 99.6 / 110.6 mm, F_c 26.8 N; no contact-free branch at 9.9 V for any hole law | matches |

## 5. Consensus

1. **Does B1 float at 12.2, 11.0 and 9.9 V? No, it drags at all three.** High confidence.
   Every converged model has a contact force of 14–27 N (0.55–1.0 W). At 11 and 9.9 V it
   is sealed or nearly sealed. The model spread changes only how hard it drags.
2. **Does B2 help? No.** High confidence. Contact falls 10–35 % in 3-D, stays at W in
   axisym2, and the flow is lower.
3. **Does B3 float? Only if the sheet corners are dealt with.** Medium confidence.
   - With constant slack (corners trimmed, pleated or tied up) it floats in both
     axisymmetric models. The land gap is 0.48–0.55 mm at 11 V (±15 % between models),
     0.41–0.42 mm at 9.9 V (also at 2730 g), and 0.54 mm at 12.2 V.
   - As cut (480 × 470 rectangle) both 3-D models show the four corners touching with
     about 2 N (1.5–2.7 N). Do not race it untrimmed.
   - The margin is thin: 0.4–0.5 mm, the same size as floor flatness, sheet wrinkles
     (0.6–0.9 mm) and tape seams.
   - **Load:** B5 (1.7 kg) gains margin (0.58–0.71 mm), but at 12.2 V it may be bistable
     or flutter. B4 drags like B1. Against +90 g (2730 g) the gap drops by only about
     0.01 mm, so B3 is robust to that load. The touchdown COM offset is about 18 mm
     (dynamics, unverified independently).
4. **Most credible hole law near the floor.**
   - For uniform gaps, axisym2's blended law: C_o 0.804, C_c 1.156, n 0.855, plus
     K_v·6μQ ln(R_out/a)/(πh³) (rms 4 %, max 11 % against CFD).
   - At a contact line, Q ≈ 0.545 · ∮h dl · √(2Δp/ρ) (±3 %), with all the flow going
     outward.
   - Below h ≈ 0.5 mm the flow is viscous-dominated: apply the land viscous term, not a
     constant Cd.
   - Expect floor suction of −0.6 to −0.8 Δp at h 1–2 mm (about −0.1 N per hole).

## 6. Open issues

1. Corner dog-ears. No model has run a trimmed-corner sheet in 3-D. This is the one run
   that would settle B3.
2. The contact force is mesh-dependent (about 20 %). sheet3d_b's B3 and B5 are unconverged.
   sheet3d_a's B5 at 12.2 V is unconverged and bistable.
3. The fan current law, I = 3.30 (V/12)²(0.55 + 0.45x), is assumed, not measured. Battery
   load against the 2 A pack rating is unverified.
4. The 0.5 mm gap is comparable to floor flatness, wrinkles and tape seams. No model
   includes them.
5. COM trim: the exhaust side force (0.08–0.09 N) is about 3× the thrust margin. Damping of
   pitch and roll is near neutral (dynamics, linearised from axisym2).
6. The 5000 rpm variant (B3 floats with h_min 0.62; B1 still drags) relies on an
   unverified fan speed.
7. The tie points must move to E1 (r 49.6) before B3 can be built.

Assumptions: the thrust margin (0.025 N) and the wrinkle height (0.6–0.9 mm) are taken from
the agents' files without independent check. The air properties are ρ 1.20 kg/m³ and
μ 1.81e-5 Pa·s. Uncertainties quoted are model-to-model spreads, not formal error bars.
