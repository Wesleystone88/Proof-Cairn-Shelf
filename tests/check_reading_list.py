#!/usr/bin/env python3
"""Check tools/reading_list.py.

    python -I tests/check_reading_list.py LADDER_FOLDER

A. The Odd Ladder: Ladder.odd_meets_gauss, whose statement is
   `oddSum n + n = triSum n + triSum n`. The Ladder names on the list must be
   exactly N, add, instAddN, oddSum and triSum, and no ladder theorem may be
   reached. mul is NOT expected: it is used in the proof, not in the statement.
B. The stage-4 fixtures: from every top, the reading list, the theorems met and
   their hop counts against a second walk made from the export's text with json
   (it shares no code with the tool or the index reader).
"""
import json
import os
import shutil
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
import index_build as IB   # noqa: E402
import index_read as IR    # noqa: E402
import make_synth          # noqa: E402
import reading_list as RL  # noqa: E402

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TWO = os.path.join(REPO, "samples", "translator", "sample0-two-plus-three", "two_plus_three.ndjson")


def read(p):
    with open(p, "rb") as f:
        return f.read()


def ladder(folder):
    ix = IR.Index(os.path.join(folder, "ladder-index"))
    reading, theorems = RL.ReadingList(ix, "Ladder.odd_meets_gauss").split()
    ix.close()
    ours = [(n, k, h) for n, k, h in reading if "Ladder" in n]
    others = [(n, k, h) for n, k, h in reading if "Ladder" not in n]
    print("reading list: %d declarations; theorems met and not entered: %d" % (len(reading), len(theorems)))
    print("  from the ladder (%d):" % len(ours))
    for n, k, h in ours:
        print("    %d  %-9s %s" % (h, k, n))
    print("  from Lean's core (%d): %s" % (len(others), ", ".join(n for n, _, _ in others)))
    print("  theorems met: %s" % (", ".join(n for n, _, _ in theorems) or "none"))
    short = {n.split("Ladder.")[-1] for n, _, _ in ours}
    return (short == {"N", "add", "instAddN", "oddSum", "triSum"}
            and not any("Ladder" in n for n, _, _ in theorems))


def text_walk(data):
    """{constant: (declaration number, kind, names used in its type, names used elsewhere)}"""
    names, exprs, decls = {0: ""}, {}, []
    for line in data.split(b"\n")[:-1]:
        o = json.loads(line)
        if "in" in o:
            if "str" in o:
                pre, part = o["str"]["pre"], o["str"]["str"]
            else:
                pre, part = o["num"]["pre"], str(o["num"]["i"])
            names[o["in"]] = (names[pre] + "." + part) if names[pre] else part
        elif "ie" in o:
            exprs[o["ie"]] = o
        elif "il" not in o and "meta" not in o:
            decls.append(o)
    memo = {}

    def consts(root):
        stack = [root]
        while stack:
            e = stack[-1]
            if e in memo:
                stack.pop()
                continue
            o = exprs[e]
            kids, mine = [], set()
            if "const" in o:
                mine.add(names[o["const"]["name"]])
            elif "app" in o:
                kids = [o["app"]["fn"], o["app"]["arg"]]
            elif "lam" in o or "forallE" in o:
                b = o.get("lam") or o.get("forallE")
                kids = [b["type"], b["body"]]
            elif "letE" in o:
                kids = [o["letE"]["type"], o["letE"]["value"], o["letE"]["body"]]
            elif "proj" in o:
                mine.add(names[o["proj"]["typeName"]])
                kids = [o["proj"]["struct"]]
            elif "mdata" in o:
                kids = [o["mdata"]["expr"]]
            todo = [k for k in kids if k not in memo]
            if todo:
                stack += todo
                continue
            for k in kids:
                mine |= memo[k]
            memo[e] = frozenset(mine)
            stack.pop()
        return memo[root]

    out = {}
    for n, o in enumerate(decls):
        (kind, v), = o.items()
        if kind == "inductive":
            parts = v["types"] + v["ctors"] + v["recs"]
            types = set().union(*[consts(p["type"]) for p in parts])
            rest = set().union(set(), *[consts(r["rhs"]) for rec in v["recs"] for r in rec["rules"]])
        else:
            parts = [v]
            types = set(consts(v["type"]))
            rest = set(consts(v["value"])) if "value" in v else set()
        for p in parts:
            out[names[p["name"]]] = (n, kind, types, rest)
    return out


def truth_for(truth, top):
    """{declaration number: hops} by the rules written in the tool's docstring."""
    first = truth[top]
    dist, layer, depth = {first[0]: 0}, [first], 0
    while layer:
        depth += 1
        nxt = []
        for n, kind, types, rest in layer:
            if kind == "thm":
                used = types if n == first[0] else set()
            elif kind == "opaque":
                used = types
            else:
                used = types | rest
            for c in used:
                if c in truth and truth[c][0] not in dist:
                    dist[truth[c][0]] = depth
                    nxt.append(truth[c])
        layer = nxt
    return dist


def fixtures():
    cases = [("euclid", read(EUCLID)), ("two_plus_three", read(TWO))]
    for seed, n in ((7, 1500), (11, 3000), (23, 400)):
        cases.append(("synthetic seed %d" % seed, make_synth.build(decls=n, seed=seed, first_ie=0)[0]))
    ok = True
    tmp = tempfile.mkdtemp(prefix="shelf-read-")
    try:
        for k, (label, data) in enumerate(cases):
            src = os.path.join(tmp, "%d.ndjson" % k)
            with open(src, "wb") as f:
                f.write(data)
            IB.build(os.path.join(tmp, "ix%d" % k), export=src)
            ix = IR.Index(os.path.join(tmp, "ix%d" % k))
            truth = text_walk(data)
            tops = sorted(truth)
            tops = tops[::max(1, len(tops) // 150)]
            wrong, skipped_theorems = [], 0
            for top in tops:
                p = RL.ReadingList(ix, top)
                if sorted(p.depth.items()) != sorted(truth_for(truth, top).items()):
                    wrong.append(top)
                skipped_theorems += len(p.split()[1])
            print("fixture %-22s %3d tops, %6d theorems met, %d wrong" % (label, len(tops), skipped_theorems, len(wrong)))
            ok &= not wrong
            ix.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return ok


def main(folder):
    a = ladder(folder)
    b = fixtures()
    print("OK" if a and b else "FAILED")
    return 0 if a and b else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
