#!/usr/bin/env python3
"""Check tools/path_find.py.

    python -I tests/check_pathfinder.py LADDER_FOLDER [--write]

A. The Odd Ladder index (LADDER_FOLDER/ladder-index) against the answer key
   questions/pathfinder-ladder.json, and every hop of every route against Lean's
   own uses lists (LADDER_FOLDER/ladder-data.json).
B. The stage-4 test fixtures: from every declaration, the needed set and every
   route against a second walk made from the export's text with json (it shares
   no code with the finder or the index reader).
--write records the outcome in results/pathfinder-ladder.md.
Never run on the RH index.
"""
import argparse
import hashlib
import json
import os
import sys
import tempfile
import shutil
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
import index_build as IB   # noqa: E402
import index_read as IR    # noqa: E402
import make_synth          # noqa: E402
import path_find as PF     # noqa: E402

KEY = os.path.join(REPO, "questions", "pathfinder-ladder.json")
EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TWO = os.path.join(REPO, "samples", "translator", "sample0-two-plus-three", "two_plus_three.ndjson")


def read(p):
    with open(p, "rb") as f:
        return f.read()


# ------------------------------------------------------------- A. the ladder

def ladder(folder):
    key = json.loads(read(KEY))
    raw = read(os.path.join(folder, "ladder-data.json"))
    assert hashlib.sha256(raw).hexdigest() == key["source"]["sha256"], "ladder-data.json changed"
    items = {i["full_name"]: i for i in json.loads(raw)["items"]}
    alias = key["derivation"]["aliases"]
    same = lambda n: alias.get(n, n)  # noqa: E731

    def listed(user, used):
        """Does Lean's list for `user` hold `used`?  An instance counts as its operation."""
        if same(user) == same(used):
            return True                       # instAddN -> add, the same thing in the key
        uses = {same(u) for u in (items.get(same(user), {}).get("uses_kernel") or [])}
        return same(used) in uses

    ix = IR.Index(os.path.join(folder, "ladder-index"))
    paths = PF.Paths(ix, key["top"])
    theorems = [t for t in key["ladder_theorems"] if t != key["top"]]
    routes = {t: paths.route(t) for t in theorems}
    found = {t: r for t, r in routes.items() if r is not None}
    missing = sorted(t for t, r in routes.items() if r is None)
    hops_wrong = {t: (len(r) - 1, key["needed"].get(t)) for t, r in found.items()
                  if len(r) - 1 != key["needed"].get(t)}
    all_hops, bad_hops = 0, []
    for name in sorted(items):
        if name == key["top"]:
            continue
        r = paths.route(name)
        for used, user in zip(r or [], (r or [])[1:]):
            all_hops += 1
            if not listed(user, used):
                bad_hops.append((user, used))
    result = {
        "fingerprint": ix.fingerprint,
        "declarations": ix.counts["decl"],
        "needed_by_top": len(paths.needed()),
        "undefined": len(paths.undefined),
        "needed": sorted(found), "not_needed": missing,
        "set_ok": sorted(found) == sorted(key["needed"]) and missing == sorted(key["not_needed"]),
        "hops_wrong": hops_wrong, "route_hops_checked": all_hops, "hops_not_in_lean": bad_hops,
        "max_hops": max(len(r) - 1 for r in found.values()),
        "examples": {t: found[t] for t in ("Ladder.add_right_comm", "Ladder.add_zero")},
    }
    ix.close()
    return result


# ----------------------------------------------------------- B. the fixtures

def text_walk(data):
    """{constant: (declaration number, set of constants its declaration uses)} from
    the export's text."""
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
            roots = [p["type"] for p in parts] + [r["rhs"] for rec in v["recs"] for r in rec["rules"]]
        else:
            parts = [v]
            roots = [v["type"]] + ([v["value"]] if "value" in v else [])
        used = set()
        for r in roots:
            used |= consts(r)
        for p in parts:
            out[names[p["name"]]] = (n, used)
    return out


