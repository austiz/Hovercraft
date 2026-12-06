#!/usr/bin/env python3
"""
report_axi.py -- collect the coupled axisymmetric runs (fsi_driver.py output) into one table.

    (WSL) bash tools/cfd/of_env.sh python skirt_cfd/cfd_axi/report_axi.py [--root ~/hovercfd/cfd_axi]
Reads skirt_cfd/cfd_axi/results/<case>_V<V>_<model>.json and, for the last outer
iteration's OpenFOAM case, the inlet flow history (for the Q scatter of the
not-quite-steady SIMPLE solution).  Writes results/summary.json and prints a table.  ~2 s.
"""
import argparse
import glob
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def q_scatter(cdir, avg):
    """Mean and block-standard-error of Q (L/s) over the averaging window, from flowIn."""
    f = os.path.join(cdir, "postProcessing", "flowIn", "0", "surfaceFieldValue.dat")
    if not os.path.exists(f):
        return None
    d = np.array([[float(v) for v in l.split()[:2]] for l in open(f) if l[0] != "#"])
    it, q = d[:, 0], -d[:, 1] * 72e3          # 5 deg wedge -> 360 deg, m3/s -> L/s
    k = it > it.max() - avg
    qq = q[k]
    nb = 4
    blocks = np.array([b.mean() for b in np.array_split(qq, nb)])
    return dict(mean=float(qq.mean()), sd=float(qq.std()), block_se=float(blocks.std(ddof=1) / math.sqrt(nb)),
                block_range=float(blocks.max() - blocks.min()))


def film(cs, prof_r_h=None):
    rf, pf = np.array(cs["r_floor"]), np.array(cs["p_floor"])
    neg = pf < -1.0
    out = dict(floor_p_min=float(pf.min()), r_at_min_mm=float(rf[np.argmin(pf)] * 1e3))
    if neg.any():
        idx = np.nonzero(neg)[0]
        out["subambient_r_mm"] = [float(rf[idx[0]] * 1e3), float(rf[idx[-1]] * 1e3)]
        # suction force on the floor (= pull on the sheet) over the ring
        rr, pp = rf[neg], pf[neg]
        out["subambient_force_N"] = float(np.sum(2 * np.pi * rr * pp * np.gradient(rf)[neg]))
    else:
        out["subambient_r_mm"] = None
        out["subambient_force_N"] = 0.0
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default="~/hovercfd/cfd_axi")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args()
    rows = []
    for jp in sorted(glob.glob(os.path.join(a.out, "[!_]*_V*_*.json"))):
        if jp.endswith("summary.json"):
            continue
        d = json.load(open(jp))
        hist = d["history"]
        last = hist[-1] if hist else {}
        fin = d["final"]
        tag = os.path.basename(jp)[:-5]
        cdir = os.path.join(os.path.expanduser(a.root), f"{tag}_it{last.get('it', 0)}")
        qs = q_scatter(cdir, d["settings"]["avg"]) if os.path.isdir(cdir) else None
        r = np.array(d["final_profile"]["r"])
        h = np.array(d["final_profile"]["h"])
        s = np.array(d["final_profile"]["s"])
        row = dict(tag=tag, coupled_converged=d["coupled_converged"], outer_its=d["outer_iterations"],
                   run_time_min=d["run_time_s"] / 60,
                   ramp=[hh.get("ramp_lambda") for hh in hist], dshape_mm=[hh.get("dshape_mm") for hh in hist],
                   Q_cfd=[hh.get("Q_cfd") for hh in hist], Q_red=[hh.get("Q_red") for hh in hist],
                   p_b_cfd=[hh.get("p_b_cfd") for hh in hist], p_in_cfd=[hh.get("p_in_cfd") for hh in hist],
                   gap_rms=[hh.get("mismatch", {}).get("gap_rms") for hh in hist],
                   gap_max=[hh.get("mismatch", {}).get("gap_max") for hh in hist],
                   K_in=d["scalars"]["K_in"], c_loss=d["scalars"]["c_loss"], dp_port=d["scalars"]["dp_port"],
                   Q_scatter=qs)
        for k in ("Q_Ls", "p_b", "p_in", "H_lip_mm", "z_pad_mm", "h_slot_in_mm", "h_slot_out_mm", "h_min_mm",
                  "r_hmin_mm", "F_contact_pad_N", "F_contact_film_N", "cord_N", "r_half_mm", "r_bulge_max_mm",
                  "near_floor_area_mm2", "footprint_h_lt_1mm_area_mm2", "plan_square_mm", "rule3a_margin_mm",
                  "fan_current_A_freeair_bound", "floats"):
            row[k] = fin.get(k)
        # land: gap 5, 10, 20 mm (in material arc length) past the slot centre
        s_slot = 0.100 if d["case"].startswith("B1") else 0.080
        row["gap_land_mm"] = {f"s+{int(ds * 1e3)}": float(np.interp(s_slot + ds, s, h) * 1e3)
                              for ds in (0.005, 0.010, 0.020)}
        row["red_only"] = {k: d["reduced_only"].get(k) for k in ("Q_Ls", "p_b", "H_lip_mm", "z_pad_mm", "h_slot_out_mm",
                                                                  "h_min_mm", "r_hmin_mm", "F_contact_pad_N", "floats")}
        if d.get("cfd_last"):
            row["film"] = film(d["cfd_last"])
        rows.append(row)
    with open(os.path.join(a.out, "summary.json"), "w") as f:
        json.dump(rows, f, indent=1, default=float)
    for rw in rows:
        print(json.dumps(rw, default=float))


if __name__ == "__main__":
    main()
