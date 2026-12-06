"""cushion_sim.py: steady-state air-network simulation of the lift system.

    python tools/cushion_sim.py [--out cushion_sim.png] [--mass 2.73]

Compares four ways to hold the cushion, all on the same Delta BFB1212GH
blower and the same packs:

  bag      the taped 3-mil sheet: blower -> bag -> 2 x d24 holes -> cushion
           -> leak under the sheet's hem (the race build today)
  plenum1  one rigid printed plenum, rim gap straight to the floor
  plenum4  rigid plenum split 2 x 2 by keels, each cell fed from a central
           bag through its own orifice (orifice-compensated, like an
           aerostatic bearing): the restoring moment comes from the orifices
  lip      plenum4 with a flexible printed TPU lip on the rim (same air
           network while the lip is clear of the floor; it only changes
           what happens at a bump, see bump_clearance())

Physics, per unit length of rim or keel (gap g, land width b):
    dp = rho/2 * (q / (Cd g))^2  +  12 mu b q / g^3      (inertial + viscous)
solved for q.  Orifices: Q = Cd A sqrt(2 dp / rho).  The fan is Delta's
straight line, scaled by voltage (shut-off ~ V^2, free flow ~ V).  The
rigid body is solved for heave h0, roll and pitch so that the cushion
force and its moments balance the weight at the centre of mass.

This is a lumped model (no turbulence model, no grid), checked against
ENGINEERING_CHECK.md s.8.7 for the bag case.  It answers "what gap, what
tilt stiffness, what bump" — not the detailed flow field.
"""
import argparse, math
import numpy as np
from scipy.optimize import fsolve, brentq

RHO, MU, G = 1.20, 1.81e-5, 9.81

# ---- blower: Delta BFB1212GH, straight line 1020 Pa .. 28.5 L/s at 12 V
FAN_P0, FAN_Q0, FAN_V = 1020.0, 28.5e-3, 12.0
PATH_K = 8.0 / 13e-3**2          # guarded air path, ~8 Pa at 13 L/s (s.8.7)
PACKS = {"fresh": 12.2, "nominal": 11.0, "tired": 9.9}


def fan_dp(Q, V):
    s = V / FAN_V
    return FAN_P0 * s * s * (1.0 - Q / (FAN_Q0 * s)) - PATH_K * Q * Q


def gap_flow(dp, g, Cd, b):
    """Flow per metre of edge through a gap g [m] with land width b."""
    if dp <= 0 or g <= 0:
        return 0.0
    a = RHO / 2.0 / (Cd * g) ** 2      # dp = a q^2 + c q
    c = 12.0 * MU * b / g ** 3
    return (-c + math.sqrt(c * c + 4 * a * dp)) / (2 * a)


def orifice_Q(dp, A, Cd=0.62):
    return math.copysign(Cd * A * math.sqrt(2 * abs(dp) / RHO), dp)


# ---------------------------------------------------------------- bag
def solve_bag(W, V, holes=2, hole_d=0.024, hem_L=1.38, A_cush=0.1124,
              Cd_gap=0.6):
    """Sheet skirt: the cushion settles at W/A, the bag above it by the
    hole drop; the hem gap is whatever passes the flow."""
    pc = W / A_cush
    A = holes * math.pi * hole_d ** 2 / 4
    f = lambda Q: fan_dp(Q, V) - (pc + RHO / 2 * (Q / (0.62 * A)) ** 2)
    Q = brentq(f, 1e-6, FAN_Q0 * V / FAN_V * 0.999)
    pb = fan_dp(Q, V)
    v = math.sqrt(2 * pc / RHO)
    h = Q / (Cd_gap * hem_L * v)
    return dict(Q=Q, pb=pb, pc=pc, h=h)


