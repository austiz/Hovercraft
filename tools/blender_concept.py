"""blender_concept.py: the all-printed, sheetless cushion concept, built in Blender.

    "%USERPROFILE%\\Tools\\blender-5.3.0-windows-x64\\blender.exe" -b --factory-startup ^
        --python tools/blender_concept.py -- --out concept [--render] [--samples 96]

CONCEPT, not the race build: nothing in hovercraft_parts.scad uses it.  It
answers "can the cushion be all printed, no plastic sheet?" with the design
tools/cushion_sim.py favours:

  * four identical PLA cells (`cell_quarter`, print x4): each quarter is its
    own sealed cushion cell, a skin with a rim wall all round and an
    isogrid of ribs.  The quarter is symmetric about its diagonal, so the
    mirror image equals the 90-degree rotation: one STL makes all four.
  * one PLA manifold cap (`manifold_cap`): the blower blows into it, and it
    feeds each cell through its own d28 orifice in the skin.  The orifices
    are what give tilt stiffness (a single open plenum has none:
    cushion_sim.py).
  * four TPU 95A lip rings (`tpu_lip`, print x4): a clip that snaps over a
    bead round each quarter's wall and a 0.6 mm flap hanging 12 mm below
    it.  The flap tip makes the ~1 mm air gap; a bump or the ramp's 4 mm
    drop bends the flap instead of hitting the rigid rim.

Units mm.  Each part is built in its print orientation (quarter: skin on
the bed; lip: upright; cap: top plate on the bed), exported to
<out>/stl/, then copied into an assembly for the renders in <out>/render/.
"""
import bpy, bmesh, math, sys, os, argparse
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--out", default="concept")
ap.add_argument("--render", action="store_true")
ap.add_argument("--samples", type=int, default=96)
ARGS = ap.parse_args(argv)

# ------- quarter (one cushion cell); print coords: skin on the bed at z=0,
#         rim grows up (+z = toward the floor in use)
S = 190.0          # quarter side; two quarters + seam = 383.5 deck (rule 3a: 400 box)
SEAM = 3.5         # gap between quarters = the two TPU clips squeezed between keels
R_OUT = 24.0       # outer corner radius of the deck
R_SMALL = 0.2      # "sharp" corners (kept >0 so every outline has the same vertex count)
NARC = 10          # points per corner arc
T_SKIN = 0.76      # 3 layers at 0.20 + 2 x 0.28: printed solid on the bed, airtight
H = 14.0           # skin to the rim's foot; shallow = small cell volume (no pneumatic hammer)
WALL = 1.2         # rim wall, 3 lines of 0.4
FOOT = 4.0         # inward foot at the rim's end, stiffens the wall's free edge
FOOT_T = 1.2
RIB_T = 0.8        # isogrid ribs, 2 lines
RIB_H = 8.0
RIB_PITCH = 50.0
RIB_ANG = (15.0, 75.0, 135.0)  # symmetric about the diagonal (15<->75, 135<->135)
ORI_D = 28.0       # cell orifice: cushion_sim.py sweep, d26-30 trades gap for stiffness
ORI_C = 24.0       # orifice centre (x = y), under the manifold cap
BOSS_D = 10.0      # cap screw boss (M4 x 12 self-tap into PILOT_D)
BOSS_C = 50.0
BOSS_H = 10.0
PILOT_D = 3.3
BOLT_X = (95.0, 160.0)  # quarter-to-quarter M3 bolts through the keels
BOLT_D = 3.6       # horizontal hole: prints ~0.4 small, so 3.6 for an M3 clearance
BOLT_Z = 3.0
PAD_W, PAD_IN, PAD_TOP = 12.0, 4.0, 5.8   # bolt pad: along the keel, into the cell, height
BEAD_Z = H - 4.0   # snap bead for the lip clip, 45-degree faces (prints without support)
BEAD = 0.6

# ------- TPU lip ring (print upright, TPU 95A, external spool)
LIP_CLR = 0.15
LIP_CLIP = 1.2     # clip wall over the rim
LIP_OVER = 8.0     # clip overlaps the rim wall this far
LIP_FLAP = 0.6     # flap thickness: 4 mm of bend needs < 1 N on a 50 mm bump, pressure bends it ~0.3 mm
LIP_EXT = 12.0     # flap below the foot
HOVER = 1.0        # hover gap at the flap tip (cushion_sim.py: ~1.0-1.3 mm)

