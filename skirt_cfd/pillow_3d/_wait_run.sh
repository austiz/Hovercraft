# usage: _wait_run.sh NEED CASE LOG  -- waits until NEED of the two running set C cases have finished, then runs CASE on one core
cd "$(dirname "$0")"
need=$1; case=$2; log=$3
while :; do n=0; for c in P50d32r120__p0__rect__9.9V__2641g__off P50d32r120__p0__rect__11.0V__2641g__off__m8g1.5; do [ -f runs/$c.json -o -f runs/$c.err.json ] && n=$((n+1)); done; [ $n -ge $need ] && break; sleep 15; done
date > $log; python run_set.py --cases $case --jobs 1 >> $log 2>&1; date >> $log
