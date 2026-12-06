#!/bin/bash
# skirt_cfd/cfd_3d/gather_axisym.sh: copy the finished axisymmetric hole-sweep results
# (WSL ~/hovercfd/hole/*/result.json) into skirt_cfd/cfd_3d/results/axisym_sweep.json.
#   wsl -d Ubuntu-20.04 -- bash skirt_cfd/cfd_3d/gather_axisym.sh
cd /mnt/c/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft
mkdir -p skirt_cfd/cfd_3d/results
python3 - <<'PY'
import json, glob, os
out = [json.load(open(f)) for f in sorted(glob.glob(os.path.expanduser('~/hovercfd/hole/*/result.json')))]
json.dump(out, open('skirt_cfd/cfd_3d/results/axisym_sweep.json', 'w'), indent=1)
print(len(out), 'cases')
PY
