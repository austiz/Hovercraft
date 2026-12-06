"""skirt_cfd/cfd_3d/cfd3d.py: 3-D OpenFOAM model of a skirt hole near the floor,
with a local membrane (FSI) patch.  Runs INSIDE WSL (OpenFOAM v2412 env):

    wsl -d Ubuntu-20.04 -- bash tools/cfd/of_env.sh python3 skirt_cfd/cfd_3d/cfd3d.py --help
    wsl -d Ubuntu-20.04 -- bash tools/cfd/of_env.sh python3 skirt_cfd/cfd_3d/cfd3d.py \
        --campaign validate -j 2 --np 1

Geometry (mm in the CLI, m inside; z up, floor z = 0, y = 0 is a symmetry plane,
so only y >= 0 is meshed; a hole centred on y = 0 is half-meshed):

    plenum box (bag side, total pressure p_b on its top and sides)
    sheet (wall, t = 0.15 mm film + tape) with circular holes (staircase, 0.4 mm cells)
    gap of height h(x, y) between the sheet underside and the floor
        x = -Lx edge: "xmin" = toward the craft centre, total pressure p_in (= p_c)
        x = +Lx edge: "xmax" = outward (bulge / atmosphere), total pressure p_out (= 0)
        y = +Ly edge: symmetry plane (a row of holes at pitch 2 Ly)
        optional circular outlet (validation against the axisymmetric hole_cd.py runs)

Gap profiles: flat (uniform h) or peel: h = h_c for x <= 0 (film in contact with the
floor; h_c stands for the roughness / leak gap), and h_c + h1 (x/l)^2 for x > 0,
softly capped at h_cap (the film peeling up into the torus bulge).

Mesh: blockMesh unit-index block -> python maps points onto graded x, y, z node
arrays -> topoSet + subsetMesh cut the plenum box and the holes -> the gap layer
is morphed in z to h(x, y) (topology fixed, so the FSI loop just moves points and
restarts simpleFoam from the previous fields).

FSI (--T > 0): an isotropic membrane T grad^2 h = q on the patch, Q1 finite elements
on the same node grid, the hole has no film (natural edge), Dirichlet h = h0 on the
x = +-Lx and y = Ly edges, contact h >= h_c (active set).  Load:
    contact side (x <= 0):  q = p_b + w_f - p_f
    peel side (x > 0):      q = q_bg(x) - p_f,  q_bg chosen so that h = h0 when p_f = 0
(the global bulge geometry supports the peel profile; the hole only perturbs it).
p_f = CFD pressure in the gap cell under the sheet.  Under-relaxed Picard loop.

Outputs per case under --root (default ~/hovercfd/cfd_3d/<case>/): result.json,
maps.npz (node grid h, column p_f, p_floor; x-z slice through the first hole).
--copy DIR copies result.json + maps.npz to DIR/<case>/ (the repo results folder).
Run time: ~2-6 min per fixed-geometry case on 2 cores, FSI ~20-40 min.
"""
import argparse, json, math, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np

RHO = 1.20
NU = 1.51e-5
MU = RHO * NU
W_F = 0.69          # film weight, Pa (76 um LDPE)
G0 = 1.0e-3         # flat gap height before the morph, m
HDR = "FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n"


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def run(cmd, cwd, log):
    with open(os.path.join(cwd, log), "a") as f:
        f.write(f"\n### {cmd}\n")
        f.flush()
        r = subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, shell=True, executable="/bin/bash")
    return r.returncode


# ---------------------------------------------------------------- grids
def graded(a, b, h_a, h_b):
    """Node array from a to b, cell size growing geometrically from h_a to h_b."""
    L = b - a
    if L <= 0:
        return np.array([a])
    if abs(h_b - h_a) < 1e-12:
        n = max(1, int(round(L / h_a)))
        return np.linspace(a, b, n + 1)
    # find n, r: h_a * (r^n - 1)/(r - 1) = L, h_a r^(n-1) ~ h_b
    best = None
    for n in range(1, 400):
        r = (h_b / h_a) ** (1.0 / max(n - 1, 1))
        s = h_a * n if abs(r - 1) < 1e-9 else h_a * (r ** n - 1) / (r - 1)
        if best is None or abs(s - L) < abs(best[2] - L):
            best = (n, r, s)
    n, r, s = best
    sizes = h_a * r ** np.arange(n)
    sizes *= L / sizes.sum()
    return a + np.concatenate([[0], np.cumsum(sizes)])


def axis_nodes(lo, hi, fine_lo, fine_hi, hf, hc):
    """lo..hi with uniform hf in [fine_lo, fine_hi], graded to hc outside."""
    fine_lo, fine_hi = max(lo, fine_lo), min(hi, fine_hi)
    nf = max(1, int(round((fine_hi - fine_lo) / hf)))
    mid = np.linspace(fine_lo, fine_hi, nf + 1)
    right = graded(fine_hi, hi, hf, hc) if hi > fine_hi + 1e-9 else np.array([hi])
    if fine_lo > lo + 1e-9:
        g = graded(0, fine_lo - lo, hf, hc)       # fine at fine_lo, coarse toward lo
        left = (fine_lo - g)[::-1]
        left[0] = lo
    else:
        left = np.array([lo])
    return np.concatenate([left[:-1], mid, right[1:]])


def patch_faces(case_dir):
    txt = open(os.path.join(case_dir, "constant/polyMesh/boundary")).read()
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"(\w+)\s*\{[^{}]*?nFaces\s+(\d+);", txt)}


