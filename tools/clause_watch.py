#!/usr/bin/env python3
"""Compare the declarations two shelves share, by portable fingerprint.

    python -I tools/clause_watch.py INDEX_A INDEX_B --out OUT.json

A declaration line goes by the name of its first constant. A name that two lines
print alike in EITHER index, whether or not the other index has it, is set aside:
listed, its lines counted, and left out of the comparison and of the "only in"
counts. Shared names are the others that name a line in both indexes. Each shared
name's portable hash (the whole declaration, tools/reading_list_fingerprint.py)
is computed on both sides.

For every changed name, OUT.json holds both declaration lines with their ids
replaced by what they stand for ("form_a", "form_b"). There an expression is its
portable hash, and "expressions" maps each such hash to its node: kind, binder
kind and name, and the children as hashes again. Nothing is shortened, so both
forms can be rebuilt in full.

Both indexes' names are held in memory. Standard library only.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import index_read as IR                 # noqa: E402
import reading_list_fingerprint as RF   # noqa: E402


def lines_by_name(ix):
    """{name: [declaration rows]}, and how many rows the index has."""
    out = {}
    for d in range(ix.counts["decl"]):
        out.setdefault(ix.name_full(ix.decl(d)[1]), []).append(d)
    return out, ix.counts["decl"]


def form(ix, P, d):
    """Declaration line d with every id replaced; its expressions go into P's memo."""
    return P.resolve(json.loads(ix.decl_line(d).decode("utf-8")))


def nodes(P):
    """{hash: node} for every expression P has hashed."""
    return {h: P._node(i) for i, h in P._exprs.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index_a")
    ap.add_argument("index_b")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    ia, ib = IR.Index(a.index_a), IR.Index(a.index_b, check=False)
    ib.verify()
    names_a, total_a = lines_by_name(ia)
    names_b, total_b = lines_by_name(ib)
    twice = sorted(n for n in set(names_a) | set(names_b)
                   if len(names_a.get(n, ())) > 1 or len(names_b.get(n, ())) > 1)
    aside = set(twice)
    shared = sorted(n for n in names_a if n in names_b and n not in aside)
    only_a = sorted(n for n in names_a if n not in names_b and n not in aside)
    only_b = sum(len(v) for n, v in names_b.items() if n not in names_a and n not in aside)
    hashes_a, hashes_b = RF.portable_of(ia, shared), RF.portable_of(ib, shared)
    changed = [n for n in shared if hashes_a[n] != hashes_b[n]]
    PA, PB = RF.Portable(ia), RF.Portable(ib)
    kinds = {}
    for n in shared:
        k = IR.DECL_KINDS[ia.decl(names_a[n][0])[0]]
        kinds[k] = kinds.get(k, 0) + 1
    entries = [{"name": n, "hash_a": hashes_a[n], "hash_b": hashes_b[n],
                "form_a": form(ia, PA, names_a[n][0]), "form_b": form(ib, PB, names_b[n][0])}
               for n in changed]
    table = nodes(PA)
    table.update(nodes(PB))
    result = {
        "a": {"fingerprint": ia.fingerprint, "declaration_lines": total_a},
        "b": {"fingerprint": ib.fingerprint, "declaration_lines": total_b},
        "set_aside_printed_by_two_lines": twice,
        "set_aside_lines_a": sum(len(names_a.get(n, ())) for n in twice),
        "set_aside_lines_b": sum(len(names_b.get(n, ())) for n in twice),
        "shared": len(shared), "shared_by_kind": kinds,
        "same": len(shared) - len(changed), "changed": len(changed),
        "only_in_a": sum(len(names_a[n]) for n in only_a),
        "only_in_b": only_b,
        "only_in_a_examples": only_a[:40],
        "changed_entries": entries,
        "expressions": table,
    }
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, sort_keys=True, indent=1)
    print("shared names %d: same %d, changed %d. Set aside: %d names (%d lines in A, %d in B). "
          "Lines only in A %d, only in B %d. Expression nodes written: %d"
          % (len(shared), result["same"], len(changed), len(twice), result["set_aside_lines_a"],
             result["set_aside_lines_b"], result["only_in_a"], result["only_in_b"], len(table)))
    ia.close()
    ib.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
