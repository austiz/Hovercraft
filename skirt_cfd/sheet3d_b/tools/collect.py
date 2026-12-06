"""Collect every skirt3d_b result into results/all_results.json (+ a compact table on stdout)."""
import glob
import json
import math
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(HERE, "results")


ASSUMPTIONS = [
    "Sheet 480 x 470 mm LDPE 76 um, 13 mm wrap per side, attached (clamped) on the lip-bottom/ridge outline at z = -10.84 mm "
    "below the lip datum; E 180 MPa, nu 0.45, 70 g/m2 (LDPE E and nu: textbook ranges from memory, unverified).",
    "Membrane: CST, Green-Lagrange strain, St.Venant-Kirchhoff, no bending; tension field (no compression) "
    "C1-smoothed over a strain band tf_w = 2e-4; residual stiffness reg = 1e-4 of E in the slack direction.",
    "Pad: PLA disc 140 mm x 0.48 mm, E 3.5 GPa, nu 0.35 (PLA values from memory, unverified), 9.15 g, modelled as linear CST membrane bonded to the sheet "
    "(no bending stiffness of the pad: its bending would raise the pad clearance, so pad contact is a lower bound on clearance).",
    "Floor: rigid, frictionless, C1 penalty k = 1e8 Pa/m, delta 2e-5 m; penetration ~0.01-0.03 mm reported as min_gap < 0.",
    "Film: 2-D finite-volume Reynolds on the sheet mesh, conductance h^3/(12 mu), h = softplus(gap, 5 um) + floor/sheet "
    "roughness h_r = 5 um (assumed), capped at h_cap = 5 mm (assumed) where the gap opens; Bernoulli inertia correction "
    "alpha 1.2, entry loss eta_r 0.1 (assumed); p = 0 on the outer sheet edge; rho 1.204 kg/m3, mu 1.825e-5 Pa s.",
    "Holes: sources Q = C_d A sqrt(2 (p_b - p_f)/rho) with the CFD-fitted law on the local rim gap (h/d) and local p_f; "
    "fit from 70 axisymmetric kOmegaSST cases (rms 3.5 %, max 8.9 %); one laminar duplicate differs by +3.8 %.",
    "Fan: Delta BFB1212GH curve pmax (1 - 0.757 x - 0.251 x^3.74), pmax and Qmax scaled by V^2 / V (affinity, from 12 V rating; "
    "curve shape and scaling from the earlier first-principles model, unverified against a bench test); port loss 8 Pa at 13 L/s, quadratic.",
    "Fan current 3.30 (V/12)^2 (0.55 + 0.45 x) A: an unverified estimate, not a measurement.",
    "Deck rigid, free in heave/pitch/roll; weight at the COM (x, y from the case, z = 20.1 mm in the deck frame, assumed; it only enters the pitch/roll moments); "
    "horizontal forces not balanced (frictionless floor, the craft would drift/yaw freely).",
    "Tie cords (B3/B5): tension-only linear springs, 25 mm rest length from (x, y, -10.84 mm) on the deck to the sheet, "
    "k = 5000 N/m (assumed), spread over a stiffened sheet patch.",
    "'Floats' = floor contact force < 1 % of W and every free node's gap > 0.02 mm; otherwise float_margin reports the "
    "contact force still carried by the floor (the lift deficit). Contact area counts nodes with contact pressure > 1 Pa; "
    "footprint = gap < 0.5 mm.",
]
LIMITATIONS = [
    "Quasi-static: no skirt flutter, no dynamic lift-off; a craft that 'does not float' here may still hop or chatter.",
    "No bending stiffness anywhere (LDPE 76 um bending is negligible at these radii; the PLA pad's is not).",
    "Hole law below h/d = 0.02 (gap < 0.3-0.6 mm) is extrapolated: CFD shows up to 23-40 % less flow there than the fit, "
    "so hole flows at near-contact gaps are upper bounds.",
    "The sub-ambient ring around a jet's impingement (CFD p_floor_min) is not modelled; the film sees only the mean source.",
    "Reynolds film uses reference-configuration cotangent weights (valid while in-plane strains stay small, < 1 %).",
    "The smoothed tension field gives the wrinkled wall a small residual stiffness; wrinkle geometry itself is not resolved.",
    "Mesh: results quoted at h = 5 mm with the h = 7 / 3.5 mm spread as the discretisation uncertainty.",
    "B3 / B5 (tied donut) do not converge: the outer Newton 2-cycles because the field solve at fixed globals stalls "
    "(near-sealed ring, p_f -> p_b, slack inner wall, the corners touching and lifting on a sub-0.1 mm scale). They are "
    "reported as brackets of the last 15 of 30 outer iterates on the coarse h = 8 mm mesh (tools/bracket.py), with the "
    "field of the last iterate (not an equilibrium) for the maps. Whether they float is undetermined: the iterates "
    "carry 1.7-2.3 N (6-13 % of W) on the four ring corners.",
    "The B1 mesh check at h = 3.5 mm does not converge either: every inner field solve ends at maxit "
    "(wrinkle/contact switching on the finer mesh); its globals are given as a bracket (mesh_B1_h3.5_bracket), so the "
    "mesh study rests on h = 7 vs 5 for the field quantities (contact force, film lift) and on h = 3.5 only for p_b and H.",
    "Contact penalty: contact force and area depend weakly on k (penetration 0.01-0.03 mm).",
]