# ---------------------------------------------------------------- rigid
class Rigid:
    """Rectangular rigid plenum Sx x Sy (outside of the rim), rim land b,
    split into nx x ny cells by keels (land bk).  orifice_d None = one
    open plenum (cells share the bag pressure directly)."""

    def __init__(self, Sx=0.38, Sy=0.38, nx=1, ny=1, b=0.008, bk=0.006,
                 orifice_d=None, Cd_gap=0.6, nseg=24):
        self.Sx, self.Sy, self.nx, self.ny = Sx, Sy, nx, ny
        self.b, self.bk, self.Cd = b, bk, Cd_gap
        self.Aor = None if orifice_d is None else math.pi * orifice_d**2 / 4
        self.cells = []
        dx, dy = Sx / nx, Sy / ny
        for i in range(nx):
            for j in range(ny):
                x0, y0 = -Sx / 2 + i * dx, -Sy / 2 + j * dy
                self.cells.append(dict(c=(x0 + dx / 2, y0 + dy / 2),
                                       A=dx * dy))
        # edges: (cell a, cell b or -1 for atmosphere, p1, p2, land)
        self.edges = []
        idx = lambda i, j: i * ny + j
        for i in range(nx):
            for j in range(ny):
                x0, y0 = -Sx / 2 + i * dx, -Sy / 2 + j * dy
                x1, y1 = x0 + dx, y0 + dy
                k = idx(i, j)
                if i == 0:      self.edges.append((k, -1, (x0, y0), (x0, y1), b))
                if i == nx - 1: self.edges.append((k, -1, (x1, y0), (x1, y1), b))
                else:           self.edges.append((k, idx(i + 1, j), (x1, y0), (x1, y1), bk))
                if j == 0:      self.edges.append((k, -1, (x0, y0), (x1, y0), b))
                if j == ny - 1: self.edges.append((k, -1, (x0, y1), (x1, y1), b))
                else:           self.edges.append((k, idx(i, j + 1), (x0, y1), (x1, y1), bk))
        self.nseg = nseg

    def gap(self, x, y, h0, ax, ay):
        """ax: roll (gap grows with +y), ay: pitch (gap grows with +x)."""
        return h0 + ay * x + ax * y

    def edge_flow(self, e, dp, h0, ax, ay):
        a, bcell, p1, p2, land = e
        L = math.dist(p1, p2)
        q = 0.0
        for t in (np.arange(self.nseg) + 0.5) / self.nseg:
            x = p1[0] + t * (p2[0] - p1[0]); y = p1[1] + t * (p2[1] - p1[1])
            q += gap_flow(abs(dp), self.gap(x, y, h0, ax, ay), self.Cd, land)
        return math.copysign(q * L / self.nseg, dp)

    def min_gap(self, h0, ax, ay):
        return min(self.gap(sx * self.Sx / 2, sy * self.Sy / 2, h0, ax, ay)
                   for sx in (-1, 1) for sy in (-1, 1))

    def cell_pressures(self, pb, h0, ax, ay):
        n = len(self.cells)
        if self.Aor is None:                 # one open plenum
            return np.full(n, pb)

        def res(p):
            r = np.array([orifice_Q(pb - p[k], self.Aor) for k in range(n)])
            for e in self.edges:
                a, bcell = e[0], e[1]
                if bcell < 0:
                    r[a] -= self.edge_flow(e, p[a], h0, ax, ay)
                else:
                    q = self.edge_flow(e, p[a] - p[bcell], h0, ax, ay)
                    r[a] -= q; r[bcell] += q
            return r * 1e3
        p, info, ier, _ = fsolve(res, np.full(n, 0.5 * pb), full_output=True)
        return p

    def total_flow(self, p, h0, ax, ay):
        return sum(self.edge_flow(e, p[e[0]], h0, ax, ay)
                   for e in self.edges if e[1] < 0)

    def loads(self, p):
        F = sum(pk * c["A"] for pk, c in zip(p, self.cells))
        Mx = sum(pk * c["A"] * c["c"][0] for pk, c in zip(p, self.cells))
        My = sum(pk * c["A"] * c["c"][1] for pk, c in zip(p, self.cells))
        return F, Mx, My

    def solve(self, W, V, xcg=0.0, ycg=0.0, guess=None):
        """Unknowns: pb, h0 [mm], ax, ay [mrad]."""
        def eqs(u):
            pb, h0, ax, ay = u[0], u[1] * 1e-3, u[2] * 1e-3, u[3] * 1e-3
            if h0 <= 0 or self.min_gap(h0, ax, ay) <= 0:
                return [1e3] * 4
            p = self.cell_pressures(pb, h0, ax, ay)
            Q = self.total_flow(p, h0, ax, ay)
            F, Mx, My = self.loads(p)
            return [(fan_dp(Q, V) - pb) / 100, (F - W) / W * 10,
                    (Mx - W * xcg) / (W * 0.01) * 10,
                    (My - W * ycg) / (W * 0.01) * 10]
        g = guess or [400.0, 1.0, 0.0, 0.0]
        u, info, ier, msg = fsolve(eqs, g, full_output=True)
        pb, h0, ax, ay = u[0], u[1] * 1e-3, u[2] * 1e-3, u[3] * 1e-3
        ok = ier == 1 and max(abs(x) for x in info["fvec"]) < 1e-3
        p = self.cell_pressures(pb, h0, ax, ay)
        return dict(ok=ok, pb=pb, h0=h0, ax=ax, ay=ay, p=p,
                    Q=self.total_flow(p, h0, ax, ay),
                    hmin=self.min_gap(h0, ax, ay))

    def max_cg_offset(self, W, V, hmin_floor=0.2e-3):
        """Largest fore-aft CoM offset that still leaves hmin_floor at the
        low edge.  One open plenum has no restoring moment: 0."""
        if self.Aor is None:
            return 0.0
        lo, hi, g = 0.0, 0.10, None
        for _ in range(18):
            mid = (lo + hi) / 2
            r = self.solve(W, V, xcg=mid, guess=g)
            if r["ok"] and r["hmin"] > hmin_floor:
                lo, g = mid, [r["pb"], r["h0"] * 1e3, r["ax"] * 1e3, r["ay"] * 1e3]
            else:
                hi = mid
        return lo