# ------- manifold cap (print top plate on the bed)
CAP_IN = 43.0      # inner half-width: covers the four orifices (ORI_C + ORI_D/2 + ~SEAM/2 = 39.8)
CAP_WALL = 2.0
CAP_H = 20.0
CAP_TOP = 2.4
CAP_R = 8.0
FLANGE = 58.0      # flange half-width; holes at the bosses
FLANGE_T = 3.0
PORT = (61.0, 29.0)   # blower outlet port (the deck's BFB1212GH port, ENGINEERING_CHECK 8.7)
CAP_HOLE = 4.5
CHAMF_SHELL = 1.6  # the flange's 45-degree chamfer is a shell, not solid (solid was 91 g)

EPS = 0.02
PLA, TPU = 1.24, 1.21   # g/cm3


# ======================================================== mesh helpers
def outline(d, s=S, r_out=R_OUT):
    """Quarter outline offset inward by d (negative = outward), CCW, 4*NARC pts.
    Corners: (0,0) keel/keel, (s,0) rim/keel, (s,s) rounded rim, (0,s) keel/rim."""
    x0, y0, x1, y1 = d, d, s - d, s - d
    rs = R_SMALL - min(d, 0)
    r = [rs, rs, max(r_out - d, rs), rs]
    cs = [(x0 + r[0], y0 + r[0], 180), (x1 - r[1], y0 + r[1], 270),
          (x1 - r[2], y1 - r[2], 0), (x0 + r[3], y1 - r[3], 90)]
    pts = []
    for (cx, cy, a0), rr in zip(cs, r):
        for i in range(NARC):
            a = math.radians(a0 + 90 * i / (NARC - 1))
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def rrect(hx, hy, r, n=NARC):
    """Centred rounded rectangle, CCW."""
    pts = []
    for cx, cy, a0 in ((hx - r, hy - r, 0), (-hx + r, hy - r, 90),
                       (-hx + r, -hy + r, 180), (hx - r, -hy + r, 270)):
        for i in range(n):
            a = math.radians(a0 + 90 * i / (n - 1))
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def circle(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n))
            for i in range(n)]


def make_obj(name, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def prism(name, poly, z0, z1):
    n = len(poly)
    v = [(x, y, z0) for x, y in poly] + [(x, y, z1) for x, y in poly]
    f = [list(range(n))[::-1], list(range(n, 2 * n))]
    f += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return make_obj(name, v, f)


def ring(name, sections, outl=outline):
    """Closed ring solid lofted through (z, d_out, d_in) sections."""
    v, f = [], []
    n = len(outl(0))
    for z, dout, din in sections:
        v += [(x, y, z) for x, y in outl(dout)]
        v += [(x, y, z) for x, y in outl(din)]
    m = len(sections)
    O = lambda k, i: 2 * n * k + (i % n)
    I = lambda k, i: 2 * n * k + n + (i % n)
    for k in range(m - 1):
        for i in range(n):
            f.append([O(k, i), O(k, i + 1), O(k + 1, i + 1), O(k + 1, i)])
            f.append([I(k, i), I(k + 1, i), I(k + 1, i + 1), I(k, i + 1)])
    for i in range(n):
        f.append([O(0, i), I(0, i), I(0, i + 1), O(0, i + 1)])
        f.append([O(m - 1, i), O(m - 1, i + 1), I(m - 1, i + 1), I(m - 1, i)])
    return make_obj(name, v, f)


def xz_prism(name, poly_xz, y0, y1):
    """Polygon in the XZ plane extruded along Y (for horizontal holes)."""
    n = len(poly_xz)
    v = [(x, y0, z) for x, z in poly_xz] + [(x, y1, z) for x, z in poly_xz]
    f = [list(range(n)), list(range(n, 2 * n))[::-1]]
    f += [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)]
    return make_obj(name, v, f)


