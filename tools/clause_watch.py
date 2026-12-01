#!/usr/bin/env python3
"""Compare the declarations two shelves share, by portable fingerprint.

    python -I tools/clause_watch.py INDEX_A INDEX_B --out OUT.json

A declaration line goes by the name of its first constant. Shared names are those
that name a line in both indexes; a name two lines print alike on either side is
set aside and listed. Each shared name's portable hash (the whole declaration,
tools/reading_list_fingerprint.py) is computed on both sides.

For every changed name, OUT.json holds both declarations written out with their
ids replaced by what they stand for.

INDEX_A should be the smaller one: its names are collected first, and INDEX_B is
read for those names only. Standard library only.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import index_read as IR                 # noqa: E402
import reading_list_fingerprint as RF   # noqa: E402


def lines_by_name(ix, wanted=None):
    """{name: [declaration rows]}, and how many rows the index has."""
    out = {}
    for d in range(ix.counts["decl"]):
        name = ix.name_full(ix.decl(d)[1])
        if wanted is None or name in wanted:
            out.setdefault(name, []).append(d)
    return out, ix.counts["decl"]


def written_out(ix, e, memo):
    """Expression e as nested lists, names spelled out. Shared parts are written
    again, so this is for small differences, with a limit on size."""
    budget = [200000]

    def walk(i):
        budget[0] -= 1
        if budget[0] < 0:
            return "..."
        kind, flags, a, b, c = ix.expr(i)
        if kind == 0:
            return ["bvar", a]
        if kind == 2:
            return ["const", ".".join(str(p) for p in memo.name(a))]
        if kind == 3:
            return ["app", walk(a), walk(b)]
        if kind in (4, 5):
            return ["lam" if kind == 4 else "forall", ".".join(str(p) for p in memo.name(c)), walk(a), walk(b)]
        if kind == 7:
            return ["proj", ".".join(str(p) for p in memo.name(a)), b, walk(c)]
        if kind == 8:
            return ["mdata", walk(a)]
        return memo._node(i) if kind in (1, 9, 10) else ["let", [walk(k) for k in memo.children(i)]]

    return walk(e)


def form(ix, P, d):
    line = json.loads(ix.decl_line(d).decode("utf-8"))

    def go(obj, key=None):
        if isinstance(obj, dict):
            return {k: go(v, k) for k, v in obj.items()}
        if isinstance(obj, list):
            if key in RF.NAME_LIST_KEYS or (key == "ctors" and all(isinstance(x, int) for x in obj)):
                return [".".join(str(p) for p in P.name(x)) for x in obj]
            return [go(x) for x in obj]
        if isinstance(obj, int) and not isinstance(obj, bool):
            if key in RF.NAME_KEYS:
                return ".".join(str(p) for p in P.name(obj))
            if key in RF.EXPR_KEYS:
                return written_out(ix, obj, P)
        return obj

    return go(line)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index_a")
    ap.add_argument("index_b")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    ia, ib = IR.Index(a.index_a), IR.Index(a.index_b, check=False)
    ib.verify()
    names_a, total_a = lines_by_name(ia)
    names_b, total_b = lines_by_name(ib, set(names_a))
    twice = sorted(n for n in names_b if len(names_a[n]) > 1 or len(names_b[n]) > 1)
    shared = sorted(n for n in names_b if len(names_a[n]) == 1 and len(names_b[n]) == 1)
    hashes_a, hashes_b = RF.portable_of(ia, shared), RF.portable_of(ib, shared)
    changed = [n for n in shared if hashes_a[n] != hashes_b[n]]
    PA, PB = RF.Portable(ia), RF.Portable(ib)
    kinds = {}
    for n in shared:
        k = IR.DECL_KINDS[ia.decl(names_a[n][0])[0]]
        kinds[k] = kinds.get(k, 0) + 1
    result = {
        "a": {"fingerprint": ia.fingerprint, "declaration_lines": total_a},
        "b": {"fingerprint": ib.fingerprint, "declaration_lines": total_b},
        "set_aside_printed_by_two_lines": twice,
        "shared": len(shared), "shared_by_kind": kinds,
        "same": len(shared) - len(changed), "changed": len(changed),
        "only_in_a": sum(len(v) for n, v in names_a.items() if n not in names_b),
        "only_in_b": total_b - sum(len(v) for v in names_b.values()),
        "only_in_a_examples": sorted(n for n in names_a if n not in names_b)[:40],
        "changed_entries": [{"name": n, "hash_a": hashes_a[n], "hash_b": hashes_b[n],
                             "form_a": form(ia, PA, names_a[n][0]), "form_b": form(ib, PB, names_b[n][0])}
                            for n in changed],
    }
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, sort_keys=True, indent=1)
    print("shared %d, same %d, changed %d, set aside %d, only in A %d, only in B %d"
          % (len(shared), result["same"], len(changed), len(twice), result["only_in_a"], result["only_in_b"]))
    ia.close()
    ib.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