# ---------------------------------------------------------------- profile
def h_profile(x, P):
    """Far-field gap h0(x) in m (x in m)."""
    if P["profile"] == "flat":
        return np.full_like(x, P["h"])
    hc, h1, l, cap = P["hc"], P["h1"], P["peel_l"], P["hcap"]
    xi = np.maximum(x, 0.0)
    raw = h1 * (xi / l) ** 2
    soft = cap * np.tanh(raw / cap)
    return hc + soft


# ---------------------------------------------------------------- polyMesh io
def read_vec_list(path):
    txt = open(path).read()
    m = re.search(r"\n(\d+)\s*\n\(\s*\n", txt)
    n = int(m.group(1))
    body = txt[m.end():]
    end = body.find("\n)")
    arr = np.array(re.findall(r"\(([^()]*)\)", body[:end]), dtype=object)
    data = np.array([list(map(float, s.split())) for s in arr])
    assert len(data) == n, (path, len(data), n)
    return txt[:m.start()], data


def write_points(path, header, pts):
    lines = [header, f"\n{len(pts)}\n(\n"]
    lines += [f"({x:.10g} {y:.10g} {z:.10g})\n" for x, y, z in pts]
    lines.append(")\n")
    w(path, "".join(lines))


def read_field(path, kind="scalar"):
    txt = open(path).read()
    i = txt.find("internalField")
    seg = txt[i:]
    if seg.startswith("internalField   uniform") or re.match(r"internalField\s+uniform", seg):
        return None
    m = re.search(r"internalField\s+nonuniform\s+List<\w+>\s*\n?(\d+)\s*\n?\(", seg)
    n = int(m.group(1))
    body = seg[m.end():]
    if kind == "scalar":
        end = body.find(")\n;")
        if end < 0:
            end = body.find("\n)")
        vals = np.array(body[:end].split(), dtype=float)
    else:
        end = body.find("\n)\n;")
        vals = np.array([list(map(float, s.split())) for s in re.findall(r"\(([^()]*)\)", body[:end])])
    assert len(vals) == n, (path, len(vals), n)
    return vals


# ---------------------------------------------------------------- case writer
def patch_list(P):
    return ["floor", "top", "xmin", "xmax", "ymin", "ymax", "sheet", "inletSide", "outlet"]


def block_mesh_dict(nx, ny, nz):
    v = [(0, 0, 0), (nx, 0, 0), (nx, ny, 0), (0, ny, 0), (0, 0, nz), (nx, 0, nz), (nx, ny, nz), (0, ny, nz)]
    s = HDR.format(cls="dictionary", obj="blockMeshDict") + "scale 1;\nvertices\n(\n"
    s += "".join(f"    ({a} {b} {c})\n" for a, b, c in v)
    s += f");\nblocks\n(\n    hex (0 1 2 3 4 5 6 7) ({nx} {ny} {nz}) simpleGrading (1 1 1)\n);\nedges\n(\n);\n"
    pf = {"floor": ("wall", "(0 3 2 1)"), "top": ("patch", "(4 5 6 7)"), "xmin": ("patch", "(0 4 7 3)"),
          "xmax": ("patch", "(1 2 6 5)"), "ymin": ("symmetryPlane", "(0 1 5 4)"), "ymax": ("symmetryPlane", "(3 7 6 2)")}
    s += "boundary\n(\n"
    for k, (t, f) in pf.items():
        s += f"    {k} {{ type {t}; faces ( {f} ); }}\n"
    s += "    sheet { type wall; faces (); }\n    inletSide { type patch; faces (); }\n    outlet { type patch; faces (); }\n"
    s += ");\nmergePatchPairs\n(\n);\n"
    return s


def control_dict(end, P, write_every=None, live=None):
    fo = ""
    for pn in ["top", "inletSide", "xmin", "xmax", "outlet"]:
        if live is not None and live.get(pn, 0) == 0:
            continue
        fo += (f"    flow_{pn} {{ type surfaceFieldValue; libs (fieldFunctionObjects); writeControl timeStep; writeInterval 10;"
               f" log false; writeFields false; regionType patch; name {pn}; operation sum; fields (phi); }}\n")
    return HDR.format(cls="dictionary", obj="controlDict") + f"""application simpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime {end};
deltaT 1; writeControl timeStep; writeInterval {write_every or end}; purgeWrite 1;
writeFormat ascii; writePrecision 9; writeCompression off; timeFormat general; runTimeModifiable true;
functions
{{
{fo}}}
"""


def fv_files(model):
    sch = HDR.format(cls="dictionary", obj="fvSchemes") + """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; grad(k) cellLimited Gauss linear 1; grad(omega) cellLimited Gauss linear 1; }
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
    p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.02; }
    "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.1; }
}
SIMPLE
{
    nNonOrthogonalCorrectors 1;
    consistent yes;
    residualControl { p 1e-7; U 1e-8; "(k|omega)" 1e-7; }
}
relaxationFactors { fields { p 1; } equations { U 0.6; "(k|omega)" 0.5; } }
"""
    turb = HDR.format(cls="dictionary", obj="turbulenceProperties")
    if model == "laminar":
        turb += "simulationType laminar;\n"
    else:
        turb += f"simulationType RAS;\nRAS {{ RASModel {model}; turbulence on; printCoeffs off; }}\n"
    tp = HDR.format(cls="dictionary", obj="transportProperties") + f"transportModel Newtonian;\nnu {NU};\n"
    return sch, sol, turb, tp


