#!/usr/bin/env python3
"""What a declaration needs, found a second way: backward sweeps in file order.

    python -I tools/reductor_sweep.py INDEX TOP --out OUT.json [--marks FOLDER]

The same definition of "needed" as tools/path_find.py, but no walk from the top:
the index is read from the end towards the start (FRAMEWORK.md, Addendum 3).
Declarations and expressions are taken in reverse file order; a marked one marks
what it points at.

One pass would be enough if everything pointed at an earlier line. Expressions
do, but a shared expression can name a constant whose declaration line comes
LATER than the expression (an inductive block writes its own types' expressions
first). So sweeps repeat until one marks nothing that it has already passed.

--marks writes expr.marks and decl.marks (one byte per id; non-zero = reached)
into FOLDER. Standard library only. Shares tools/index_read.py with path_find.py.
"""
import argparse
import bisect
import json
import os
import struct
import sys
import time
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

TODO, DONE = 1, 2
AXIOM, INDUCTIVE = 3, 5


def column(ix, name):
    a = array("I")
    a.frombytes(bytes(ix.f[name]))
    return a


def sweep(ix, top_full, progress=False):
    t0 = time.time()
    ndecl, nexpr = ix.counts["decl"], ix.counts["expr"]
    decl_of = {}
    for d in range(ndecl):
        for row in ix.decl_consts(d):
            decl_of[row[0]] = d
    top_name = ix.find_name(top_full)
    if top_name is None or top_name not in decl_of:
        raise SystemExit("no declaration named %r" % top_full)
    top = decl_of[top_name]

    # how many expression lines come before each declaration line
    name_line, level_line = column(ix, "name.line"), column(ix, "level.line")
    del name_line[0], level_line[0]                 # row 0 has no line
    before = array("L", [0]) * ndecl
    for d in range(ndecl):
        line = ix.decl(d)[4]
        before[d] = (line - 1 - bisect.bisect_left(name_line, line)
                     - bisect.bisect_left(level_line, line) - d)
    del name_line, level_line

    expr = ix.f["expr.rows"]
    lets = ix.f["let.rows"]
    em = bytearray(nexpr)
    dm = bytearray(ndecl)
    dm[top] = TODO
    undefined = set()
    unpack = struct.Struct("<BIII").unpack_from
    passes, late = 0, True
    late_by_pass = []

    while late:
        passes += 1
        late = 0
        pos = nexpr                                 # expressions >= pos are behind us
        at = ndecl                                  # declarations >= at are behind us

        def use(name):
            nonlocal late
            d = decl_of.get(name)
            if d is None:
                undefined.add(name)
            elif not dm[d]:
                dm[d] = TODO
                if d >= at:
                    late += 1

        def child(e):
            nonlocal late
            if not em[e]:
                em[e] = TODO
                if e >= pos:
                    late += 1

        def expressions(lo):
            nonlocal pos
            while True:
                i = em.rfind(TODO, lo, pos)
                if i < 0:
                    break
                pos = i
                em[i] = DONE
                code, a, b, c = unpack(expr, 13 * i)
                kind = code & 15
                if kind == 3 or kind == 4 or kind == 5:      # app, lam, forallE
                    child(a)
                    child(b)
                elif kind == 2:                              # const
                    use(a)
                elif kind == 6:                              # letE
                    child(a)
                    child(b)
                    child(struct.unpack_from("<II", lets, 8 * c)[0])
                elif kind == 7:                              # proj
                    use(a)
                    child(c)
                elif kind == 8:                              # mdata
                    child(a)
            pos = lo

        for d in range(ndecl - 1, -1, -1):
            at = d + 1
            expressions(before[d])
            if dm[d] == TODO:
                at = d                              # naming itself is not "late"
                dm[d] = DONE
                kind, _, ty, value = ix.decl(d)[:4]
                if kind == INDUCTIVE:
                    for row in ix.decl_consts(d):
                        child(row[3])
                    for rule in ix.decl_rules(d):
                        child(rule[3])
                else:
                    child(ty)
                    if value != IR.NONE:
                        child(value)
            if progress and d % 200000 == 0:
                sys.stderr.write("  pass %d: at declaration %d, %.0f s\n" % (passes, d, time.time() - t0))
                sys.stderr.flush()
        at = 0
        expressions(0)
        late_by_pass.append(late)
        if progress:
            sys.stderr.write("  pass %d done: %d marks behind the sweep, %.0f s\n"
                             % (passes, late, time.time() - t0))
            sys.stderr.flush()

    assert em.count(TODO) == 0 and dm.count(TODO) == 0
    return top, dm, em, undefined, passes, late_by_pass, time.time() - t0


