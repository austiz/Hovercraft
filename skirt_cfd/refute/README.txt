skirt_cfd/refute/  -  adversarial check of the Phase 2 claim
"an untied pillow bag skirt cannot float the 2.7 kg craft; it always drags with 14-27 N"
(2026-12-05; no existing repo file was edited; every script imports the Phase 2 code unchanged
or is written from scratch)

Verdict: PARTLY REFUTED
  Refuted : "always 14-27 N". 14-27 N is a property of the 2-6 large-hole ring. With a dense or
            continuous ring the same Phase 2 models give 0.1-0.6 N (axisymmetric) and about 3 N (3-D).
            The "0.025 N thrust margin" is also wrong: that is the thrust a TT-18 run NEEDS.
            The spare thrust is 0.12-0.31 N (pmax 250 Pa, unverified).
  Survives: "cannot truly float". No model here found an airborne equilibrium at 2730 g. The
            best cases touch lightly at the pad rim. In 3-D a dense ring seals (Q ~ 0.05 L/s).

Files
  dense_ring_3d.py     runs sheet3d_a/skirt3d_a.py unchanged with dense hole rings
                       -> results/dense_ring_*.json, results_run1.log
                       R24in (24 x d12 @ r85, 11 V, 2730 g): sealed, p_b 855 Pa,
                       Q 0.053 L/s, 1.53 A, contact 2.85 N
                       R24/R36/R48 @ r100: diverged ("no sheet within 30 mm").
                       Before diverging they sat sealed at 3-4 N.
  slot_sweep.py        runs cfd_axi/membrane_axi.py unchanged (reduced, no CFD correction)
                       for a continuous slot -> results/slot_sweep.json
  reduced_axi.py       independent axisymmetric membrane + Reynolds land, dead-end vs series law
                       -> results/reduced_axi_spot.txt (no airborne state at r_h 100)
  thrust_budget.py     drag allowance from tools/tfan_model.js numbers
                       -> results/thrust_budget.json
Unverified inputs: mu 0.2-0.4, pmax 150-400 Pa, discharge coefficients 0.62 / 0.70.
