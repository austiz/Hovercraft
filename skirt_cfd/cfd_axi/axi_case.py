#!/usr/bin/env python3
"""
axi_case.py -- axisymmetric (5 degree wedge) OpenFOAM case of the whole cushion,
built on a membrane shape from membrane_axi.py.  Used by fsi_driver.py; can be
run alone on a saved shape.

    (WSL)  bash tools/cfd/of_env.sh python skirt_cfd/cfd_axi/axi_case.py --help
    bash tools/cfd/of_env.sh python skirt_cfd/cfd_axi/axi_case.py --case B1ring --V 11 \\
         --shape shape.json --model kOmegaSST --root ~/hovercfd/cfd_axi --run

Needs the WSL OpenFOAM v2412 env (tools/cfd/of_env.sh): gmsh (python), numpy,
simpleFoam, checkMesh.  Mesh build ~2-5 s; a run of 3000 SIMPLE iterations on
~20-40k cells ~3-10 min serial.

DOMAIN (r, z; floor z = 0; the wedge is +-2.5 deg about the z axis)
  bag   : above the membrane, under the deck ceiling z = H + lip, out to the lip
          inner wall r = R_a; inlet = disc r < r_in on the ceiling (blower port
          as an equal-area disc on the axis).
  lower : everything under / outside the membrane: the thin gap, a donut's inner
          cavity, and the outside air out to r = R_out, up to the deck top.
  membrane: zero-thickness baffle (patches memTop / memBot); the hole ring is an
          annular slot s1..s2 left open (internal faces).  The 0.48 mm rigid pad
          sits under the sheet (r < r_p); its rim is a chamfer from the pad
          underside at r_p to the next membrane node (solid sliver, noted).
  The gap uses the regularised height h_eff = (z + sqrt(z^2 + 4 h_m^2))/2, h_m =
  0.03 mm, so contact leaves a 0.03 mm film (the CFD cannot close a gap).
MESH
  Where the gap h <= z_g (3 mm): structured columns (one per membrane node,
  extra columns so dr <= 0.5 mm), nz cells across with mild wall clustering.
  Everything else: gmsh (Frontal-Delaunay, recombined to quads where it can)
  between fixed boundary nodes.  Own polyMesh writer (prisms + hexes).
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from membrane_axi import RHO, MU, Skirt, case_params, h_eff  # noqa: E402

WEDGE = 2.5          # half angle, deg
R0 = 1e-6            # axis offset (slip wall), as tools/cfd/hole_cd.py
NU = MU / RHO
HDR = "FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n"


# --------------------------------------------------------------------------- 2D mesh
class Mesh2D:
    def __init__(self):
        self.pts = []
        self.cells = []
        self.btag = {}

    def node(self, r, z):
        self.pts.append((float(r), float(z)))
        return len(self.pts) - 1

    def tag(self, a, b, patch, info=None):
        self.btag[(min(a, b), max(a, b))] = (patch, info)


def grow_line(pa, pb, ha, hb, hmax, ratio=1.2):
    """Interior points on the segment pa->pb, sizes growing from ha / hb at the
    ends by `ratio` per cell up to hmax."""
    pa, pb = np.asarray(pa, float), np.asarray(pb, float)
    L = float(np.linalg.norm(pb - pa))
    left, right = [0.0], [L]
    sa, sb = ha, hb
    while True:
        gap = right[-1] - left[-1]
        na, nb = min(sa, hmax), min(sb, hmax)
        if gap <= na + nb:
            n = max(1, int(round(gap / (0.5 * (na + nb)))))
            xs = left + [left[-1] + gap * k / n for k in range(1, n)] + right[::-1]
            break
        if na <= nb:
            left.append(left[-1] + na)
            sa *= ratio
        else:
            right.append(right[-1] - nb)
            sb *= ratio
    return [tuple(pa + (pb - pa) * (v / L)) for v in xs[1:-1]]


def gmsh_polygon(m, ids, hmax, recombine=True, name="poly"):
    """Mesh the closed polygon whose boundary nodes are `ids` (in order, already
    discretised: gmsh adds no boundary nodes).  Appends cells and interior nodes to m."""
    import gmsh
    gmsh.model.add(name)
    xy = np.array([m.pts[i] for i in ids])
    n = len(ids)
    el = np.hypot(*(np.roll(xy, -1, 0) - xy).T)            # edge i: i -> i+1
    lc = 0.5 * (el + np.roll(el, 1))
    tags = [gmsh.model.geo.addPoint(xy[i, 0], xy[i, 1], 0.0, lc[i]) for i in range(n)]
    lines = [gmsh.model.geo.addLine(tags[i], tags[(i + 1) % n]) for i in range(n)]
    loop = gmsh.model.geo.addCurveLoop(lines)
    surf = gmsh.model.geo.addPlaneSurface([loop])
    gmsh.model.geo.synchronize()
    for ln in lines:
        gmsh.model.mesh.setTransfiniteCurve(ln, 2)
    gmsh.option.setNumber("Mesh.MeshSizeMax", hmax)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 1)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
    gmsh.option.setNumber("Mesh.Algorithm", 6)
    if recombine:
        gmsh.model.mesh.setRecombine(2, surf)
        gmsh.option.setNumber("Mesh.RecombinationAlgorithm", 1)
    gmsh.model.mesh.generate(2)
    gmap = {}
    for i, t in enumerate(tags):
        nt, _, _ = gmsh.model.mesh.getNodes(0, t)
        gmap[int(nt[0])] = ids[i]
    nt, co, _ = gmsh.model.mesh.getNodes(2, surf, includeBoundary=False)
    co = np.asarray(co).reshape(-1, 3)
    for t, c in zip(nt, co):
        gmap[int(t)] = m.node(c[0], c[1])
    # any node on curves (should be none)
    nt1, co1, _ = gmsh.model.mesh.getNodes(1, -1, includeBoundary=False)
    if len(nt1):
        raise RuntimeError("gmsh added boundary nodes")
    et, _, en = gmsh.model.mesh.getElements(2, surf)
    nc = 0
    for typ, nodes in zip(et, en):
        k = {2: 3, 3: 4}[int(typ)]
        for c in np.asarray(nodes, int).reshape(-1, k):
            cell = [gmap[int(v)] for v in c]
            p = np.array([m.pts[v] for v in cell])
            a = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
            if a < 0:
                cell = cell[::-1]
            m.cells.append(cell)
            nc += 1
    gmsh.model.remove()
    return nc


def build_mesh(sk, x, opt=None):
    """2D mesh of the r-z half plane for shape x.  Returns (Mesh2D, meta)."""
    o = dict(z_g=3.0e-3, nz=10, dx_gap=0.5e-3, R_out=0.30, h_bag=4e-3, h_out=6e-3,
             ratio=1.2, recombine=True)
    o.update(opt or {})
    P = sk.P
    r, z, z_pad, H = sk.unpack(x)
    hm, t = P["h_m"], P["t_pad"]
    N, ip, i1, i2 = sk.N, sk.ip, sk.i1, sk.i2
    assert sk.s1 > P["r_p"] + 1e-4, "slot must lie outside the pad"
    ze = h_eff(z, hm)
    zp = float(h_eff(z_pad, hm))
    rU = r.copy()
    rU[0] = R0
    zU = ze.copy()
    zU[: ip + 1] = zp + t
    zU[N] = H
    rL, zL = rU.copy(), zU.copy()
    zL[: ip + 1] = zp
    lip_top = H + P["lip"]
    m = Mesh2D()
    smid = sk.smid
    # ---- lower polyline L (refined in the gap)
    Lid, Lr, Lz, Lseg = [], [], [], []      # Lseg[k] = (elem, s_mid) of segment k -> k+1
    mem2L = {}
    slot_ids = {}
    for e in range(N + 1):
        if i1 <= e <= i2:
            nid = m.node(rL[e], zL[e])
            slot_ids[e] = nid
        else:
            nid = m.node(rL[e], zL[e])
        mem2L[e] = len(Lid)
        Lid.append(nid)
        Lr.append(rL[e])
        Lz.append(zL[e])
        if e == N:
            break
        ha, hb = zL[e], zL[e + 1]
        nsub = 1
        if not sk.slot_el[e] and min(ha, hb) <= o["z_g"]:
            nsub = max(1, int(math.ceil(abs(rL[e + 1] - rL[e]) / o["dx_gap"])))
        for k in range(nsub):
            f0, f1 = k / nsub, (k + 1) / nsub
            Lseg.append((e, float(sk.s[e] + (f0 + f1) / 2 * (sk.s[e + 1] - sk.s[e]))))
            if k < nsub - 1:
                Lid.append(m.node(rL[e] + f1 * (rL[e + 1] - rL[e]), zL[e] + f1 * (zL[e + 1] - zL[e])))
                Lr.append(rL[e] + f1 * (rL[e + 1] - rL[e]))
                Lz.append(zL[e] + f1 * (zL[e + 1] - zL[e]))
    Lr, Lz = np.array(Lr), np.array(Lz)
    nL = len(Lid)

    def tagL(k):          # tag L segment k (k -> k+1)
        e, s = Lseg[k]
        if sk.slot_el[e]:
            return
        m.tag(Lid[k], Lid[k + 1], "memBot", ("pad" if e < ip else ("rim" if e == ip else "mem"), s))

    # ---- gap blocks: maximal runs with h <= z_g, r increasing
    inside = Lz <= o["z_g"]
    runs = []
    k = 0
    while k < nL:
        if inside[k]:
            j = k
            while j + 1 < nL and inside[j + 1] and Lr[j + 1] > Lr[j] + 1e-9:
                j += 1
            if j > k:
                runs.append((k, j))
            k = j + 1
        else:
            k += 1
    nz = o["nz"]
    fk = np.arange(nz + 1) / nz
    fk = 0.6 * 0.5 * (1 - np.cos(np.pi * fk)) + 0.4 * fk
    cols = {}
    for (k0, k1) in runs:
        for k in range(k0, k1 + 1):
            c = [m.node(Lr[k], 0.0)] + [m.node(Lr[k], Lz[k] * f) for f in fk[1:-1]] + [Lid[k]]
            cols[k] = c
        for k in range(k0, k1):
            a, b = cols[k], cols[k + 1]
            for q in range(nz):
                m.cells.append([a[q], b[q], b[q + 1], a[q + 1]])
            m.tag(a[0], b[0], "floor", ("floor", 0.5 * (Lr[k] + Lr[k + 1])))
            tagL(k)
        if k0 == 0:
            for q in range(nz):
                m.tag(cols[0][q], cols[0][q + 1], "axis")
    # ---- lower gmsh polygons (between blocks / axis / outer boundary)
    polys = []
    bounds = [(-1, -1)] + runs + [(nL, nL)]
    for bi in range(len(bounds) - 1):
        kprev_end = bounds[bi][1]       # last L index of the left block (or -1: axis)
        knext = bounds[bi + 1][0]       # first L index of the right block (or nL: outer)
        if bi == 0 and runs and runs[0][0] == 0:
            continue                     # first block starts at the axis
        ids = []
        tags_after = []                  # (a, b, patch, info) to tag after ids are fixed

        def add(nid):
            ids.append(nid)
        # start at the floor of the left side
        if kprev_end < 0:
            p0 = m.node(R0, 0.0)
            add(p0)
            left_r, left_h = R0, None
        else:
            add(cols[kprev_end][0])
            left_r = Lr[kprev_end]
        # floor to the right side
        if knext < nL:
            right_floor = cols[knext][0]
            ra = left_r
            rb = Lr[knext]
            ha = (Lz[kprev_end] * (fk[1] - fk[0])) if kprev_end >= 0 else 1e-3
            hb = Lz[knext] * (fk[1] - fk[0])
            for (pr, pz) in grow_line((ra, 0), (rb, 0), ha, hb, o["h_out"], o["ratio"]):
                add(m.node(pr, 0.0))
            add(right_floor)
            for nid in cols[knext][1:]:
                add(nid)
            # membrane backward from knext to kprev_end (or to L index 0)
            kstop = kprev_end if kprev_end >= 0 else 0
            for kk in range(knext - 1, kstop - 1, -1):
                add(Lid[kk])
        else:
            # outer region: floor -> R_out, atmo up, top back to the lip, lip outer wall down
            ha = (Lz[kprev_end] * (fk[1] - fk[0])) if kprev_end >= 0 else 1e-3
            Ro = o["R_out"]
            for (pr, pz) in grow_line((left_r, 0), (Ro, 0), ha, o["h_out"], o["h_out"], o["ratio"]):
                add(m.node(pr, 0.0))
            add(m.node(Ro, 0.0))
            for (pr, pz) in grow_line((Ro, 0), (Ro, lip_top), o["h_out"], o["h_out"], o["h_out"], o["ratio"]):
                add(m.node(Ro, pz))
            add(m.node(Ro, lip_top))
            hl = 0.5e-3
            for (pr, pz) in grow_line((Ro, lip_top), (P["R_a"], lip_top), o["h_out"], hl, o["h_out"], o["ratio"]):
                add(m.node(pr, lip_top))
            add(m.node(P["R_a"], lip_top))
            for (pr, pz) in grow_line((P["R_a"], lip_top), (P["R_a"], H), hl, hl, 2e-3, o["ratio"]):
                add(m.node(P["R_a"], pz))
            kstop = kprev_end if kprev_end >= 0 else 0
            for kk in range(nL - 1, kstop - 1, -1):
                add(Lid[kk])
        if kprev_end >= 0:
            for nid in cols[kprev_end][-2:0:-1]:
                add(nid)
        else:
            # down the axis from (R0, zp) to the start
            for (pr, pz) in grow_line((R0, Lz[0]), (R0, 0.0), 1e-3, 1e-3, o["h_out"], o["ratio"]):
                add(m.node(R0, pz))
        polys.append(("lower%d" % bi, ids))
    # tag the lower polygons' outer edges
    for name, ids in polys:
        n = len(ids)
        for q in range(n):
            a, b = ids[q], ids[(q + 1) % n]
            (ra, za), (rb, zb) = m.pts[a], m.pts[b]
            key = (min(a, b), max(a, b))
            if key in m.btag:
                continue
            if za == 0.0 and zb == 0.0:
                m.tag(a, b, "floor", ("floor", 0.5 * (ra + rb)))
            elif ra == R0 and rb == R0:
                m.tag(a, b, "axis")
            elif abs(ra - o["R_out"]) < 1e-12 and abs(rb - o["R_out"]) < 1e-12:
                m.tag(a, b, "atmo", ("side", 0.5 * (za + zb)))
            elif abs(za - lip_top) < 1e-12 and abs(zb - lip_top) < 1e-12:
                m.tag(a, b, "atmo", ("top", 0.5 * (ra + rb)))
            elif abs(ra - P["R_a"]) < 1e-12 and abs(rb - P["R_a"]) < 1e-12 and za >= H - 1e-12 and zb >= H - 1e-12:
                m.tag(a, b, "deck", ("lipOut", 0.5 * (za + zb)))
    # L segments not inside blocks
    in_block = set()
    for (k0, k1) in runs:
        in_block.update(range(k0, k1))
    for k in range(nL - 1):
        if k not in in_block:
            tagL(k)
    # ---- bag polygon
    Uid = []
    for e in range(N + 1):
        Uid.append(slot_ids[e] if e in slot_ids else m.node(rU[e], zU[e]))
    ids = list(Uid)
    hl = 0.5e-3
    for (pr, pz) in grow_line((P["R_a"], H), (P["R_a"], lip_top), hl, hl, 2e-3, o["ratio"]):
        ids.append(m.node(P["R_a"], pz))
    c0 = m.node(P["R_a"], lip_top)
    ids.append(c0)
    r_in = P["r_in"]
    for (pr, pz) in grow_line((P["R_a"], lip_top), (r_in, lip_top), hl, 1e-3, o["h_bag"], o["ratio"]):
        ids.append(m.node(pr, lip_top))
    ids.append(m.node(r_in, lip_top))
    for (pr, pz) in grow_line((r_in, lip_top), (R0, lip_top), 1e-3, 1e-3, 2e-3, o["ratio"]):
        ids.append(m.node(pr, lip_top))
    ids.append(m.node(R0, lip_top))
    for (pr, pz) in grow_line((R0, lip_top), (R0, zU[0]), 2e-3, 1e-3, o["h_bag"], o["ratio"]):
        ids.append(m.node(R0, pz))
    n = len(ids)
    for q in range(n):
        a, b = ids[q], ids[(q + 1) % n]
        (ra, za), (rb, zb) = m.pts[a], m.pts[b]
        if q < N:
            if not sk.slot_el[q]:
                m.tag(a, b, "memTop", ("pad" if q < ip else "mem", float(smid[q])))
        elif ra == R0 and rb == R0:
            m.tag(a, b, "axis")
        elif abs(za - lip_top) < 1e-12 and abs(zb - lip_top) < 1e-12:
            rm = 0.5 * (ra + rb)
            if rm < r_in:
                m.tag(a, b, "inlet", ("inlet", rm))
            else:
                m.tag(a, b, "deck", ("ceil", rm))
        else:
            m.tag(a, b, "deck", ("lipIn", 0.5 * (za + zb)))
    polys.append(("bag", ids))
    # ---- gmsh
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    ncells = {}
    for name, ids in polys:
        hmax = o["h_bag"] if name == "bag" else o["h_out"]
        ncells[name] = gmsh_polygon(m, ids, hmax, o["recombine"], name)
    gmsh.finalize()
    meta = dict(runs=[(int(a), int(b)) for a, b in runs], ncells=ncells, nL=nL, lip_top=lip_top, H=H,
                z_pad=zp, opt=o)
    return m, meta


# --------------------------------------------------------------------------- polyMesh
PATCH_ORDER = [("inlet", "patch"), ("atmo", "patch"), ("deck", "wall"), ("memTop", "wall"),
               ("memBot", "wall"), ("floor", "wall"), ("axis", "wall"), ("front", "wedge"), ("back", "wedge")]


def write_polymesh(m, cdir):
    a = math.radians(WEDGE)
    pts2 = np.array(m.pts)
    Nn = len(pts2)
    P3 = np.zeros((2 * Nn, 3))
    P3[:Nn, 0] = pts2[:, 0] * math.cos(a)
    P3[:Nn, 1] = pts2[:, 0] * math.sin(a)
    P3[:Nn, 2] = pts2[:, 1]
    P3[Nn:, 0] = pts2[:, 0] * math.cos(a)
    P3[Nn:, 1] = -pts2[:, 0] * math.sin(a)
    P3[Nn:, 2] = pts2[:, 1]
    cells = m.cells
    nc = len(cells)
    cc = np.array([0.5 * (P3[c].mean(0) + P3[[v + Nn for v in c]].mean(0)) for c in cells])
    # edges -> cells
    emap = {}
    for ci, c in enumerate(cells):
        k = len(c)
        for q in range(k):
            a_, b_ = c[q], c[(q + 1) % k]
            emap.setdefault((min(a_, b_), max(a_, b_)), []).append(ci)
    internal = []
    bnd = {p: [] for p, _ in PATCH_ORDER}
    finfo = {p: [] for p, _ in PATCH_ORDER}
    missing = 0
    for e, cs in emap.items():
        f = [e[0], e[1], e[1] + Nn, e[0] + Nn]
        if len(cs) == 2:
            o_, n_ = min(cs), max(cs)
            internal.append((o_, n_, f))
        elif len(cs) == 1:
            tg = m.btag.get(e)
            if tg is None:
                missing += 1
                continue
            bnd[tg[0]].append((cs[0], f))
            finfo[tg[0]].append((cs[0], tg[1]))
        else:
            raise RuntimeError("edge shared by %d cells" % len(cs))
    if missing:
        raise RuntimeError("%d boundary edges without a patch" % missing)
    for ci, c in enumerate(cells):
        bnd["front"].append((ci, list(c)))
        bnd["back"].append((ci, [v + Nn for v in c]))

    def orient(f, owner):
        p = P3[f]
        nrm = np.zeros(3)
        for q in range(len(f)):
            nrm += np.cross(p[q], p[(q + 1) % len(f)])
        if np.dot(nrm, p.mean(0) - cc[owner]) < 0:
            return f[::-1]
        return f

    internal.sort(key=lambda t: (t[0], t[1]))
    faces, owner, neigh = [], [], []
    for o_, n_, f in internal:
        faces.append(orient(f, o_))
        owner.append(o_)
        neigh.append(n_)
    starts = {}
    for p, _ in PATCH_ORDER:
        starts[p] = len(faces)
        for ci, f in bnd[p]:
            faces.append(orient(f, ci))
            owner.append(ci)
    pm = os.path.join(cdir, "constant", "polyMesh")
    os.makedirs(pm, exist_ok=True)
    note = f"note \"nPoints:{2*Nn} nCells:{nc} nFaces:{len(faces)} nInternalFaces:{len(internal)}\";"
    with open(os.path.join(pm, "points"), "w") as fh:
        fh.write(HDR.format(cls="vectorField", obj="points"))
        fh.write(f"{2*Nn}\n(\n" + "\n".join(f"({x:.10g} {y:.10g} {z:.10g})" for x, y, z in P3) + "\n)\n")
    with open(os.path.join(pm, "faces"), "w") as fh:
        fh.write(HDR.format(cls="faceList", obj="faces"))
        fh.write(f"{len(faces)}\n(\n" + "\n".join(f"{len(f)}(" + " ".join(map(str, f)) + ")" for f in faces) + "\n)\n")
    hdr_o = "FoamFile { version 2.0; format ascii; class labelList; " + note + " object %s; }\n"
    with open(os.path.join(pm, "owner"), "w") as fh:
        fh.write(hdr_o % "owner")
        fh.write(f"{len(owner)}\n(\n" + "\n".join(map(str, owner)) + "\n)\n")
    with open(os.path.join(pm, "neighbour"), "w") as fh:
        fh.write(hdr_o % "neighbour")
        fh.write(f"{len(neigh)}\n(\n" + "\n".join(map(str, neigh)) + "\n)\n")
    with open(os.path.join(pm, "boundary"), "w") as fh:
        fh.write(HDR.format(cls="polyBoundaryMesh", obj="boundary"))
        fh.write(f"{len(PATCH_ORDER)}\n(\n")
        for p, typ in PATCH_ORDER:
            fh.write(f"    {p}\n    {{\n        type {typ};\n" + ("        inGroups 1(wall);\n" if typ == "wall" else "")
                     + f"        nFaces {len(bnd[p])};\n        startFace {starts[p]};\n    }}\n")
        fh.write(")\n")
    fmap = {p: dict(owner=[int(c) for c, _ in finfo[p]], info=[i for _, i in finfo[p]])
            for p in ("inlet", "atmo", "deck", "memTop", "memBot", "floor")}
    fmap["nCells"] = nc
    with open(os.path.join(cdir, "facemap.json"), "w") as fh:
        json.dump(fmap, fh)
    return dict(nCells=nc, nPoints=2 * Nn, nFaces=len(faces))


# --------------------------------------------------------------------------- case files
# SIMPLEC for RANS.  Laminar (no eddy viscosity, Re ~ 1e4 in the bag) blew up after
# 1540 iterations with SIMPLEC (GAMG overflow), so it gets plain SIMPLE, heavier relaxation.
SIMPLE_RAS = """SIMPLE
{
    nNonOrthogonalCorrectors 1;
    consistent yes;
    residualControl { p 1e-6; U 1e-7; "(k|omega)" 1e-6; }
}
relaxationFactors { fields { p 1; } equations { U 0.7; "(k|omega)" 0.6; } }
"""
SIMPLE_LAM = """SIMPLE
{
    nNonOrthogonalCorrectors 1;
    consistent no;
    residualControl { p 1e-6; U 1e-7; }
}
relaxationFactors { fields { p 0.3; } equations { U 0.5; } }
"""


def write_case(cdir, p0, model, iters, avg, nproc=1):
    """p0 = inlet total pressure, Pa (gauge).  avg = iterations averaged at the end."""
    pk = p0 / RHO
    walls = ("deck", "memTop", "memBot", "floor")

    def bf(entries):
        return "boundaryField\n{\n" + "".join(f"    {k} {{ {v} }}\n" for k, v in entries) + "}\n"
    U = HDR.format(cls="volVectorField", obj="U") + "dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n" + bf(
        [("inlet", "type pressureInletOutletVelocity; value uniform (0 0 0);"),
         ("atmo", "type pressureInletOutletVelocity; value uniform (0 0 0);")]
        + [(w_, "type noSlip;") for w_ in walls]
        + [("axis", "type slip;"), ("front", "type wedge;"), ("back", "type wedge;")])
    p = HDR.format(cls="volScalarField", obj="p") + "dimensions [0 2 -2 0 0 0 0];\ninternalField uniform 0;\n" + bf(
        [("inlet", f"type totalPressure; p0 uniform {pk:.6g}; value uniform {pk:.6g};"),
         ("atmo", "type totalPressure; p0 uniform 0; value uniform 0;")]
        + [(w_, "type zeroGradient;") for w_ in walls + ("axis",)]
        + [("front", "type wedge;"), ("back", "type wedge;")])
    files = {"0/U": U, "0/p": p}
    if model == "kOmegaSST":
        vref = math.sqrt(2 * max(p0, 1.0) / RHO)
        k = 1.5 * (0.05 * vref) ** 2
        om = math.sqrt(k) / (0.09 ** 0.25 * 0.005)

        def sc(name, dims, val, wallbc):
            return HDR.format(cls="volScalarField", obj=name) + f"dimensions {dims};\ninternalField uniform {val};\n" + bf(
                [("inlet", f"type inletOutlet; inletValue uniform {val}; value uniform {val};"),
                 ("atmo", f"type inletOutlet; inletValue uniform {val}; value uniform {val};")]
                + [(w_, wallbc) for w_ in walls]
                + [("axis", "type zeroGradient;"), ("front", "type wedge;"), ("back", "type wedge;")])
        files["0/k"] = sc("k", "[0 2 -2 0 0 0 0]", f"{k:.4g}", f"type kLowReWallFunction; value uniform {k:.4g};")
        files["0/omega"] = sc("omega", "[0 0 -1 0 0 0 0]", f"{om:.4g}", f"type omegaWallFunction; value uniform {om:.4g};")
        nut = HDR.format(cls="volScalarField", obj="nut") + "dimensions [0 2 -1 0 0 0 0];\ninternalField uniform 0;\n" + bf(
            [("inlet", "type calculated; value uniform 0;"), ("atmo", "type calculated; value uniform 0;")]
            + [(w_, "type nutLowReWallFunction; value uniform 0;") for w_ in walls]
            + [("axis", "type calculated; value uniform 0;"), ("front", "type wedge;"), ("back", "type wedge;")])
        files["0/nut"] = nut
    t0 = max(1, iters - avg)
    files["system/controlDict"] = HDR.format(cls="dictionary", obj="controlDict") + f"""application simpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime {iters};
