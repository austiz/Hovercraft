#!/bin/bash
# Collect the CFD hole-law results (result.json of each finished case under ~/hovercfd/hole)
# into one JSON list on stdout (without the floor profiles).  Run inside WSL.
python3 - <<'PY'
import json, glob, os
out = []
for f in sorted(glob.glob(os.path.expanduser("~/hovercfd/hole/*/result.json"))):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    d.pop("p_floor_at_r", None)
    out.append(d)
print(json.dumps(out, indent=1))
PY