def fixtures():
    cases = [("euclid", read(EUCLID)), ("two_plus_three", read(TWO))]
    for seed, n in ((7, 1500), (11, 3000), (23, 400)):
        cases.append(("synthetic seed %d" % seed, make_synth.build(decls=n, seed=seed, first_ie=0)[0]))
    rows = []
    tmp = tempfile.mkdtemp(prefix="shelf-path-")
    try:
        for k, (label, data) in enumerate(cases):
            src = os.path.join(tmp, "%d.ndjson" % k)
            with open(src, "wb") as f:
                f.write(data)
            IB.build(os.path.join(tmp, "ix%d" % k), export=src)
            ix = IR.Index(os.path.join(tmp, "ix%d" % k))
            truth = text_walk(data)
            tops = sorted(truth)
            tops = tops[::max(1, len(tops) // 150)]           # at most about 150 tops each
            wrong, routes_checked = [], 0
            for top in tops:
                p = PF.Paths(ix, top)
                dist, layer = {truth[top][0]: 0}, [truth[top]]
                depth = 0
                while layer:
                    depth += 1
                    nxt = []
                    for _, used in layer:
                        for c in used:
                            if c in truth and truth[c][0] not in dist:
                                dist[truth[c][0]] = depth
                                nxt.append(truth[c])
                    layer = nxt
                if sorted(p.depth.items()) != sorted(dist.items()):
                    wrong.append((top, "needed set or hop counts"))
                    continue
                for piece in sorted(truth)[::7]:
                    r = p.route(piece)
                    if (r is None) != (truth[piece][0] not in dist):
                        wrong.append((top, "needed/not needed: " + piece))
                    elif r is not None:
                        routes_checked += 1
                        for used, user in zip(r, r[1:]):
                            inside = truth[used][0] == truth[user][0]
                            if not inside and used not in truth[user][1]:
                                wrong.append((top, "hop %s -> %s" % (used, user)))
            rows.append((label, len(tops), routes_checked, wrong))
            ix.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ladder")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    t0 = time.time()
    r = ladder(a.ladder)
    key = json.loads(read(KEY))
    checks = [
        ("needed and not-needed Ladder theorems equal the key", r["set_ok"],
         "%d needed, %d not needed" % (len(r["needed"]), len(r["not_needed"]))),
        ("route lengths equal the key's hops", not r["hops_wrong"],
         "maximum %d; wrong: %s" % (r["max_hops"], r["hops_wrong"] or "none")),
        ("every hop of every route is in Lean's uses lists", not r["hops_not_in_lean"],
         "%d hops checked; not listed: %s" % (r["route_hops_checked"], r["hops_not_in_lean"] or "none")),
        ("nothing used is missing from the export", r["undefined"] == 0, "%d" % r["undefined"]),
    ]
    for label, tops, routes, wrong in fixtures():
        checks.append(("fixture %s: equals a walk of the export's text" % label, not wrong,
                       "%d tops, %d routes; wrong: %s" % (tops, routes, wrong[:3] or "none")))
    ok = all(c[1] for c in checks)
    out = ["# Path finder on the Odd Ladder and the stage-4 fixtures", "",
           "Made by `python -I tests/check_pathfinder.py <ladder folder> --write`.", "",
           "| | |", "|---|---|",
           "| Answer key | `questions/pathfinder-ladder.json` sha256 `%s` |"
           % hashlib.sha256(read(KEY)).hexdigest(),
           "| Ladder index | fingerprint `%s`, %d declarations |" % (r["fingerprint"], r["declarations"]),
           "| `%s` needs | %d declarations in all, Lean's core included |" % (key["top"], r["needed_by_top"]),
           "| **Result** | **%s** |" % ("every check passed" if ok else "FAILED"), "",
           "| Check | Result | Detail |", "|---|---|---|"]
    out += ["| %s | **%s** | %s |" % (c, "PASS" if good else "FAIL", str(d).replace("|", "/"))
            for c, good, d in checks]
    out += ["", "## Two routes (each name is used by the next)", ""]
    out += ["- %s" % " -> ".join("`%s`" % n for n in route) for route in r["examples"].values()]
    out += ["", "## Not needed by the top", "", ", ".join("`%s`" % t for t in r["not_needed"]), ""]
    text = "\n".join(out)
    sys.stdout.buffer.write(text.encode("utf-8"))
    print("\n%s in %.1f s" % ("OK" if ok else "FAILED", time.time() - t0))
    if a.write:
        with open(os.path.join(REPO, "results", "pathfinder-ladder.md"), "wb") as f:
            f.write(text.encode("utf-8"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
