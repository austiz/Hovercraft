"""run_corner.py -- would corner clips inside the skirt help or hurt?  (asked 2026-12-05)

The 3-D sheet model (../shootout_com0/skirt3d_sc.py, imported unchanged) finds all of the tied
skirt's floor contact at its four corners.  The idea tested here: a printed clip under each deck
corner, inside the bag, that shapes the corner of the bubble.  Three ways such a clip can act:

  former  (E..)  INSIDE the bag: a rounded body fixed to the deck that the film drapes over; it
                 can only PUSH the film outward.  Modelled as an ellipsoid under the ridge's corner
                 arc, horizontal semi-axis a (the number in the name), vertical semi-axis 21 mm,
                 centre 21 mm below the ridge: it starts at the ridge, is widest half way down the
                 bag and ends 42 mm below the lip (8 to 10 mm off the floor in flight).
  helper  (S..)  the same, short ("just a lil helper clip", the user, same day): vertical semi-axis
                 12 mm, so it ends 24 mm below the lip, half way down the bag.  O4h12 is the short
                 outside one.
  guard   (O..)  OUTSIDE the bag (the user's second idea): a wall that wraps the corner, b mm
                 outside the ridge line (the number after O), reaching h mm down from the lip (the
                 number after h) and 30 mm along each side.  The bag presses the film against it;
                 it can only hold the corner's bulge IN.
                 Both are frictionless penalty contacts with the reaction applied to the deck,
                 patched in here (ClipModel); the solver file is not edited.
  cut     (C5)   no part at all: the sheet's corners cut 5 mm tighter on the diagonal, which takes
                 the same slack out of the corner as a mild former does.
  tether  (T..)  the film fastened to a short post at the corner: it can only PULL the film up.
                 The solver's own tension-only tie, from the rib bottom to the film point just
                 inside the corner land, length L (the number in the name).
  foot           a clip long enough to reach the floor.  NOT run: the film solver has no rigid
                 foot.  analyse.py estimates it from the control's ride heights and stiffness.

Every case is the race skirt as drawn (run_stress.pil: pad on the four pillars, 6 x D25 on r 95),
in two conditions that balanced in the stress batches: 11.0 V at 2600 g and 9.9 V at 2466 g.
The control (no clip) is re-run here so that every row comes from the same code path.

python run_corner.py --list
python run_corner.py --all --jobs 12        (each case in its own process; skips finished ones)
python run_corner.py --cases a,b
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
STRESS = os.path.abspath(os.path.join(HERE, "..", "stress"))
sys.path.insert(0, STRESS)
import run_stress as RS  # noqa: E402  (adds ../shootout_com0 to sys.path)

RES = os.path.join(HERE, "results")
LOGS = os.path.join(RES, "logs")
WALL_CAP_S = int(os.environ.get("CORNER_WALL_S", 70 * 60))
BUDGET_S = int(os.environ.get("CORNER_BUDGET_S", 50 * 60))

# ridge corner arc centre in the solver / .scad frame (x right, y forward), mm.  SKIRT_SPEC.md gives
# the sheet's corner arc centre as (x 145.7, y 150.8) in its own frame, which is (150.8, 145.7) here.
CORNER = (150.8, 145.7)
Z_RIDGE = -10.84            # mm, deck frame: ridge bottom = rib bottoms (the solver's Z_ATT)
R_RIDGE = 11.6              # mm, the ridge's corner radius about CORNER (its diagonal point is (159.0, 153.97))
E_B = 21.0                  # mm, tall former's vertical semi-axis = its centre's drop below the ridge (it starts at the ridge)
S_B = 12.0                  # mm, the same for the short "little helper" former: it ends 24 mm below the lip
G_WING = 30.0               # mm, guard reach along each side from the corner arc's centre
T_PT = (142.0, 137.0)       # mm, tether point on the flat sheet: just inside the corner land
SIGNS = ((1, 1), (-1, 1), (-1, -1), (1, -1))      # FR, FL, BL, BR

# the two conditions: (V, W g, com, root of the stress batch's balanced run)
COND = {"11.0V_2600g": (11.0, 2600, RS.COM0, 372.0),
        "9.9V_2466g": (9.9, 2466, RS.COM_REB, 327.0)}


def formers(a, b=E_B):
    """ellipsoids that start at the ridge: horizontal semi-axis a, vertical semi-axis b, centre b below the ridge."""
    return [dict(c=(sx * CORNER[0], sy * CORNER[1], Z_RIDGE - b), ax=(a, a, b)) for sx, sy in SIGNS]


def guards(b, h):
    return [dict(kind="guard", c=(sx * CORNER[0], sy * CORNER[1], Z_RIDGE), s=(sx, sy), r=R_RIDGE + b, h=h) for sx, sy in SIGNS]


def trim_corners(c):
    """the trimmed sheet with its corners cut c mm tighter on the diagonal (fading to 0 where the
    corner arc meets the sides): the no-part way of taking slack out of the corner."""
    import sheets
    P = sheets.trim().copy()
    for sx, sy in SIGNS:
        dx, dy = sx * P[:, 0] - CORNER[0], sy * P[:, 1] - CORNER[1]
        k = (dx > 0) & (dy > 0)
        r = np.hypot(dx[k], dy[k])
        th = np.arctan2(dy[k], dx[k])
        f = (r - c * np.sin(2 * th) ** 2) / r
        P[k, 0] = sx * (CORNER[0] + dx[k] * f)
        P[k, 1] = sy * (CORNER[1] + dy[k] * f)
    return P.tolist()


def tethers(L):
    return [(sx * T_PT[0], sy * T_PT[1], L) for sx, sy in SIGNS]


CASES = {}
for _cn, (_V, _W, _com, _p) in COND.items():
    def _base(**kw):
        return RS.pil(25, _V, _W, com=_com, p_first_Pa=_p, p_lo_Pa=_p - 40.0, p_hi_Pa=_p + 50.0, **kw)
    CASES[f"cc_ctrl_{_cn}"] = _base()
    for _a in (30, 34, 38):
        CASES[f"cc_E{_a}_{_cn}"] = _base(clips=formers(float(_a)))
    for _a in (28, 32):
        CASES[f"cc_S{_a}_{_cn}"] = _base(clips=formers(float(_a), S_B))
    for _b, _h in ((4, 12), (4, 25), (4, 40)):
        CASES[f"cc_O{_b}h{_h}_{_cn}"] = _base(clips=guards(float(_b), float(_h)))
    CASES[f"cc_C5_{_cn}"] = _base(sheet_poly=5.0)
    for _L in (48, 44):
        _c = _base()
        _c["ties"] = list(_c["ties"]) + tethers(float(_L))
        CASES[f"cc_T{_L}_{_cn}"] = _c


# ------------------------------------------------------------------------------ the former patch
def make_clip_model(S):
    class ClipModel(S.GlobalModel):
        """GlobalModel + rigid ellipsoid formers fixed to the deck.  A film node inside a former is
        pushed out along the former's normal (penalty k_clip x node area x depth); the reaction goes
        to the deck's heave / roll / pitch balance.  The formers grow from 30 % to full size over
        the first clip_ramp force calls (inside the tie ramp, which holds convergence off)."""
        last = None

        def __init__(self, cfg, geo, mesh):
            super().__init__(cfg, geo, mesh)
            self.clips = [c for c in cfg.get("clips", [])]
            self.freemask = np.zeros(mesh.N, bool)
            self.freemask[mesh.free] = True              # the pinned edge nodes never touch a clip
            self.k_clip = float(cfg.get("clip_k", 2e7))          # Pa/m; the floor's is 2e8
            self.clip_ramp = int(cfg.get("clip_ramp", 6000))
            self._calls = 0
            ClipModel.last = self

        def clip_forces(self, x, q, scale=1.0):
            """node forces (N,3), normal stiffness (N), deck force and moment about the deck origin,
            per-clip push (N), nodes touching.  scale 0.3..1 = the ramp-in."""
            m = self.m
            R = self.rot(q)
            O = np.array([0.0, 0.0, q[0]])
            f = np.zeros_like(x)
            kn = np.zeros(m.N)
            Fd, Md, per, cnt = np.zeros(3), np.zeros(3), [], []
            for c in self.clips:
                c0 = np.array(c["c"], float) * 1e-3
                d = (x - (R @ c0 + O)) @ R                   # node positions in the deck frame, about the clip's datum
                if c.get("kind") == "guard":
                    sx, sy = c["s"]
                    dx, dy = sx * d[:, 0], sy * d[:, 1]
                    px, py = np.maximum(dx, 0.0), np.maximum(dy, 0.0)
                    rho = np.hypot(px, py)                   # distance outside the corner's square, rounded
                    r_out = c["r"] * 1e-3 + (1.0 - scale) / 0.7 * 0.020      # starts 20 mm further out
                    # the guard is a solid: everything further out than r_out, above its bottom edge and
                    # within its wings.  A node inside it is pushed out through the NEAREST face (inner
                    # face -> inward, bottom -> down, wing end -> along the side), with the force the
                    # gradient of 1/2 k depth^2, so the contact is conservative (the first version faded
                    # a horizontal push with height, which is not, and the relaxation never settled).
                    d_in = rho - r_out                              # through the inner face
                    d_bot = d[:, 2] + c["h"] * 1e-3                 # through the bottom
                    d_wx, d_wy = dx + G_WING * 1e-3, dy + G_WING * 1e-3     # through a wing end
                    D = np.c_[d_in, d_bot, d_wx, d_wy]
                    depth = D.min(1)
                    ins = np.where((depth > 0) & self.freemask)[0]
                    if len(ins) == 0:
                        per.append(0.0); cnt.append(0)
                        continue
                    face = D[ins].argmin(1)
                    nl = np.zeros((len(ins), 3))                    # push direction, deck frame
                    k0 = face == 0
                    nl[k0] = -np.c_[sx * px[ins][k0], sy * py[ins][k0], np.zeros(k0.sum())] / rho[ins][k0, None]
                    nl[face == 1] = [0.0, 0.0, -1.0]
                    nl[face == 2] = [-sx, 0.0, 0.0]
                    nl[face == 3] = [0.0, -sy, 0.0]
                    nrm = nl @ R.T
                    depth = depth[ins]
                    fn = (self.k_clip * m.An[ins] * depth)[:, None] * nrm
                    kn[ins] += self.k_clip * m.An[ins]
                else:
                    a = np.array(c["ax"], float) * 1e-3 * scale
                    u = d / a
                    g = np.sqrt((u * u).sum(1))
                    ins = np.where((g < 1.0) & self.freemask)[0]
                    if len(ins) == 0:
                        per.append(0.0); cnt.append(0)
                        continue
                    grad = u[ins] / a / np.maximum(g[ins], 1e-9)[:, None]      # gradient of g
                    gn = np.linalg.norm(grad, axis=1)
                    depth = (1.0 - g[ins]) / np.maximum(gn, 1e-9)
                    nrm = (grad / np.maximum(gn, 1e-9)[:, None]) @ R.T          # outward normal, world
                    fn = (self.k_clip * m.An[ins] * depth)[:, None] * nrm
                    kn[ins] += self.k_clip * m.An[ins]
                f[ins] += fn
                Fd -= fn.sum(0)
                Md -= np.cross(x[ins] - O, fn).sum(0)
                per.append(float(np.linalg.norm(fn, axis=1).sum())); cnt.append(int(len(ins)))
            return f, kn, Fd, Md, per, cnt

        def forces(self, x, q, p_b, psamp):
            f, gen, aux = super().forces(x, q, p_b, psamp)
            if self.clips:
                self._calls += 1
                s = 0.3 + 0.7 * min(self._calls / self.clip_ramp, 1.0)
                fc, kn, Fd, Md, per, cnt = self.clip_forces(x, q, s)
                f += fc
                self._kgeo = self._kgeo + kn                 # normal-direction fictitious mass for the DR
                gen = gen + np.array([Fd[2], Md[0], Md[1]])
                aux["clip_N"] = per
            return f, gen, aux

    return ClipModel


def run_one(name):
    import skirt3d_sc as S
    c = CASES[name]
    RS.CASES[name] = c
    cfg = RS.config(name, S)
    cfg["time_budget_s"] = BUDGET_S
    cfg["clips"] = c.get("clips", [])
    if "sheet_poly" in c:
        cfg["sheet_poly"] = trim_corners(c["sheet_poly"])
    CM = make_clip_model(S)
    S.GlobalModel = CM
    t0 = time.time()
    try:
        r = S.solve(cfg)
    except Exception as e:
        import traceback
        traceback.print_exc()
        json.dump(dict(name=name, error=repr(e), run_s=time.time() - t0), open(os.path.join(RES, name + ".err.json"), "w"), indent=1)
        return
    gm = CM.last
    try:
        S.plot_maps(r, os.path.join(RES, f"map_{name}.png"))
    except Exception as e:
        print("plot failed", e)
    out = S.strip(r)
    out["clips_cfg"] = cfg["clips"]
    out["ties_cfg"] = cfg["ties"]
    out["com_mm"] = list(c["com"])
    if gm.clips:
        _, _, Fd, Md, per, cnt = gm.clip_forces(gm.x, gm.q)
        R = gm.rot(gm.q)
        low = [float((R @ (np.array(cc["c"], float) - np.array([0, 0, cc["ax"][2] if "ax" in cc else cc["h"]])) * 1e-3)[2] + gm.q[0]) * 1e3
               for cc in gm.clips]
        out["clip"] = dict(push_N=per, nodes=cnt, deck_lift_N=float(Fd[2]), bottom_above_floor_mm=low)
    np.savez_compressed(os.path.join(RES, name + "_shape.npz"), x=gm.x, X=gm.m.X, tri=gm.m.tri, q=gm.q,
                        h=r["_fields"]["h"], pc=r["_fields"]["pc"], p=r["_fields"]["p"], xc=r["_fields"]["xc"])
    json.dump(out, open(os.path.join(RES, name + ".json"), "w"), indent=1, default=float)
    print("SAVED", name, flush=True)


def run_batch(names, jobs):
    os.makedirs(LOGS, exist_ok=True)
    todo = [n for n in names if not os.path.exists(os.path.join(RES, n + ".json"))
            and not os.path.exists(os.path.join(RES, n + ".err.json"))]
    print("batch", todo, flush=True)
    procs, queue, t0 = {}, list(todo), time.time()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    while queue or procs:
        while queue and len(procs) < jobs:
            n = queue.pop(0)
            lf = open(os.path.join(LOGS, n + ".log"), "w")
            p = subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "--one", n], stdout=lf,
                                 stderr=subprocess.STDOUT, cwd=RS.SHOOT, env=env)
            procs[n] = (p, lf, time.time())
            print(f"[{time.time() - t0:5.0f}s] start {n}", flush=True)
        time.sleep(10)
        for n in list(procs):
            p, lf, ts = procs[n]
            if p.poll() is not None:
                lf.close()
                print(f"[{time.time() - t0:5.0f}s] end {n} rc {p.returncode} after {time.time() - ts:.0f}s", flush=True)
                del procs[n]
            elif time.time() - ts > WALL_CAP_S:
                p.kill(); p.wait(); lf.close()
                json.dump(dict(name=n, error="wall cap %d s hit; killed" % WALL_CAP_S, run_s=time.time() - ts),
                          open(os.path.join(RES, n + ".err.json"), "w"), indent=1)
                print(f"[{time.time() - t0:5.0f}s] KILLED {n} at wall cap", flush=True)
                del procs[n]
    print("batch done", round(time.time() - t0), "s", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--one")
    ap.add_argument("--cases")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    if a.list:
        for n, c in CASES.items():
            print(n, len(c.get("clips", [])), "formers", len(c["ties"]), "ties")
    elif a.one:
        run_one(a.one)
    elif a.cases or a.all:
        run_batch(a.cases.split(",") if a.cases else list(CASES), a.jobs)


if __name__ == "__main__":
    main()
