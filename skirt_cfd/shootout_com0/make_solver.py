"""make_solver.py -- builds skirt3d_sc.py (this folder) from skirt3d_a_trim.py, an unmodified copy of
donut_3d/skirt3d_a_trim.py, adding:

  1. the pillow_3d retry patch (ported verbatim from pillow_3d/make_solver.py, step 6): when the frozen film
     field from the previous pass lifts the whole sheet clear of the 30 mm rasterising band, the global
     relaxation is retried with the film field scaled x0.7, x0.4, x0 ("sheet lifted clear with film field x..;
     retry smaller").  It is inert unless rasterise() raises.  Applied pre-emptively: the pillow_3d logs show it
     fires on P50d32r120's first pass in every one of its runs (P50d32r120__*.log line 4).
  2. a wall-time budget on the outer regula falsi (cfg["time_budget_s"]): when it is exceeded the loop stops and
     the solver's own "bracket closed / budget ran out" branch evaluates the interpolated point (the last
     bracket is kept in root.bracket_Pa); root.time_budget_hit records it.

Each replacement is asserted to match exactly once.  Run:  python make_solver.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "skirt3d_a_trim.py"), encoding="utf-8").read()


def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, (n, old[:80])
    src = src.replace(old, new)


rep('"""skirt3d_a.py -- 3-D quasi-static', '"""skirt3d_sc.py (shootout_com0 copy of donut_3d/skirt3d_a_trim.py + pillow_3d retry + time budget) -- 3-D quasi-static')

# 1. retry (pillow_3d/make_solver.py step 6, same text)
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

# 2. time budget
rep("""    for ev in range(cfg.get("max_eval", 10)):
        Q, r = evaluate(pm, nfb, f"eval{ev}")""", """    budget_hit = False
    for ev in range(cfg.get("max_eval", 10)):
        if ev > 0 and time.time() - t0 > cfg.get("time_budget_s", 1e12):
            budget_hit = True
            if vb:
                print(f"  time budget {cfg['time_budget_s']:.0f} s hit after {ev} evals; bracket {a:.1f}..{b:.1f} Pa", flush=True)
            break
        Q, r = evaluate(pm, nfb, f"eval{ev}")""")
rep("""                     converged=bool(abs(r) < max(tol_r, 0.01 * pm)))""",
    """                     converged=bool(abs(r) < max(tol_r, 0.01 * pm)), time_budget_hit=budget_hit)""")

open(os.path.join(HERE, "skirt3d_sc.py"), "w", encoding="utf-8").write(src)
print("wrote skirt3d_sc.py")
