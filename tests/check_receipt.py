#!/usr/bin/env python3
"""tools/receipt.py must measure the whole process tree and write a receipt even on failure.

    python -I tests/check_receipt.py

Three checks, each running the wrapper on a small Python command:
1. a parent that only sleeps while a CHILD process busy-loops about 3 seconds: cpu_seconds >= 2.5
   (so the child is counted; the parent itself uses almost nothing) and at least 2 processes seen;
2. a command that holds about 200 MB: peak_memory_bytes >= 150 MB;
3. a command that exits 7 and a command that does not exist: both still write a receipt, with the
   exit code (7, and 127), and the receipt keeps the fields.
Also: the declared assumption and the 5 W and 15 W bounds are present, --measured-kwh is carried
through, and a --result file's sha256 is right. Standard library only (receipt.py itself needs psutil).
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, "tools", "receipt.py")
PY = sys.executable
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def wrap(tmp, name, command, extra=()):
    out = os.path.join(tmp, name + ".receipt.json")
    p = subprocess.run([PY, TOOL, "--out", out] + list(extra) + ["--"] + command,
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    r = json.load(open(out, encoding="utf-8")) if os.path.exists(out) else None
    return p, r


BUSY_CHILD = "import time\nt=time.time()\nwhile time.time()-t<3: pass\n"
PARENT = ("import subprocess,sys\n"
          "subprocess.run([sys.executable,'-c',%r])\n" % BUSY_CHILD)
MEMORY = "import time\nb=bytearray(200*1000*1000)\nfor i in range(0,len(b),4096): b[i]=1\ntime.sleep(1.5)\n"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        p, r = wrap(tmp, "busy", [PY, "-c", PARENT])
        check(p.returncode == 0 and r is not None, "busy: exit 0 and a receipt")
        if r:
            check(r["cpu_seconds"] >= 2.5, "busy: cpu_seconds >= 2.5 (got %s)" % r["cpu_seconds"])
            check(r["processes_seen"] >= 2, "busy: parent and child both seen (%s)" % r["processes_seen"])
            check(r["wall_seconds"] >= 2.9, "busy: wall >= 2.9 s (got %s)" % r["wall_seconds"])
            check(r["samples"] >= 2 * int(r["wall_seconds"]), "busy: sampled at least twice a second (%s samples)"
                  % r["samples"])
            e = r["energy_kwh_estimated_bounds"]
            check(set(e) == {"5W", "15W"} and "ESTIMATE" in r["assumption"], "busy: assumption and bounds written")
            check(r["energy_kwh_measured"] is None, "busy: measured energy is null unless given")
            check(abs(r["energy_kwh_estimated"] - r["cpu_seconds"] * 10 / 3.6e6) < 1e-5, "busy: 10 W estimate")
            for k in ("command", "started", "finished", "machine", "threads_max", "result_sha256"):
                check(k in r, "busy: field %s present" % k)
            check(r["machine"]["ram_bytes"] > 0 and r["machine"]["cpu_model"], "busy: machine filled in")

        p, r = wrap(tmp, "mem", [PY, "-c", MEMORY])
        check(r is not None and r["peak_memory_bytes"] >= 150 * 1000 * 1000,
              "memory: peak >= 150 MB (got %s)" % (r and r["peak_memory_bytes"]))

        res = os.path.join(tmp, "res.txt")
        open(res, "wb").write(b"hello")
        p, r = wrap(tmp, "res", [PY, "-c", "print(1)"], ["--result", res, "--measured-kwh", "0.5"])
        check(r is not None and r["result_sha256"] == {res: hashlib.sha256(b"hello").hexdigest()},
              "result: sha256 of the --result file")
        check(r is not None and r["energy_kwh_measured"] == 0.5, "measured-kwh carried through")

        p, r = wrap(tmp, "fail", [PY, "-c", "import sys; sys.exit(7)"])
        check(p.returncode == 7 and r is not None and r["exit_code"] == 7, "failing command: exit 7 in the receipt")
        check(r is not None and r["cpu_seconds"] >= 0 and "machine" in r, "failing command: receipt complete")

        p, r = wrap(tmp, "missing", ["this-command-does-not-exist-xyz"])
        check(p.returncode == 127 and r is not None and r["exit_code"] == 127 and "could not start" in r.get("note", ""),
              "missing command: exit 127 and a receipt")

        out = os.path.join(tmp, "busy.receipt.json")
        p = subprocess.run([PY, TOOL, "--out", out, "--", PY, "-c", "pass"], capture_output=True, text=True)
        check(p.returncode == 2, "refuses to overwrite an existing receipt")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
