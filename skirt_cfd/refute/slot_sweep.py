"""Targeted check (refute/): the Phase-2 axisymmetric FSI structure model, skirt_cfd/cfd_axi/membrane_axi.py,
imported UNCHANGED, run as a reduced model (no CFD correction) for an untied pillow with a CONTINUOUS slot
ring (the dense-ring limit) and a dead-end interior (p_in = p_b - K_in rho/2 (Q/A)^2).

Phase 2 ran it only for B1ring (A = 905 mm^2, r_h 100, W 2641 g) and got 0.72 N (11 V) / 1.54 N (12.2 V)
of pad-rim contact, which crosscheck.md then grouped with the 14-27 N results.  Here: W 2730 g, three
voltages, slot area and radius swept, and a lighter / smaller pad.

    python slot_sweep.py [quick]      -> results/slot_sweep.json
"""
import os, sys, json, math, time, itertools
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "cfd_axi"))
import membrane_axi as M

W_RACE = 2730.0


def one(V, A_mm2, r_h, pad, W=W_RACE, K_in=1.0):
    P = M.case_params("B1ring", V, W)
    P.update(A_slot=A_mm2 * 1e-6, r_h=r_h, K_in=K_in)
    if pad == "none":         # a 30 mm, 0.48 mm patch (structure needs a pad disc): ~0.4 g
        P.update(r_p=0.015, m_pad=0.4e-3)
    elif pad == "light":      # 140 mm but 1 g (e.g. thin tape-laminated film)
        P.update(m_pad=1.0e-3)
    t0 = time.time()
    try:
        sk, r = M.run_reduced(P)
        out, prof = M.summarize(sk, r.x)
        out.update(converged=bool(r.success), cost=float(r.cost))
    except Exception as e:
        out = dict(error=repr(e))
    out.update(V=V, A_slot_mm2=A_mm2, r_h_mm=r_h * 1e3, pad=pad, W_g=W, run_s=time.time() - t0)
    return out


if __name__ == "__main__":
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    if quick:
        grid = [(11.0, 905, 0.100, "pad140"), (11.0, 2700, 0.100, "pad140")]
    else:
        grid = list(itertools.product((12.2, 11.0, 9.9), (905, 2700, 5000), (0.085, 0.100, 0.115), ("pad140",)))
        grid += list(itertools.product((12.2, 11.0, 9.9), (2700,), (0.100,), ("light", "none")))
    res = []
    for g in grid:
        o = one(*g)
        res.append(o)
        if "error" in o:
            print(g, "ERROR", o["error"], flush=True); continue
        print(f"V {o['V']:4.1f} A {o['A_slot_mm2']:5.0f} r_h {o['r_h_mm']:4.0f} {o['pad']:6s} conv={o['converged']}  "
              f"p_b {o['p_b']:5.0f} p_in {o['p_in']:5.0f} Q {o['Q_Ls']:5.2f}  h_slot {o['h_slot_out_mm']:.3f}  h_min {o['h_min_mm']:.3f}@{o['r_hmin_mm']:.0f}  "
              f"Fc pad {o['F_contact_pad_N']:.2f} film {o['F_contact_film_N']:.2f}  T {o['T_footprint']:.0f}  plan {o['plan_size_mm']:.0f}  {o['run_s']:.0f}s", flush=True)
    json.dump(res, open(os.path.join(HERE, "results", "slot_sweep_quick.json" if quick else "slot_sweep.json"), "w"), indent=1)
