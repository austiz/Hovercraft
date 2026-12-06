#!/bin/bash
# tools/cfd/of_env.sh: run a command inside the WSL OpenFOAM v2412 install.
#
#   wsl -d Ubuntu-20.04 -- bash tools/cfd/of_env.sh <command> [args...]
#   (from Windows give the /mnt/c/... path of this file)
#
# OpenFOAM v2412 lives in a user-space micromamba env (~/mamba/envs/cfd,
# conda-forge), installed 2026-12-05 with no sudo.  Its binaries carry an
# RPATH to the dummy (serial-only) Pstream library, so a parallel run dies
# with "The dummy Pstream library cannot be used in parallel mode".  The
# same package ships a real MPICH Pstream: preload it for PARALLEL solver
# runs only (preloading it into python or other non-OpenFOAM programs makes
# them die with an undefined symbol).  mpirun is MPICH's hydra:
#     mpirun -np N -genv LD_PRELOAD "$OF_MPI_PRELOAD" simpleFoam -parallel
# (no --oversubscribe).  Serial runs need nothing.
export MAMBA_ROOT_PREFIX=~/mamba
eval "$(~/.local/bin/micromamba shell hook -s bash)"
micromamba activate cfd
source "$CONDA_PREFIX/etc/bashrc" >/dev/null 2>&1 || true
export OF_MPI_PRELOAD="$CONDA_PREFIX/lib/mpich-3.3/libPstream.so"
"$@"
