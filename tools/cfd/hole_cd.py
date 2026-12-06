"""tools/cfd/hole_cd.py: OpenFOAM case for one skirt hole close to the floor.

Runs inside WSL (OpenFOAM v2412, see of_env.sh):

    wsl -d Ubuntu-20.04 -- bash tools/cfd/of_env.sh python3 tools/cfd/hole_cd.py \
        --d 24 --h 1.0 --dp 300 [--t 0.15] [--model laminar|kOmegaSST] \
        [--lgap 48] [--root ~/hovercfd/hole] [--sweep h=0.25,0.5,1,2,4 dp=150,300,500] [-j 12]

What it models (axisymmetric wedge, z up, the floor at z = 0):

    inlet (bag, total pressure dp)            z = h + t + hp
    +-----------------------------------+
    |   plenum (the bag above the hole) |
    +------+----------------------------+     z = h + t  sheet top face
    |throat| ### sheet (wall) #########       z = h      sheet bottom face
    +------+----------------------------+---> outlet, static p = 0 at r = r_out
    |  gap under the hole | radial gap  |
    +-------------------------------------    z = 0      floor (wall)
    r=0    r=d/2                        r_out = d/2 + lgap

The sheet is the film plus its tape patch (t = 0.15 mm), parallel to the
floor at stand-off h.  The hole is sharp-edged.  Reported:

    Cd      = Q / (A_hole * sqrt(2 dp / rho))       A_hole = pi d^2 / 4
    Cd_cur  = Q / (pi d h * sqrt(2 dp / rho))       on the "curtain" pi d h
    p_floor(r) along the floor (stagnation under the jet, recovery or a
    sub-atmospheric dip in the radial gap)

dp is the bag-minus-film pressure drop the hole sees.  The outlet is at the
gap's own exit, so Cd here includes the radial run of length lgap: keep lgap
short (~1-2 d) to isolate the hole + turn, or long to see the film's
viscous loss.  Validate with a large h (h/d >= 1): a thin sharp orifice is
Cd ~ 0.61.
"""
import argparse, itertools, json, math, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

RHO = 1.20          # air, kg/m^3 (20 C)
NU = 1.51e-5        # m^2/s
WEDGE = 2.5         # half-angle, degrees (5 degree wedge)
R0 = 1e-6           # tiny inner radius instead of a collapsed axis, m