def bump_clearance(design, h):
    """How tall a bump or step can pass under the rim without touching.
    bag: the sheet hangs ~15-20 mm below the deck lip and gives way
    (taken as 15 mm of give, s.9.1b's puff).  rigid: the gap.  lip: the
    gap plus what the TPU lip deflects at the cushion pressure (~3-6 mm,
    see the text)."""
    return dict(bag=15e-3, plenum1=h, plenum4=h, lip=h + 4e-3)[design]


# ---------------------------------------------------------------- report
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mass", type=float, default=2.73, help="loaded kg (bag build)")
    ap.add_argument("--rigid-extra", type=float, default=0.09,
                    help="kg the printed plenum adds net of the sheet")
    ap.add_argument("--out", default=None, help="write a summary plot (PNG)")
    a = ap.parse_args()
    Wb = a.mass * G
    Wr = (a.mass + a.rigid_extra) * G

    print(f"Loaded weight: bag build {a.mass:.2f} kg, printed plenum "
          f"{a.mass + a.rigid_extra:.2f} kg\n")
    print("BAG SKIRT (2 x d24 holes, cushion over ~1124 cm2, hem ~1.38 m)")
    for k, V in PACKS.items():
        r = solve_bag(Wb, V)
        print(f"  {k:8s} {V:4.1f} V  bag {r['pb']:4.0f} Pa  cushion {r['pc']:3.0f} Pa"
              f"  flow {r['Q']*1e3:4.1f} L/s  hem gap {r['h']*1e3:4.2f} mm")

    designs = {
        "plenum1": Rigid(nx=1, ny=1),
        "plenum4": Rigid(nx=2, ny=2, orifice_d=0.032),
    }
    res = {}
    for name, d in designs.items():
        print(f"\n{name.upper()}  (38 x 38 cm, rim land 8 mm"
              + (", 2x2 cells, 4 x d32 orifices)" if d.Aor else ", one cell)"))
        for k, V in PACKS.items():
            r = d.solve(Wr, V)
            res[(name, k)] = r
            ps = " ".join(f"{p:3.0f}" for p in r["p"])
            print(f"  {k:8s} {V:4.1f} V  bag {r['pb']:4.0f} Pa  cells [{ps}] Pa"
                  f"  flow {r['Q']*1e3:4.1f} L/s  gap {r['h0']*1e3:4.2f} mm"
                  f"  {'ok' if r['ok'] else 'NO CONVERGE'}")
        cg = d.max_cg_offset(Wr, PACKS["tired"])
        print(f"  CoM may sit {cg*1e3:.0f} mm off centre (tired pack) before the "
              f"low edge closes to 0.2 mm" + ("  <- no restoring moment" if cg == 0 else ""))

    print("\nORIFICE SWEEP, plenum4, tired pack: gap vs tilt stiffness")
    sweep = []
    for dmm in (18, 22, 26, 30, 34, 40, 50, 70):
        d = Rigid(nx=2, ny=2, orifice_d=dmm * 1e-3)
        r = d.solve(Wr, PACKS["tired"])
        cg = d.max_cg_offset(Wr, PACKS["tired"]) if r["ok"] else float("nan")
        sweep.append((dmm, r["h0"] * 1e3, cg * 1e3, r["pb"]))
        print(f"  d{dmm:2d}  gap {r['h0']*1e3:4.2f} mm  bag {r['pb']:4.0f} Pa  "
              f"CoM tolerance {cg*1e3:4.0f} mm")

    print("\nBUMP / STEP that passes under the edge without touching (tired pack)")
    hb = solve_bag(Wb, PACKS["tired"])["h"]
    for name in ("bag", "plenum1", "plenum4", "lip"):
        h = hb if name == "bag" else res[("plenum4" if name == "lip" else name, "tired")]["h0"]
        print(f"  {name:8s} {bump_clearance(name, h)*1e3:5.1f} mm   "
              f"(ramp step allowed by rule 6f: 4.0 mm)")

    if a.out:
        import matplotlib; matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        packs = list(PACKS)
        for name, col in (("bag", "#888"), ("plenum1", "#d55e00"), ("plenum4", "#0072b2")):
            ys = [(solve_bag(Wb, PACKS[k])["h"] if name == "bag" else res[(name, k)]["h0"]) * 1e3
                  for k in packs]
            ax[0].plot(packs, ys, "o-", color=col, label=name)
        ax[0].set_ylabel("hover gap at the edge, mm"); ax[0].set_title("Gap by pack state")
        ax[0].legend(); ax[0].grid(alpha=.3)
        s = np.array(sweep)
        ax[1].plot(s[:, 0], s[:, 1], "o-", color="#0072b2", label="gap, mm")
        ax2 = ax[1].twinx()
        ax2.plot(s[:, 0], s[:, 2], "s--", color="#009e73", label="CoM tolerance, mm")
        ax[1].set_xlabel("cell orifice diameter, mm"); ax[1].set_ylabel("gap, mm")
        ax2.set_ylabel("CoM offset tolerated, mm")
        ax[1].set_title("plenum4: orifice size trades gap for stiffness")
        ax[1].grid(alpha=.3)
        fig.tight_layout(); fig.savefig(a.out, dpi=130)
        print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
