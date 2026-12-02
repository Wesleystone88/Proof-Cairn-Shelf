#!/usr/bin/env python3
"""Which theorems with an `OpenLiteratureStatements` binder apply one of its field projections to that
binder directly, in their own proof term, with no helper declaration in between?

    python -I tools/literature_direct.py INDEX OUT.json

Written 2 December 2026 by Claude Code, JOB 83 of prompts/CC-8-receipts.md. DESCRIPTIVE AND POST HOC:
this is a candidate explanation of Epstein's "4" found after the pre-registered count did not hold
(results/literature-bundles.md, E1 and E2). It is not a test, and nothing in that file is changed by it.

The set is every theorem with a binder whose type's head constant has the last name part
`OpenLiteratureStatements` (any theorem name), less the structure's own field projections
(`OpenLiteratureStatements.<field>`, which take the structure as their binder). For each, the value is
walked with de Bruijn bookkeeping for the bundle binder. DIRECT means one of two shapes in the theorem's
own term:
  - an application whose head is the constant of one of the structure's field projection functions and
    one of whose arguments is exactly the bundle variable, or
  - a `proj` node whose structure is exactly the bundle variable.
Anything that merely passes the variable to some other declaration is not direct.
Uses tools/literature_bundles.py (its walker) and tools/index_read.py; standard library only.
"""
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402
import literature_bundles as LB  # noqa: E402

STRUCT = "UpperTheory.LiteratureTheorems.OpenLiteratureStatements"
FIELDS = ("localLanglandsExists", "galoisRepOfPolarizedPairLit", "caraianiLocalGlobalDual")


def run(index, out):
    ix = IR.Index(index, check=False)
    w = LB.Walker(ix)
    wanted = ["%s.%s" % (STRUCT, n) for n in FIELDS]
    got = ix.find_names(wanted)
    missing = [n for n in wanted if n not in got]
    if missing:
        sys.exit("field projection not found in the index: %s" % missing)
    proj_ids = {got[n]: n.rsplit(".", 1)[1] for n in wanted}
    memo = {}

    def scan(i, k):
        key = (i, k)
        if key in memo:
            return memo[key]
        memo[key] = frozenset()
        kind, _, a, b, c = w.e(i)
        found = set()
        if kind == LB.K_APP:
            head, args = w.spine(i)
            hk, _, ha, _, _ = w.e(head)
            if hk == LB.K_CONST:
                if ha in proj_ids:
                    for arg in args:
                        sk, _, sa, _, _ = w.e(w.strip(arg))
                        if sk == LB.K_BVAR and sa == k:
                            found.add(proj_ids[ha])
            else:
                found |= scan(head, k)
            for arg in args:
                found |= scan(arg, k)
        elif kind in (LB.K_LAM, LB.K_FORALL):
            found |= scan(a, k) | scan(b, k + 1)
        elif kind == LB.K_LET:
            body = LB.LETU(w.lets, 8 * c)[0]
            found |= scan(a, k) | scan(b, k) | scan(body, k + 1)
        elif kind == LB.K_PROJ:
            sk, _, sa, _, _ = w.e(w.strip(c))
            if sk == LB.K_BVAR and sa == k:
                found.add("proj:%s#%d" % (ix.name_full(a), b))
            else:
                found |= scan(c, k)
        elif kind == LB.K_MDATA:
            found |= scan(a, k)
        memo[key] = frozenset(found)
        return memo[key]

    rows = []
    for d, binders, value in LB.literature_theorems(ix, w, any_name=True):
        if not binders:
            continue
        name = w.name_of_decl(d)
        if name.startswith(STRUCT + "."):
            rows.append({"name": name, "set": "field projection (left out)", "direct": []})
            continue
        direct = set()
        if value != LB.NONE:
            body, n = w.strip(value), 0
            while True:
                kk, _, _, tb, _ = w.e(body)
                if kk != LB.K_LAM:
                    break
                n += 1
                body = w.strip(tb)
            for b in binders:
                if b < n:
                    direct |= scan(body, n - 1 - b)
        rows.append({"name": name, "set": "main", "direct": sorted(direct)})
    main = [r for r in rows if r["set"] == "main"]
    users = [r for r in main if r["direct"]]
    res = {"index_fingerprint": ix.fingerprint, "structure": STRUCT, "field_projections": list(FIELDS),
           "binder_theorems": len(rows), "left_out": len(rows) - len(main), "set_size": len(main),
           "direct_users": len(users), "users": users,
           "users_ending_of_literature": sum(1 for r in users if r["name"].endswith("_of_literature"))}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
        f.write("\n")
    print("theorems with the binder %d, left out %d, set %d, direct users %d"
          % (res["binder_theorems"], res["left_out"], res["set_size"], res["direct_users"]))
    for r in users:
        print(" ", r["name"], r["direct"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.setrecursionlimit(100000)
    threading.stack_size(64 * 1024 * 1024)
    failure = []

    def go():
        try:
            run(sys.argv[1], sys.argv[2])
        except BaseException as e:  # a failure in the thread must be the process's failure too
            failure.append(e)

    t = threading.Thread(target=go)
    t.start()
    t.join()
    if failure:
        raise failure[0]
