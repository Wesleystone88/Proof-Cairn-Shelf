#!/usr/bin/env python3
"""Write the reachable-only export: the lines the marked declarations depend on.

    python -I tools/cut_export.py INDEX MARKS_FOLDER OUT.ndjson --stats OUT.json [--progress]

MARKS_FOLDER holds decl.marks and expr.marks from tools/reductor_sweep.py. The
kept lines stay in their original order. Because pcs-index/1 and lean4export
number ids with no gaps, kept ids are renumbered; a line none of whose ids move
is written exactly as it was.

The output is a DERIVED payload. No kernel checker has checked it. "Depends on"
is the definition of tools/path_find.py, so number and string literals do not
pull in Nat or String by themselves, and nothing is added for a kernel's sake.

Stops if a kept line would point at a dropped one. Standard library only.
"""
import argparse
import hashlib
import json
import os
import struct
import sys
import time
from array import array
from bisect import bisect_left

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

EXPR = struct.Struct("<BIII")
BINDERS = [b.encode() for b in IR.BINDERS]


class Broken(Exception):
    pass


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def read(p):
    with open(p, "rb") as f:
        return bytearray(f.read())


def decl_name_refs(v, kind):
    """Every name id a declaration object holds."""
    parts = v["types"] + v["ctors"] + v["recs"] if kind == "inductive" else [v]
    for p in parts:
        yield p["name"]
        yield from p["levelParams"]
        yield from p.get("all", ())
        yield from p.get("ctors", ())
        if "induct" in p:
            yield p["induct"]
        for r in p.get("rules", ()):
            yield r["ctor"]


def renumber_decl(v, kind, nm, ex):
    parts = v["types"] + v["ctors"] + v["recs"] if kind == "inductive" else [v]
    for p in parts:
        p["name"] = nm(p["name"])
        p["type"] = ex(p["type"])
        for key in ("levelParams", "all", "ctors"):
            if key in p:
                p[key] = [nm(x) for x in p[key]]
        if "induct" in p:
            p["induct"] = nm(p["induct"])
        if "value" in p:
            p["value"] = ex(p["value"])
        for r in p.get("rules", ()):
            r["ctor"] = nm(r["ctor"])
            r["rhs"] = ex(r["rhs"])


def dropped(marks):
    """Sorted ids that are not kept."""
    out = array("L")
    i = marks.find(0)
    while i >= 0:
        out.append(i)
        i = marks.find(0, i + 1)
    return out


