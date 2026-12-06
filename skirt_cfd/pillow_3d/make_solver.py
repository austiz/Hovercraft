"""make_solver.py -- builds skirt3d_p.py (this folder) from an unmodified copy of
sheet3d_a/skirt3d_a.py (skirt3d_a_orig.py), adding:

  * sheet outline "round": the 480 x 470 sheet with its corners cut on an arc of radius
    corner_R (mm, in free-sheet coordinates, i.e. after the 13 mm wrap), so the free length
    on the diagonal matches the mid-side (trimmed corners);
  * attach map "even": the sheet edge is spread over the ridge in proportion to arc length
    between the mid-sides and the corners (pleats / gathers all along the edge) instead of
    "corner" (sides 1:1 for |t| < 130 mm, the rest crammed onto the corner arc = as built);
  * hole-law file defaults to the copy in this folder.

The original solver is not edited; the patch is applied by exact string replacement and
each replacement is asserted to match exactly once.  Run:  python make_solver.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "skirt3d_a_orig.py"), encoding="utf-8").read()


def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, (n, old[:80])
    src = src.replace(old, new)


# 1. header note
rep('"""skirt3d_a.py -- 3-D quasi-static', '"""skirt3d_p.py (pillow_3d copy of skirt3d_a.py + trimmed / gathered sheet outlines) -- 3-D quasi-static')

# 2. defaults: sheet outline options, local hole law
rep('    sheet=dict(Lx=480.0, Ly=470.0, wrap=13.0, t_um=76.0, E=180e6, nu=0.45, gsm=70.0),',
    '    sheet=dict(Lx=480.0, Ly=470.0, wrap=13.0, t_um=76.0, E=180e6, nu=0.45, gsm=70.0,\n'
    '               outline="rect", corner_R=89.0, attach="corner"),')
rep('    hole_law_file=os.path.join(HERE, "results", "hole_law.json"),',
    '    hole_law_file=os.path.join(HERE, "hole_law.json"),')
rep('    ap.add_argument("--hole-law", default=CFG_DEFAULT["hole_law_file"]',
    '    ap.add_argument("--hole-law", default=CFG_DEFAULT["hole_law_file"]')

# 3. Geometry: general outline
rep('''            self.Pc = np.vstack([P, P[:1]])
            self.tc = 0.130
''', '''            self.Pc = np.vstack([P, P[:1]])
            self.tc = 0.130
            self.general = (sh.get("outline", "rect") != "rect") or (sh.get("attach", "corner") != "corner")
            if self.general:
                self._build_general(sh)

    # ---------------- general sheet outline (pillow_3d addition)
    def _build_general(self, sh):
        from scipy.spatial import cKDTree
        ax, ay = self.ax, self.ay
        if sh.get("outline", "rect") == "rect":
            R = 0.0
        else:
            R = sh["corner_R"] * 1e-3
        R = min(R, min(ax, ay) - 1e-3)
        # dense CCW polygon starting at (ax, 0)
        pts = []
        def seg(a, b, n):
            for k in range(n):
                f = k / n
                pts.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])))
        ds = 0.25e-3
        corners = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
        # start (ax,0) -> up the +x side
        cur = (ax, 0.0)
        for (sx, sy) in corners:
            # straight run to the arc start, then the arc
            cx, cy = sx * (ax - R), sy * (ay - R)
            if (sx, sy) == (1, 1):
                a0 = (ax, cy); th0 = 0.0
            elif (sx, sy) == (-1, 1):
                a0 = (cx, ay); th0 = math.pi / 2
            elif (sx, sy) == (-1, -1):
                a0 = (-ax, cy); th0 = math.pi
            else:
                a0 = (cx, -ay); th0 = 1.5 * math.pi
            L = math.hypot(a0[0] - cur[0], a0[1] - cur[1])
            seg(cur, a0, max(1, int(L / ds)))
            if R > 0:
                n = max(2, int(R * math.pi / 2 / ds))
                for k in range(n):
                    th = th0 + (math.pi / 2) * k / n
                    pts.append((cx + R * math.cos(th), cy + R * math.sin(th)))
                cur = (cx + R * math.cos(th0 + math.pi / 2), cy + R * math.sin(th0 + math.pi / 2))
            else:
                cur = a0
        seg(cur, (ax, 0.0), max(1, int(math.hypot(ax - cur[0], cur[1]) / ds)))
        Pp = np.array(pts)
        sg = np.linalg.norm(np.diff(np.vstack([Pp, Pp[:1]]), axis=0), axis=1)
        self.g_P = Pp
        self.g_sig = np.r_[0, np.cumsum(sg)][:-1]
        self.g_Ls = float(sg.sum())
        self.g_tree = cKDTree(Pp)
        self.g_R = R
        th = np.arctan2(Pp[:, 1], Pp[:, 0])
        rr = np.hypot(Pp[:, 0], Pp[:, 1])
        o = np.argsort(th)
        self.g_th, self.g_r = th[o], rr[o]
        # knots: sheet sigma <-> ridge s
        def sig_of(p):
            return float(self.g_sig[self.g_tree.query(p)[1]])
        def sig_corner(sx, sy):
            return float(self.g_sig[int(np.argmax(sx * Pp[:, 0] + sy * Pp[:, 1]))])
        tc = self.tc
        mode = sh.get("attach", "corner")
        ks, kr = [], []
        # order CCW from +x mid: +x mid, (+x, +tc), corner ++, (+y, +tc), +y mid, (+y, -tc), corner -+, ...
        seq = [("mid", "+x", 0.0), ("tc", "+x", tc), ("cor", (1, 1), None), ("tc", "+y", tc), ("mid", "+y", 0.0),
               ("tc", "+y", -tc), ("cor", (-1, 1), None), ("tc", "-x", tc), ("mid", "-x", 0.0), ("tc", "-x", -tc),
               ("cor", (-1, -1), None), ("tc", "-y", -tc), ("mid", "-y", 0.0), ("tc", "-y", tc), ("cor", (1, -1), None),
               ("tc", "+x", -tc)]
        for kind, a, t in seq:
            if kind == "tc" and mode == "even":
                continue
            if kind == "cor":
                ks.append(sig_corner(*a)); kr.append(self._s_corner(*a))
            else:
                p = {"+x": (ax, t), "-x": (-ax, t), "+y": (t, ay), "-y": (t, -ay)}[a]
                ks.append(sig_of(p)); kr.append(self._s_of_side(a, t))
        S = self.s[-1]
        ks, kr = np.array(ks), np.array(kr)
        ks = np.unwrap(ks * 2 * np.pi / self.g_Ls) * self.g_Ls / (2 * np.pi)
        kr = np.unwrap(kr * 2 * np.pi / S) * S / (2 * np.pi)
        if kr[-1] < kr[0]:
            raise RuntimeError("ridge outline runs clockwise; general attach map assumes CCW")
        assert np.all(np.diff(ks) > 0) and np.all(np.diff(kr) > 0), (ks, kr)
        self.g_ks = np.r_[ks, ks[0] + self.g_Ls]
        self.g_kr = np.r_[kr, kr[0] + S]

    def boundary_points(self, h):
        """sheet edge sampled at spacing ~h (general outline)."""
        n = int(math.ceil(self.g_Ls / h))
        sg = np.linspace(0, self.g_Ls, n, endpoint=False)
        idx = np.searchsorted(self.g_sig, sg).clip(0, len(self.g_P) - 1)
        return self.g_P[idx]

    def inside(self, P, margin):
        from matplotlib.path import Path
        ins = Path(self.g_P).contains_points(P)
        d = self.g_tree.query(P)[0]
        return ins & (d > margin)

    def r_boundary(self, th):
        return np.interp(th, self.g_th, self.g_r, period=2 * np.pi)
''')

rep('''        out = np.zeros_like(X)
        S = self.s[-1]
        for n, (x, y) in enumerate(X):''', '''        if getattr(self, "general", False):
            sg = self.g_sig[self.g_tree.query(X)[1]]
            sg = np.where(sg < self.g_ks[0], sg + self.g_Ls, sg)
            s = np.interp(sg, self.g_ks, self.g_kr)
            return self._at(s)
        out = np.zeros_like(X)
        S = self.s[-1]
        for n, (x, y) in enumerate(X):''')

# 4. Mesh boundary + inside
rep('''        else:
            ax, ay = geo.ax, geo.ay
            nx, ny = int(math.ceil(2 * ax / hm)), int(math.ceil(2 * ay / hm))''', '''        elif getattr(geo, "general", False):
            bnd = geo.boundary_points(hm)
            inside = lambda P, m: geo.inside(P, m)
        else:
            ax, ay = geo.ax, geo.ay
            nx, ny = int(math.ceil(2 * ax / hm)), int(math.ceil(2 * ay / hm))''')

# 5. initial shape rho
rep('''        else:
            rho = np.maximum(np.abs(X[:, 0]) / geo.ax, np.abs(X[:, 1]) / geo.ay)''', '''        elif getattr(geo, "general", False):
            rho = np.hypot(X[:, 0], X[:, 1]) / geo.r_boundary(np.arctan2(X[:, 1], X[:, 0]))
        else:
            rho = np.maximum(np.abs(X[:, 0]) / geo.ax, np.abs(X[:, 1]) / geo.ay)''')


# 6. retry when the frozen film field lifts the whole sheet clear (seen on 12-hole rings)
rep("""            dr = gm.relax(p_b, grid.sampler(pg) if pg is not None else None, verbose=vb, fix_deck=st["rigid"])
            grid.rasterise(gm)
""", """            _x0, _q0 = gm.x.copy(), gm.q.copy()
            for _fac in (1.0, 0.7, 0.4, 0.0):
                _pg = None if (pg is None or _fac == 0.0) else pg * _fac
                dr = gm.relax(p_b, grid.sampler(_pg) if _pg is not None else None, verbose=vb, fix_deck=st["rigid"])
                try:
                    grid.rasterise(gm)
                    break
                except RuntimeError:
                    if _fac == 0.0:
                        raise
                    if vb:
                        print(f"    sheet lifted clear with film field x{_fac}; retry smaller", flush=True)
                    gm.x, gm.q = _x0.copy(), _q0.copy()
            pg = _pg
""")

open(os.path.join(HERE, "skirt3d_p.py"), "w", encoding="utf-8").write(src)
print("wrote skirt3d_p.py")