HDR = "FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n"


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def block_mesh(d, h, t, lgap, hp, n):
    """blockMeshDict text.  All lengths in m."""
    rh, ro = d / 2, d / 2 + lgap
    R = [R0, rh, ro]
    Z = [0.0, h, h + t, h + t + hp]
    a = math.radians(WEDGE)
    verts, idx = [], {}
    for side, s in ((0, 1), (1, -1)):          # 0 = +y (front), 1 = -y (back)
        for iz, z in enumerate(Z):
            for ir, r in enumerate(R):
                idx[(ir, iz, side)] = len(verts)
                verts.append((r * math.cos(a), s * r * math.sin(a), z))

    def hexb(ir, iz):
        # x1 = r, x2 = z, x3 = front -> back (r x z = -y: right-handed)
        f = [idx[(ir, iz, 0)], idx[(ir + 1, iz, 0)], idx[(ir + 1, iz + 1, 0)], idx[(ir, iz + 1, 0)]]
        b = [idx[(ir, iz, 1)], idx[(ir + 1, iz, 1)], idx[(ir + 1, iz + 1, 1)], idx[(ir, iz + 1, 1)]]
        return f + b

    nr1, nr2, nzg, nzt, nzp = n["r1"], n["r2"], n["zg"], n["zt"], n["zp"]
    gz_gap = "((0.5 0.5 4) (0.5 0.5 0.25))"          # fine at the floor and the sheet
    gr_in = "0.125"                                    # fine toward the hole edge
    gr_out = "10"                                      # fine at the hole edge, coarse outward
    blocks = [
        # (ir, iz, cells, grading)
        (0, 0, (nr1, nzg), f"({gr_in} {gz_gap} 1)"),   # B1 gap under the hole
        (1, 0, (nr2, nzg), f"({gr_out} {gz_gap} 1)"),  # B2 radial gap
        (0, 1, (nr1, nzt), f"({gr_in} 1 1)"),          # B3 throat
        (0, 2, (nr1, nzp), f"({gr_in} 10 1)"),         # B4 plenum core
        (1, 2, (nr2, nzp), f"({gr_out} 10 1)"),        # B5 plenum outer
    ]
    out = [HDR.format(cls="dictionary", obj="blockMeshDict"), "scale 1;\n", "vertices\n(\n"]
    out += [f"    ({x:.9g} {y:.9g} {z:.9g})\n" for x, y, z in verts]
    out.append(");\nblocks\n(\n")
    for ir, iz, (cr, cz), g in blocks:
        hb = " ".join(map(str, hexb(ir, iz)))
        out.append(f"    hex ({hb}) ({cr} {cz} 1) edgeGrading {expand_edge(g)}\n")
    out.append(");\nedges\n(\n);\n")

    def q(ir0, iz0, ir1, iz1, side):     # quad on a plane of constant side
        return (idx[(ir0, iz0, side)], idx[(ir1, iz0, side)], idx[(ir1, iz1, side)], idx[(ir0, iz1, side)])

    def rz_face(p0, p1):                 # face swept front->back between (ir,iz) points p0, p1
        return (idx[(p0[0], p0[1], 0)], idx[(p1[0], p1[1], 0)], idx[(p1[0], p1[1], 1)], idx[(p0[0], p0[1], 1)])

    patches = {
        "inlet": ("patch", [rz_face((0, 3), (1, 3)), rz_face((1, 3), (2, 3))]),
        "outlet": ("patch", [rz_face((2, 0), (2, 1))]),
        "floor": ("wall", [rz_face((0, 0), (1, 0)), rz_face((1, 0), (2, 0))]),
        "sheet": ("wall", [rz_face((1, 1), (2, 1)),       # sheet underside
                           rz_face((1, 1), (1, 2)),       # hole edge
                           rz_face((1, 2), (2, 2))]),     # sheet top face
        "plenumWall": ("wall", [rz_face((2, 2), (2, 3))]),
        "axis": ("wall", [rz_face((0, 0), (0, 1)), rz_face((0, 1), (0, 2)), rz_face((0, 2), (0, 3))]),
        "front": ("wedge", [q(ir, iz, ir + 1, iz + 1, 0) for ir, iz, _, _ in blocks]),
        "back": ("wedge", [q(ir, iz, ir + 1, iz + 1, 1) for ir, iz, _, _ in blocks]),
    }
    out.append("boundary\n(\n")
    for name, (typ, faces) in patches.items():
        fs = "\n".join("            (" + " ".join(map(str, f)) + ")" for f in faces)
        out.append(f"    {name}\n    {{\n        type {typ};\n        faces\n        (\n{fs}\n        );\n    }}\n")
    out.append(");\nmergePatchPairs\n(\n);\n")
    return "".join(out)


def expand_edge(simple):
    """Turn '(gx gy gz)' simpleGrading into a 12-entry edgeGrading
    (x edges 0-3, y edges 4-7, z edges 8-11)."""
    s = simple.strip()[1:-1]
    toks, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == " " and depth == 0:
            if cur:
                toks.append(cur)
            cur = ""
        else:
            cur += ch
    if cur:
        toks.append(cur)
    gx, gy, gz = toks
    return "(" + " ".join([gx] * 4 + [gy] * 4 + [gz] * 4) + ")"