def load(name):
    p = os.path.join(RES, name)
    return json.load(open(p)) if os.path.exists(p) else None


def brief(r):
    keys = ("name", "V", "W_g", "p_b_Pa", "Q_Ls", "Q_per_hole_Ls", "fan_current_A_unverified", "lip_bottom_height_mm",
            "pitch_deg_front_up", "roll_deg_right_up", "footprint_area_cm2_gap_lt_0p5mm", "contact_area_cm2",
            "contact_force_N", "contact_force_frac_W", "film_lift_N", "min_gap_mm", "min_gap_at_mm", "gap_at_holes",
            "pad", "centre", "tie_tension_N", "p_f_max_Pa", "plan_size_mm", "rule3a_margin_mm",
            "sheet_puff_past_ridge_mm", "bag_depth_below_lip_mm", "floats", "float_margin",
            "vertical_balance_floor_over_W", "deck_residual", "profile_y0")
    out = {k: r.get(k) for k in keys if k in r}
    s = r.get("solver", {})
    out["solver"] = {k: s.get(k) for k in ("status", "log", "total_time_s", "nodes", "triangles", "unknowns")}
    return out


def main():
    allr = dict(benchmarks={}, validation={}, mesh_convergence={})
    for b in ("B1", "B2", "B3", "B4", "B5"):
        d = load(f"{b}.json")
        if d:
            allr["benchmarks"][b] = [brief(r) for r in d]
    fp = load("first_principles_rerun.json") or []
    fp_sealed = {round(o["V"], 1): o for o in fp if o.get("kind") == "sealed"}
    fp_ring = [o for o in fp if o.get("hole_law") == "ring"]
    axs = load("val_AX_sealed.json") or []
    rows = []
    for r in axs:
        o = fp_sealed.get(round(r["V"], 1))
        rc3 = math.sqrt(r["contact_area_cm2"] / math.pi) * 10
        rows.append(dict(V=r["V"], p_b_3d=r["p_b_Pa"], p_b_fp=o and o["p_b"],
                         r_c_mm_3d=rc3, r_c_mm_fp=o and o["r_c"] * 1e3,
                         H_a_mm_3d=r["lip_bottom_height_mm"]["centre"], H_a_mm_fp=o and o["H_a"] * 1e3,
                         contact_N_3d=r["contact_force_N"], contact_N_fp=o and o["F_c"],
                         solver=r["solver"]["log"], time_s=r["solver"]["total_time_s"]))
    allr["validation"]["AX_sealed_vs_first_principles"] = rows
    axr = load("val_AX_ring.json") or []
    rows = []
    for r in axr:
        o = fp_ring[0] if fp_ring else None
        rows.append(dict(V=r["V"], Q_Ls_3d=r["Q_Ls"], Q_Ls_fp=o and o["Q"] * 1e3, p_b_3d=r["p_b_Pa"], p_b_fp=o and o["p_b"],
                         contact_N_3d=r["contact_force_N"], contact_N_fp=o and o["F_c"],
                         p_c_ring_mean_3d=(r.get("centre") or {}).get("p_f_mean_r_lt_30mm_Pa"),
                         p_f_max_3d=r.get("p_f_max_Pa"),
                         p_c_fp=o and o["p_c"],
                         H_a_mm_3d=r["lip_bottom_height_mm"]["centre"], H_a_mm_fp=o and o["H_a"] * 1e3,
                         film_lift_N_3d=r["film_lift_N"], solver=r["solver"]["log"], time_s=r["solver"]["total_time_s"]))
    allr["validation"]["AX_ring_vs_first_principles"] = rows
    for h in ("7", "5", "3.5"):
        d = load(f"mesh_B1_h{h}.json")
        if d is None and h == "5":
            d = [r for r in (load("B1.json") or []) if abs(r["V"] - 12.2) < 1e-9]
        if d:
            allr["mesh_convergence"][f"h{h}"] = brief(d[0])
    # B3 / B5 (donut with ties): the nested outer loop 2-cycles; tools/bracket.py turns the iterates into bounds
    allr["unconverged_brackets"] = {}
    for p in sorted(glob.glob(os.path.join(RES, "*_bracket.json"))):
        d = json.load(open(p))
        allr["unconverged_brackets"][os.path.basename(p)[:-len("_bracket.json")]] = d
    sc = os.path.join(HERE, "_scratch")
    allr["unconverged_run_times_s"] = {}
    for p in sorted(glob.glob(os.path.join(sc, "B[35]_h8*.json"))):
        d = json.load(open(p))
        r = d[0] if isinstance(d, list) else d
        allr["unconverged_run_times_s"][os.path.basename(p)[:-5]] = r["solver"]["total_time_s"]
    allr["unconverged_run_times_s"]["note"] = ("h = 8 mm, 30 outer steps each; the first h = 5 attempts of B3 and B5 "
                                               "were stopped after 2185 s and 840 s (same 2-cycle)")
    allr["hole_law_fit"] = load("hole_law_fit.json")
    allr["assumptions"] = ASSUMPTIONS
    allr["limitations"] = LIMITATIONS
    allr["run_times_s"] = {b: [r["solver"]["total_time_s"] for r in lst] for b, lst in allr["benchmarks"].items()}
    allr["run_times_s"].update({f"mesh_{k}": r["solver"]["total_time_s"] for k, r in allr["mesh_convergence"].items()})
    with open(os.path.join(RES, "all_results.json"), "w") as f:
        json.dump(allr, f, indent=1, default=float)
    hdr = "case  V    p_b   Q    I   H_c   pitch  roll  Fc_N  Afp  hmin  plan     floats"
    print(hdr)
    for b, lst in allr["benchmarks"].items():
        for r in lst:
            print(f"{b} {r['V']:5.1f} {r['p_b_Pa']:5.0f} {r['Q_Ls']:5.2f} {r['fan_current_A_unverified']:4.2f} "
                  f"{r['lip_bottom_height_mm']['centre']:5.1f} {r['pitch_deg_front_up']:5.2f} {r['roll_deg_right_up']:5.2f} "
                  f"{r['contact_force_N']:5.2f} {r['footprint_area_cm2_gap_lt_0p5mm']:5.0f} {r['min_gap_mm']:6.3f} "
                  f"{r['plan_size_mm'][0]:.0f}x{r['plan_size_mm'][1]:.0f} {r['floats']} {r['solver']['status']}")
    print(json.dumps(allr["validation"], indent=1, default=float)[:3000])
    for k, r in allr["mesh_convergence"].items():
        print(k, r["solver"]["nodes"], round(r["p_b_Pa"], 1), round(r["Q_Ls"], 3), round(r["lip_bottom_height_mm"]["centre"], 2),
              round(r["contact_force_N"], 2), round(r["pitch_deg_front_up"], 3), round(r["roll_deg_right_up"], 3),
              r["solver"]["total_time_s"])


if __name__ == "__main__":
    main()
