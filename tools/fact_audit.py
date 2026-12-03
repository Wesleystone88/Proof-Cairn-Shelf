#!/usr/bin/env python3
"""List the `Fact _` constants of an export that are not Mathlib's or Lean's own.

    python -I tools/fact_audit.py INDEX MODULES.tsv OUT.json [--tree SPINE_TREE.md]

Written 2 December 2026 by Claude Code for launch L2 (results/fact-audit-prereg.md).
Counting rule, as pre-registered: a Fact constant is a constant in the export whose type has
the head constant `Fact`, and whose name is neither in Mathlib's name list nor in Lean's core.
(The list in MODULES.tsv, made by tools/lean/ModuleOf.lean, already holds Init, Std and Lean
names as well as Mathlib's and the other packages'; so one lookup serves both.)
NAMES ARE NOT IDENTITIES. The list writes names part by part with no quoting, and so do this
shelf's readers and spine trees, so two different constants can print alike (A.«b.c» and A.b.c).
A constant whose spelling is in the list is therefore NOT known to be the listed constant: it is
reported apart, in `unresolved_by_spelling`, not silently dropped. The count not in the list is a
lower bound, and that count plus the unresolved ones the upper bound. A spine region is given only
when the spelling belongs to one constant of the export and appears once in the tree; otherwise the
row says `tree_unresolved`.
"Head constant" is taken after the type's leading binders (forall) and metadata are peeled; a
constant with such binders is a conditional instance, and is listed as such. Standard library only.
"""
import argparse
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402
import literature_bundles as LB  # noqa: E402  (its Walker reads expression rows)

K_BVAR, K_SORT, K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA, K_NAT, K_STR = range(11)


def render(w, ix, i, budget):
    """A short text of an expression; `budget` is a one-element list of characters left."""
    if budget[0] <= 0:
        return "..."
    k, _, a, b, c = w.e(i)
    if k == K_MDATA:
        return render(w, ix, a, budget)
    if k == K_BVAR:
        s = "#%d" % a
    elif k == K_SORT:
        s = "Sort"
    elif k == K_CONST:
        s = ix.name_full(a)
    elif k == K_NAT:
        s = ix.blob(a).decode("utf-8")
    elif k == K_STR:
        s = repr(ix.blob(a).decode("utf-8"))
    elif k == K_APP:
        head, args = w.spine(i)
        parts = [render(w, ix, x, budget) for x in [head] + args]
        s = "(" + " ".join(parts) + ")"
    elif k in (K_LAM, K_FORALL):
        s = "(%s %s, %s)" % ("fun" if k == K_LAM else "forall", render(w, ix, a, budget), render(w, ix, b, budget))
    elif k == K_PROJ:
        s = "%s.%d" % (render(w, ix, c, budget), b + 1)
    else:
        s = "(let ...)"
    budget[0] -= len(s)
    return s


def run(index, tsv, out, tree):
    ix = IR.Index(index, check=False)
    w = LB.Walker(ix)
    inlist = set()
    with open(tsv, "rb") as f:
        for line in f.read().split(b"\n"):
            if line:
                inlist.add(line.split(b"\t", 1)[0].decode("utf-8"))
    fact_ids = [i for i in (ix.find_names(["Fact"]).get("Fact"),) if i is not None]
    fact = fact_ids[0] if fact_ids else None
    facts_all, rows, listed = 0, [], []
    for d in range(ix.counts["decl"]):
        kind, nm, ty, val = ix.decl(d)[:4]
        for const in ix.decl_consts(d):
            cty = const[3] if kind == 5 else ty
            t, binders = w.strip(cty), 0
            while True:
                k, _, a, b, _ = w.e(t)
                if k != K_FORALL:
                    break
                binders += 1
                t = w.strip(b)
            head, args = w.spine(t)
            hk, _, ha, _, _ = w.e(head)
            if hk != K_CONST or ha != fact:
                continue
            facts_all += 1
            full = ix.name_full(const[0])
            row = {"name": full, "decl_kind": IR.DECL_KINDS[kind], "conditional": binders > 0,
                   "proposition": render(w, ix, args[0], [240]) if args else "(none)"}
            # head constant of the proving term
            v = val
            if v != IR.NONE:
                v = w.strip(v)
                while w.e(v)[0] == K_LAM:
                    v = w.strip(w.e(v)[3])
                h, aa = w.spine(v)
                hk2, _, ha2, _, _ = w.e(h)
                if hk2 == K_CONST and ix.name_full(ha2) == "Fact.intro" and aa:
                    h, aa = w.spine(aa[-1])
                    hk2, _, ha2, _, _ = w.e(h)
                    row["through"] = "Fact.intro"
                row["proof_head"] = ix.name_full(ha2) if hk2 == K_CONST else "(a %s)" % ["bvar", "sort", "const", "app", "lam", "forall", "let", "proj", "mdata"][hk2]
            else:
                row["proof_head"] = "(no value: %s)" % IR.DECL_KINDS[kind]
            (listed if full in inlist else rows).append(row)
    result = {"index_fingerprint": ix.fingerprint, "fact_constants_in_export_all": facts_all,
              "fact_constants_not_in_list": len(rows), "rows": rows,
              "unresolved_by_spelling_count": len(listed), "unresolved_by_spelling": listed,
              "fact_found_in_export": fact is not None}
    if tree:
        every = rows + listed
        wanted = {r["name"] for r in every}
        owners = dict.fromkeys(wanted, 0)
        for d in range(ix.counts["decl"]):
            for const in ix.decl_consts(d):
                full = ix.name_full(const[0])
                if full in owners:
                    owners[full] += 1
        reached = {}
        with open(tree, encoding="utf-8") as f:
            for line in f:
                s = line.lstrip(" ")
                if not s.startswith("- `"):
                    continue
                name, _, rest = s[3:].rpartition("` (")
                if name in wanted:
                    reached.setdefault(name, []).append(
                        {"region": int(rest.rstrip(")\n")), "depth": (len(line) - len(s)) // 2})
        for r in every:
            at = reached.get(r["name"], [])
            r["tree_unresolved"] = bool(at) and (owners[r["name"]] != 1 or len(at) != 1)
            one = at[0] if at and not r["tree_unresolved"] else {}
            r["reached"] = bool(at) if not r["tree_unresolved"] else None
            r["region"] = one.get("region")
            r["spine_depth"] = one.get("depth")
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return result


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("index")
    ap.add_argument("tsv")
    ap.add_argument("out")
    ap.add_argument("--tree")
    a = ap.parse_args(argv)
    box = {}

    def go():
        box["r"] = run(a.index, a.tsv, a.out, a.tree)

    sys.setrecursionlimit(100000)
    threading.stack_size(64 * 1024 * 1024)
    t = threading.Thread(target=go)
    t.start()
    t.join()
    r = box.get("r")
    if r is None:
        return 1
    print("Fact constants in the export (all):", r["fact_constants_in_export_all"])
    print("not in Mathlib's or Lean's name list:", r["fact_constants_not_in_list"])
    print("spelled like a listed name, identity unresolved:", r["unresolved_by_spelling_count"])
    print("rows whose spine region is unresolved:", sum(1 for x in r["rows"] if x.get("tree_unresolved")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