def cut(ix, dm, em, out_path, progress=False):
    t0 = time.time()
    say = (lambda s: (sys.stderr.write("  %s, %.0f s\n" % (s, time.time() - t0)), sys.stderr.flush())) \
        if progress else (lambda s: None)
    c = ix.counts
    if len(dm) != c["decl"] or len(em) != c["expr"]:
        raise Broken("the marks do not belong to this index")
    nm_keep = bytearray(c["name"])
    lv_keep = bytearray(c["level"])
    nm_keep[0] = lv_keep[0] = 1
    lets = ix.f["let.rows"]
    us = ix.f["us.u32"]

    # ---- which names and levels do the kept lines use?
    for i, (code, a, b, cc) in enumerate(EXPR.iter_unpack(ix.f["expr.rows"])):
        if progress and i % 200000000 == 0 and i:
            say("looked at %d expressions" % i)
        if not em[i]:
            continue
        kind = code & 15
        if kind == 2:                                     # const
            nm_keep[a] = 1
            if cc:
                for u in struct.unpack_from("<%dI" % cc, us, 4 * b):
                    lv_keep[u] = 1
        elif kind == 4 or kind == 5:                      # lam, forallE
            nm_keep[cc] = 1
        elif kind == 1:                                   # sort
            lv_keep[a] = 1
        elif kind == 6:                                   # letE
            nm_keep[struct.unpack_from("<II", lets, 8 * cc)[1]] = 1
        elif kind == 7:                                   # proj
            nm_keep[a] = 1
    d = 0
    for d in range(c["decl"]):
        if dm[d]:
            line = ix.decl_line(d)
            (kind, v), = json.loads(line).items()
            for n in decl_name_refs(v, kind):
                nm_keep[n] = 1
    for i in range(c["level"] - 1, 0, -1):                # parts have lower ids
        if lv_keep[i]:
            kind, a, b = ix.level(i)
            if kind == 4:
                nm_keep[a] = 1
            else:
                lv_keep[a] = 1
                if kind != 1:
                    lv_keep[b] = 1
    for i in range(c["name"] - 1, 0, -1):                 # prefixes have lower ids
        if nm_keep[i]:
            nm_keep[ix.name(i)[1]] = 1
    say("names and levels chosen")

    drop_e, drop_n, drop_l = dropped(em), dropped(nm_keep), dropped(lv_keep)

    def mapper(keep, drop, what):
        def f(x):
            if not keep[x]:
                raise Broken("a kept line points at the dropped %s %d" % (what, x))
            return x - bisect_left(drop, x)
        return f

    ex = mapper(em, drop_e, "expression")
    nm = mapper(nm_keep, drop_n, "name")
    lv = mapper(lv_keep, drop_l, "level")

    def expr_line(i, new):
        code, a, b, cc = EXPR.unpack_from(ix.f["expr.rows"], 13 * i)
        kind, flags = code & 15, code >> 4
        if kind == 3:
            return b'{"app":{"arg":%d,"fn":%d},"ie":%d}' % (ex(b), ex(a), new)
        if kind == 0:
            return b'{"bvar":%d,"ie":%d}' % (a, new)
        if kind == 1:
            return b'{"ie":%d,"sort":%d}' % (new, lv(a))
        if kind == 2:
            levels = b",".join(b"%d" % lv(u) for u in struct.unpack_from("<%dI" % cc, us, 4 * b)) if cc else b""
            return b'{"const":{"name":%d,"us":[%s]},"ie":%d}' % (nm(a), levels, new)
        if kind == 4:
            return b'{"ie":%d,"lam":{"binderInfo":"%s","body":%d,"name":%d,"type":%d}}' % (
                new, BINDERS[flags], ex(b), nm(cc), ex(a))
        if kind == 5:
            return b'{"forallE":{"binderInfo":"%s","body":%d,"name":%d,"type":%d},"ie":%d}' % (
                BINDERS[flags], ex(b), nm(cc), ex(a), new)
        if kind == 6:
            body, name = struct.unpack_from("<II", lets, 8 * cc)
            return (b'{"ie":%d,"letE":{"body":%d,"name":%d,"nondep":%s,"type":%d,"value":%d}}'
                    % (new, ex(body), nm(name), b"true" if flags & 1 else b"false", ex(a), ex(b)))
        if kind == 7:
            return b'{"ie":%d,"proj":{"idx":%d,"struct":%d,"typeName":%d}}' % (new, b, ex(cc), nm(a))
        if kind == 8:
            return b'{"ie":%d,"mdata":{"data":%s,"expr":%d}}' % (new, ix.blob(b), ex(a))
        if kind == 9:
            return b'{"ie":%d,"natVal":"%s"}' % (new, ix.blob(a))
        return b'{"ie":%d,"strVal":%s}' % (new, IR.jstr(ix.blob(a).decode("utf-8")))

    if ix.counts["exc"]:
        raise Broken("this index has exception lines; the cut writer does not handle them")

    # ---- write, in the original line order
    lines, tags, rows = ix._non_expression_lines()
    count = {"meta": 0, "name": 0, "level": 0, "expression": 0, "declaration": 0}
    h = hashlib.sha256()
    total = size = 0
    buf = []
    eid = 0                       # next expression id in the original
    new_e = 0
    with open(out_path, "xb") as out:
        def flush():
            nonlocal buf, size, total
            if buf:
                block = b"\n".join(buf) + b"\n"
                h.update(block)
                out.write(block)
                total += len(block)
                buf, size = [], 0

        def emit(line, what):
            nonlocal size
            buf.append(line)
            size += len(line) + 1
            count[what] += 1
            if size >= 4 << 20:
                flush()

        def expressions(upto):
            nonlocal eid, new_e, size
            for i in range(eid, upto):
                if em[i]:
                    emit(expr_line(i, new_e), "expression")
                    new_e += 1
                    if progress and new_e % 100000000 == 0:
                        say("wrote %d expressions" % new_e)
            eid = upto

        previous = -1
        for k in range(len(lines)):
            no, tag, row = lines[k], tags[k], rows[k]
            gap = no - previous - 1                       # expression lines before this one
            if gap:
                expressions(eid + gap)
            previous = no
            if tag == IR.T_META:
                emit(ix.source["meta"].encode("utf-8"), "meta")
            elif tag == IR.T_NAME:
                if nm_keep[row]:
                    kind, pre, num = ix.name(row)
                    if kind == 1:
                        emit(b'{"in":%d,"str":{"pre":%d,"str":%s}}' % (
                            nm(row), nm(pre), IR.jstr(ix.name_part(row).decode("utf-8"))), "name")
                    else:
                        emit(b'{"in":%d,"num":{"i":%d,"pre":%d}}' % (nm(row), num, nm(pre)), "name")
            elif tag == IR.T_LEVEL:
                if lv_keep[row]:
                    kind, a, b = ix.level(row)
                    new = lv(row)
                    if kind == 1:
                        emit(b'{"il":%d,"succ":%d}' % (new, lv(a)), "level")
                    elif kind == 2:
                        emit(b'{"il":%d,"max":[%d,%d]}' % (new, lv(a), lv(b)), "level")
                    elif kind == 3:
                        emit(b'{"il":%d,"imax":[%d,%d]}' % (new, lv(a), lv(b)), "level")
                    else:
                        emit(b'{"il":%d,"param":%d}' % (new, nm(a)), "level")
            elif dm[row]:
                line = ix.decl_line(row)
                obj = json.loads(line)
                (kind, v), = obj.items()
                before = canon(obj)
                renumber_decl(v, kind, nm, ex)
                emit(line if canon(obj) == before else canon(obj), "declaration")
        expressions(eid + ix.source["lines"] - previous - 1)
        flush()
    return {"file": out_path, "bytes": total, "sha256": h.hexdigest(), "lines": sum(count.values()),
            "lines_by_kind": count,
            "dropped": {"declarations": dm.count(0), "expressions": len(drop_e),
                        "names": len(drop_n), "levels": len(drop_l)},
            "source": {"sha256": ix.source["sha256"], "bytes": ix.source["bytes"],
                       "lines": ix.source["lines"], "index_fingerprint": ix.fingerprint},
            "seconds": round(time.time() - t0, 1)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("marks")
    ap.add_argument("out")
    ap.add_argument("--stats", required=True)
    ap.add_argument("--progress", action="store_true")
    a = ap.parse_args(argv)
    ix = IR.Index(a.index, check=False)
    try:
        r = cut(ix, read(os.path.join(a.marks, "decl.marks")), read(os.path.join(a.marks, "expr.marks")),
                a.out, a.progress)
    except Broken as e:
        sys.stderr.write("STOPPED: %s\n" % e)
        return 2
    with open(a.stats, "wb") as f:
        f.write((json.dumps(r, indent=1) + "\n").encode("utf-8"))
    sys.stderr.write("done: %d lines, %d bytes, sha256 %s\n" % (r["lines"], r["bytes"], r["sha256"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
