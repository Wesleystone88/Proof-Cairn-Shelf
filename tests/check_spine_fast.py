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
Then the controls of Codex's second review: a diamond whose two users share one
expression; a stream with one edge removed must be seen to differ; and the
reader must refuse a repeated record or a stray byte.
Needs a C compiler (see tools/index_build_c/build.py).
"""
import io
import json
import struct
from array import array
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
sys.path.insert(0, os.path.join(REPO, "tests"))
from check_spine import tiny_export  # noqa: E402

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


def say(good, what):
    print("%s  %s" % ("PASS" if good else "FAIL", what))
    return good


def diamond(tmp):
    """T uses A and B; A and B share the one expression "const X"; A mentions X twice."""
    src, index = os.path.join(tmp, "diamond.ndjson"), os.path.join(tmp, "diamond")
    tiny_export(src, [("X", []), ("A", ["X", "X"]), ("B", ["X"]), ("T", ["A", "B"])])
    IB.build(index, export=src)
    ix = IR.Index(index)
    good = True
    for label, spine in (("Python", PYTHON_SPINE), ("compiled", SF.spine)):
        g, top, idom, depth, reached, cache = spine(ix, "T", keep=True)
        edges = {g.name(d): sorted(g.name(u) for u in cache[d]) for d in reached}
        above = {g.name(n): (None if idom[n] is None else g.name(idom[n])) for n in reached}
        good &= say(edges == {"T": ["A", "B"], "A": ["X"], "B": ["X"], "X": []} and above["X"] == "T",
                    "diamond, %s walk: one edge to X from each user; X hangs from T" % label)
    row = {g.name(d): d for d in reached}
    ix.close()

    real = SF.walk

    class Less:
        """The compiled uses with the edge B -> X taken out."""

        def __init__(self, uses):
            self.uses, self.at, self.undefined = uses, uses.at, uses.undefined

        def __contains__(self, d):
            return d in self.uses

        def __getitem__(self, d):
            found = self.uses[d]
            return array("I", [u for u in found if u != row["X"]]) if d == row["B"] else found

    SF.walk = lambda ix_, top_: Less(real(ix_, top_))
    out = io.StringIO()
    try:
        with redirect_stdout(out):
            passed = check(index, "T", tmp)
    finally:
        SF.walk = real
    return good & say(not passed and "uses DIFFER" in out.getvalue(),
                      "a stream with B -> X removed (same declarations reached) is seen to differ")


def stream(tmp):
    """The reader of the walker's output, fed broken streams."""
    end = 0xFFFFFFFF
    whole = struct.pack("<7I", 1, 1, 0, 0, 0, end, 0)        # row 1 uses row 0; row 0 uses nothing
    cases = [("a repeated declaration record", struct.pack("<10I", 1, 1, 0, 1, 1, 0, 0, 0, end, 0)),
             ("one trailing byte", whole + b"\x00")]
    path = os.path.join(tmp, "uses.u32")

    def refused(data):
        with open(path, "wb") as f:
            f.write(data)
        try:
            SF.Uses(path)
        except SystemExit:
            return True
        return False

    good = say(not refused(whole), "the reader takes a well-formed stream")
    for label, data in cases:
        good &= say(refused(data), "the reader refuses %s" % label)
    return good


def main(argv):
    tmp = tempfile.mkdtemp()
    try:
        euclid = os.path.join(tmp, "euclid")
        IB.build(euclid, export=EUCLID)
        jobs = [(euclid, "Sample.exists_prime_dvd"), (euclid, "Nat.dvd_add_right")]
        jobs += list(zip(argv[::2], argv[1::2]))
        results = [check(index, top, tmp) for index, top in jobs]
        results += [diamond(tmp), stream(tmp)]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if all(results) else "FAILED")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
