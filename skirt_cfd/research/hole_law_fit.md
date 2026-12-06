# Skirt hole near the floor: CFD sweep and fitted law

Data: `hole_sweep.json`, 81 axisymmetric OpenFOAM cases from `tools/cfd/hole_cd.py`. The
model is kOmegaSST on a 5° wedge with 15,500 cells. The hole is in a 0.15 mm sheet at height
h above the floor, and the radial gap runs 24 mm beyond the hole edge to ambient. Swept:
d = 16 / 24 / 32 mm, h = 0.25 to 12 mm, Δp = 150 / 300 / 550 Pa. Q is the mean over the last
500 iterations, with drift under 0.2 %. Date 2026-12-05. Refit with
`python skirt_cfd/research/hole_law_fit.py`.

## Fitted law (all 81 cases: rms 7.7 %, max 15 %)

    Δp = ½ρQ² [ 1/(C_o·πd²/4)² + 1/(C_c·πdh)² ] + k_v · 6μQ·ln(r_out/r_in)/(πh³)

- C_o = 0.522
- C_c = 0.802
- k_v = 1.36
- r_in = d/2
- r_out = d/2 + 24 mm (the CFD's gap length)

The viscous term covers the 24 mm radial gap of the CFD domain. A film solver that models the
gap flow itself should use only the first bracket (the entrance) as the hole law, and take the
×1.36 as evidence that the developing-flow viscous loss is about 36 % above fully developed
Poiseuille flow. A fit to h ≤ 4 mm only gives C_o 0.44, C_c 0.87, k_v 1.39 (rms 6 %).

## What the sweep shows

**Curtain Cd = Q/(πdh·√(2Δp/ρ)) is not constant.**
- It peaks at 0.72–0.79 at h ≈ 1–1.5 mm (h/d 0.03–0.06).
- It falls to 0.13–0.30 at h = 0.25 mm. That regime is viscous, so it depends on Re and Δp.
- At large h it gives way to the hole Cd, which is about 0.55–0.59 at h/d = 0.5.

**Cd against h, for d = 24 and Δp = 300:**

| h (mm) | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 | 12 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cd | 0.008 | 0.047 | 0.128 | 0.182 | 0.223 | 0.291 | 0.344 | 0.419 | 0.548 | 0.596 |

**Strong sub-ambient floor pressure just outside the hole rim, at h ≈ 1–3 mm.**
- p_min ≈ −0.7 to −0.8 Δp. For example, d = 24 and Δp = 550 gives −441 Pa at h = 1.5 mm.
- This is the Bernoulli-gripper / radial-flow-paradox effect. The jet turns, separates at the
  rim, and recovers pressure downstream.
- It shrinks at h ≥ 6 mm (−0.14 Δp) and vanishes at h ≤ 0.5 mm, where the flow is viscous.

**Consequence for the skirt.** A hole whose rim hovers about 1–3 mm off the floor sucks the
sheet around it toward the floor. The local film force goes the "wrong way", so the hole tends
to close itself. That is the classic flapper-valve slam and a flutter/buzz source. It does not
happen when the gap is either ≫ d/4 (a free jet) or ≲ 0.5 mm (viscous film).

These are axisymmetric cases with a flat sheet. The 3-D hole-at-the-footprint-edge and blister
question is in `skirt_cfd/cfd_3d/`.