deltaT 1; writeControl timeStep; writeInterval {iters}; purgeWrite 1;
writeFormat ascii; writePrecision 8; timeFormat general; runTimeModifiable false;
functions
{{
    flowIn  {{ type surfaceFieldValue; libs (fieldFunctionObjects); writeControl timeStep; writeInterval 10;
               log false; writeFields false; regionType patch; name inlet; operation sum; fields (phi); }}
    flowOut {{ type surfaceFieldValue; libs (fieldFunctionObjects); writeControl timeStep; writeInterval 10;
               log false; writeFields false; regionType patch; name atmo; operation sum; fields (phi); }}
    avg {{ type fieldAverage; libs (fieldFunctionObjects); timeStart {t0}; writeControl writeTime;
           fields ( p {{ mean on; prime2Mean off; base iteration; }} U {{ mean on; prime2Mean off; base iteration; }} ); }}
}}
"""
    files["system/fvSchemes"] = HDR.format(cls="dictionary", obj="fvSchemes") + """ddtSchemes { default steadyState; }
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
    files["system/fvSolution"] = HDR.format(cls="dictionary", obj="fvSolution") + """solvers
{
    p { solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0.05; }
    "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.1; }
}
""" + (SIMPLE_LAM if model == "laminar" else SIMPLE_RAS)
    files["system/decomposeParDict"] = HDR.format(cls="dictionary", obj="decomposeParDict") + \
        f"numberOfSubdomains {nproc};\nmethod scotch;\n"
    turb = HDR.format(cls="dictionary", obj="turbulenceProperties")
    turb += "simulationType laminar;\n" if model == "laminar" else \
        f"simulationType RAS;\nRAS {{ RASModel {model}; turbulence on; printCoeffs off; }}\n"
    files["constant/turbulenceProperties"] = turb
    files["constant/momentumTransport"] = turb
    files["constant/transportProperties"] = HDR.format(cls="dictionary", obj="transportProperties") + \
        f"transportModel Newtonian;\nnu {NU:.6g};\n"
    for k_, v in files.items():
        fp = os.path.join(cdir, k_)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w") as fh:
            fh.write(v)


