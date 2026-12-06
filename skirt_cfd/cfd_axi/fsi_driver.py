#!/usr/bin/env python3
"""
fsi_driver.py -- two-way quasi-static coupling of the axisymmetric cushion CFD
(axi_case.py, OpenFOAM simpleFoam on a 5 deg wedge) and the membrane
(membrane_axi.py), by defect correction:

  0. reduced model (membrane + 1-D flow + fan curve) -> shape x0
  repeat:
  1. mesh the shape, run the CFD with inlet total pressure
        p0 = fan(Q) + rho/2 (Q/A_in)^2       (Q from the reduced model)
     so at convergence the inlet static pressure sits on the fan curve
  2. calibrate the reduced model on the CFD at this shape:
        K_in   = (p_b - p_in) / (rho/2 (Q/A_slot)^2)       (slot/inner loss)
        c_loss = p_in / (outward losses at c = 1)          (exit path)
        dp_port = p_b(bag, CFD) - p(inlet, CFD)             (bag vs fan outlet)
        dp_above(s), dp_deck(r)  = CFD wall pressure - p_b(CFD)
        dp_below(s)              = CFD gap pressure  - reduced gap pressure (same Q, p_b, shape)
     all under-relaxed by omega (first pass: omega = 1)
  3. re-solve the membrane (fan curve, corrected pressures) -> new shape
  stop when max |shape change| < tol (0.02 mm) over all nodes, z_pad and H.

    (WSL) bash tools/cfd/of_env.sh python skirt_cfd/cfd_axi/fsi_driver.py --case B1ring --V 11 --model kOmegaSST
          ... --help for all options.  Run time: ~3-10 min per outer iteration (1 core).
Writes skirt_cfd/cfd_axi/results/<case>_V<V>_<model>.json (history, final state,
CFD wall/floor pressures) and a .png of shape and pressures.
"""
import argparse
import json
import math
import os
import shutil
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from membrane_axi import RHO, Skirt, case_params, fan_pb, run_reduced, summarize  # noqa: E402
import axi_case as ac  # noqa: E402


def area_mean(xs, ps, lo, hi):
    xs, ps = np.asarray(xs, float), np.asarray(ps, float)
    k = (xs >= lo) & (xs <= hi)
    if not k.any():
        return float("nan")
    return float(np.sum(ps[k] * xs[k]) / np.sum(xs[k]))


def face_arrays(res, patch, kinds):
    d = res[patch]
    k = [i for i, kk in enumerate(d["kind"]) if kk in kinds]
    x = np.array([d["x"][i] for i in k])
    p = np.array([d["p"][i] for i in k])
    o = np.argsort(x)
    return x[o], p[o]


def binned(x, p, grid):
    """Face values (x, p) onto grid points by linear interpolation of bin means."""
    if len(x) == 0:
        return np.zeros(len(grid))
    return np.interp(grid, x, p)


def cfd_state(sk, x, res):
    P = sk.P
    out = {}
    rc, pc = face_arrays(res, "deck", ("ceil",))
    ri, pi_ = face_arrays(res, "inlet", ("inlet",))
    out["p_b"] = area_mean(rc, pc, P["r_in"], P["R_a"])
    out["p_inlet"] = area_mean(ri, pi_, 0, P["r_in"])
    sb, pb = face_arrays(res, "memBot", ("pad", "rim", "mem"))
    # inner region (dead end under a pillow, open cavity in a donut): area mean inside the slot
    out["p_in"] = area_mean(sb, pb, 0.0, sk.s1 - 1e-4)
    st, pt = face_arrays(res, "memTop", ("pad", "mem"))
    rf, pf = face_arrays(res, "floor", ("floor",))
    out.update(s_bot=sb, p_bot=pb, s_top=st, p_top=pt, r_ceil=rc, p_ceil=pc, r_floor=rf, p_floor=pf)
    out["Q"] = res["Q"]
    return out