def summary(ix, top, dm, em, undefined):
    root_memo = {0: ""}

    def prefix(n):
        """The first part of a name."""
        chain = []
        while n and n not in root_memo:
            chain.append(n)
            n = ix.name(n)[1]
        got = root_memo[n]
        for m in reversed(chain):
            if not got:
                kind, _, num = ix.name(m)
                got = ix.name_part(m).decode("utf-8") if kind == 1 else str(num)
            root_memo[m] = got
        return got

    reached, axioms, by_prefix, by_kind = [], [], {}, {}
    d = dm.find(DONE)
    while d >= 0:
        if d != top:
            kind, name = ix.decl(d)[:2]
            full = ix.name_full(name)
            k = IR.DECL_KINDS[kind]
            reached.append((full, k))
            by_kind[k] = by_kind.get(k, 0) + 1
            p = prefix(name)
            by_prefix[p] = by_prefix.get(p, 0) + 1
            if kind == AXIOM:
                axioms.append(full)
        d = dm.find(DONE, d + 1)

    # literal expressions among the reached ones (not followed by this definition)
    literals = {"natVal": 0, "strVal": 0}
    view = memoryview(ix.f["expr.rows"])
    i = em.find(DONE)
    while i >= 0:
        kind = view[13 * i] & 15
        if kind == 9:
            literals["natVal"] += 1
        elif kind == 10:
            literals["strVal"] += 1
        i = em.find(DONE, i + 1)

    names = {n for n, _ in reached}
    return {
        "reachable_declarations_without_top": len(reached),
        "reachable_declarations_with_top": len(reached) + 1,
        "declarations_total": ix.counts["decl"],
        "distinct_expressions": em.count(DONE),
        "expressions_total": ix.counts["expr"],
        "axioms": sorted(axioms),
        "by_kind": dict(sorted(by_kind.items())),
        "by_prefix": dict(sorted(by_prefix.items(), key=lambda kv: (-kv[1], kv[0]))),
        "undefined_names": sorted(ix.name_full(n) for n in undefined),
        "literal_expressions": literals,
        "literal_types_reached": {n: n in names for n in ("Nat", "String")},
    }, sorted(reached)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("top")
    ap.add_argument("--out", required=True)
    ap.add_argument("--marks")
    ap.add_argument("--progress", action="store_true")
    a = ap.parse_args(argv)
    ix = IR.Index(a.index, check=False)
    top, dm, em, undefined, passes, late_by_pass, secs = sweep(ix, a.top, a.progress)
    if a.marks:
        os.makedirs(a.marks, exist_ok=True)
        for name, data in (("decl.marks", dm), ("expr.marks", em)):
            with open(os.path.join(a.marks, name), "wb") as f:
                f.write(data)
    result, reached = summary(ix, top, dm, em, undefined)
    result.update({"fingerprint": ix.fingerprint, "top": a.top, "passes": passes,
                   "late_marks_by_pass": late_by_pass, "sweep_seconds": round(secs, 1),
                   "reached": [list(x) for x in reached]})
    with open(a.out, "wb") as f:
        f.write((json.dumps(result, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    sys.stderr.write("done: %d declarations (without the top), %d expressions, %d passes, %.0f s\n"
                     % (result["reachable_declarations_without_top"], result["distinct_expressions"],
                        passes, secs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
