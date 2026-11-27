#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 3b: are ids in order, and is everything defined before it is used?

Reads a lean4export ndjson payload straight from a shelf's page store, checking
every page against its fingerprint, and answers in ONE pass:

    python -I order_check.py --store ROOT --pages PAGE_TABLE_HASH \
                             --batch BATCH.json --out OUT.json [--stats STATS.json]

Operations (BATCH is a JSON list of {"op": ..., "params": {}}):

  id_order            for each kind of id (expression "ie", name "in", level "il"):
                      how many lines define one, the first and last id in file
                      order, how many are not larger than every earlier id of the
                      same kind ("out_of_order"), and whether each id is exactly
                      one more than the one before it ("dense"); plus the first
                      20 out-of-order places as [kind, line, id, largest earlier id].

  defined_before_use  every reference a line makes to an id (an expression's
                      children, names and levels; a name's prefix; a level's
                      parts; a declaration's names, statement and proof roots)
                      must point to an id defined on an EARLIER line. Name 0 (the
                      empty name) and level 0 (zero) are defined by the format
                      itself. Answer: references checked per kind, forward
                      references per kind, the first 20 as [line, key, kind, id],
                      and any integer-valued key this tool does not know
                      ("unknown_keys"; it must be empty for the check to be complete).
                      An empty list holds no ids and is skipped; so is an mdata
                      line's free-form "data" object.

Which keys are references (lean4export format 3.1.0, format_ndjson.md):
  name ids   pre, name, levelParams, all, ctors (the list of names), induct, ctor,
             typeName, param
  level ids  succ, max, imax, sort, us
  expr ids   type, value, body, fn, arg, struct, expr, rhs
  not ids    bvar, idx, cidx, nfields, regular, i, numParams, numIndices,
             numFields, numNested, numMotives, numMinors

Why this matters: the streaming tools read the file once, front to back. That is
only sound if nothing is used before the line that defines it. lean4export's
source writes every part before the thing made from it; this checks the file.

Shares no code with lean_stream.py. Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import zlib

VERSION = "order_check stage3b"
KINDS = ("ie", "il", "in")
REF = {}
for _k in ("pre", "name", "levelParams", "all", "ctors", "induct", "ctor", "typeName", "param"):
    REF[_k] = "in"
for _k in ("succ", "max", "imax", "sort", "us"):
    REF[_k] = "il"
for _k in ("type", "value", "body", "fn", "arg", "struct", "expr", "rhs"):
    REF[_k] = "ie"
NOT_IDS = {"bvar", "idx", "cidx", "nfields", "regular", "i", "numParams", "numIndices",
           "numFields", "numNested", "numMotives", "numMinors"}
EXAMPLES = 20

PAIR = re.compile(rb'"([A-Za-z]+)":(\d+|\[[\d,]*\])')
# fast paths for the commonest lines; each lists references in the order they
# appear in the line, exactly as the generic path would
F_APP = re.compile(rb'\{"app":\{"arg":(\d+),"fn":(\d+)\},"ie":(\d+)\}$')
F_BVAR = re.compile(rb'\{"bvar":\d+,"ie":(\d+)\}$')
F_CONST = re.compile(rb'\{"const":\{"name":(\d+),"us":\[([\d,]*)\]\},"ie":(\d+)\}$')
F_FORALL = re.compile(rb'\{"forallE":\{"binderInfo":"[A-Za-z]+","body":(\d+),"name":(\d+),'
                      rb'"type":(\d+)\},"ie":(\d+)\}$')
F_LAM = re.compile(rb'\{"ie":(\d+),"lam":\{"binderInfo":"[A-Za-z]+","body":(\d+),"name":(\d+),'
                   rb'"type":(\d+)\}\}$')
F_STR = re.compile(rb'\{"in":(\d+),"str":\{"pre":(\d+),"str":"')
# an mdata line's "data" object is free-form (any keys), so it is skipped whole:
# only the line's own id and its "expr" child are read
F_MDATA = re.compile(rb'\{"ie":(\d+),"mdata":\{"data":.*,"expr":(\d+)\}\}$')


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def page_bytes(root, packed, h):
    with open(os.path.join(root, "objects", h[:2], h[2:]), "rb") as f:
        b = f.read()
    if packed:
        b = zlib.decompress(b)
    if hashlib.sha256(b).hexdigest() != h:
        raise SystemExit("object %s does not match its fingerprint" % h)
    return b


class Check:
    def __init__(self):
        self.defined = {k: bytearray(1 << 16) for k in KINDS}
        self.defined["in"][0] |= 1                  # the empty name
        self.defined["il"][0] |= 1                  # level zero
        self.count = {k: 0 for k in KINDS}
        self.first = {k: None for k in KINDS}
        self.last = {k: None for k in KINDS}
        self.top = {k: -1 for k in KINDS}           # largest id defined on a line so far
        self.ooo = {k: 0 for k in KINDS}
        self.dense = {k: True for k in KINDS}
        self.order_examples = []
        self.checked = {k: 0 for k in KINDS}
        self.forward = {k: 0 for k in KINDS}
        self.fwd_examples = []
        self.unknown = set()
        self.lines = 0
        self.bytes = 0
        self.generic_lines = 0

    def is_defined(self, kind, i):
        bm = self.defined[kind]
        j = i >> 3
        return j < len(bm) and (bm[j] >> (i & 7)) & 1

    def ref(self, ln, key, kind, i):
        self.checked[kind] += 1
        if not self.is_defined(kind, i):
            self.forward[kind] += 1
            if len(self.fwd_examples) < EXAMPLES:
                self.fwd_examples.append([ln, key, kind, i])

    def define(self, ln, kind, i):
        self.count[kind] += 1
        if self.first[kind] is None:
            self.first[kind] = i
        else:
            if i != self.last[kind] + 1:
                self.dense[kind] = False
            if i <= self.top[kind]:
                self.ooo[kind] += 1
                if len(self.order_examples) < EXAMPLES:
                    self.order_examples.append([kind, ln, i, self.top[kind]])
        self.last[kind] = i
        if i > self.top[kind]:
            self.top[kind] = i
        bm = self.defined[kind]
        j = i >> 3
        if j >= len(bm):
            bm.extend(bytes(max(j + 1 - len(bm), len(bm))))
        bm[j] |= 1 << (i & 7)

    def generic(self, ln, line):
        self.generic_lines += 1
        m = F_MDATA.match(line)
        if m:
            self.ref(ln, "expr", "ie", int(m.group(2)))
            self.define(ln, "ie", int(m.group(1)))
            return
        dk = di = None
        refs = []
        for key, val in PAIR.findall(line):
            if val == b"[]":                       # an empty list holds no ids
                continue
            k = key.decode("ascii")
            if k in KINDS:
                dk, di = k, int(val)
            elif k in REF:
                if val[:1] == b"[":
                    refs.extend((k, REF[k], int(x)) for x in val[1:-1].split(b",") if x)
                else:
                    refs.append((k, REF[k], int(val)))
            elif k not in NOT_IDS:
                self.unknown.add(k)
        for k, kind, i in refs:
            self.ref(ln, k, kind, i)
        if dk is not None:
            self.define(ln, dk, di)

    def run(self, root, table_hash):
        packed = os.path.exists(os.path.join(root, "PACKED"))
        table = json.loads(page_bytes(root, packed, table_hash).decode("utf-8"))
        if table.get("kind") != "pages":
            raise SystemExit("%s is not a page table" % table_hash)
        t0 = time.time()
        ln, nbytes, carry = 0, 0, b""
        ref, define, generic = self.ref, self.define, self.generic
        f_app, f_bvar, f_const = F_APP.match, F_BVAR.match, F_CONST.match
        f_forall, f_lam, f_str = F_FORALL.match, F_LAM.match, F_STR.match
        for h in table["pages"]:
            data = carry + page_bytes(root, packed, h)
            k = data.rfind(b"\n")
            if k < 0:
                carry = data
                continue
            carry = data[k + 1:]
            for line in data[:k].split(b"\n"):
                ln += 1
                nbytes += len(line) + 1
                if not line:
                    continue
                t = line[2:5]
                if t == b"app":
                    m = f_app(line)
                    if m:
                        ref(ln, "arg", "ie", int(m.group(1)))
                        ref(ln, "fn", "ie", int(m.group(2)))
                        define(ln, "ie", int(m.group(3)))
                        continue
                elif t == b"bva":
                    m = f_bvar(line)
                    if m:
                        define(ln, "ie", int(m.group(1)))
                        continue
                elif t == b"con":
                    m = f_const(line)
                    if m:
                        ref(ln, "name", "in", int(m.group(1)))
                        us = m.group(2)
                        if us:
                            for x in us.split(b","):
                                ref(ln, "us", "il", int(x))
                        define(ln, "ie", int(m.group(3)))
                        continue
                elif t == b"for":
                    m = f_forall(line)
                    if m:
                        ref(ln, "body", "ie", int(m.group(1)))
                        ref(ln, "name", "in", int(m.group(2)))
                        ref(ln, "type", "ie", int(m.group(3)))
                        define(ln, "ie", int(m.group(4)))
                        continue
                elif t == b'ie"':
                    m = f_lam(line)
                    if m:
                        ref(ln, "body", "ie", int(m.group(2)))
                        ref(ln, "name", "in", int(m.group(3)))
                        ref(ln, "type", "ie", int(m.group(4)))
                        define(ln, "ie", int(m.group(1)))
                        continue
                elif t == b'in"':
                    m = f_str(line)
                    if m:
                        ref(ln, "pre", "in", int(m.group(2)))
                        define(ln, "in", int(m.group(1)))
                        continue
                generic(ln, line)
        if carry:
            raise SystemExit("payload does not end with a newline")
        if nbytes != table["length"]:
            raise SystemExit("byte count %d does not match the page table (%d)" % (nbytes, table["length"]))
        self.lines, self.bytes, self.seconds = ln, nbytes, time.time() - t0
        self.pages = len(table["pages"])

    def answers(self, batch):
        out = []
        for b in batch:
            if b["op"] == "id_order":
                v = {k: {"count": self.count[k], "first": self.first[k], "last": self.last[k],
                         "out_of_order": self.ooo[k], "dense": self.dense[k]} for k in KINDS}
                v["examples"] = self.order_examples
                out.append({"value": v})
            elif b["op"] == "defined_before_use":
                out.append({"value": {"checked": dict(self.checked), "forward": dict(self.forward),
                                      "examples": self.fwd_examples,
                                      "unknown_keys": sorted(self.unknown)}})
            else:
                raise SystemExit("unknown operation: %s" % b["op"])
        return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=True)
    ap.add_argument("--pages", required=True)
    ap.add_argument("--batch", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stats")
    a = ap.parse_args(argv)
    with open(a.batch, "rb") as f:
        batch = json.loads(f.read().decode("utf-8"))
    c = Check()
    c.run(a.store, a.pages)
    result = c.answers(batch)
    with open(a.out, "wb") as f:
        f.write(canon(result))
    if a.stats:
        st = {"lines": c.lines, "bytes": c.bytes, "seconds": round(c.seconds, 1), "pages": c.pages,
              "generic_lines": c.generic_lines, "version": VERSION}
        try:
            import resource
            st["max_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
        except ImportError:
            pass
        with open(a.stats, "wb") as f:
            f.write(canon(st))
    return 0


if __name__ == "__main__":
    sys.exit(main())