def field_files(P):
    pb, pin, pout = P["pb"] / RHO, P["pin"] / RHO, P["pout"] / RHO
    tp = lambda v: f"type totalPressure; p0 uniform {v:.6g}; value uniform {v:.6g};"
    pbc = {"floor": "type zeroGradient;", "sheet": "type zeroGradient;", "top": tp(pb), "inletSide": tp(pb),
           "xmin": tp(pin), "xmax": tp(pout), "outlet": tp(pout), "ymin": "type symmetryPlane;", "ymax": "type symmetryPlane;"}
    ubc = {k: "type noSlip;" for k in ("floor", "sheet")}
    for k in ("top", "inletSide", "xmin", "xmax", "outlet"):
        ubc[k] = "type pressureInletOutletVelocity; value uniform (0 0 0);"
    ubc["ymin"] = ubc["ymax"] = "type symmetryPlane;"

    def fld(cls, obj, dims, val, bcs):
        s = HDR.format(cls=cls, obj=obj) + f"dimensions {dims};\ninternalField uniform {val};\nboundaryField\n{{\n"
        s += "".join(f"    {k} {{ {v} }}\n" for k, v in bcs.items())
        return s + "}\n"
    out = {"p": fld("volScalarField", "p", "[0 2 -2 0 0 0 0]", "0", pbc),
           "U": fld("volVectorField", "U", "[0 1 -1 0 0 0 0]", "(0 0 0)", ubc)}
    if P["model"] == "kOmegaSST":
        vref = math.sqrt(2 * max(P["pb"] - min(P["pin"], P["pout"]), 50) / RHO)
        k = 1.5 * (0.05 * vref) ** 2
        om = math.sqrt(k) / (0.09 ** 0.25 * 0.002)
        def sbc(wall, val):
            b = {"floor": wall, "sheet": wall, "ymin": "type symmetryPlane;", "ymax": "type symmetryPlane;"}
            for kk in ("top", "inletSide", "xmin", "xmax", "outlet"):
                b[kk] = f"type inletOutlet; inletValue uniform {val:.4g}; value uniform {val:.4g};"
            return b
        out["k"] = fld("volScalarField", "k", "[0 2 -2 0 0 0 0]", f"{k:.4g}", sbc(f"type kLowReWallFunction; value uniform {k:.4g};", k))
        out["omega"] = fld("volScalarField", "omega", "[0 0 -1 0 0 0 0]", f"{om:.4g}", sbc(f"type omegaWallFunction; value uniform {om:.4g};", om))
        nb = sbc("type nutLowReWallFunction; value uniform 0;", 0)
        for kk in ("top", "inletSide", "xmin", "xmax", "outlet"):
            nb[kk] = "type calculated; value uniform 0;"
        out["nut"] = fld("volScalarField", "nut", "[0 2 -1 0 0 0 0]", "0", nb)
    return out