def sh(cmd, cwd, log):
    with open(os.path.join(cwd, log), "w") as f:
        return subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, shell=True,
                              executable="/bin/bash").returncode


def run_case(cdir, nproc=1):
    rc = sh("checkMesh", cdir, "log.checkMesh")
    cm = open(os.path.join(cdir, "log.checkMesh")).read()
    ok = "Mesh OK" in cm
    if nproc > 1:
        sh("decomposePar -force", cdir, "log.decomposePar")
        rc = sh(f'mpirun -np {nproc} -genv LD_PRELOAD "$OF_MPI_PRELOAD" simpleFoam -parallel', cdir, "log.simpleFoam")
        sh("reconstructPar -latestTime", cdir, "log.reconstructPar")
    else:
        rc = sh("simpleFoam", cdir, "log.simpleFoam")
    return dict(mesh_ok=ok, rc=rc, checkMesh_fail=re.findall(r"\*\*\*.*", cm)[:5])


def read_field(path):
    txt = open(path).read()
    mm = re.search(r"internalField\s+nonuniform\s+List<(scalar|vector)>\s*(\d+)\s*\(", txt)
    if not mm:
        mu = re.search(r"internalField\s+uniform\s+([-\d.eE+]+)", txt)
        return float(mu.group(1)) if mu else None
    n = int(mm.group(2))
    body = txt[mm.end():]
    if mm.group(1) == "scalar":
        return np.array(body.split(None, n)[:n], float)
    vals = re.findall(r"\(([^()]*)\)", body[: body.find("\n)") + 2])[:n]
    return np.array([v.split() for v in vals], float)


