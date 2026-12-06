#!/bin/bash
# list simpleFoam processes and their case directories
for p in $(pgrep simpleFoam); do echo "$p $(readlink /proc/$p/cwd)"; done
