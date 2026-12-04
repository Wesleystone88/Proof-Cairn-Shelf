#!/usr/bin/env python3
"""tools/receipt.py must measure the whole process tree and write a receipt even on failure.

    python -I tests/check_receipt.py

Three checks, each running the wrapper on a small Python command:
1. a parent that only sleeps while a CHILD process busy-loops about 3 seconds: observed_cpu_seconds >= 2.5
   (so the child is counted; the parent itself uses almost nothing) and at least 2 processes seen;
2. a command that holds about 200 MB, and a parent that only waits while a GRANDCHILD holds it:
   sampled_peak_memory_bytes >= 150 MB both times;
3. a command that exits 7 and a command that does not exist: both still write a receipt, with the
   exit code (7, and 127), and the receipt keeps the fields.
Also: the declared assumption and the 5 W and 15 W bounds are present, --measured-kwh is carried
through, and a --result file's sha256 is right.
Codex's review C19, line 7: the CPU figure is OBSERVED CPU, not a lifetime total, and the receipt says so.
The sampler is driven by hand over a sleeping root with (a) a child created and reaped between two samples,
(b) a child alive at samples, (c) a child still running and busy after the root exits; each child writes its
own final CPU counter to compare with. A surviving descendant is also reported by the command line tool.
Standard library only (receipt.py itself needs psutil).
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time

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


# a root that leaves a child running; the child ends by itself after a few seconds
SURVIVING = ("import subprocess,sys,time\n"
             "D=subprocess.DEVNULL\n"
             "subprocess.Popen([sys.executable,'-c','import time; time.sleep(6)'],stdin=D,stdout=D,stderr=D)\n"
             "time.sleep(1.5)\n")

# argv: folder, tag. Burns CPU, writes its own counter; "long" and "survivor" then idle until told to stop;
# "survivor" burns again when told to go.
WORKER = r'''
import os, sys, time
folder, tag = sys.argv[1:3]
def at(name): return os.path.join(folder, name)
def burn(extra):
    end = time.process_time() + extra
    while time.process_time() < end: pass
def tell(name):
    with open(at(name + ".part"), "w") as f: f.write("%d %f" % (os.getpid(), time.process_time()))
    os.replace(at(name + ".part"), at(name))
def wait(name):
    t = time.time()
    while not os.path.exists(at(name)) and time.time() - t < 60: time.sleep(0.02)
burn(0.6)
tell(tag + ".burnt")
if tag == "survivor":
    wait("go")
    burn(0.8)
    tell(tag + ".again")
if tag != "short":
    wait("stop")
'''

ROOT = r'''
import os, subprocess, sys, time
folder, worker = sys.argv[1:3]
D = subprocess.DEVNULL
for line in sys.stdin:
    tag = line.strip()
    if tag == "quit": break
    args = [sys.executable, worker, folder, tag]
    if tag == "short":
        subprocess.run(args, stdin=D, stdout=D, stderr=D)
    else:
        subprocess.Popen(args, stdin=D, stdout=D, stderr=D)
        while not os.path.exists(os.path.join(folder, tag + ".burnt")): time.sleep(0.02)
    print("done", flush=True)
os._exit(0)
'''


def lifetimes(tmp):
    """The sampler driven by hand, so that which samples fall where is not left to timing."""
    sys.path.insert(0, os.path.join(REPO, "tools"))
    import receipt
    folder = os.path.join(tmp, "life")
    os.mkdir(folder)
    worker = os.path.join(folder, "worker.py")
    open(worker, "w", encoding="utf-8").write(WORKER)

    def told(name):
        t = time.time()
        while not os.path.exists(os.path.join(folder, name)):
            if time.time() - t > 60:
                raise SystemExit("no " + name)
            time.sleep(0.02)
        pid, cpu = open(os.path.join(folder, name)).read().split()
        return int(pid), float(cpu)

    root = subprocess.Popen([PY, "-c", ROOT, folder, worker], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        tree = receipt.Tree(root.pid)
        tree.sample()

        def ask(tag):
            root.stdin.write(tag + "\n")
            root.stdin.flush()
            assert root.stdout.readline().strip() == "done"

        def observed(pid):
            return sum(v for (p, _), v in tree.cpu.items() if p == pid)

        ask("short")                       # starts and is reaped with no sample in between
        short_pid, short_cpu = told("short.burnt")
        tree.sample()
        ask("long")
        long_pid, long_cpu = told("long.burnt")
        tree.sample()
        ask("survivor")
        surv_pid, _ = told("survivor.burnt")
        tree.sample()
        root.stdin.write("quit\n")
        root.stdin.flush()
        root.wait(timeout=30)
        tree.sample()                      # the wrapper takes its last sample here and stops
        open(os.path.join(folder, "go"), "w").close()
        _, surv_cpu = told("survivor.again")
        total = short_cpu + long_cpu + surv_cpu
        seen = sum(tree.cpu.values())
        check(observed(short_pid) == 0, "C19: a child reaped between samples is missed (own counter %.2f s)" % short_cpu)
        check(observed(long_pid) >= long_cpu - 0.1,
              "C19: a sampled child is counted (own %.2f s, observed %.2f s)" % (long_cpu, observed(long_pid)))
        check(observed(surv_pid) <= surv_cpu - 0.5,
              "C19: a survivor's work after the root exits is missed (own %.2f s, observed %.2f s)"
              % (surv_cpu, observed(surv_pid)))
        check(seen < total - 0.9, "C19: observed CPU %.2f s against the children's own %.2f s: partial" % (seen, total))
        still = getattr(tree, "still_running", None)
        check(still is not None and still() >= 2, "C19: the survivors seen are reported as still running (%s)"
              % (still and still()))
    finally:
        open(os.path.join(folder, "go"), "w").close()
        open(os.path.join(folder, "stop"), "w").close()
        if root.poll() is None:
            root.kill()
        time.sleep(1.0)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        p, r = wrap(tmp, "busy", [PY, "-c", PARENT])
        check(p.returncode == 0 and r is not None, "busy: exit 0 and a receipt")
        if r:
            check(r.get("observed_cpu_seconds", 0) >= 2.5,
                  "busy: observed_cpu_seconds >= 2.5 (got %s)" % r.get("observed_cpu_seconds"))
            check(r["processes_seen"] >= 2, "busy: parent and child both seen (%s)" % r["processes_seen"])
            check(r["wall_seconds"] >= 2.9, "busy: wall >= 2.9 s (got %s)" % r["wall_seconds"])
            check(r["samples"] >= 2 * int(r["wall_seconds"]), "busy: sampled at least twice a second (%s samples)"
                  % r["samples"])
            e = r["energy_kwh_estimated_bounds"]
            check(set(e) == {"5W", "15W"} and "ESTIMATE" in r["assumption"], "busy: assumption and bounds written")
            check(r["energy_kwh_measured"] is None, "busy: measured energy is null unless given")
            cpu = r.get("observed_cpu_seconds", -1000)
            for got, watts in ((r["energy_kwh_estimated"], 10), (e.get("5W"), 5), (e.get("15W"), 15)):
                check(got is not None and abs(got - cpu * watts / 3.6e6) < 1.5e-6, "busy: %d W estimate" % watts)
            check("cpu_seconds" not in r and "observed" in r["limits"].lower() and "never above" not in r["limits"]
                  and "up to one interval" not in r["limits"],
                  "C19: the figure is labelled observed CPU, with no shortfall bound claimed")
            check(r.get("sample_interval_seconds") == 0.25, "C19: the sampling interval is a field")
            for k in ("command", "started", "finished", "machine", "sampled_threads_max", "result_sha256"):
                check(k in r, "busy: field %s present" % k)
            check(r["machine"]["ram_bytes"] > 0 and r["machine"]["cpu_model"], "busy: machine filled in")

        p, r = wrap(tmp, "mem", [PY, "-c", MEMORY])
        check(r is not None and r.get("sampled_peak_memory_bytes", 0) >= 150 * 1000 * 1000,
              "memory: peak >= 150 MB (got %s)" % (r and r.get("sampled_peak_memory_bytes")))
        deep = "import subprocess,sys\nsubprocess.run([sys.executable,'-c',%r])\n" % MEMORY
        p, r = wrap(tmp, "grandchild", [PY, "-c", "import subprocess,sys\nsubprocess.run([sys.executable,'-c',%r])\n" % deep])
        check(r is not None and r.get("sampled_peak_memory_bytes", 0) >= 150 * 1000 * 1000 and r["processes_seen"] >= 3,
              "memory held by a grandchild is in the tree's peak (got %s)" % (r and r.get("sampled_peak_memory_bytes")))

        res = os.path.join(tmp, "res.txt")
        open(res, "wb").write(b"hello")
        p, r = wrap(tmp, "res", [PY, "-c", "print(1)"], ["--result", res, "--measured-kwh", "0.5"])
        check(r is not None and r["result_sha256"] == {res: hashlib.sha256(b"hello").hexdigest()},
              "result: sha256 of the --result file")
        check(r is not None and r["energy_kwh_measured"] == 0.5, "measured-kwh carried through")

        p, r = wrap(tmp, "fail", [PY, "-c", "import sys; sys.exit(7)"])
        check(p.returncode == 7 and r is not None and r["exit_code"] == 7, "failing command: exit 7 in the receipt")
        check(r is not None and r.get("observed_cpu_seconds", -1) >= 0 and "machine" in r,
              "failing command: receipt complete")

        p, r = wrap(tmp, "missing", ["this-command-does-not-exist-xyz"])
        check(p.returncode == 127 and r is not None and r["exit_code"] == 127 and "could not start" in r.get("note", ""),
              "missing command: exit 127 and a receipt")

        p, r = wrap(tmp, "survivor", [PY, "-c", SURVIVING])
        check(r is not None and r.get("descendants_seen_still_running", 0) >= 1 and "still running" in r["cpu_accounting"],
              "C19: a descendant still running when the command ends is reported (%s)"
              % (r and r.get("descendants_seen_still_running")))

        lifetimes(tmp)

        out = os.path.join(tmp, "busy.receipt.json")
        p = subprocess.run([PY, TOOL, "--out", out, "--", PY, "-c", "pass"], capture_output=True, text=True)
        check(p.returncode == 2, "refuses to overwrite an existing receipt")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