def fields(dp, model):
    p0 = dp / RHO
    U = HDR.format(cls="volVectorField", obj="U") + """dimensions [0 1 -1 0 0 0 0];
internalField uniform (0 0 0);
boundaryField
{
    inlet { type pressureInletOutletVelocity; value uniform (0 0 0); }
    outlet { type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0); }
    floor { type noSlip; }
    sheet { type noSlip; }
    plenumWall { type noSlip; }
    axis { type slip; }
    front { type wedge; }
    back { type wedge; }
}
"""
    P = HDR.format(cls="volScalarField", obj="p") + f"""dimensions [0 2 -2 0 0 0 0];
internalField uniform 0;
boundaryField
{{
    inlet {{ type totalPressure; p0 uniform {p0:.6g}; value uniform {p0:.6g}; }}
    outlet {{ type totalPressure; p0 uniform 0; value uniform 0; }}
    floor {{ type zeroGradient; }}
    sheet {{ type zeroGradient; }}
    plenumWall {{ type zeroGradient; }}
    axis {{ type zeroGradient; }}
    front {{ type wedge; }}
    back {{ type wedge; }}
}}
"""
    out = {"U": U, "p": P}
    if model == "kOmegaSST":
        def sc(name, dims, val, wallbc, inletbc):
            return HDR.format(cls="volScalarField", obj=name) + f"""dimensions {dims};
internalField uniform {val};
boundaryField
{{
    inlet {{ {inletbc} }}
    outlet {{ type inletOutlet; inletValue uniform {val}; value uniform {val}; }}
    floor {{ {wallbc} }}
    sheet {{ {wallbc} }}
    plenumWall {{ {wallbc} }}
    axis {{ type zeroGradient; }}
    front {{ type wedge; }}
    back {{ type wedge; }}
}}
"""
        vref = math.sqrt(2 * dp / RHO)
        k = 1.5 * (0.05 * vref) ** 2
        om = math.sqrt(k) / (0.09 ** 0.25 * 0.002)
        out["k"] = sc("k", "[0 2 -2 0 0 0 0]", f"{k:.4g}", f"type kLowReWallFunction; value uniform {k:.4g};",
                      f"type inletOutlet; inletValue uniform {k:.4g}; value uniform {k:.4g};")
        out["omega"] = sc("omega", "[0 0 -1 0 0 0 0]", f"{om:.4g}", f"type omegaWallFunction; value uniform {om:.4g};",
                          f"type inletOutlet; inletValue uniform {om:.4g}; value uniform {om:.4g};")
        out["nut"] = sc("nut", "[0 2 -1 0 0 0 0]", "0", "type nutLowReWallFunction; value uniform 0;",
                        "type calculated; value uniform 0;")
    return out


def system_files(model, h, ro, iters):
    ctl = HDR.format(cls="dictionary", obj="controlDict") + f"""application simpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime {iters};
deltaT 1; writeControl timeStep; writeInterval {iters}; purgeWrite 1;
writeFormat ascii; writePrecision 8; timeFormat general; runTimeModifiable false;
functions
{{
    flowOut {{ type surfaceFieldValue; libs (fieldFunctionObjects); writeControl timeStep; writeInterval 50;
               log false; writeFields false; regionType patch; name outlet; operation sum; fields (phi); }}
    flowIn  {{ type surfaceFieldValue; libs (fieldFunctionObjects); writeControl timeStep; writeInterval 50;
               log false; writeFields false; regionType patch; name inlet; operation sum; fields (phi); }}
    floorP
    {{
        type sets; libs (sampling); writeControl writeTime; setFormat raw; interpolationScheme cellPoint;
        fields (p U);
        sets ( floor {{ type uniform; axis x; start ({R0*2:.6g} 0 {h*0.02:.6g}); end ({ro*0.999:.6g} 0 {h*0.02:.6g}); nPoints 400; }}
               mid   {{ type uniform; axis x; start ({R0*2:.6g} 0 {h*0.5:.6g}); end ({ro*0.999:.6g} 0 {h*0.5:.6g}); nPoints 400; }} );
    }}
}}
"""
    sch = HDR.format(cls="dictionary", obj="fvSchemes") + """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }
divSchemes
{
    default none;
    div(phi,U) bounded Gauss linearUpwind grad(U);
    div(phi,k) bounded Gauss upwind;
    div(phi,omega) bounded Gauss upwind;
    div((nuEff*dev2(T(grad(U))))) Gauss linear;
}
laplacianSchemes { default Gauss linear limited 0.5; }
interpolationSchemes { default linear; }
snGradSchemes { default limited 0.5; }
wallDist { method meshWave; }
"""
    sol = HDR.format(cls="dictionary", obj="fvSolution") + """solvers
{
    p { solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0.05; }
    "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.1; }
}
SIMPLE
{
    nNonOrthogonalCorrectors 1;
    consistent yes;
    residualControl { p 1e-6; U 1e-7; "(k|omega)" 1e-6; }
}
relaxationFactors { fields { p 1; } equations { U 0.7; "(k|omega)" 0.6; } }
"""
    turb = HDR.format(cls="dictionary", obj="turbulenceProperties")
    if model == "laminar":
        turb += "simulationType laminar;\n"
    else:
        turb += f"simulationType RAS;\nRAS {{ RASModel {model}; turbulence on; printCoeffs off; }}\n"
    tp = HDR.format(cls="dictionary", obj="transportProperties") + f"transportModel Newtonian;\nnu {NU};\n"
    return ctl, sch, sol, turb, tp


