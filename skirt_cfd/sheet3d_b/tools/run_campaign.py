"""Run the skirt3d_b benchmark campaign as a queue of single-threaded jobs.
Parallel slots: 2 while the OpenFOAM hole sweep runs (WSL simpleFoam), up to 5 after.
Usage:  python tools/run_campaign.py [job names...]"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(HERE, "results")
V3 = ["12.2", "11.0", "9.9"]

JOBS = {
    "B1": ["--case", "B1", "--V", *V3, "--maps", "results/map_B1_11V.png", "--maps-V", "11.0", "--out", "results/B1.json"],
    "B3": ["--case", "B3", "--V", *V3, "--maps", "results/map_B3_11V.png", "--maps-V", "11.0", "--out", "results/B3.json"],
    "B2": ["--case", "B2", "--V", *V3, "--out", "results/B2.json"],
    "B4": ["--case", "B4", "--V", *V3, "--out", "results/B4.json"],
    "B5": ["--case", "B5", "--V", *V3, "--out", "results/B5.json"],
    "mesh7": ["--case", "B1", "--V", "12.2", "--h", "7", "--out", "results/mesh_B1_h7.json"],
    "mesh3.5": ["--case", "B1", "--V", "12.2", "--h", "3.5", "--out", "results/mesh_B1_h3.5.json"],
}


def cfd_running():
    """True while a simpleFoam of the hole sweep (~/hovercfd/hole/*) runs.  Other simpleFoam
    jobs on the machine (cfd_3d, cfd_axi) are not the hole sweep and do not count."""
    sh = "for p in $(pgrep simpleFoam); do readlink /proc/$p/cwd; done | grep -c /hovercfd/hole/ || true"
    try:
        out = subprocess.run(["wsl", "-d", "Ubuntu-20.04", "--", "bash", "-c", sh],
                             capture_output=True, text=True, timeout=60).stdout.strip()
        return int(out or "0") > 0
    except Exception:
        return True


def main():
    names = sys.argv[1:] or list(JOBS)
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    queue = list(names)
    running = {}
    t0 = time.time()
    while queue or running:
        for n, (p, ts, fh) in list(running.items()):
            if p.poll() is not None:
                fh.close()
                print(f"{time.time()-t0:7.0f}s done {n} rc={p.returncode} ({time.time()-ts:.0f}s)", flush=True)
                del running[n]
        slots = 2 if cfd_running() else 5
        while queue and len(running) < slots:
            n = queue.pop(0)
            fh = open(os.path.join(RES, f"_log_{n}.txt"), "w")
            p = subprocess.Popen([sys.executable, "skirt3d_b.py", *JOBS[n], "--states", "results/states", "-v", "1"],
                                 cwd=HERE, env=env, stdout=fh, stderr=subprocess.STDOUT)
            running[n] = (p, time.time(), fh)
            print(f"{time.time()-t0:7.0f}s start {n} (slots {slots})", flush=True)
        time.sleep(20)


if __name__ == "__main__":
    main()
