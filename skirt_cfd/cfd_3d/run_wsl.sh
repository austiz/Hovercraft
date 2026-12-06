#!/bin/bash
# skirt_cfd/cfd_3d/run_wsl.sh: run cfd3d.py inside WSL from the repo root.
#   wsl -d Ubuntu-20.04 -- bash skirt_cfd/cfd_3d/run_wsl.sh --campaign validate -j 2 --np 1
cd /mnt/c/Users/austi/Desktop/SoulBox/Soulbox3/Hovercraft
exec bash tools/cfd/of_env.sh bash -c 'exec "$CONDA_PREFIX/bin/python3" "$@"' _ skirt_cfd/cfd_3d/cfd3d.py "$@"
