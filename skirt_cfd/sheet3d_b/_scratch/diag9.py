"""B3 diagnosis: stage the coarse donut (membrane, tie continuation, film at fixed globals) and draw it."""
import sys, os, math, json
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import skirt3d_b as S

H0 = float(sys.argv[1]) if len(sys.argv) > 1 else 86.0
cfg = S.merge(S.default_config(), dict(S.BENCH["B3"], name="B3", mesh=dict(h=8.0), H0=H0, verbose=0))
M = S.Model(cfg)
s = cfg["V"] / 12
U, g = M.initial_state(H0 * 1e-3, 0.9 * 1020 * s * s)
U, g, inf = M.newton(U, g, film=False, free_g=[], label="membrane")
print("membrane", inf["status"], inf["iters"])
d0 = np.linalg.norm(U[M.tie_node, :3] - M.to_world(M.tie_D, g), axis=1)
sc0 = max(1.0, float((d0 / M.tie_L).max()) * 1.02)
nst = max(2, int(math.ceil(math.log(sc0) / math.log(1.35))))
for sc in np.geomspace(sc0, 1.0, nst + 1)[1:]:
    M._tie_scale = sc
    U, g, inf = M.newton(U, g, film=False, free_g=[], tie_scale=sc, label=f"tie {sc:.2f}")
    print("tie", round(sc, 2), inf["status"], inf["iters"])
M._tie_scale = 1.0
np.save(os.path.join(HERE, "_scratch", "B3m_U.npy"), U); np.save(os.path.join(HERE, "_scratch", "B3m_g.npy"), g)
U, g, inf = M.newton(U, g, film=True, free_g=[], label="film", maxit=80)
print("film", inf["status"], inf["iters"])
np.save(os.path.join(HERE, "_scratch", "B3f_U.npy"), U); np.save(os.path.join(HERE, "_scratch", "B3f_g.npy"), g)
r = S.postprocess(M, U, g, True)
r["_model"], r["_state"] = M, (U, g)
print(json.dumps({k: r[k] for k in ("p_b_Pa", "Q_Ls", "Q_per_hole_Ls", "contact_force_N", "contact_area_cm2", "gap_at_holes",
                                    "tie_tension_N", "centre", "deck_residual", "p_f_max_Pa")}, default=float, indent=None))
S.plot_maps(r, os.path.join(HERE, "_scratch", f"B3diag_H{H0:g}.png"))
S.plot_side([r], os.path.join(HERE, "_scratch", f"B3diag_side_H{H0:g}.png"))
