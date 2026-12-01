#!/usr/bin/env python3
"""Check that tools/spine_fast.py (the compiled walk) matches tools/spine.py.

    python -I tests/check_spine_fast.py [INDEX TOP ...]

Always runs on the Euclid sample; each INDEX TOP pair given is checked too (for
example the Odd Ladder's index). For each:
 1. the walker reaches the same declarations, and for each of them finds the same
    set of direct uses as spine.py's own walk, with the same undefined names;
 2. the JSON report (apart from the time taken) and the Markdown with the tree are
    identical;
 3. the brute-force check passes from the compiled uses.
Needs a C compiler (see tools/index_build_c/build.py).
"""
import io
import json
import os
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import index_build as IB    # noqa: E402
import index_read as IR     # noqa: E402
import spine as SP          # noqa: E402
import spine_fast as SF     # noqa: E402

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
PYTHON_SPINE = SP.spine


def report(spine_function, index, top, tmp):
    """(JSON without the time, Markdown, printed lines, exit code) of spine.main."""
    j, m = os.path.join(tmp, "s.json"), os.path.join(tmp, "s.md")
    SP.spine = spine_function
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = SP.main([index, top, "--json", j, "--md", m, "--tree", "--brute-force"])
    SP.spine = PYTHON_SPINE
    with open(j, encoding="utf-8") as f:
        s = json.load(f)
    s.pop("seconds")
    with open(m, "rb") as f:
        md = f.read()
    # the first line printed ends with the time taken
    lines = buf.getvalue().splitlines()
    lines[0] = lines[0].rsplit(",", 1)[0]
    return s, md, lines, code


def check(index, top, tmp):
    ix = IR.Index(index)
    g, t, idom, depth, reached, cache = PYTHON_SPINE(ix, top, keep=True)
    fg, ft, fidom, fdepth, freached, fast = SF.spine(ix, top, keep=True)
    differing = [d for d in reached if set(cache[d]) != set(fast[d]) or len(fast[d]) != len(set(fast[d]))]
    one = (t == ft and reached == freached and idom == fidom and depth == fdepth and not differing
           and g.undefined == fg.undefined and set(fast.at) == set(reached))
    ix.close()
    a, b = report(PYTHON_SPINE, index, top, tmp), report(SF.spine, index, top, tmp)
    two = a[0] == b[0] and a[1] == b[1]
    three = a[2] == b[2] and a[3] == b[3] == 0
    print("%s  %s: %d declarations, uses %s, reports %s, brute force %s" % (
        "PASS" if one and two and three else "FAIL", top, len(reached),
        "same" if one else "DIFFER (%d rows)" % len(differing), "identical" if two else "DIFFER",
        "passes" if three else "FAILS"))
    return one and two and three


def main(argv):
    tmp = tempfile.mkdtemp()
    try:
        euclid = os.path.join(tmp, "euclid")
        IB.build(euclid, export=EUCLID)
        jobs = [(euclid, "Sample.exists_prime_dvd"), (euclid, "Nat.dvd_add_right")]
        jobs += list(zip(argv[::2], argv[1::2]))
        results = [check(index, top, tmp) for index, top in jobs]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if all(results) else "FAILED")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
