#!/usr/bin/env python3
"""Re-emit a lean4export 3.1.x export with every id renumbered and nothing meant changed.

    python -I tests/reemit_export.py IN.ndjson OUT.ndjson

For tests only. Every record (name, level, expression, declaration) is written
again in a different order that still defines everything before its first use:
among the records that are ready, the one that came LAST in the original goes
first. Declarations keep their order among themselves, so a declaration still
comes after the ones whose constants it uses. Names and levels are numbered again from 1, expressions from 0, densely,
in the new order, and every reference is rewritten to the new numbers. The
meaning of the export does not change; its ids, line order and bytes do.

It knows the fields of format 3.1.0 as INDEX.md §4 lists them. An mdata line's
"data" object is free-form and holds no ids (as tools/order_check.py and
INDEX.md §4.1 treat it), so it is copied unchanged; only its "expr" moves.
"""
import heapq
import json
import sys
from array import array

NAME_KEYS = {"name", "induct", "ctor"}
NAME_LIST_KEYS = {"all", "levelParams"}
EXPR_KEYS = {"type", "value", "rhs"}


def decl_refs(obj, key=None, names=None, exprs=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            decl_refs(v, k, names, exprs)
    elif isinstance(obj, list):
        if key in NAME_LIST_KEYS or (key == "ctors" and all(isinstance(x, int) for x in obj)):
            names.extend(obj)
        else:
            for x in obj:
                decl_refs(x, key if not isinstance(x, (dict, list)) else None, names, exprs)
    elif isinstance(obj, int) and not isinstance(obj, bool):
        if key in NAME_KEYS:
            names.append(obj)
        elif key in EXPR_KEYS:
            exprs.append(obj)


def decl_map(obj, nmap, emap, key=None):
    if isinstance(obj, dict):
        return {k: decl_map(v, nmap, emap, k) for k, v in obj.items()}
    if isinstance(obj, list):
        if key in NAME_LIST_KEYS or (key == "ctors" and all(isinstance(x, int) for x in obj)):
            return [nmap[x] for x in obj]
        return [decl_map(x, nmap, emap) for x in obj]
    if isinstance(obj, int) and not isinstance(obj, bool):
        if key in NAME_KEYS:
            return nmap[obj]
        if key in EXPR_KEYS:
            return emap[obj]
    return obj


def expr_refs(o):
    """(name ids, level ids, expression ids) an expression line points to."""
    if "bvar" in o or "natVal" in o or "strVal" in o:
        return [], [], []
    if "sort" in o:
        return [], [o["sort"]], []
    if "const" in o:
        return [o["const"]["name"]], list(o["const"]["us"]), []
    if "app" in o:
        return [], [], [o["app"]["fn"], o["app"]["arg"]]
    for k in ("lam", "forallE"):
        if k in o:
            return [o[k]["name"]], [], [o[k]["type"], o[k]["body"]]
    if "letE" in o:
        x = o["letE"]
        return [x["name"]], [], [x["type"], x["value"], x["body"]]
    if "proj" in o:
        return [o["proj"]["typeName"]], [], [o["proj"]["struct"]]
    if "mdata" in o:
        return [], [], [o["mdata"]["expr"]]
    raise SystemExit("unknown expression line: %r" % o)


def record(o):
    """(kind, own id or None, [(kind, id) it needs]) of one parsed line."""
    if "in" in o:
        pre = (o["str"] if "str" in o else o["num"])["pre"]
        return "n", o["in"], [("n", pre)] if pre else []
    if "il" in o:
        deps = []
        for k in ("succ", "max", "imax", "param"):
            if k in o:
                v = o[k]
                if k == "param":
                    deps = [("n", v)] if v else []
                else:
                    deps = [("l", x) for x in (v if isinstance(v, list) else [v]) if x]
        return "l", o["il"], deps
    if "ie" in o:
        ns, ls, es = expr_refs(o)
        return "e", o["ie"], ([("n", x) for x in ns if x] + [("l", x) for x in ls if x]
                              + [("e", x) for x in es])
    ns, es = [], []
    decl_refs(o, None, ns, es)
    return "d", None, [("n", x) for x in ns if x] + [("e", x) for x in es]


def rewrite(o, kind, maps, counters):
    """The line's object with its new id and new references."""
    nmap, lmap, emap = maps["n"], maps["l"], maps["e"]
    if kind == "d":
        return decl_map(o, nmap, emap)
    new = counters[kind]
    counters[kind] += 1
    maps[kind][o[{"n": "in", "l": "il", "e": "ie"}[kind]]] = new
    if kind == "n":
        body = dict(o)
        body["in"] = new
        part = "str" if "str" in o else "num"
        body[part] = dict(o[part], pre=nmap[o[part]["pre"]])
        return body
    if kind == "l":
        body = {"il": new}
        for k in ("succ", "max", "imax", "param"):
            if k in o:
                v = o[k]
                body[k] = (nmap[v] if k == "param" else
                           [lmap[x] for x in v] if isinstance(v, list) else lmap[v])
        return body
    body = dict(o)
    body["ie"] = new
    if "sort" in body:
        body["sort"] = lmap[o["sort"]]
    elif "const" in body:
        body["const"] = {"name": nmap[o["const"]["name"]], "us": [lmap[u] for u in o["const"]["us"]]}
    elif "app" in body:
        body["app"] = {"arg": emap[o["app"]["arg"]], "fn": emap[o["app"]["fn"]]}
    else:
        for k in ("lam", "forallE"):
            if k in body:
                x = o[k]
                body[k] = dict(x, name=nmap[x["name"]], type=emap[x["type"]], body=emap[x["body"]])
        if "letE" in body:
            x = o["letE"]
            body["letE"] = dict(x, name=nmap[x["name"]], type=emap[x["type"]],
                                value=emap[x["value"]], body=emap[x["body"]])
        if "proj" in body:
            x = o["proj"]
            body["proj"] = dict(x, typeName=nmap[x["typeName"]], struct=emap[x["struct"]])
        if "mdata" in body:
            body["mdata"] = dict(o["mdata"], expr=emap[o["mdata"]["expr"]])
    return body


def main(src, dst):
    with open(src, "rb") as f:
        raw = f.read().split(b"\n")
    if raw[-1] == b"":
        raw.pop()
    n = len(raw) - 1                                   # records, without the meta line
    where = {"n": {}, "l": {}, "e": {}}                # old id -> record number
    need_start, needed = array("l", [0]), array("l")   # what record k needs, flat
    last_decl = None
    for k in range(n):
        kind, own, deps = record(json.loads(raw[k + 1]))
        wanted = {where[d][i] for d, i in deps}
        if kind == "d":
            if last_decl is not None:
                wanted.add(last_decl)                  # keep declarations in order
            last_decl = k
        else:
            where[kind][own] = k
        needed.extend(sorted(wanted))
        need_start.append(len(needed))
    del where
    missing = array("l", (need_start[k + 1] - need_start[k] for k in range(n)))
    first = array("l", [0]) * (n + 1)                  # users of record k, flat
    for d in needed:
        first[d + 1] += 1
    for k in range(n):
        first[k + 1] += first[k]
    fill = array("l", first)
    users = array("l", [0]) * len(needed)
    for k in range(n):
        for d in needed[need_start[k]:need_start[k + 1]]:
            users[fill[d]] = k
            fill[d] += 1
    del needed, need_start, fill
    ready = [-k for k in range(n) if missing[k] == 0]
    heapq.heapify(ready)
    maps = {"n": {0: 0}, "l": {0: 0}, "e": {}}
    counters = {"n": 1, "l": 1, "e": 0}
    written = 0
    with open(dst, "wb") as out:
        out.write(raw[0] + b"\n")
        while ready:
            k = -heapq.heappop(ready)
            o = json.loads(raw[k + 1])
            kind = "n" if "in" in o else "l" if "il" in o else "e" if "ie" in o else "d"
            out.write(json.dumps(rewrite(o, kind, maps, counters), sort_keys=True,
                                 separators=(",", ":"), ensure_ascii=False).encode("utf-8") + b"\n")
            written += 1
            for u in users[first[k]:first[k + 1]]:
                missing[u] -= 1
                if missing[u] == 0:
                    heapq.heappush(ready, -u)
    if written != n:
        raise SystemExit("could not order every record (%d of %d)" % (written, n))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