# ---------------------------------------------------------------- the case
class Case:
    def __init__(self, P):
        self.P = P
        self.dir = os.path.join(os.path.expanduser(P["root"]), P["name"])
        self.res = dict(case=P["name"], params={k: v for k, v in P.items() if k != "root"})

    # ---- geometry
    def build_grid(self):
        P = self.P
        hf, hcz = P["dx_fine"], P["dx_coarse"]
        r = P["d"] / 2
        xs = [hx for hx, hy in P["holes"]]
        ys = [hy for hx, hy in P["holes"]]
        fx0 = min(min(xs) - r - 4e-3, 0 if P["profile"] == "peel" else 1e9)
        fx1 = max(max(xs) + r + 4e-3, 0.012 if P["profile"] == "peel" else -1e9)
        fy1 = max(ys) + r + 4e-3
        if P.get("outlet_r"):
            fx0, fx1, fy1 = min(xs) - P["outlet_r"] - 1e-3, max(xs) + P["outlet_r"] + 1e-3, max(ys) + P["outlet_r"] + 1e-3
        self.X = axis_nodes(P["x0"], P["x1"], fx0, fx1, hf, hcz)
        self.Y = axis_nodes(0.0, P["Ly"], 0.0, fy1, hf, hcz)
        nzg, nzp = P["nzg"], P["nzp"]
        zg = np.linspace(0, G0, nzg + 1)
        zs = G0 + np.linspace(0, P["t"], 3)
        zp = graded(0, P["Hp"], 0.25e-3, 2.5e-3) + G0 + P["t"]
        self.Z = np.concatenate([zg, zs[1:], zp[1:]])
        self.nzg = nzg
        # column types
        xc = 0.5 * (self.X[1:] + self.X[:-1])
        yc = 0.5 * (self.Y[1:] + self.Y[:-1])
        XC, YC = np.meshgrid(xc, yc, indexing="ij")
        hole = np.zeros(XC.shape, bool)
        for hx, hy in P["holes"]:
            hole |= (XC - hx) ** 2 + (YC - hy) ** 2 < r * r
        self.hole_col = hole
        self.xc, self.yc = xc, yc

    def mesh(self):
        P, d = self.P, self.dir
        nx, ny, nz = len(self.X) - 1, len(self.Y) - 1, len(self.Z) - 1
        w(os.path.join(d, "system/blockMeshDict"), block_mesh_dict(nx, ny, nz))
        w(os.path.join(d, "system/controlDict"), control_dict(1, P))
        sch, sol, turb, tp = fv_files(P["model"])
        w(os.path.join(d, "system/fvSchemes"), sch)
        w(os.path.join(d, "system/fvSolution"), sol)
        w(os.path.join(d, "constant/turbulenceProperties"), turb)
        w(os.path.join(d, "constant/momentumTransport"), turb)
        w(os.path.join(d, "constant/transportProperties"), tp)
        w(os.path.join(d, "system/decomposeParDict"), HDR.format(cls="dictionary", obj="decomposeParDict")
          + f"numberOfSubdomains {P['np']};\nmethod scotch;\n")
        if run("blockMesh", d, "log.mesh"):
            raise RuntimeError("blockMesh failed")
        pp = os.path.join(d, "constant/polyMesh/points")
        hdr, pts = read_vec_list(pp)
        ii = np.rint(pts).astype(int)
        pts = np.stack([self.X[ii[:, 0]], self.Y[ii[:, 1]], self.Z[ii[:, 2]]], 1)
        write_points(pp, hdr, pts)
        zsh0, zsh1 = G0, G0 + P["t"]
        r = P["d"] / 2
        big = 10.0
        # plenum box
        hx = [a for a, b in P["holes"]]
        hy = [b for a, b in P["holes"]]
        pr = r + P["plen_margin"]
        box = (min(hx) - pr, -1, zsh1, max(hx) + pr, max(hy) + pr, big)
        steps = [("inletSide", [("new", f"boxToCell; box (-{big} -{big} -{big}) ({big} {big} {zsh1 - 1e-9});"),
                                ("add", f"boxToCell; box ({box[0]} {box[1]} {box[2]}) ({box[3]} {box[4]} {box[5]});")]),
                 ("sheet", [("new", f"boxToCell; box (-{big} -{big} -{big}) ({big} {big} {zsh0 - 1e-9});"),
                            ("add", f"boxToCell; box (-{big} -{big} {zsh1 + 1e-9}) ({big} {big} {big});")]
                  + [("add", f"cylinderToCell; point1 ({a} {b} {zsh0 - 1e-6}); point2 ({a} {b} {zsh1 + 1e-6}); radius {r};")
                     for a, b in P["holes"]])]
        if P.get("outlet_r"):
            a, b = P["holes"][0]
            steps.append(("outlet", [("new", f"boxToCell; box (-{big} -{big} {zsh0 - 1e-9}) ({big} {big} {big});"),
                                     ("add", f"cylinderToCell; point1 ({a} {b} -1); point2 ({a} {b} {zsh0}); radius {P['outlet_r']};")]))
        for patch, acts in steps:
            s = HDR.format(cls="dictionary", obj="topoSetDict") + "actions\n(\n"
            for act, src in acts:
                srcname, rest = src.split(";", 1)
                s += f"    {{ name keep; type cellSet; action {act}; source {srcname}; {rest} }}\n"
            s += ");\n"
            w(os.path.join(d, "system/topoSetDict"), s)
            if run("topoSet", d, "log.mesh") or run(f"subsetMesh keep -patch {patch} -overwrite", d, "log.mesh"):
                raise RuntimeError("topoSet/subsetMesh failed at " + patch)
            shutil.rmtree(os.path.join(d, "constant/polyMesh/sets"), ignore_errors=True)
        for f in ("cellZones", "faceZones", "pointZones"):
            try:
                os.remove(os.path.join(d, "constant/polyMesh", f))
            except OSError:
                pass
        # flat points and cell centres
        hdr, pts = read_vec_list(pp)
        self.pts_hdr, self.pts0 = hdr, pts
        np.save(os.path.join(d, "pts0.npy"), pts)
        os.makedirs(os.path.join(d, "0"), exist_ok=True)
        run("postProcess -func writeCellCentres -time 0", d, "log.mesh")
        _, C = read_vec_list(os.path.join(d, "0/C"))
        for f in os.listdir(os.path.join(d, "0")):
            os.remove(os.path.join(d, "0", f))
        self.C0 = C
        np.save(os.path.join(d, "C0.npy"), C)
        self.index_cells()

    def index_cells(self):
        C = self.C0
        ic = np.clip(np.searchsorted(self.X, C[:, 0]) - 1, 0, len(self.X) - 2)
        jc = np.clip(np.searchsorted(self.Y, C[:, 1]) - 1, 0, len(self.Y) - 2)
        kc = np.clip(np.searchsorted(self.Z, C[:, 2]) - 1, 0, len(self.Z) - 2)
        self.ic, self.jc, self.kc = ic, jc, kc
        nx, ny = len(self.X) - 1, len(self.Y) - 1
        self.top_cell = -np.ones((nx, ny), int)
        self.bot_cell = -np.ones((nx, ny), int)
        g = kc < self.nzg
        self.top_cell[ic[g & (kc == self.nzg - 1)], jc[g & (kc == self.nzg - 1)]] = np.where(g & (kc == self.nzg - 1))[0]
        self.bot_cell[ic[g & (kc == 0)], jc[g & (kc == 0)]] = np.where(g & (kc == 0))[0]
        self.slice_cells = np.where(jc == 0)[0]

    def node_xy(self):
        return np.meshgrid(self.X, self.Y, indexing="ij")

    def morph(self, hn):
        """hn: (nx+1, ny+1) gap at the nodes (m)."""
        p0 = self.pts0
        ii = np.clip(np.searchsorted(self.X, p0[:, 0] - 1e-9), 0, len(self.X) - 1)
        jj = np.clip(np.searchsorted(self.Y, p0[:, 1] - 1e-9), 0, len(self.Y) - 1)
        hp = hn[ii, jj]
        z = p0[:, 2].copy()
        gap = z <= G0 + 1e-12
        z[gap] = z[gap] / G0 * hp[gap]
        z[~gap] = z[~gap] + hp[~gap] - G0
        pts = p0.copy()
        pts[:, 2] = z
        write_points(os.path.join(self.dir, "constant/polyMesh/points"), self.pts_hdr, pts)
        self.hn = hn
        np.save(os.path.join(self.dir, "hn.npy"), hn)

    # ---- solve
    def solve(self, iters):
        P, d = self.P, self.dir
        t0 = self.latest_time()
        end = t0 + iters
        w(os.path.join(d, "system/controlDict"), control_dict(end, P, live=patch_faces(d)))
        if t0 == 0:
            for k, v in field_files(P).items():
                w(os.path.join(d, "0", k), v)
        if P["np"] > 1:
            shutil.rmtree(os.path.join(d, "processor0"), ignore_errors=True)
            for i in range(1, P["np"]):
                shutil.rmtree(os.path.join(d, f"processor{i}"), ignore_errors=True)
            run("decomposePar -force -latestTime", d, "log.decompose")
            rc = run(f'mpirun -np {P["np"]} -genv LD_PRELOAD "$OF_MPI_PRELOAD" simpleFoam -parallel', d, "log.simpleFoam")
            run("reconstructPar -latestTime", d, "log.decompose")
            for i in range(P["np"]):
                shutil.rmtree(os.path.join(d, f"processor{i}"), ignore_errors=True)
        else:
            rc = run("simpleFoam", d, "log.simpleFoam")
        t1 = self.latest_time()
        # older time dirs
        for tdir in self.times()[:-1]:
            if tdir != 0:
                shutil.rmtree(os.path.join(d, str(tdir)), ignore_errors=True)
        return rc, t1

    def times(self):
        out = []
        for f in os.listdir(self.dir):
            if re.fullmatch(r"\d+", f):
                out.append(int(f))
        return sorted(out)

    def latest_time(self):
        t = self.times()
        return t[-1] if t else 0

    def flows(self, window=100):
        """Mean phi per patch over the last `window` iterations, m^3/s on the half domain."""
        pp = os.path.join(self.dir, "postProcessing")
        out = {}
        for pn in ["top", "inletSide", "xmin", "xmax", "outlet"]:
            vals = []
            base = os.path.join(pp, f"flow_{pn}")
            if not os.path.isdir(base):
                continue
            for sub in sorted(os.listdir(base), key=lambda s: float(s)):
                fn = os.path.join(base, sub, "surfaceFieldValue.dat")
                if os.path.exists(fn):
                    for line in open(fn):
                        if line.startswith("#") or not line.strip():
                            continue
                        a = line.split()
                        try:
                            vals.append((float(a[0]), float(a[1])))
                        except ValueError:
                            pass
            if vals:
                vals = sorted(dict(vals).items())
                tl = vals[-1][0]
                tail = [v for t, v in vals if t > tl - window]
                out[pn] = (float(np.mean(tail)), float(np.max(tail) - np.min(tail)))
        return out

    def read_p(self):
        t = self.latest_time()
        p = read_field(os.path.join(self.dir, str(t), "p")) * RHO
        U = read_field(os.path.join(self.dir, str(t), "U"), "vector")
        return p, U

    # ---- membrane
    def membrane_setup(self):
        P = self.P
        X, Y = self.X, self.Y
        nx, ny = len(X) - 1, len(Y) - 1
        N = (nx + 1) * (ny + 1)
        nid = lambda i, j: i * (ny + 1) + j
        Kx = np.array([[2, -2, -1, 1], [-2, 2, 1, -1], [-1, 1, 2, -2], [1, -1, -2, 2]], float)
        Ky = np.array([[2, 1, -1, -2], [1, 2, -2, -1], [-1, -2, 2, 1], [-2, -1, 1, 2]], float)
        I, J = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij")
        a = (X[1:] - X[:-1])[I]
        b = (Y[1:] - Y[:-1])[J]
        Tel = np.where(self.hole_col, 1e-4 * P["T"], P["T"])
        conn = np.stack([nid(I, J), nid(I + 1, J), nid(I + 1, J + 1), nid(I, J + 1)], -1).reshape(-1, 4)
        ke = (Tel * b / (6 * a)).reshape(-1, 1, 1) * Kx + (Tel * a / (6 * b)).reshape(-1, 1, 1) * Ky
        rows = np.repeat(conn, 4, axis=1).ravel()
        cols = np.tile(conn, (1, 4)).ravel()
        import scipy.sparse as sp
        self.K = sp.csr_matrix((ke.ravel(), (rows, cols)), shape=(N, N))
        self.conn, self.area = conn, (a * b).ravel()
        film = ~self.hole_col.ravel()
        XN, YN = self.node_xy()
        self.h0n = h_profile(XN, P)
        dir_mask = np.zeros((nx + 1, ny + 1), bool)
        dir_mask[0, :] = dir_mask[-1, :] = True
        dir_mask[:, -1] = True
        self.dir_mask = dir_mask.ravel()
        # background nodal load
        Fb = np.zeros(N)
        np.add.at(Fb, conn.ravel(), np.repeat(film * (P["pb"] + W_F) * self.area / 4, 4))
        Kh0 = self.K @ self.h0n.ravel()
        peel = (XN.ravel() > 1e-9) if P["profile"] == "peel" else np.zeros(N, bool)
        self.fbg = np.where(peel, -Kh0, Fb)
        self.film_el = film

    def membrane_solve(self, pf_col, h_guess):
        """pf_col: (nx, ny) gap pressure under the film (Pa).  Returns node h (m) and contact info."""
        import scipy.sparse.linalg as sla
        P = self.P
        N = self.K.shape[0]
        Fp = np.zeros(N)
        q = np.where(self.film_el, pf_col.ravel(), 0.0)
        np.add.at(Fp, self.conn.ravel(), np.repeat(q * self.area / 4, 4))
        f = self.fbg - Fp
        hc = P["hc"]
        h = h_guess.ravel().copy()
        fixed_val = self.h0n.ravel()
        act = (h <= hc * 1.0001) & ~self.dir_mask
        for it in range(80):
            known = self.dir_mask | act
            hk = np.where(self.dir_mask, fixed_val, hc)
            free = np.where(~known)[0]
            kn = np.where(known)[0]
            Kf = self.K[free]
            A = Kf[:, free]
            rhs = -f[free] - Kf[:, kn] @ hk[kn]
            h = hk.copy()
            h[free] = sla.spsolve(A.tocsc(), rhs)
            lam = self.K @ h + f            # contact reaction (up) needed at active nodes
            new_act = act.copy()
            new_act[act & (lam < 0)] = False
            new_act[(~known) & (h < hc)] = True
            if np.array_equal(new_act, act):
                break
            act = new_act
        lam = np.where(act, lam, 0.0)
        return h.reshape(h_guess.shape), act.reshape(h_guess.shape), lam.reshape(h_guess.shape)

    # ---- post
    def column_fields(self, p):
        nx, ny = self.top_cell.shape
        pf = np.full((nx, ny), np.nan)
        pfl = np.full((nx, ny), np.nan)
        m = self.top_cell >= 0
        pf[m] = p[self.top_cell[m]]
        m2 = self.bot_cell >= 0
        pfl[m2] = p[self.bot_cell[m2]]
        return pf, pfl

    def rim_stats(self, hn):
        from scipy.interpolate import RegularGridInterpolator
        P = self.P
        itp = RegularGridInterpolator((self.X, self.Y), hn)
        r = P["d"] / 2 + 1e-4
        out = []
        for hx, hy in P["holes"]:
            th = np.linspace(-math.pi, math.pi, 721)
            xs, ys = hx + r * np.cos(th), hy + r * np.sin(th)
            ys_m = np.abs(ys)          # mirror image through y = 0
            hh = itp(np.stack([np.clip(xs, self.X[0], self.X[-1]), np.clip(ys_m, 0, self.Y[-1])], 1))
            ds = r * (th[1] - th[0])
            inner = np.cos(th) < 0
            Ac_in = float(np.sum(hh[inner]) * ds)
            Ac_out = float(np.sum(hh[~inner]) * ds)
            out.append(dict(hole=(hx * 1e3, hy * 1e3), h_rim_min_mm=float(hh.min() * 1e3), h_rim_max_mm=float(hh.max() * 1e3),
                            h_rim_mean_mm=float(hh.mean() * 1e3), A_curtain_mm2=(Ac_in + Ac_out) * 1e6,
                            A_curtain_inner_mm2=Ac_in * 1e6, A_curtain_outer_mm2=Ac_out * 1e6,
                            h_rim_inner_mid_mm=float(hh[np.argmin(np.abs(th - math.pi))] * 1e3),
                            h_rim_outer_mid_mm=float(hh[np.argmin(np.abs(th))] * 1e3)))
        return out

    def report(self, p, U, label=""):
        P = self.P
        fl = self.flows()
        n_full = sum(1.0 if hy > 1e-9 else 0.5 for hx, hy in P["holes"])  # holes in the half domain
        Qin = -(fl.get("top", (0, 0))[0] + fl.get("inletSide", (0, 0))[0])
        Qxmin = fl.get("xmin", (0, 0))[0]
        Qxmax = fl.get("xmax", (0, 0))[0]
        Qout = fl.get("outlet", (0, 0))[0]
        per = 1.0 / n_full          # from half-domain to per hole
        R = self.res
        R["label"] = label
        R["Q_hole_Ls"] = Qin * per * 1e3
        R["Q_inward_Ls"] = Qxmin * per * 1e3
        R["Q_outward_Ls"] = Qxmax * per * 1e3
        R["Q_outlet_Ls"] = Qout * per * 1e3
        R["Q_drift_pct"] = 100 * (fl.get("top", (0, 0))[1] + fl.get("inletSide", (0, 0))[1]) / max(abs(Qin), 1e-30)
        R["inward_fraction"] = Qxmin / Qin if Qin else None
        A = math.pi * P["d"] ** 2 / 4
        dpref = P["pb"] - P["pout"]
        vid = math.sqrt(2 * abs(dpref) / RHO)
        R["Cd_hole_vs_pout"] = Qin * per / (A * vid)
        pf, pfl = self.column_fields(p)
        film = ~self.hole_col
        R["p_film_min_Pa"] = float(np.nanmin(pf[film]))
        R["p_floor_min_Pa"] = float(np.nanmin(pfl))
        R["p_floor_max_Pa"] = float(np.nanmax(pfl))
        dA = np.outer(self.X[1:] - self.X[:-1], self.Y[1:] - self.Y[:-1])
        R["area_film_subambient_mm2"] = float(np.sum(dA[film & (pf < 0)]) * 2e6)
        R["area_film_below_pout_minus10_mm2"] = float(np.sum(dA[film & (pf < P["pout"] - 10)]) * 2e6)
        R["film_force_lift_N"] = float(np.nansum((pf * dA)[film]) * 2)
        # the "valve seat": annulus d/2 .. d/2 + 6 mm round the first hole, split inner/outer half
        XC, YC = np.meshgrid(self.xc, self.yc, indexing="ij")
        hx, hy = P["holes"][0]
        rr = np.hypot(XC - hx, YC - hy)
        ann = film & (rr < P["d"] / 2 + 6e-3) & ~np.isnan(pf)
        for nm, sel in (("seat", ann), ("seat_inner", ann & (XC < hx)), ("seat_outer", ann & (XC >= hx))):
            if sel.any():
                R[f"p_{nm}_mean_Pa"] = float(np.sum((pf * dA)[sel]) / np.sum(dA[sel]))
                R[f"p_{nm}_min_Pa"] = float(np.min(pf[sel]))
        R["rim"] = self.rim_stats(self.hn)
        if P["profile"] == "flat":
            h = P["h"]
            R["Cd_curtain"] = Qin * per / (math.pi * P["d"] * h * vid)
        R["Re_d"] = (Qin * per / A) * P["d"] / NU
        hb = self.hn - self.h0n
        R["blister_max_mm"] = float(hb.max() * 1e3)
        R["blister_min_mm"] = float(hb.min() * 1e3)
        # x-z slice through y = first row
        sc = self.slice_cells
        C = self.C0[sc]
        ii = np.clip(np.searchsorted(self.X, C[:, 0] - 1e-12) - 1, 0, len(self.X) - 2)
        ic = self.ic[sc]
        hcol = 0.5 * (self.hn[ic, 0] + self.hn[ic + 1, 0])
        zf = C[:, 2]
        zr = np.where(zf <= G0, zf / G0 * hcol, zf + hcol - G0)
        np.savez_compressed(os.path.join(self.dir, "maps.npz"), X=self.X, Y=self.Y, hn=self.hn, h0n=self.h0n,
                            pf=pf, pfloor=pfl, hole=self.hole_col, sx=C[:, 0], sz=zr, sp=p[sc], sU=U[sc],
                            lam=getattr(self, "lam", np.zeros_like(self.hn)))
        with open(os.path.join(self.dir, "result.json"), "w") as f:
            json.dump(R, f, indent=1, default=float)
        return R

    def run(self):
        P = self.P
        t0 = time.time()
        if os.path.isdir(self.dir) and not P["keep"]:
            shutil.rmtree(self.dir)
        os.makedirs(self.dir, exist_ok=True)
        self.build_grid()
        self.mesh()
        XN, YN = self.node_xy()
        h0 = h_profile(XN, P)
        self.h0n = h0
        self.morph(h0)
        run("checkMesh", self.dir, "log.checkMesh")
        cm = open(os.path.join(self.dir, "log.checkMesh")).read()
        m = re.search(r"cells:\s+(\d+)", cm)
        self.res["cells"] = int(m.group(1)) if m else None
        self.res["mesh_ok"] = "Mesh OK" in cm
        rc, t = self.solve(P["iters"])
        p, U = self.read_p()
        self.res["history"] = []
        R = self.report(p, U, "rigid")
        self.res["history"].append(dict(it=0, Q=R["Q_hole_Ls"], Qin=R["Q_inward_Ls"], blister=0.0))
        if P["T"] > 0:   # keep the rigid (prescribed-profile) state: it is the straddle result at this dp
            shutil.copy(os.path.join(self.dir, "result.json"), os.path.join(self.dir, "result_rigid.json"))
            shutil.copy(os.path.join(self.dir, "maps.npz"), os.path.join(self.dir, "maps_rigid.npz"))
            self.membrane_setup()
            h = h0.copy()
            for k in range(1, P["fsi_iters"] + 1):
                pf, _ = self.column_fields(p)
                pf = np.where(np.isnan(pf), 0.0, pf)
                hnew, act, lam = self.membrane_solve(pf, h)
                dh = hnew - h
                lim = P["fsi_maxstep"]
                step = np.clip(P["omega"] * dh, -lim, lim)
                h = np.maximum(h + step, P["hc"])
                self.lam = lam
                self.morph(h)
                rc, t = self.solve(P["fsi_cfd_iters"])
                p, U = self.read_p()
                R = self.report(p, U, f"fsi{k}")
                res_dh = float(np.abs(dh).max() * 1e3)
                self.res["history"].append(dict(it=k, Q=R["Q_hole_Ls"], Qin=R["Q_inward_Ls"],
                                                blister=R["blister_max_mm"], max_dh_mm=res_dh,
                                                Ac=sum(r["A_curtain_mm2"] for r in R["rim"])))
                print(f"[{P['name']}] fsi {k}: Q={R['Q_hole_Ls']:.4f} L/s in={R['Q_inward_Ls']:.4f} "
                      f"blister={R['blister_max_mm']:.3f} mm max|dh|={res_dh:.4f} mm", flush=True)
                if k >= 4 and res_dh < P["fsi_tol_mm"]:
                    break
            self.res["fsi_converged_dh_mm"] = res_dh
            self.res["contact_area_mm2"] = float(act.sum())  # node count, informative
        self.res["wall_s"] = time.time() - t0
        R = self.report(p, U, "final")
        return R


