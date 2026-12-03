#!/usr/bin/env python3
"""tools/names_speed.py must not call a lookup "found" unless it returned the drawn id.

    python -I tests/check_names_speed.py

Codex's fourth review: stub a reader that returns nothing for one sampled name and a
different valid id for another, while its bulk lookup returns a complete correct map.
The timing run must keep its timings, count the missing and the wrong single results
apart, fail its correctness check, and compare the whole bulk map with the drawn ids
too. Runs `time` against a stub index_read.py in a scratch folder. Standard library only.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = ["n%d" % i for i in range(8)]
IDS = [100 + i for i in range(8)]
STUB = '''
class BadIndex(Exception):
    pass


MISSING_SINGLE = {missing_single}
WRONG_SINGLE = {wrong_single}
WRONG_BULK = {wrong_bulk}
TRUTH = {truth}


class Index:
    def __init__(self, folder, check=True):
        pass

    def close(self):
        pass

    def find_name(self, q):
        if q in MISSING_SINGLE:
            return None
        if q in WRONG_SINGLE:
            return TRUTH[q] + 1
        return TRUTH[q]

    def find_names(self, names):
        return {{q: (TRUTH[q] + 7 if q in WRONG_BULK else TRUTH[q]) for q in names}}
'''


def run(tmp, label, missing, wrong, wrong_bulk):
    tools = os.path.join(tmp, "tools-" + label)
    os.makedirs(tools)
    with open(os.path.join(tools, "index_read.py"), "w", encoding="utf-8", newline="\n") as f:
        f.write(STUB.format(missing_single=repr(set(missing)), wrong_single=repr(set(wrong)),
                            wrong_bulk=repr(set(wrong_bulk)), truth=repr(dict(zip(NAMES, IDS)))))
    draw = os.path.join(tmp, "draw.json")
    if not os.path.exists(draw):
        with open(draw, "w", encoding="utf-8") as f:
            json.dump({"seed": 0, "drawn_from": 8, "names": NAMES, "ids": IDS}, f)
    out = os.path.join(tmp, "out-%s.json" % label)
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "names_speed.py"), "time", tools,
                        "fixture-index", draw, out], capture_output=True, text=True)
    try:
        with open(out, encoding="utf-8") as f:
            return r.returncode, json.load(f), r.stdout + r.stderr
    except OSError:
        return r.returncode, None, r.stdout + r.stderr


def main():
    tmp = tempfile.mkdtemp()
    results = []

    def say(good, what, note=""):
        results.append(good)
        print("%s  %s" % ("PASS" if good else "FAIL", what))
        if not good and note:
            print("      " + note[:500])

    try:
        code, r, text = run(tmp, "bad", missing=["n3"], wrong=["n5"], wrong_bulk=[])
        say(r is not None and code != 0, "a missing and a wrong single result fail the run, and the timings are kept",
            "exit %s, output %s" % (code, text))
        r = r or {}
        say(r.get("singles_missing") == 1 and r.get("singles_wrong") == 1 and r.get("singles_correct") == 6,
            "missing, wrong and correct singles are counted apart (1, 1, 6)", json.dumps(r))
        say(r.get("correct") is False and "singles_seconds" in r and "bulk_seconds" in r,
            "the correctness check failed, with the timings still there", json.dumps(r))
        say(r.get("bulk_wrong") == 0 and r.get("bulk_missing") == 0,
            "the complete, correct bulk map is counted as correct", json.dumps(r))

        code, r, text = run(tmp, "bulk", missing=[], wrong=[], wrong_bulk=["n2"])
        r = r or {}
        say(code != 0 and r.get("bulk_wrong") == 1 and r.get("correct") is False,
            "a wrong entry in the bulk map is found by comparing the whole mapping", json.dumps(r))

        code, r, text = run(tmp, "good", missing=[], wrong=[], wrong_bulk=[])
        r = r or {}
        say(code == 0 and r.get("correct") is True and r.get("singles_correct") == 8,
            "all correct: the run succeeds", json.dumps(r) + text)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if all(results) else "FAILED")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
