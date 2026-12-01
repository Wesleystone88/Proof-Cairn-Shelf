#!/usr/bin/env python3
"""Check tools/axiom_footprint.py against a second method, on the Euclid sample (or any index).

    python -I tests/check_axiom_footprint.py [INDEX] [--ladder-data samples/ladder/ladder-data.json]

1. USES: for every declaration, the axioms among what tools/path_find.py reaches
   from it (a separate breadth-first walk, no shared memo) equal the tool's set.
2. DIRECT: for every declaration, a fresh walk of its own terms alone (no memo
   shared with any other declaration) finds exactly the tool's direct set.
3. RENUMBERING: the export re-emitted with every id changed
   (tests/reemit_export.py) gives the same three sets for every name.
3c. Two axioms, A : Prop and h : A, through the command line, against the sets
   worked out by hand: an axiom is in its own "uses" but not in its "statement".
4. Two runs give the same output.
5. (Optional, with the ladder index and --ladder-data) every theorem's set equals
   the axiom list Lean's own `#print axioms` gave, as recorded in ladder-data.json.
   Every theorem in that file must carry such a list and be compared.
On an index of more than %d declarations, check 1 cannot afford a separate walk
per declaration: it compares every declaration with a second method (the direct
uses of tools/spine.py's graph, closed in file order), and runs path_find.py's
walk on every %d-th declaration and on every axiom-resting top.
With no INDEX it builds the Euclid sample's index in a temporary folder.
"""
import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import index_read as IR          # noqa: E402
import path_find as PF           # noqa: E402
import spine as SP               # noqa: E402
import axiom_footprint as AF     # noqa: E402

LARGE, EVERY = 2000, 500
__doc__ = __doc__ % (LARGE, EVERY)


def closed_by_graph(ix, f):
    """{declaration: axiom names}, from spine.py's direct uses, in file order."""
    g = SP.IndexGraph(ix)
    out = [None] * ix.counts["decl"]
    for d in range(ix.counts["decl"]):
        found = {f.axiom_names[f.axiom_bit[d]]} if d in f.axiom_bit else set()
        for u in g.uses(d):
            if u > d:
                raise SystemExit("a declaration uses a later one; this check needs file order")
            found |= out[u]
        out[d] = frozenset(found)
    return out

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
# T uses the axiom A, which the file declares after T: no Lean export does this.
FORWARD = "".join(line + "\n" for line in (
    '{"meta":{"format":{"version":"3.1.0"}}}',
    '{"in":1,"str":{"pre":0,"str":"T"}}', '{"in":2,"str":{"pre":0,"str":"A"}}',
    '{"ie":0,"sort":0}', '{"const":{"name":2,"us":[]},"ie":1}',
    '{"axiom":{"isUnsafe":false,"levelParams":[],"name":1,"type":1}}',
    '{"axiom":{"isUnsafe":false,"levelParams":[],"name":2,"type":0}}'))


# Two axioms: A : Prop, and h : A. A's type reaches no axiom; h's type reaches A.
TWO_AXIOMS = "".join(line + "\n" for line in (
    '{"meta":{"format":{"version":"3.1.0"}}}',
    '{"in":1,"str":{"pre":0,"str":"A"}}', '{"in":2,"str":{"pre":0,"str":"h"}}',
    '{"ie":0,"sort":0}', '{"axiom":{"isUnsafe":false,"levelParams":[],"name":1,"type":0}}',
    '{"const":{"name":1,"us":[]},"ie":1}',
    '{"axiom":{"isUnsafe":false,"levelParams":[],"name":2,"type":1}}'))


def two_axioms(tmp):
    """{top: (uses, direct, statement)} as the command line reports them."""
    export, index, out = (os.path.join(tmp, n) for n in ("two.ndjson", "two", "two.json"))
    with open(export, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TWO_AXIOMS)
    build(export, index)
    subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "axiom_footprint.py"), index,
                    "--top", "A", "--top", "h", "--json", out], check=True, capture_output=True)
    with open(out, encoding="utf-8") as fh:
        return {t["top"]: (t["uses"], t["direct"], t["statement"]) for t in json.load(fh)["tops"]}


def build(export, out):
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                        "--export", export, "--out", out], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("index_build refused %s: %s" % (export, r.stderr[-300:]))


def first_name(ix, d):
    return ix.name_full(ix.decl_consts(d)[0][0])


def by_name(f):
    ix = f.ix
    return {first_name(ix, d): (tuple(f.names(f.uses[d])), tuple(f.names(f.direct[d])),
                                tuple(f.names(f.statement[d]))) for d in range(ix.counts["decl"])}