# ---------------------------------------------------------------- campaigns
def base_params(a):
    return dict(root=a.root, keep=a.keep, np=a.np, model="kOmegaSST", d=24e-3, holes=[(0.0, 0.0)], t=0.15e-3,
                profile="flat", h=1e-3, hc=0.05e-3, h1=1e-3, peel_l=7.5e-3, hcap=8e-3,
                pb=300.0, pin=0.0, pout=0.0, x0=-60e-3, x1=60e-3, Ly=60e-3, dx_fine=0.5e-3, dx_coarse=3e-3,
                nzg=8, nzp=10, Hp=16e-3, plen_margin=4e-3, iters=a.iters, T=0.0, fsi_iters=a.fsi_iters,
                fsi_cfd_iters=a.fsi_cfd_iters, omega=0.5, fsi_maxstep=0.3e-3, fsi_tol_mm=0.01, outlet_r=None)


def campaign(name, a):
    B = base_params(a)
    C = []
    def add(**kw):
        P = dict(B); P.update(kw); C.append(P)
    if name == "smoke":
        add(name="smoke", profile="flat", h=2e-3, pb=300, x0=-37e-3, x1=37e-3, Ly=37e-3, outlet_r=36e-3, iters=200)
    elif name == "validate":
        for d in (24e-3, 16e-3):
            for h in (0.5e-3, 2e-3):
                for model in ("kOmegaSST", "laminar"):
                    if d == 16e-3 and model == "laminar":
                        continue
                    ro = d / 2 + 24e-3
                    add(name=f"val_d{d*1e3:g}_h{h*1e3:g}_{model}", d=d, h=h, model=model, pb=300, x0=-ro - 1e-3,
                        x1=ro + 1e-3, Ly=ro + 1e-3, outlet_r=ro)
    elif name == "straddle":
        for d in (24e-3, 16e-3):
            for xc in (-6e-3, 0.0, 6e-3):
                add(name=f"str_d{d*1e3:g}_x{xc*1e3:+g}", d=d, holes=[(xc, 0.0)], profile="peel", pb=900, pin=700, pout=0)
        add(name="str_d24_x+0_lam", d=24e-3, holes=[(0.0, 0.0)], profile="peel", pb=900, pin=700, pout=0, model="laminar")
        add(name="str_d24_x+0_pb400", d=24e-3, holes=[(0.0, 0.0)], profile="peel", pb=400, pin=300, pout=0)
    elif name == "fsi":
        for dpc in (50, 200, 600):
            add(name=f"fsi_d24_x+0_dp{dpc}_T80", d=24e-3, holes=[(0.0, 0.0)], profile="peel", pb=900, pin=900 - dpc,
                pout=0, T=80.0)
    elif name == "fsi_sens":
        add(name="fsi_d24_x+0_dp200_T60", d=24e-3, profile="peel", pb=900, pin=700, T=60.0)
        add(name="fsi_d24_x+0_dp200_T115", d=24e-3, profile="peel", pb=900, pin=700, T=115.0)
        add(name="fsi_d24_x-6_dp200_T80", d=24e-3, holes=[(-6e-3, 0.0)], profile="peel", pb=900, pin=700, T=80.0)
        add(name="fsi_d24_x+6_dp200_T80", d=24e-3, holes=[(6e-3, 0.0)], profile="peel", pb=900, pin=700, T=80.0)
        add(name="fsi_d16_x+0_dp200_T80", d=16e-3, profile="peel", pb=900, pin=700, T=80.0)
        add(name="fsi_contact_d24_dp200_T80", d=24e-3, profile="flat", h=0.05e-3, hc=0.05e-3, pb=900, pin=700,
            pout=700, T=80.0)
    elif name == "pair":
        add(name="pair_flat_d24_h1", d=24e-3, holes=[(0.0, 15e-3)], profile="flat", h=1e-3, pb=300, pin=0, pout=0)
        add(name="single_flat_d24_h1", d=24e-3, holes=[(0.0, 0.0)], profile="flat", h=1e-3, pb=300, pin=0, pout=0)
        add(name="pair_str_d24_x+0", d=24e-3, holes=[(0.0, 15e-3)], profile="peel", pb=900, pin=700, pout=0)
        add(name="pair_fsi_d24_x+0_dp200_T80", d=24e-3, holes=[(0.0, 15e-3)], profile="peel", pb=900, pin=700, T=80.0)
    else:
        raise SystemExit("unknown campaign " + name)
    return C