def run(cmd, cwd, log):
    with open(os.path.join(cwd, log), "w") as f:
        r = subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, shell=True)
    return r.returncode


def last_value(path):
    if not os.path.exists(path):
        return None
    val = None
    with open(path) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split()
            try:
                val = (int(float(parts[0])), float(parts[1]))
            except ValueError:
                pass
    return val


def series(path):
    out = []
    if os.path.exists(path):
        for line in open(path):
            if line.startswith("#") or not line.strip():
                continue
            p = line.split()
            try:
                out.append((float(p[0]), float(p[1])))
            except ValueError:
                pass
    return out


def case(args, d_mm, h_mm, dp, model):
    d, h, t, lgap = d_mm / 1000, h_mm / 1000, args.t / 1000, args.lgap / 1000
    hp = 1.5 * d
    name = f"d{d_mm:g}_h{h_mm:g}_dp{dp:g}_{model}_L{args.lgap:g}"
    cdir = os.path.join(os.path.expanduser(args.root), name)
    res = dict(case=name, d_mm=d_mm, h_mm=h_mm, dp_Pa=dp, model=model, lgap_mm=args.lgap, t_mm=args.t)
    if os.path.isdir(cdir) and not args.keep:
        shutil.rmtree(cdir)
    os.makedirs(cdir, exist_ok=True)
    n = dict(r1=args.nr1, r2=args.nr2, zg=args.nzg, zt=4, zp=args.nzp)
    w(os.path.join(cdir, "system/blockMeshDict"), block_mesh(d, h, t, lgap, hp, n))
    ctl, sch, sol, turb, tp = system_files(model, h, d / 2 + lgap, args.iters)
    w(os.path.join(cdir, "system/controlDict"), ctl)
    w(os.path.join(cdir, "system/fvSchemes"), sch)
    w(os.path.join(cdir, "system/fvSolution"), sol)
    w(os.path.join(cdir, "constant/turbulenceProperties"), turb)
    w(os.path.join(cdir, "constant/momentumTransport"), turb)
    w(os.path.join(cdir, "constant/transportProperties"), tp)
    for k, v in fields(dp, model).items():
        w(os.path.join(cdir, "0", k), v)
    if run("blockMesh", cdir, "log.blockMesh") != 0:
        res["error"] = "blockMesh failed"
        return res
    run("checkMesh", cdir, "log.checkMesh")
    cm = open(os.path.join(cdir, "log.checkMesh")).read()
    res["mesh_ok"] = "Mesh OK" in cm
    m = re.search(r"cells:\s+(\d+)", cm)
    res["cells"] = int(m.group(1)) if m else None
    rc = run("simpleFoam", cdir, "log.simpleFoam")
    logt = open(os.path.join(cdir, "log.simpleFoam")).read()
    res["converged"] = "SIMPLE solution converged" in logt
    its = re.findall(r"^Time = (\d+)", logt, re.M)
    res["iters"] = int(its[-1]) if its else None
    if rc != 0:
        res["error"] = "simpleFoam rc=%d" % rc
    # flow: phi summed over the wedge, scaled to the full circle
    pp = os.path.join(cdir, "postProcessing")
    def fv(fo):
        for root, _, files in os.walk(os.path.join(pp, fo)):
            for fn in files:
                if fn.endswith(".dat"):
                    return series(os.path.join(root, fn))
        return []
    so, si = fv("flowOut"), fv("flowIn")
    scale = 360.0 / (2 * WEDGE)
    if so:
        # mean over the last 500 iterations: a laminar run at Re_d ~ 2e4 does not
        # settle to a steady state, it wanders a few per cent round its mean
        tailv = [v for it, v in so if it >= so[-1][0] - 500] or [so[-1][1]]
        Qo = sum(tailv) / len(tailv) * scale
        Qi = -si[-1][1] * scale if si else float("nan")
        res["Q_Ls"] = Qo * 1000
        res["Q_in_Ls"] = Qi * 1000
        # last-500-iteration drift of the outlet flow, as a convergence measure
        tail = [v for it, v in so if it >= so[-1][0] - 500]
        res["Q_drift_pct"] = 100 * (max(tail) - min(tail)) / abs(so[-1][1]) if tail and so[-1][1] else None
        vid = math.sqrt(2 * dp / RHO)
        A = math.pi * d * d / 4
        res["Cd"] = Qo / (A * vid)
        res["Cd_curtain"] = Qo / (math.pi * d * h * vid)
        res["h_over_d"] = h / d
        res["Re_d"] = (Qo / A) * d / NU
        res["Re_gap_edge"] = Qo / (math.pi * d) / NU          # q per unit length / nu = U*h/nu
    # floor pressure profile
    for root, _, files in os.walk(os.path.join(pp, "floorP")):
        for fn in files:
            if fn.startswith("floor") and "p" in fn:
                prof = []
                for line in open(os.path.join(root, fn)):
                    p = line.split()
                    if len(p) >= 2 and not line.startswith("#"):
                        try:
                            # raw set file "floor_p_U.xy": x  p  Ux Uy Uz (p kinematic)
                            prof.append((float(p[0]) * 1000, float(p[1]) * RHO))
                        except (ValueError, IndexError):
                            pass
                if prof:
                    res["p_floor_max_Pa"] = max(v for _, v in prof)
                    res["p_floor_min_Pa"] = min(v for _, v in prof)
                    res["p_floor_at_r"] = [prof[i] for i in range(0, len(prof), max(1, len(prof) // 25))]
    with open(os.path.join(cdir, "result.json"), "w") as f:
        json.dump(res, f, indent=1)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=float, default=24)
    ap.add_argument("--h", type=float, default=1.0)
    ap.add_argument("--dp", type=float, default=300)
    ap.add_argument("--t", type=float, default=0.15)
    ap.add_argument("--lgap", type=float, default=24)
    ap.add_argument("--model", default="laminar")
    ap.add_argument("--root", default="~/hovercfd/hole")
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--nr1", type=int, default=50)
    ap.add_argument("--nr2", type=int, default=120)
    ap.add_argument("--nzg", type=int, default=30)
    ap.add_argument("--nzp", type=int, default=60)
    ap.add_argument("--sweep", nargs="*", help="key=v1,v2 for d,h,dp,model")
    ap.add_argument("-j", type=int, default=12)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--out", default=None, help="write all results to this JSON file")
    args = ap.parse_args()
    grid = dict(d=[args.d], h=[args.h], dp=[args.dp], model=[args.model])
    for s in args.sweep or []:
        k, v = s.split("=")
        grid[k] = [x if k == "model" else float(x) for x in v.split(",")]
    combos = list(itertools.product(grid["d"], grid["h"], grid["dp"], grid["model"]))
    with ThreadPoolExecutor(max_workers=args.j) as ex:
        results = list(ex.map(lambda c: case(args, *c), combos))
    for r in results:
        print(json.dumps({k: v for k, v in r.items() if k != "p_floor_at_r"}))
    if args.out:
        with open(os.path.expanduser(args.out), "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
