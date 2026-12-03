#!/usr/bin/env python3
"""Which theorems with an `OpenLiteratureStatements` binder apply one of its field projections to that
binder directly, in their own proof term, with no helper declaration in between?

    python -I tools/literature_direct.py INDEX OUT.json

Written 2 December 2026 by Claude Code, JOB 83 of prompts/CC-8-receipts.md; changed 3 December 2026 after
Codex's review C20. DESCRIPTIVE AND POST HOC: this is a candidate explanation of Epstein's "4" found after
the pre-registered count did not hold (results/literature-bundles.md, E1 and E2). It is not a test, and
nothing in that file is changed by it.

The set is every theorem with a binder whose type's head constant has the last name part
`OpenLiteratureStatements` (any theorem name), less exactly the three field projection declarations of
the structure (their names are listed in the output; a theorem merely NAMED under the structure stays in).
For each, the proof term is walked with de Bruijn bookkeeping for the bundle binder: the domains of the
leading lambdas after the binder's own (a later binder's type can depend on it) and the body under them.
DIRECT means one of two shapes in the theorem's own term:
  - an application whose head is the constant of one of the structure's field projection functions and
    whose RECEIVER argument (the slot of the structure value, read off the projection function's own
    value) is exactly the bundle variable, or
  - a `proj` node of that structure whose operand is exactly the bundle variable.
Passing the variable to another declaration, or in another argument slot of a projection application,
is not direct. No helper's body is followed and a `let` alias is not followed.
Each reported theorem carries its term witnesses. A theorem whose bundle binder cannot be lined up with a
leading lambda of its value, and with no direct read found, is listed as UNRESOLVED, not as "no read".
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


def projections(ix, w):
    """{name id of a field projection function: description}, read from the declarations themselves."""
    wanted = {"%s.%s" % (STRUCT, f): f for f in FIELDS}
    parts = {f.encode() for f in FIELDS}
    hits = {n: [] for n in wanted}
    for d in range(ix.counts["decl"]):
        nm = ix.decl(d)[1]
        if ix.name_part(nm) in parts:
            full = ix.name_full(nm)
            if full in hits:
                hits[full].append(d)
    out = {}
    for full, ds in hits.items():
        if len(ds) != 1:
            sys.exit("%d declarations print as %s; exactly one is needed" % (len(ds), full))
        d = ds[0]
        row = ix.decl(d)
        value = row[3]
        if value == LB.NONE:
            sys.exit("%s has no value to read its receiver slot from" % full)
        domains, body = w.lambdas(value)
        kind, _, a, b, c = w.e(body)
        ok = kind == LB.K_PROJ and domains and ix.name_full(a) == STRUCT
        if ok:
            ck, _, ca, _, _ = w.e(w.strip(c))
            ok = ck == LB.K_BVAR and ca == 0
        if not ok:
            sys.exit("%s is not `fun ... self => self.i` of %s" % (full, STRUCT))
        out[row[1]] = {"decl": d, "name": full, "field": wanted[full], "field_index": b,
                       "receiver_slot": len(domains) - 1}
    return out


def render(ix, w, i, budget):
    if budget[0] <= 0:
        return "..."
    budget[0] -= 1
    kind, _, a, b, c = w.e(i)
    if kind == LB.K_MDATA:
        return render(ix, w, a, budget)
    if kind == LB.K_BVAR:
        return "#%d" % a
    if kind == LB.K_SORT:
        return "Sort"
    if kind == LB.K_CONST:
        return ix.name_full(a)
    if kind == LB.K_APP:
        head, args = w.spine(i)
        return "(" + " ".join(render(ix, w, x, budget) for x in [head] + args) + ")"
    if kind in (LB.K_LAM, LB.K_FORALL):
        word = "fun" if kind == LB.K_LAM else "forall"
        return "(%s _ : %s, %s)" % (word, render(ix, w, a, budget), render(ix, w, b, budget))
    if kind == LB.K_PROJ:
        return "%s.proj[%s %d]" % (render(ix, w, c, budget), ix.name_full(a), b)
    return "<let or literal>"


def binder_structures(ix, w, ty):
    """{binder index of the type: full name of the head of its domain, for the bundle-named ones}"""
    out, t, idx = {}, w.strip(ty), 0
    while True:
        k, _, a, b, _ = w.e(t)
        if k != LB.K_FORALL:
            return out
        head, _ = w.spine(a)
        hk, _, ha, _, _ = w.e(head)
        if hk == LB.K_CONST and ix.name_part(ha) == b"OpenLiteratureStatements":
            out[idx] = ix.name_full(ha)
        idx += 1
        t = w.strip(b)


def run(index, out):
    ix = IR.Index(index, check=False)
    w = LB.Walker(ix)
    proj = projections(ix, w)
    by_index = {p["field_index"]: p["field"] for p in proj.values()}
    omit = {p["decl"] for p in proj.values()}
    memo = {}

    def scan(i, k):
        """{(field, form, expression id, de Bruijn index there): (path, receiver slot or None)}"""
        key = (i, k)
        got = memo.get(key)
        if got is not None:
            return got
        found = {}

        def merge(sub, step, kk):
            for key2, (path, slot) in scan(sub, kk).items():
                found.setdefault(key2, ((step,) + path, slot))

        def is_var(e):
            sk, _, sa, _, _ = w.e(w.strip(e))
            return sk == LB.K_BVAR and sa == k

        kind, _, a, b, c = w.e(i)
        if kind == LB.K_APP:
            head, args = w.spine(i)
            hk, _, ha, _, _ = w.e(head)
            if hk == LB.K_CONST:
                p = proj.get(ha)
                if p and len(args) > p["receiver_slot"] and is_var(args[p["receiver_slot"]]):
                    found[(p["field"], "application of the projection function", i, k)] = ((), p["receiver_slot"])
            else:
                merge(head, "head", k)
            for n, arg in enumerate(args):
                merge(arg, "argument %d" % n, k)
        elif kind in (LB.K_LAM, LB.K_FORALL):
            word = "lambda" if kind == LB.K_LAM else "forall"
            merge(a, word + " domain", k)
            merge(b, word + " body", k + 1)
        elif kind == LB.K_LET:
            body = LB.LETU(w.lets, 8 * c)[0]
            merge(a, "let type", k)
            merge(b, "let value", k)
            merge(body, "let body", k + 1)
        elif kind == LB.K_PROJ:
            if is_var(c):
                if ix.name_full(a) == STRUCT:
                    found[(by_index.get(b, "field #%d" % b), "proj node", i, k)] = ((), None)
            else:
                merge(c, "proj operand", k)
        elif kind == LB.K_MDATA:
            merge(a, "mdata", k)
        memo[key] = found
        return found

    rows, omitted, all_structs = [], [], set()
    for d, binders, value in LB.literature_theorems(ix, w, any_name=True):
        if not binders:
            continue
        name = w.name_of_decl(d)
        structs = binder_structures(ix, w, ix.decl(d)[2])
        all_structs.update(structs.values())
        if d in omit:
            omitted.append(name)
            continue
        witnesses, unaligned = [], []
        domains, body = w.lambdas(value) if value != LB.NONE else ([], None)
        n = len(domains)
        for bnd in binders:
            if bnd >= n:
                unaligned.append({"binder": bnd, "why": "no value" if value == LB.NONE else
                                  "the value starts with %d lambdas" % n})
                continue
            places = [("domain of lambda %d" % i, domains[i], i - 1 - bnd) for i in range(bnd + 1, n)]
            places.append(("body", body, n - 1 - bnd))
            for where, term, k in places:
                for (field, form, node, kk), (path, slot) in sorted(scan(term, k).items(), key=lambda x: x[1][0]):
                    witnesses.append({"binder": bnd, "binder_structure": structs.get(bnd), "field": field,
                                      "form": form, "receiver_slot": slot, "receiver": "#%d" % kk,
                                      "where": where, "path": list(path), "expr_id": node,
                                      "subterm": render(ix, w, node, [60])[:600]})
        rows.append({"name": name, "direct": sorted({x["field"] for x in witnesses}),
                     "witnesses": witnesses, "unaligned": unaligned})
    users = [r for r in rows if r["direct"]]
    unresolved = [{"name": r["name"], "unaligned": r["unaligned"]}
                  for r in rows if r["unaligned"] and not r["direct"]]
    res = {"index_fingerprint": ix.fingerprint, "structure": STRUCT,
           "projections": [{k: v for k, v in p.items() if k != "decl"}
                           for p in sorted(proj.values(), key=lambda p: p["field_index"])],
           "binder_theorems": len(rows) + len(omitted), "omitted": sorted(omitted), "left_out": len(omitted),
           "set_size": len(rows), "direct_users": len(users),
           "users_ending_of_literature": sum(1 for r in users if r["name"].endswith("_of_literature")),
           "unresolved": unresolved, "users": users,
           "binder_structures": sorted(all_structs)}
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("theorems with the binder %d, left out %d, set %d, direct users %d, unresolved %d"
          % (res["binder_theorems"], res["left_out"], res["set_size"], res["direct_users"], len(unresolved)))
    for r in users:
        print(" ", r["name"], r["direct"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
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