def run_one(P, copy):
    try:
        R = Case(P).run()
    except Exception as e:  # noqa
        import traceback
        R = dict(case=P["name"], error=repr(e), tb=traceback.format_exc())
    if copy:
        dst = os.path.join(copy, P["name"])
        os.makedirs(dst, exist_ok=True)
        src = os.path.join(os.path.expanduser(P["root"]), P["name"])
        for f in ("result.json", "maps.npz"):
            if os.path.exists(os.path.join(src, f)):
                shutil.copy(os.path.join(src, f), dst)
        if os.path.exists(os.path.join(src, "result_rigid.json")):   # rigid stage -> results/<name>_rigid/
            dr = dst + "_rigid"
            os.makedirs(dr, exist_ok=True)
            shutil.copy(os.path.join(src, "result_rigid.json"), os.path.join(dr, "result.json"))
            shutil.copy(os.path.join(src, "maps_rigid.npz"), os.path.join(dr, "maps.npz"))
        if "error" in R:
            json.dump(R, open(os.path.join(dst, "error.json"), "w"), indent=1)
    short = {k: v for k, v in R.items() if k not in ("params", "history", "rim", "tb")}
    print(json.dumps(short, default=float), flush=True)
    return R


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--campaign", required=True, help="smoke | validate | straddle | fsi | fsi_sens | pair")
    ap.add_argument("--only", default=None, help="comma list of case names to run")
    ap.add_argument("--root", default="~/hovercfd/cfd_3d")
    ap.add_argument("--copy", default="skirt_cfd/cfd_3d/results", help="copy result.json + maps.npz here")
    ap.add_argument("-j", type=int, default=1, help="cases at once")
    ap.add_argument("--np", type=int, default=2, help="MPI ranks per case")
    ap.add_argument("--iters", type=int, default=1500, help="SIMPLE iterations, rigid run")
    ap.add_argument("--fsi-iters", type=int, default=12)
    ap.add_argument("--fsi-cfd-iters", type=int, default=400)
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    cases = campaign(a.campaign, a)
    if a.only:
        keep = set(a.only.split(","))
        cases = [c for c in cases if c["name"] in keep]
    with ThreadPoolExecutor(max_workers=a.j) as ex:
        list(ex.map(lambda P: run_one(P, a.copy), cases))


if __name__ == "__main__":
    main()