def series(path):
    out = []
    if os.path.exists(path):
        for line in open(path):
            if line.startswith("#") or not line.strip():
                continue
            q = line.split()
            try:
                out.append((float(q[0]), float(q[1])))
            except ValueError:
                pass
    return out


def read_results(cdir, avg):
    """Q (m^3/s, full circle), pressures (Pa) at the faces of each patch (owner-cell values)."""
    times = [d for d in os.listdir(cdir) if re.fullmatch(r"\d+(\.\d+)?", d) and d != "0"]
    if not times:
        return None
    last = max(times, key=float)
    td = os.path.join(cdir, last)
    pf = os.path.join(td, "pMean") if os.path.exists(os.path.join(td, "pMean")) else os.path.join(td, "p")
    pc = read_field(pf) * RHO
    fmap = json.load(open(os.path.join(cdir, "facemap.json")))
    scale = 360.0 / (2 * WEDGE)

    def fo(name):
        for root, _, files in os.walk(os.path.join(cdir, "postProcessing", name)):
            for fn in files:
                if fn.endswith(".dat"):
                    return series(os.path.join(root, fn))
        return []
    si, so = fo("flowIn"), fo("flowOut")
    it_end = si[-1][0] if si else 0
    tail = [v for i_, v in si if i_ >= it_end - avg] or [0.0]
    tail_o = [v for i_, v in so if i_ >= it_end - avg] or [0.0]
    Qin = -float(np.mean(tail)) * scale
    Qout = float(np.mean(tail_o)) * scale
    # drift: mean of the last quarter of the window against the first quarter
    q4 = max(1, len(tail) // 4)
    drift = float((np.mean(tail[-q4:]) - np.mean(tail[:q4])) / (abs(np.mean(tail)) + 1e-30))
    logt = open(os.path.join(cdir, "log.simpleFoam")).read() if os.path.exists(os.path.join(cdir, "log.simpleFoam")) else ""
    res = dict(time=last, iters=int(float(last)), Q=Qin, Q_out=Qout, Q_drift=drift,
               Q_series=[(i_, -v * scale) for i_, v in si[::10]],
               converged="SIMPLE solution converged" in logt, pfield=os.path.basename(pf))
    for pname in ("memTop", "memBot", "deck", "floor", "inlet"):
        own = np.array(fmap[pname]["owner"], int)
        info = fmap[pname]["info"]
        res[pname] = dict(kind=[i[0] if i else None for i in info], x=[i[1] if i else None for i in info],
                          p=pc[own].tolist() if len(own) else [])
    return res


# --------------------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default="B1ring")
    ap.add_argument("--V", type=float, default=11.0)
    ap.add_argument("--shape", help="JSON with 'x' from membrane_axi.py --json (default: solve the reduced model)")
    ap.add_argument("--model", default="kOmegaSST", help="kOmegaSST | laminar")
    ap.add_argument("--root", default="~/hovercfd/cfd_axi")
    ap.add_argument("--name", default=None)
    ap.add_argument("--p0", type=float, default=None, help="inlet total pressure, Pa (default: reduced p_b + inlet dynamic head)")
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--avg", type=int, default=800)
    ap.add_argument("--nproc", type=int, default=1)
    ap.add_argument("--run", action="store_true", help="also run checkMesh + simpleFoam and print Q")
    a = ap.parse_args()
    P = case_params(a.case, a.V)
    sk = Skirt(P)
    if a.shape:
        x = np.array(json.load(open(a.shape))["x"])
    else:
        from membrane_axi import run_reduced
        sk, r = run_reduced(P, sk=sk)
        x = r.x
    r_, z_, zp_, H_ = sk.unpack(x)
    fl = sk.flow(r_, z_, zp_)
    p0 = a.p0 if a.p0 is not None else fl["p_b"] + 0.5 * RHO * (fl["Q"] / (math.pi * P["r_in"] ** 2)) ** 2
    name = a.name or f"{a.case}_V{a.V:g}_{a.model}"
    cdir = os.path.join(os.path.expanduser(a.root), name)
    if os.path.isdir(cdir):
        shutil.rmtree(cdir)
    os.makedirs(cdir)
    m, meta = build_mesh(sk, x)
    info = write_polymesh(m, cdir)
    write_case(cdir, p0, a.model, a.iters, a.avg, a.nproc)
    print(json.dumps(dict(case_dir=cdir, p0=p0, **info, **{k: meta[k] for k in ("runs", "ncells")})))
    if a.run:
        rr = run_case(cdir, a.nproc)
        res = read_results(cdir, a.avg)
        print(json.dumps(dict(run=rr, Q_Ls=res["Q"] * 1e3 if res else None, iters=res and res["iters"])))


if __name__ == "__main__":
    main()
