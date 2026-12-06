"""Thrust budget check (refute/): is the '0.025-0.08 N thrust margin' used by Phase 2 right?

Sources: tools/tfan_model.js (fan line, open-window thrust 0.34 N at 12 V, pmax 250 Pa UNVERIFIED,
0.24 N at 150 Pa, 0.44 N at 400 Pa per ENGINEERING_CHECK.md section on thrust), rules: TT 6.0-18.0 s,
track 1.85 m (tfan_model S), incomplete run if the vehicle fails to move for 3 s or exceeds 2 x TT.
Contact with the track surface is permitted by rule 3c; levitation test = push down, it rises.

A constant drag D adds to the thrust the run needs: F_need = 2 S m / (RUNIN * TT)^2 ... the timed run
is RUNIN x the standing time (tfan_model), so standing time t_s = TT / RUNIN and F_need = 2 S m / t_s^2 + D.
The largest D the craft can carry and still make TT is F_max - 2 S m / t_s^2.
Coulomb contact drag D = mu F_c, mu 0.2-0.4 (UNVERIFIED, polymer film / PLA on a lacquered or vinyl floor).
"""
import math, json, os

S, M, DOWEL_BACK = 1.85, 2.73, 0.025
RUNIN = math.sqrt(1 + DOWEL_BACK / S) - math.sqrt(DOWEL_BACK / S)
FMAX = {"pmax150": 0.24, "pmax250": 0.34, "pmax400": 0.44}     # N, open window, 12 V (ENGINEERING_CHECK / tfan_model)
rows = []
for TT in (6.0, 9.0, 12.0, 15.0, 18.0):
    ts = TT / RUNIN
    need = 2 * S * M / ts ** 2
    r = dict(TT=TT, F_need_N=round(need, 4))
    for k, f in FMAX.items():
        dmax = f - need
        r[f"Dmax_{k}_N"] = round(dmax, 3)
        r[f"Fc_max_mu0.3_{k}_N"] = round(dmax / 0.3, 2) if dmax > 0 else None
    rows.append(r)
# drag predicted by Phase 2 for the pillow, and what it would do
pillow = {"B1_axisym2": 25.9, "B1_sheet3d_a_11V": 18.06, "B2_sheet3d_a_11V": 13.16, "B3_donut_3d_11V": 2.46}
drag = {k: {f"mu{mu}": round(mu * v, 2) for mu in (0.2, 0.3, 0.4)} for k, v in pillow.items()}
out = dict(runin=RUNIN, rows=rows, pillow_drag_N=drag,
           note="'thrust margin 0.025 N' is the thrust a TT-18 run NEEDS (0.02-0.03 N), not the spare thrust. "
                "The spare thrust (largest constant drag the fan can still beat) is 0.12 N at TT 6 to 0.31 N at TT 18 "
                "(pmax 250), 0.02-0.21 at pmax 150, 0.22-0.41 at pmax 400, i.e. F_c <= ~0.06-1.4 N at mu 0.3. Any contact drag also has to be "
                "repeatable to within ~10% of F_need for the run time to be calibratable.")
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "thrust_budget.json"), "w"), indent=1)
