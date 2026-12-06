"""compile.py -- summary table, maps and side views from results/donut_a.json (+ _fields.npz), and the tie geometry.

python compile.py  ->  results/summary.json, results/summary.txt, results/map_<name>.png, results/side_<group>.png

Contact drag = mu F_c with mu 0.2-0.4 (UNVERIFIED, axisym2.md / dynamics.md assumption).  Current from the solver's
fan_current law (UNVERIFIED shape vs flow).  Thrust margin 0.025-0.08 N (from the task).
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RES = os.path.join(HERE, "results")

EARS = [(36.0, -22.9), (-36.0, -22.9), (36.0, 29.1), (-36.0, 29.1)]   # M4 ear column centres, D10 (BLW_COL_D)
PORT = (-2.5, 58.5, -14.5, 14.5)


def tie_geometry(pts):
    out = []
    for (x, y, L) in pts:
        d_ear = min(math.hypot(x - ex, y - ey) for ex, ey in EARS)
        dx = max(PORT[0] - x, 0, x - PORT[1]); dy = max(PORT[2] - y, 0, y - PORT[3])
        out.append(dict(x=x, y=y, L_mm=L, r_mm=round(math.hypot(x, y), 1), angle_deg=round(math.degrees(math.atan2(y, x)), 1),
                        ear_centre_mm=round(d_ear, 1), ear_surface_mm=round(d_ear - 5.0, 1), port_mm=round(math.hypot(dx, dy), 1)))
    return out


def load():
    d = json.load(open(os.path.join(RES, "donut_a.json")))
    z = np.load(os.path.join(RES, "donut_a_fields.npz"))
    return d["results"], z


def fields(z, name):
    pre = name + "__"
    return {k[len(pre):]: z[k] for k in z.files if k.startswith(pre)}


def row(r):
    if "error" in r:
        return dict(name=r["name"], error=r["error"])
    s = r.get("sectors", {})
    corners = {k: (round(v["min_gap_mm"], 3) if v["min_gap_mm"] is not None else None, round(v["contact_N"], 2))
               for k, v in s.items() if k.startswith("corner")}
    Fc = r["F_contact_N"]
    return dict(name=r["name"], V=r["V"], W_g=r["W_g"], F_c_N=round(Fc, 3), drag_N=[round(0.2 * Fc, 2), round(0.4 * Fc, 2)],
                Q_Ls=round(r["Q_Ls"], 2), p_b_Pa=round(r["p_b_Pa"], 1), I_A=round(r["fan_I_A"], 2),
                worst_corner_gap_mm=r.get("worst_corner_gap_mm"), worst_side_gap_mm=r.get("worst_side_gap_mm"),
                land_min_gap_mm=r.get("land_min_gap_mm"), corners_gap_contact=corners,
                pad=r.get("pad"), n_plenums=r.get("n_plenums"), p_plenum_Pa=r.get("p_plenum_Pa"),
                lip_mm=round(r["lip_height_mm"]["centre"], 1), roll_deg=round(r["roll_deg"], 3), pitch_deg=round(r["pitch_deg"], 3),
                plan_mm=[round(r["plan_mm"]["size_x"], 1), round(r["plan_mm"]["size_y"], 1)], rule3a_ok=r["rule3a_ok"],
                tie_T_N=[round(t, 2) for t in r.get("tie_tension_N", [])], converged=r["converged"],
                root_r_Pa=round(r["root"]["r_Pa"], 1) if r.get("root") else None, run_s=round(r["run_s"]))


def main():
    import skirt3d_a_trim as A
    res, z = load()
    rows = [row(r) for r in res]
    rows.sort(key=lambda q: q["name"])
    lines = []
    for q in rows:
        if "error" in q:
            lines.append(f"{q['name']:26s} ERROR {q['error']}")
            continue
        lines.append(f"{q['name']:26s} Fc {q['F_c_N']:6.2f} N drag {q['drag_N'][0]:.2f}-{q['drag_N'][1]:.2f}  Q {q['Q_Ls']:5.2f}  p_b {q['p_b_Pa']:5.0f}  "
                     f"I {q['I_A']:.2f}  corner gap {q['worst_corner_gap_mm']}  side {q['worst_side_gap_mm']}  plen {q['n_plenums']}  "
                     f"plan {q['plan_mm'][0]:.0f}x{q['plan_mm'][1]:.0f}  lip {q['lip_mm']}  ties {q['tie_T_N']}  conv {q['converged']} r {q['root_r_Pa']}")
        try:
            r = next(x for x in res if x["name"] == q["name"])
            r = dict(r); r["_fields"] = fields(z, q["name"])
            mp = os.path.join(RES, f"map_{q['name']}.png")
            if not os.path.exists(mp):
                A.plot_maps(r, mp)
        except Exception as e:
            lines.append(f"   (map failed: {e})")
    import run_donut_a as D
    geo = dict(S4=tie_geometry(D.S4), E1=tie_geometry(D.ties()), D67=tie_geometry(D.D67), K73=tie_geometry(D.K73),
               T35=tie_geometry(D.T35))
    json.dump(dict(rows=rows, tie_geometry=geo, notes=dict(
        drag="mu 0.2-0.4 UNVERIFIED", current="fan_current law shape UNVERIFIED", thrust_margin_N="0.025-0.08 (task)")),
        open(os.path.join(RES, "summary.json"), "w"), indent=1, default=float)
    open(os.path.join(RES, "summary.txt"), "w").write("\n".join(lines) + "\n\nties\n" + json.dumps(geo, indent=1))
    print("\n".join(lines))
    for k, v in geo.items():
        print(k, [(g["x"], g["y"], g["r_mm"], g["ear_surface_mm"], g["port_mm"]) for g in v])
    # side views for groups that exist
    groups = dict(S4_99_2730=["trimS4_9.9_2730", "rectS4_9.9_2730", "chamferS4_9.9_2730", "rect4S4_9.9_2730"])
    for g, names in groups.items():
        rr = []
        for n in names:
            r = next((x for x in res if x["name"] == n and "error" not in x), None)
            if r is not None:
                r = dict(r); r["_fields"] = fields(z, n); rr.append(r)
        if rr:
            try:
                A.plot_side(rr, os.path.join(RES, f"side_{g}.png"))
            except Exception as e:
                print("side failed", e)


if __name__ == "__main__":
    main()