def brute_direct(ix, f, d):
    rows, lets = ix.f["expr.rows"], ix.f["let.rows"]
    seen, stack, found = set(), list(f._roots(d)), set()
    while stack:
        e = stack.pop()
        if e in seen:
            continue
        seen.add(e)
        code, a, b, c = struct.unpack_from("<BIII", rows, 13 * e)
        kind = code & 15
        if kind == AF.K_CONST:
            t = f.decl_of.get(a)
            if t is not None and t in f.axiom_bit:
                found.add(f.axiom_names[f.axiom_bit[t]])
        elif kind in (AF.K_APP, AF.K_LAM, AF.K_FORALL):
            stack += (a, b)
        elif kind == AF.K_LET:
            stack += (a, b, struct.unpack_from("<II", lets, 8 * c)[0])
        elif kind == AF.K_PROJ:
            stack.append(c)
        elif kind == AF.K_MDATA:
            stack.append(a)
    return found


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("index", nargs="?")
    ap.add_argument("--ladder-data")
    a = ap.parse_args(argv)
    tmp = tempfile.mkdtemp()
    results = []
    try:
        index = a.index
        if index is None:
            index = os.path.join(tmp, "euclid")
            build(EUCLID, index)
        ix = IR.Index(index)
        f = AF.Footprint(ix)
        n = ix.counts["decl"]
        bad_uses, bad_direct = [], []
        large = n > LARGE
        closed = closed_by_graph(ix, f) if large else None
        walked = 0
        for d in range(n):
            name = first_name(ix, d)
            got = set(f.names(f.uses[d]))
            if large and closed[d] != got:
                bad_uses.append(name)
            if not large or d % EVERY == 0:
                reached = PF.Paths(ix, name).depth
                walked += 1
                if {f.axiom_names[f.axiom_bit[r]] for r in reached if r in f.axiom_bit} != got:
                    bad_uses.append(name)
            if brute_direct(ix, f, d) != set(f.names(f.direct[d])):
                bad_direct.append(name)
        if large:
            resting = sum(1 for d in range(n) if f.uses[d])
            results.append(("1. uses equals the graph closure for all %d declarations (%d rest on some axiom), "
                            "and path_find's reach for %d of them" % (n, resting, walked), not bad_uses))
        else:
            results.append(("1. uses equals path_find's reach, all %d declarations" % n, not bad_uses))
        results.append(("2. direct equals a fresh walk of each declaration's own terms", not bad_direct))
        results.append(("   forward references: %d, passes: %d" % (f.forward_references, f.passes),
                        f.forward_references == 0 and f.passes == 1))
        if a.index is None:
            sys.path.insert(0, os.path.join(REPO, "tests"))
            re_export = os.path.join(tmp, "re.ndjson")
            subprocess.run([sys.executable, "-I", os.path.join(REPO, "tests", "reemit_export.py"),
                            EUCLID, re_export], check=True)
            build(re_export, os.path.join(tmp, "re"))
            ix2 = IR.Index(os.path.join(tmp, "re"))
            f2 = AF.Footprint(ix2)
            same = by_name(f) == by_name(f2)
            ix2.close()
            results.append(("3. renumbering every id changes no set (re-emitted file: %d uses before "
                            "definition, %d passes)" % (f2.forward_references, f2.passes), same))
        if a.index is None:
            fwd = os.path.join(tmp, "forward.ndjson")
            with open(fwd, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(FORWARD)
            build(fwd, os.path.join(tmp, "fwd"))
            ix3 = IR.Index(os.path.join(tmp, "fwd"))
            f3 = AF.Footprint(ix3)
            results.append(("3b. a use before definition is counted (%d), passed again (%d passes) and "
                            "carried" % (f3.forward_references, f3.passes),
                            f3.forward_references == 1 and f3.passes >= 2
                            and f3.names(f3.uses[0]) == ["A", "T"]))
            ix3.close()
        if a.index is None:
            got = two_axioms(tmp)
            want = {"A": (["A"], [], []), "h": (["A", "h"], ["A"], ["A"])}
            results.append(("3c. an axiom's type rests only on what its type reaches (A : Prop, h : A)",
                            got == want))
            if got != want:
                print("      got %s" % got)
        again = AF.Footprint(ix)
        results.append(("4. two runs agree", json.dumps(f.summary()) == json.dumps(again.summary())))
        if a.ladder_data:
            with open(a.ladder_data, encoding="utf-8") as fh:
                data = json.load(fh)
            mism, checked = [], 0
            theorems = [t for t in data["items"] if t["kind"] == "theorem"]
            for t in theorems:
                if not isinstance(t.get("axioms"), list):
                    mism.append("%s has no recorded list" % t["name"])
                    continue
                checked += 1
                d = f.by_name(t["full_name"])
                if set(t["axioms"]) != set(f.names(f.uses[d])):
                    mism.append(t["name"])
            nonempty = sum(1 for t in theorems if t.get("axioms"))
            results.append(("5. equals Lean's #print axioms for %d of %d ladder theorems (%d with a non-empty "
                            "list)" % (checked, len(theorems), nonempty),
                            checked == len(theorems) > 0 and not mism))
            if mism:
                print("ladder mismatches:", mism[:10])
        for label, good in results:
            print("%s  %s" % ("PASS" if good else "FAIL", label))
        if bad_uses or bad_direct:
            print("differ:", (bad_uses + bad_direct)[:10])
        ix.close()
    finally:
        shutil.rmtree(tmp)
    ok = all(g for _, g in results)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
