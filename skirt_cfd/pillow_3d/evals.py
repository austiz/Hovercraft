"""evals.py -- per-evaluation p_b, Q, local/global contact from a run log (shows jumps / bistable roots).
    python evals.py NAME [NAME ..]"""
import re
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
for n in sys.argv[1:]:
    print("==", n)
    last = {}
    for l in open(os.path.join(HERE, "runs", n + ".log")):
        m = re.match(r"\s+eval(\d+) fb(\d+): p_b ([\d.]+) Pa\s+Q ([-\d.]+) L/s\s+r ([-+\d.]+).*?PTC \d+ it conv=(\w+).*Fc loc/glob ([\d.]+)/([\d.]+)", l)
        if m:
            last[int(m[1])] = m.groups()
    for k, v in sorted(last.items()):
        print(f"  eval {k:2d} fb {v[1]}  p_b {float(v[2]):6.1f}  Q {float(v[3]):7.3f}  r {float(v[4]):+8.1f}  PTCconv {v[5]:5s}  Fc loc {v[6]:>5s} glob {v[7]:>5s}")