def smooth(x, y, w=2e-3, d=0.1e-3):
    """Running mean of width w (m) of y(x) on a non-uniform grid x."""
    xu = np.arange(x[0], x[-1] + d, d)
    yu = np.interp(xu, x, y)
    n = max(1, int(round(w / d)))
    k = np.ones(n) / n
    ys = np.convolve(np.pad(yu, (n // 2, n - 1 - n // 2), mode="edge"), k, mode="valid")
    return np.interp(x, xu, ys)


CORR_KEYS = ("dp_a", "dp_b", "dp_d")
SCAL_KEYS = ("K_in", "c_loss", "dp_port")


def solve_ramped(sk, x0, P_old, corr_old, steps=(0.25, 0.5, 0.75, 1.0), min_dl=1 / 32, verbose=0, max_it=40):
    """Continuation from the previous calibration (P_old scalars, corr_old fields) to the
    current one in sk: solve the membrane at lambda = 0.25, 0.5, ... from the last solution,
    halving the increment on failure.  Returns (result, lambda reached)."""
    P_new = {k: sk.P.get(k, 0.0) for k in SCAL_KEYS}
    c_new = dict(sk.corr)
    grids = dict(dp_a=c_new["s_a"], dp_b=c_new["s_b"], dp_d=c_new["r_d"])
    c0 = {k: (np.zeros_like(c_new[k]) if corr_old.get(k) is None else corr_old[k]) for k in CORR_KEYS}

    def setl(lam):
        for k in SCAL_KEYS:
            sk.P[k] = P_old[k] + lam * (P_new[k] - P_old[k])
        sk.corr = dict(s_a=grids["dp_a"], dp_a=c0["dp_a"] + lam * (c_new["dp_a"] - c0["dp_a"]),
                       s_b=grids["dp_b"], dp_b=c0["dp_b"] + lam * (c_new["dp_b"] - c0["dp_b"]),
                       r_d=grids["dp_d"], dp_d=c0["dp_d"] + lam * (c_new["dp_d"] - c0["dp_d"]),
                       dyn_b=True)

    x = np.array(x0, float)
    lam, dl = 0.0, steps[0]
    best = None
    while lam < 1.0 - 1e-12:
        lt = min(1.0, lam + dl)
        setl(lt)
        rs = sk.solve(x, max_it=max_it)
        if verbose:
            print(f"   ramp lambda {lt:.3f}: ok {rs.success} nit {rs.nit} cost {rs.cost:.2e}", flush=True)
        if rs.success:
            lam, x, best = lt, rs.x, rs
            dl = min(2 * dl, 0.25)
        else:
            dl *= 0.5
            if dl < min_dl:
                break
    if best is None or lam < 1.0 - 1e-12:
        # leave the model at the last lambda reached (so the reported state is consistent)
        setl(lam)
        if best is None:
            best = sk.solve(x)
    return best, lam


def calibrate(sk, x, cs, omega):
    """Update sk.P scalars and sk.corr from the CFD state cs at shape x."""
    P = sk.P
    r, z, zp, H = sk.unpack(x)
    Q, p_b, p_in = cs["Q"], cs["p_b"], cs["p_in"]
    new = {}
    # K_in < 0 is allowed: in the CFD the slot jet stagnates on the floor and the dead end
    # under a pillow sits ABOVE the bag's static pressure (recovered jet dynamic pressure)
    new["K_in"] = float(np.clip((p_b - p_in) / (0.5 * RHO * (Q / P["A_slot"]) ** 2), -30.0, 50.0))
    # outward losses at c_loss = 1 (seg_terms scales by P['c_loss'])
    c_old = P["c_loss"]
    P["c_loss"] = 1.0
    _, ic, Aseg, Bseg, A_ent = sk.seg_terms(r, z, zp)
    P["c_loss"] = c_old
    loss1 = (A_ent + Aseg.sum()) * Q * Q + Bseg.sum() * Q
    new["c_loss"] = float(np.clip(p_in / loss1, 0.05, 20.0)) if loss1 > 0 else 1.0
    new["dp_port"] = p_b - cs["p_inlet"]
    for k_, v in new.items():
        P[k_] = (1 - omega) * P.get(k_, 0.0 if k_ == "dp_port" else 1.0) + omega * v
    # additive fields on fixed grids
    sg = sk.s
    rg = np.linspace(0, P["R_a"], 240)
    dpa = binned(cs["s_top"], cs["p_top"] - p_b, sg)
    dpd = binned(cs["r_ceil"], cs["p_ceil"] - p_b, rg)
    # reduced gap pressure at this shape with the calibrated scalars, the CFD Q and p_b, no field corrections
    keep = dict(sk.corr)
    sk.corr = dict(s_a=None, dp_a=None, s_b=None, dp_b=None, r_d=None, dp_d=None)
    fl = sk.flow(r, z, zp, Q_fixed=Q, pb_fixed=p_b)
    sk.corr = keep
    smid_bot = cs["s_bot"]
    p_red = np.interp(smid_bot, sg, fl["p_below"])
    dpb = binned(smid_bot, cs["p_bot"] - p_red, sg)
    # inner region: its level is carried by K_in (it moves with the slot gap); keep only the
    # zero-mean pattern of the CFD there, so a fixed-in-s offset cannot float the pad away
    inner = sg < sk.s1
    dpb[inner] = binned(smid_bot, cs["p_bot"] - p_in, sg)[inner]
    # outside: cap so one CFD pass cannot impose more than half the bag pressure
    dpb = np.clip(dpb, -0.5 * p_b, 0.5 * p_b)
    # 2 mm running mean: removes the one-face spikes at the slot's sharp edges
    dpa, dpb, dpd = smooth(sg, dpa), smooth(sg, dpb), smooth(rg, dpd)
    # outside the slot: store per unit U_e^2 at the slot exit (scaled back in Skirt.flow), so the
    # jet's suction ring weakens as the exit gap closes or Q falls instead of staying fixed in Pa
    dpb[sk.i2 + 1:] /= fl["U2e"] * Q * Q
    c = sk.corr

    def relax(old, newv):
        return newv if old is None else (1 - omega) * old + omega * newv
    sk.corr = dict(s_a=sg, dp_a=relax(c["dp_a"], dpa), s_b=sg, dp_b=relax(c["dp_b"], dpb),
                   r_d=rg, dp_d=relax(c["dp_d"], dpd), dyn_b=True)
    mism = dict(gap_rms=float(np.sqrt(np.mean((cs["p_bot"] - p_red) ** 2))),
                gap_max=float(np.max(np.abs(cs["p_bot"] - p_red))),
                top_rms=float(np.sqrt(np.mean((cs["p_top"] - p_b) ** 2))),
                Q_red_at_pb=float(fl["Q"]))
    return new, mism


def benchmarks(sk, x, cs=None):
    P = sk.P
    out, prof = summarize(sk, x)
    r = np.array(prof["r"])
    h = np.array(prof["h"])
    # contact / footprint: sheet within 0.1 mm of the floor (the film is 0.03 mm in the CFD)
    near = (h[1:] < 0.1e-3) & (h[:-1] < 0.1e-3)
    out["near_floor_area_mm2"] = float(np.sum(np.pi * np.abs(r[1:] ** 2 - r[:-1] ** 2)[near]) * 1e6)
    land = (h[1:] < 1.0e-3) & (h[:-1] < 1.0e-3)
    out["footprint_h_lt_1mm_area_mm2"] = float(np.sum(np.pi * np.abs(r[1:] ** 2 - r[:-1] ** 2)[land]) * 1e6)
    # plan size: deck is a bowed rounded square of the same area; the bulge adds (r_max - R_a) per side
    side = math.sqrt(103459e-6)
    out["plan_square_mm"] = (side + 2 * max(0.0, r.max() - P["R_a"])) * 1e3
    out["rule3a_margin_mm"] = 400.0 - max(out["plan_square_mm"], 0)
    out["fan_current_A_freeair_bound"] = 3.30 * (P["V"] / 12) ** 2
    if cs is not None:
        out["cfd_floor_p_min"] = float(np.min(cs["p_floor"]))
        out["cfd_floor_r_at_min_mm"] = float(cs["r_floor"][int(np.argmin(cs["p_floor"]))] * 1e3)
        out["cfd_gap_p_min"] = float(np.min(cs["p_bot"]))
    return out, prof


def plot(path, sk, hist, final_prof, cs, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(3, 1, figsize=(9, 11))
    for k, hh in enumerate(hist):
        if "shape_r" in hh:
            ax[0].plot(np.array(hh["shape_r"]) * 1e3, np.array(hh["shape_z"]) * 1e3, lw=0.8,
                       color=plt.cm.viridis(k / max(1, len(hist))), label=f"it {k}")
    ax[0].plot(np.array(final_prof["r"]) * 1e3, np.array(final_prof["z"]) * 1e3, "k", lw=1.6, label="final")
    ax[0].set_xlabel("r, mm"); ax[0].set_ylabel("z, mm"); ax[0].set_title(title + ": membrane shape")
    ax[0].set_aspect("equal"); ax[0].legend(fontsize=7)
    ax[1].semilogy(np.array(final_prof["r"]) * 1e3, np.maximum(np.array(final_prof["h"]), 1e-6) * 1e3, "k")
    ax[1].set_ylim(1e-2, 50); ax[1].set_xlabel("r, mm"); ax[1].set_ylabel("gap h, mm"); ax[1].grid(True, which="both", alpha=0.3)
    if cs is not None:
        ax[2].plot(cs["r_floor"] * 1e3, cs["p_floor"], "b", label="CFD floor")
        ax[2].plot(np.interp(cs["s_bot"], sk.s, final_prof["r"]) * 1e3, cs["p_bot"], "c", lw=0.8, label="CFD sheet underside")
        ax[2].plot(np.interp(cs["s_top"], sk.s, final_prof["r"]) * 1e3, cs["p_top"], "r", lw=0.8, label="CFD sheet top (bag)")
    ax[2].plot(np.array(final_prof["r"]) * 1e3, final_prof["p_below"], "k--", lw=1, label="reduced+corr, gap")
    ax[2].axhline(0, color="gray", lw=0.5)
    ax[2].set_xlabel("r, mm"); ax[2].set_ylabel("p, Pa (gauge)"); ax[2].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default="B1ring", help="B1ring | B3ring | B2ring")
    ap.add_argument("--V", type=float, default=11.0)
    ap.add_argument("--W", type=float, default=None, help="mass, g (default 2641)")
    ap.add_argument("--model", default="kOmegaSST", help="kOmegaSST | laminar")
    ap.add_argument("--root", default="~/hovercfd/cfd_axi")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--iters", type=int, default=2500)
    ap.add_argument("--avg", type=int, default=800)
    ap.add_argument("--maxit", type=int, default=8)
    ap.add_argument("--tol", type=float, default=0.02e-3, help="shape change to stop, m")
    ap.add_argument("--omega", type=float, default=0.5)
    ap.add_argument("--nproc", type=int, default=1)
    ap.add_argument("--keep", action="store_true", help="keep every outer iteration's case dir")
    ap.add_argument("--oneway", action="store_true", help="one CFD run on the reduced shape, no update")
    ap.add_argument("--reuse", action="store_true", help="reuse an existing solved it0 case dir (same tag)")
    ap.add_argument("--tag", default="", help="suffix for the output file names")
    a = ap.parse_args()
    t0 = time.time()
    P = case_params(a.case, a.V, a.W)
    sk, r0 = run_reduced(P)
    x = r0.x
    red_sum, red_prof = benchmarks(sk, x)
    tag = f"{a.case}_V{a.V:g}_{a.model}"
    os.makedirs(a.out, exist_ok=True)
    hist = []
    cs = None
    conv = False
    for it in range(a.maxit):
        r, z, zp, H = sk.unpack(x)
        fl = sk.flow(r, z, zp)
        Q = fl["Q"]
        p0 = (fl["p_b"] - P.get("dp_port", 0.0)) + 0.5 * RHO * (Q / (math.pi * P["r_in"] ** 2)) ** 2
        cdir = os.path.join(os.path.expanduser(a.root), f"{tag}_it{it}")
        res = ac.read_results(cdir, a.avg) if (a.reuse and it == 0 and os.path.isdir(cdir)) else None
        if res is not None:
            # --reuse: the first outer iteration's case is already solved (same shape, same p0)
            m, meta = ac.build_mesh(sk, x)
            minfo = dict(nCells=json.load(open(os.path.join(cdir, "facemap.json"))).get("nCells", -1))
            rr = dict(rc=0, mesh_ok=True)
        else:
            if os.path.isdir(cdir):
                shutil.rmtree(cdir)
            os.makedirs(cdir)
            m, meta = ac.build_mesh(sk, x)
            minfo = ac.write_polymesh(m, cdir)
            ac.write_case(cdir, p0, a.model, a.iters, a.avg, a.nproc)
            rr = ac.run_case(cdir, a.nproc)
            res = ac.read_results(cdir, a.avg)
        h = dict(it=it, p0=p0, Q_red=Q * 1e3, p_b_red=fl["p_b"], cells=minfo["nCells"], mesh_ok=rr["mesh_ok"],
                 rc=rr["rc"], shape_r=r.tolist(), shape_z=z.tolist(), z_pad=zp, H=H, t=time.time() - t0)
        if res is None or rr["rc"] != 0:
            h["error"] = "CFD failed"
            hist.append(h)
            break
        cs = cfd_state(sk, x, res)
        h.update(Q_cfd=cs["Q"] * 1e3, Q_out=res["Q_out"] * 1e3, Q_drift=res["Q_drift"], iters=res["iters"],
                 cfd_converged=res["converged"], p_b_cfd=cs["p_b"], p_inlet_cfd=cs["p_inlet"], p_in_cfd=cs["p_in"],
                 floor_p_min=float(np.min(cs["p_floor"])))
        omega = 1.0 if it == 0 else a.omega
        P_old = {k: P.get(k, 0.0) for k in SCAL_KEYS}
        corr_old = {k: sk.corr[k] for k in CORR_KEYS}
        new, mism = calibrate(sk, x, cs, omega)
        h.update(cal_new=new, K_in=P["K_in"], c_loss=P["c_loss"], dp_port=P["dp_port"], mismatch=mism)
        if a.oneway:
            hist.append(h)
            break
        rs, lam = solve_ramped(sk, x, P_old, corr_old, verbose=1)
        h.update(ramp_lambda=lam, K_in_used=P["K_in"], c_loss_used=P["c_loss"])
        x_new = rs.x
        rn, zn, zpn, Hn = sk.unpack(x_new)
        dx = float(max(np.abs(rn - r).max(), np.abs(zn - z).max(), abs(zpn - zp), abs(Hn - H)))
        # change of the gap in the flow path (the part the CFD is sensitive to)
        h.update(membrane_ok=bool(rs.success), dshape_mm=dx * 1e3)
        hist.append(h)
        print(json.dumps({k: v for k, v in h.items() if k not in ("shape_r", "shape_z")}), flush=True)
        x = x_new
        if not a.keep and it > 0:
            prev = os.path.join(os.path.expanduser(a.root), f"{tag}_it{it-1}")
            if os.path.isdir(prev):
                shutil.rmtree(prev, ignore_errors=True)
        if dx < a.tol and rs.success and lam >= 1.0 - 1e-12:
            conv = True
            break
    fin_sum, fin_prof = benchmarks(sk, x, cs)
    out = dict(case=a.case, V=a.V, model=a.model, coupled_converged=conv, outer_iterations=len(hist),
               run_time_s=time.time() - t0, reduced_only=red_sum, final=fin_sum,
               scalars=dict(K_in=P["K_in"], c_loss=P["c_loss"], dp_port=P.get("dp_port", 0.0)),
               history=hist, final_profile=fin_prof, reduced_profile=red_prof,
               cfd_last=None if cs is None else {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in cs.items()},
               settings=vars(a))
    jp = os.path.join(a.out, tag + a.tag + ".json")
    with open(jp, "w") as f:
        json.dump(out, f, default=float)
    try:
        plot(os.path.join(a.out, tag + a.tag + ".png"), sk, hist, fin_prof, cs, tag + a.tag)
    except Exception as e:  # plotting is optional
        print("plot failed:", e)
    print(json.dumps(dict(json=jp, converged=conv, its=len(hist), t=time.time() - t0,
                          **{k: fin_sum[k] for k in ("Q_Ls", "p_b", "H_lip_mm", "h_min_mm", "r_hmin_mm", "floats")})))


if __name__ == "__main__":
    main()