def teardrop_xz(cx, cz, r, n=32):
    """Hole profile with a 45-degree point up (+z): prints without support."""
    pts = []
    for i in range(n + 1):
        a = math.radians(135) + (math.radians(405) - math.radians(135)) * i / n
        pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    pts.append((cx, cz + r * math.sqrt(2)))
    return pts


def boolean(target, others, op):
    coll = bpy.data.collections.new("ops")
    bpy.context.scene.collection.children.link(coll)
    for o in others:
        for c in o.users_collection:
            c.objects.unlink(o)
        coll.objects.link(o)
    last = None
    for solver in ("MANIFOLD", "EXACT"):
        try:
            m = target.modifiers.new("B", 'BOOLEAN')
            m.operation = op; m.operand_type = 'COLLECTION'; m.collection = coll
            m.solver = solver
        except TypeError as e:  # solver not available in this build
            target.modifiers.clear(); last = e; continue
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(target.evaluated_get(dg))
        target.modifiers.clear()
        if len(me.polygons) > 0:
            old = target.data; target.data = me; bpy.data.meshes.remove(old)
            break
        bpy.data.meshes.remove(me); last = f"{solver} gave an empty mesh"
    else:
        raise RuntimeError(f"boolean {op} on {target.name} failed: {last}")
    for o in list(coll.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
    return target


def check(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bad = sum(1 for e in bm.edges if not e.is_manifold)
    vol = bm.calc_volume(signed=False)
    bm.free()
    xs = [v.co for v in ob.data.vertices]
    lo = Vector((min(c.x for c in xs), min(c.y for c in xs), min(c.z for c in xs)))
    hi = Vector((max(c.x for c in xs), max(c.y for c in xs), max(c.z for c in xs)))
    return bad, vol, lo, hi


# ======================================================== parts
def build_quarter():
    q = prism("cell_quarter", outline(0), 0, T_SKIN)
    adds = [ring("rim", [(T_SKIN / 2, 0, WALL),
                         (H - FOOT_T - (FOOT - WALL), 0, WALL),
                         (H - FOOT_T, 0, FOOT), (H, 0, FOOT)]),
            ring("bead", [(BEAD_Z - BEAD - 0.1, 0.1, WALL / 2),
                          (BEAD_Z, -BEAD, WALL / 2),
                          (BEAD_Z + BEAD + 0.1, 0.1, WALL / 2)])]
    # isogrid ribs, clipped to the cell and kept off the orifice
    ribs = []
    L = 3 * S
    for ang in RIB_ANG:
        a = math.radians(ang); t = (math.cos(a), math.sin(a)); nrm = (-t[1], t[0])
        for k in range(-12, 13):
            c = (k * RIB_PITCH * nrm[0], k * RIB_PITCH * nrm[1])
            p = [(c[0] + sx * L * t[0] + sy * RIB_T / 2 * nrm[0],
                  c[1] + sx * L * t[1] + sy * RIB_T / 2 * nrm[1])
                 for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            ribs.append(prism(f"rib{ang}_{k}", p, T_SKIN / 2, T_SKIN + RIB_H))
    rib = ribs.pop()
    boolean(rib, ribs, 'UNION')
    boolean(rib, [prism("cellclip", outline(WALL - 0.3), 0, H)], 'INTERSECT')
    boolean(rib, [prism("orikeep", circle(ORI_C, ORI_C, ORI_D / 2 + 5), -1, H + 1)], 'DIFFERENCE')
    adds.append(rib)
    adds.append(prism("boss", circle(BOSS_C, BOSS_C, BOSS_D / 2), T_SKIN / 2, BOSS_H))
    for xb in BOLT_X:   # pads on both keels (y=0 face and x=0 face), out to the seam's mid-plane
        adds.append(prism(f"padY{xb}", [(xb - PAD_W / 2, -SEAM / 2), (xb + PAD_W / 2, -SEAM / 2),
                                         (xb + PAD_W / 2, WALL + PAD_IN), (xb - PAD_W / 2, WALL + PAD_IN)],
                          T_SKIN / 2, PAD_TOP))
        adds.append(prism(f"padX{xb}", [(-SEAM / 2, xb - PAD_W / 2), (WALL + PAD_IN, xb - PAD_W / 2),
                                         (WALL + PAD_IN, xb + PAD_W / 2), (-SEAM / 2, xb + PAD_W / 2)],
                          T_SKIN / 2, PAD_TOP))
    boolean(q, adds, 'UNION')
    cuts = [prism("orifice", circle(ORI_C, ORI_C, ORI_D / 2), -1, H + 1),
            prism("pilot", circle(BOSS_C, BOSS_C, PILOT_D / 2, 24), -1, BOSS_H - 1.5)]
    for xb in BOLT_X:
        cuts.append(xz_prism(f"holeY{xb}", teardrop_xz(xb, BOLT_Z, BOLT_D / 2), -SEAM, WALL + PAD_IN + 1))
        h = xz_prism(f"holeX{xb}", teardrop_xz(xb, BOLT_Z, BOLT_D / 2), -SEAM, WALL + PAD_IN + 1)
        # swap x<->y: mirror across the diagonal (keeps the point up)
        h.data.transform(Matrix(((0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))))
        h.data.flip_normals()
        cuts.append(h)
    boolean(q, cuts, 'DIFFERENCE')
    return q


def build_lip():
    c, gz = LIP_CLR, BEAD + 0.15 + 0.1
    z0 = H - LIP_OVER
    secs = [(z0, -(c + LIP_CLIP), -c),
            (BEAD_Z - gz, -(c + LIP_CLIP), -c),
            (BEAD_Z, -(c + LIP_CLIP), -(BEAD + c)),
            (BEAD_Z + gz, -(c + LIP_CLIP), -c),
            (H + 0.6, -(c + LIP_CLIP), -c),
            (H + 0.6 + (LIP_CLIP - LIP_FLAP), -(c + LIP_FLAP), -c),
            (H + LIP_EXT, -(c + LIP_FLAP), -c)]
    lip = ring("tpu_lip", secs)
    return lip, z0


def build_cap():
    rr = lambda d: rrect(CAP_IN + CAP_WALL - d, CAP_IN + CAP_WALL - d, max(CAP_R - d, 0.5))
    fl = lambda d: rrect(FLANGE - d, FLANGE - d, max(CAP_R - d, 0.5))
    nlo, nhi = len(rr(0)), len(fl(0))
    assert nlo == nhi
    top = prism("manifold_cap", rr(0), 0, CAP_TOP)
    wall = ring("capwall", [(CAP_TOP / 2, 0, CAP_WALL), (CAP_H, 0, CAP_WALL)], outl=rr)
    # flange: 45-degree chamfer out from the wall, then flat (print: top plate on the bed)
    w = CAP_IN + CAP_WALL
    ch = FLANGE - w
    flange = make_flange(w, ch)
    boolean(top, [wall, flange], 'UNION')
    # hollow the chamfer to a CHAMF_SHELL skin: the void's roof is a short bridge under the flange
    zc0 = CAP_H - FLANGE_T - ch
    sh = CHAMF_SHELL * math.sqrt(2)
    half = lambda h: rrect(h, h, max(CAP_R + (h - w), 0.5))
    void = ring("void", [(zc0 + sh + 0.5, w + 0.5, w - 0.01),
                         (CAP_H - FLANGE_T, FLANGE - sh, w - 0.01)], outl=half)
    cuts = [void, prism("port", rrect(PORT[0] / 2, PORT[1] / 2, 1.0), -1, CAP_TOP + 1)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = (sx * (BOSS_C + SEAM / 2), sy * (BOSS_C + SEAM / 2))
            cuts.append(prism("caphole", circle(p[0], p[1], CAP_HOLE / 2, 24), -1, CAP_H + 1))
    boolean(top, cuts, 'DIFFERENCE')
    return top


def make_flange(w, ch):
    # outer loop grows from the wall (w) to FLANGE over a 45-degree chamfer
    zc0 = CAP_H - FLANGE_T - ch
    def loop(half):
        return rrect(half, half, max(CAP_R + (half - w), 0.5))
    secs = [(zc0, w - 0.05), (CAP_H - FLANGE_T, FLANGE), (CAP_H, FLANGE)]
    inner = CAP_IN + CAP_WALL / 2
    n = len(loop(w))
    v, f = [], []
    for z, half in secs:
        v += [(x, y, z) for x, y in loop(half)]
        v += [(x, y, z) for x, y in rrect(inner, inner, max(CAP_R - CAP_WALL / 2, 0.5))]
    m = len(secs)
    O = lambda k, i: 2 * n * k + (i % n)
    I = lambda k, i: 2 * n * k + n + (i % n)
    for k in range(m - 1):
        for i in range(n):
            f.append([O(k, i), O(k, i + 1), O(k + 1, i + 1), O(k + 1, i)])
            f.append([I(k, i), I(k + 1, i), I(k + 1, i + 1), I(k, i + 1)])
    for i in range(n):
        f.append([O(0, i), I(0, i), I(0, i + 1), O(0, i + 1)])
        f.append([O(m - 1, i), O(m - 1, i + 1), I(m - 1, i + 1), I(m - 1, i)])
    return make_obj("flange", v, f)


# ======================================================== export + report
def export_stl(ob, path):
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.wm.stl_export(filepath=path, export_selected_objects=True, ascii_format=False,
                          apply_modifiers=True, global_scale=1.0)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 0.001
    sc.unit_settings.length_unit = 'MILLIMETERS'

    out = os.path.abspath(ARGS.out)
    os.makedirs(os.path.join(out, "stl"), exist_ok=True)

    q = build_quarter()
    lip, lip_z0 = build_lip()
    cap = build_cap()

    lip_print = lip.copy(); lip_print.data = lip.data.copy(); lip_print.name = "tpu_lip_print"
    sc.collection.objects.link(lip_print)
    lip_print.data.transform(Matrix.Translation((0, 0, -lip_z0)))

    print("\nPART            non-manifold  volume cm3   g      bbox mm (x y z)        z-min")
    total = {}
    for ob, rho, name in ((q, PLA, "cell_quarter"), (lip_print, TPU, "tpu_lip"), (cap, PLA, "manifold_cap")):
        bad, vol, lo, hi = check(ob)
        g = vol / 1000 * rho
        total[name] = g
        size = hi - lo
        print(f"{name:15s} {bad:6d}        {vol/1000:7.1f}   {g:6.1f}   "
              f"{size.x:6.1f} {size.y:6.1f} {size.z:5.1f}   {lo.z:6.2f}")
        assert bad == 0, f"{name} is not manifold"
        assert abs(lo.z) < 1e-3, f"{name} does not sit at z=0"
        assert size.x <= 256 and size.y <= 256 and size.z <= 256, f"{name} does not fit the P1S bed"
        export_stl(ob, os.path.join(out, "stl", f"{name}.stl"))
    deck = 2 * S + SEAM + 2 * (LIP_CLR + LIP_CLIP)
    print(f"\nprinted mass (solid, 4 quarters + 4 lips + cap): "
          f"{4 * total['cell_quarter'] + 4 * total['tpu_lip'] + total['manifold_cap']:.0f} g"
          f"  (today: bdeck 224 g + sheet skirt and pad 44 g)")
    print(f"deck over the lips: {deck:.1f} mm square (rule 3a box 400)")
    assert deck < 400 - 6, "no room for the flaps to bow out"
    lip_print.hide_render = True; lip_print.hide_set(True)

    if ARGS.render:
        render_all(q, lip, cap, out)


# ======================================================== assembly + renders
def mat(name, rgb, rough=0.45):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    return m


def place(src, name, M, material):
    ob = bpy.data.objects.new(name, src.data)
    ob.matrix_world = M
    bpy.context.scene.collection.objects.link(ob)
    if not ob.data.materials:
        ob.data.materials.append(material)
    return ob


def box(name, c, size, material):
    hx, hy, hz = (s / 2 for s in size)
    ob = prism(name, [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)], -hz, hz)
    ob.location = c; ob.data.materials.append(material)
    return ob


def render_all(q, lip, cap, out):
    sc = bpy.context.scene
    os.makedirs(os.path.join(out, "render"), exist_ok=True)
    for ob in (q, lip, cap):
        ob.hide_render = True; ob.hide_set(True)
    m_pla = mat("PLA", (0.78, 0.80, 0.84)); m_tpu = mat("TPU", (0.05, 0.05, 0.06), 0.7)
    m_cap = mat("cap", (0.95, 0.45, 0.10)); m_fan = mat("fan", (0.12, 0.12, 0.13))
    m_pack = mat("pack", (0.15, 0.35, 0.75)); m_wood = mat("wood", (0.75, 0.55, 0.30))
    m_floor = mat("floor", (0.55, 0.56, 0.58), 0.8)

    top_z = H + LIP_EXT + HOVER        # skin's top face above the floor
    flip = Matrix.Rotation(math.pi, 4, 'X')
    parts = []
    for k in range(4):
        R = Matrix.Rotation(k * math.pi / 2, 4, 'Z')
        M = R @ Matrix.Translation((0, 0, top_z)) @ flip @ Matrix.Translation((SEAM / 2, SEAM / 2, 0))
        parts.append(place(q, f"Q{k}", M, m_pla))
        parts.append(place(lip, f"L{k}", M, m_tpu))
    parts.append(place(cap, "cap", Matrix.Translation((0, 0, top_z + CAP_H)) @ flip, m_cap))
    cap_top = top_z + CAP_H
    mock = [box("blower", (0, 0, cap_top + 60), (32, 120, 120), m_fan),
            box("thrust_fan", (-150, 0, top_z + 46), (38, 92, 92), m_fan),
            box("pack_a", (90, 110, top_z + 15), (75, 58, 30), m_pack),
            box("pack_b", (-70, -110, top_z + 15), (75, 58, 30), m_pack)]
    dw = prism("dowel", circle(0, 0, 3.2, 24), 0, 210 - top_z)
    dw.location = (175, 0, top_z); dw.data.materials.append(m_wood)
    mock.append(dw)
    floor = box("floor", (0, 0, -0.5), (2400, 2400, 1), m_floor)

    world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.92, 0.95, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    sun = bpy.data.lights.new("sun", 'SUN'); sun.energy = 3.0; sun.angle = math.radians(8)
    so = bpy.data.objects.new("sun", sun); so.rotation_euler = (math.radians(40), math.radians(15), math.radians(35))
    sc.collection.objects.link(so)

    sc.render.engine = 'CYCLES'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        for dt in ('OPTIX', 'CUDA'):
            prefs.compute_device_type = dt; prefs.get_devices()
            if any(d.type == dt for d in prefs.devices):
                break
        for d in prefs.devices:
            d.use = d.type != 'CPU'
        sc.cycles.device = 'GPU'
    except Exception as e:
        print("GPU not available, rendering on CPU:", e)
    sc.cycles.samples = ARGS.samples
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.render.film_transparent = False

    cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 50; cam_d.clip_end = 20000; cam_d.clip_start = 5
    cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam

    def shoot(name, loc, target, hide=()):
        cam.location = loc
        d = Vector(target) - Vector(loc)
        cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        for o in hide: o.hide_render = True
        sc.render.filepath = os.path.join(out, "render", name + ".png")
        bpy.ops.render.render(write_still=True)
        for o in hide: o.hide_render = False
        print("rendered", sc.render.filepath)

    shoot("01_iso", (820, -900, 620), (0, 0, 40))
    shoot("02_underside", (700, -760, -420), (0, 0, 10), hide=[floor] + mock)
    # section through two orifices and the cap: cut away everything at y < ORI_C + SEAM/2
    ycut = ORI_C + SEAM / 2
    for o in parts:
        o.data = o.data.copy()
        o.data.transform(o.matrix_world); o.matrix_world = Matrix()
        ys = [v.co.y for v in o.data.vertices]
        if max(ys) <= ycut:          # wholly on the cut-away side
            o.hide_render = True; continue
        if min(ys) >= ycut:
            continue
        cutter = prism("cut", [(-400, -400), (400, -400), (400, ycut), (-400, ycut)], -50, 400)
        boolean(o, [cutter], 'DIFFERENCE')
    shoot("03_section", (120, -520, 60), (120, ycut, 20), hide=mock)
    shoot("04_section_rim", (300, -260, 25), (178, ycut, 18), hide=mock)


main()
