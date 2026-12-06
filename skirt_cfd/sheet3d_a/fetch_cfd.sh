#!/bin/bash
# fetch_cfd.sh: copy the finished OpenFOAM hole-sweep results (WSL ~/hovercfd/hole/*/result.json)
# into results/cfd_hole_snapshot/ next to this script, so the hole-law fit is reproducible.
#   wsl -d Ubuntu-20.04 -- bash /mnt/c/.../skirt_cfd/sheet3d_a/fetch_cfd.sh
here="$(cd "$(dirname "$0")" && pwd)"
dst="$here/results/cfd_hole_snapshot"
mkdir -p "$dst"
n=0
for f in ~/hovercfd/hole/*/result.json; do
  c=$(basename "$(dirname "$f")")
  cp "$f" "$dst/$c.json" && n=$((n+1))
done
[ -f ~/hovercfd/hole_sweep.json ] && cp ~/hovercfd/hole_sweep.json "$dst/hole_sweep.json"
echo "copied $n results"
