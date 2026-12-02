import sys, subprocess, time, shutil, os, json
sys.path.insert(0, r"C:\Users\timmy\OneDrive\Desktop\XPostCode\proof-cairn-shelf\tools")
import nanoda_check as NC
out = sys.argv[1]; cmd = sys.argv[2:]
t0 = time.time()
with open(out + ".out", "wb") as o, open(out + ".err", "wb") as e:
    p = subprocess.Popen(cmd, stdout=o, stderr=e, stdin=subprocess.DEVNULL)
    minfree = 1e9; stopped = False
    while p.poll() is None:
        f = shutil.disk_usage("C:\\").free / 1e9
        minfree = min(minfree, f)
        if f < 20:
            p.kill(); stopped = True
        time.sleep(5)
    peak = NC.peak_memory(p)
res = {"cmd": cmd, "exit": p.returncode, "seconds": round(time.time() - t0, 1),
       "peak_working_set_MB": round(peak / 1e6) if peak else None, "min_C_free_GB": round(minfree, 1), "stopped_low_C": stopped}
open(out + ".res.json", "w").write(json.dumps(res, indent=1))
