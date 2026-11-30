#!/usr/bin/env python3
"""Check tools/path_find_readable.py.

    python -I tests/check_pathfinder_readable.py LADDER_FOLDER LADDER_NDJSON

LADDER_FOLDER is the one tests/check_pathfinder.py takes (ladder-index and
ladder-data.json); LADDER_NDJSON is the export that index was built from.

A. Both options off: tests/check_pathfinder.py, unchanged, run against the copy
   instead of path_find.py; and the same needed set and routes as path_find.py.
B. --via: every label along every route from the ladder's top, against a walk of
   the export's text that keeps types apart from bodies.
C. --fold: made-up names with known parents, and what a route does with them.
"""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)
import path_find as ORIGINAL     # noqa: E402
import path_find_readable as PR  # noqa: E402
sys.modules["path_find"] = PR    # check_pathfinder imports "path_find"
import check_pathfinder as CP    # noqa: E402
import index_build as IB         # noqa: E402
import index_read as IR          # noqa: E402

TWO = os.path.join(REPO, "samples", "translator", "sample0-two-plus-three", "two_plus_three.ndjson")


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


def off(folder):
    assert CP.PF is PR
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    with contextlib.redirect_stdout(out):
        code = CP.main([folder])
        out.flush()
    text = out.buffer.getvalue().decode("utf-8")
    print("check_pathfinder.py against the copy:")
    print("\n".join(line for line in text.splitlines()
                    if "**PASS**" in line or "**FAIL**" in line or line.startswith(("OK", "FAILED"))))
    return code == 0


def same_output(folder):
    ix = IR.Index(os.path.join(folder, "ladder-index"))
    top = "Ladder.odd_meets_gauss"
    a, b = ORIGINAL.Paths(ix, top), PR.Paths(ix, top)
    names = [ix.name_full(r[0]) for d in range(0, ix.counts["decl"], 97) for r in ix.decl_consts(d)]
    names += [n for n, _, _ in a.needed()]
    ok = a.needed() == b.needed() and all(a.route(n) == b.route(n) for n in names)
    print("both options off: needed set and %d routes equal path_find's: %s" % (len(names), ok))
    ix.close()
    return ok


def labels(folder, ndjson):
    with open(ndjson, "rb") as f:
        truth = text_walk(f.read())
    ix = IR.Index(os.path.join(folder, "ladder-index"))
    p = PR.Paths(ix, "Ladder.odd_meets_gauss")
    count, wrong = {}, []
    for piece, _, _ in p.needed():
        names, hows = p.route(piece, via=True)
        if names != p.route(piece):
            wrong.append((piece, "route changed"))
        for used, user, how in zip(names, names[1:], hows):
            want = (PR.BLOCK if truth[used][0] == truth[user][0]
                    else PR.STATEMENT if used in truth[user][2] else PR.PROOF)
            count[how] = count.get(how, 0) + 1
            if how != want:
                wrong.append((used, user, how, want))
    print("via labels along every route: %s; wrong: %s" % (count, wrong[:3] or "none"))
    ix.close()
    return not wrong


FOLDS = {                      # name -> what it should fold into
    "A": "A", "A.f": "A.f", "A.f._proof_1": "A.f", "A.f.match_1": "A.f", "A.f.eq_2": "A.f",
    "A.f.proof_12.extra": "A.f", "A.f._cstage1": "A.f", "A.f.eq_def": "A.f.eq_def",
    "A.f.match_x": "A.f.match_x", "A.f._sunfold.eq_1": "A.f", "B._aux_x": "B._aux_x",
    "_private.M.N.0.A.g": "_private.M.N.0.A.g", "_private.M.N.0.A.g._proof_3": "_private.M.N.0.A.g",
    "_private.M.N.0.A.f.match_1": "A.f",
}


def folds():
    """A tiny export with the names above as axioms."""
    with open(TWO, "rb") as f:
        lines = [f.read().split(b"\n")[0]]
    ids = {"": 0}

    def name(parts):
        key = ".".join(parts)
        if key not in ids:
            pre = name(parts[:-1])
            ids[key] = len(ids)
            if parts[-1] == "0":
                lines.append(b'{"in":%d,"num":{"i":0,"pre":%d}}' % (ids[key], pre))
            else:
                lines.append(b'{"in":%d,"str":{"pre":%d,"str":"%s"}}' % (ids[key], pre, parts[-1].encode()))
        return ids[key]

    wanted = {n: name(n.split(".")) for n in FOLDS}
    lines.append(b'{"il":1,"succ":0}')
    lines.append(b'{"ie":0,"sort":1}')
    lines += [b'{"axiom":{"isUnsafe":false,"levelParams":[],"name":%d,"type":0}}' % n
              for n in wanted.values()]
    tmp = tempfile.mkdtemp(prefix="shelf-fold-")
    try:
        src = os.path.join(tmp, "x.ndjson")
        with open(src, "wb") as f:
            f.write(b"\n".join(lines) + b"\n")
        IB.build(os.path.join(tmp, "ix"), export=src)
        ix = IR.Index(os.path.join(tmp, "ix"))
        p = PR.Paths(ix, "A")
        got = {n: ix.name_full(p.parent(i)) for n, i in wanted.items()}
        # a route: X -(statement)-> A.f._proof_1 -(proof)-> A.f -(statement)-> A
        ids3 = [wanted[n] for n in ("B._aux_x", "A.f._proof_1", "A.f", "A")]
        route, hows = p.fold_route(ids3, [PR.STATEMENT, PR.PROOF, PR.STATEMENT])
        route_ok = ([ix.name_full(n) for n in route] == ["B._aux_x", "A.f", "A"]
                    and hows == [PR.PROOF, PR.STATEMENT])
        ix.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    wrong = {n: (got[n], FOLDS[n]) for n in FOLDS if got[n] != FOLDS[n]}
    print("folding %d made-up names: wrong: %s; folded route and labels right: %s"
          % (len(FOLDS), wrong or "none", route_ok))
    return not wrong and route_ok


def main(folder, ndjson):
    results = [off(folder), same_output(folder), labels(folder, ndjson), folds()]
    print("OK" if all(results) else "FAILED")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
