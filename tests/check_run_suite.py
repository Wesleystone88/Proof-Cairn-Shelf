#!/usr/bin/env python3
"""tests/run_suite.py must never write over a ledger, even one that appears after its
preflight check, or one a second run with the same stamp is about to write.

    python -I tests/check_run_suite.py

Builds a scratch repository holding a copy of run_suite.py and one stub ledger
writer that waits for a signal file before writing, so the test can act in the gap.
(Codex's fourth review: pause just before the first child writes, create the
target with sentinel bytes, resume; and start two runs with the same stamp.)
Also checks that each of the five real ledger writers opens its file the way the
stub does. Standard library only.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN_LINE = 'open(out, "xb" if os.environ.get("PCS_LEDGER_EXCLUSIVE") else "wb")'
WRITERS = ("run_all.py", "run_stage2.py", "run_stage3.py", "run_stage3b.py", "run_stage4.py")
STUB = '''import os, sys, time
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(REPO, "results", os.path.basename(sys.argv[1]))
while not os.path.exists(os.path.join(REPO, "go")):
    time.sleep(0.05)
with %s as f:
    f.write(b"ledger written by the stub")
''' % OPEN_LINE
SENTINEL = b"sentinel: somebody else's ledger"


def scratch():
    root = tempfile.mkdtemp()
    os.makedirs(os.path.join(root, "tests"))
    os.makedirs(os.path.join(root, "results"))
    shutil.copyfile(os.path.join(REPO, "tests", "run_suite.py"), os.path.join(root, "tests", "run_suite.py"))
    with open(os.path.join(root, "tests", "run_all.py"), "w", encoding="utf-8", newline="\n") as f:
        f.write(STUB)
    with open(os.path.join(root, "results", "kept.md"), "wb") as f:
        f.write(b"an earlier result")
    return root


def start(root, stamp, logs):
    return subprocess.Popen([sys.executable, "-I", os.path.join(root, "tests", "run_suite.py"),
                             "--stamp", stamp, "--logs", os.path.join(root, logs)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def wait_for(path, seconds=30):
    end = time.time() + seconds
    while not os.path.exists(path):
        if time.time() > end:
            raise SystemExit("timed out waiting for %s" % path)
        time.sleep(0.05)


def release(root):
    with open(os.path.join(root, "go"), "wb"):
        pass


def sentinel_case():
    root = scratch()
    try:
        run = start(root, "race", "logs1")
        wait_for(os.path.join(root, "logs1", "mvp.log"))          # past the preflight, child started
        target = os.path.join(root, "results", "suite-race-mvp-results.md")
        with open(target, "xb") as f:
            f.write(SENTINEL)
        release(root)
        out = run.communicate(timeout=60)[0]
        with open(target, "rb") as f:
            kept = f.read()
        problems = []
        if kept != SENTINEL:
            problems.append("the ledger created after the preflight was written over: %r" % kept)
        if run.returncode == 0 or "ALL PASS" in out:
            problems.append("the run reported success")
        return "; ".join(problems) or None
    finally:
        shutil.rmtree(root, ignore_errors=True)


def contenders_case():
    root = scratch()
    try:
        runs = [start(root, "race", "logs%d" % i) for i in (1, 2)]
        for i in (1, 2):
            wait_for(os.path.join(root, "logs%d" % i, "mvp.log"))  # both passed the preflight
        release(root)
        codes = []
        for run in runs:
            run.communicate(timeout=60)
            codes.append(run.returncode)
        with open(os.path.join(root, "results", "suite-race-mvp-results.md"), "rb") as f:
            kept = f.read()
        problems = []
        if sorted(c != 0 for c in codes) != [False, True]:
            problems.append("exit codes %r: exactly one run should have published the name" % codes)
        if kept != b"ledger written by the stub":
            problems.append("the ledger holds %r" % kept)
        return "; ".join(problems) or None
    finally:
        shutil.rmtree(root, ignore_errors=True)


def writers_case():
    missing = []
    for name in WRITERS:
        with open(os.path.join(REPO, "tests", name), encoding="utf-8") as f:
            if OPEN_LINE not in f.read():
                missing.append(name)
    return ("these ledger writers can still overwrite: %s" % ", ".join(missing)) if missing else None


def main():
    ok = True
    for label, case in (("a ledger created after the preflight is refused and left as it was", sentinel_case),
                        ("two runs with one stamp: at most one publishes each name", contenders_case),
                        ("the five ledger writers create their file exclusively when asked", writers_case)):
        problem = case()
        print("%s  %s" % ("FAIL" if problem else "PASS", label))
        if problem:
            print("      " + problem)
        ok &= not problem
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
