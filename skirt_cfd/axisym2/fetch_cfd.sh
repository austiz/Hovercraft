#!/bin/bash
# fetch_cfd.sh: gather every finished hole-sweep result.json (WSL ~/hovercfd/hole/*/) into one JSON list on stdout.
# usage (from the repo root): wsl -d Ubuntu-20.04 -- bash skirt_cfd/axisym2/fetch_cfd.sh > skirt_cfd/axisym2/results/cfd_hole_points.json
python3 - <<'PY'
import json, glob, os
out = []
for f in sorted(glob.glob(os.path.expanduser('~/hovercfd/hole/*/result.json'))):
    try:
        r = json.load(open(f))
    except Exception:
        continue
    r.pop('p_floor_at_r', None)
    out.append(r)
print(json.dumps(out, indent=0))
PY
