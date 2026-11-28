#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 4: the reference builder for the index (pcs-index/1).

Reads a lean4export 3.1.x export ONCE and writes the index exactly as INDEX.md
lays it out: tables of numbers where expression 12,345 is row 12,345, plus
everything needed to rebuild the export byte for byte. It also follows
INDEX-ERRATA.md.

    python -I tools/index_build.py --export FILE --out DIR
    python -I tools/index_build.py --store ROOT --pages PAGE_TABLE --out DIR

DIR must not exist yet (or be empty). The index is complete only once
DIR/MANIFEST.json is written, which happens last; its SHA-256 is the index's
fingerprint, printed at the end. Build details (tool, time, machine) go in
DIR/BUILD.json, which is not part of the index.

This is the Python reference: written for clarity and exactness, not speed.
The compiled builder is written separately, from INDEX.md, and must produce the
same fingerprint. Standard library only; shares no code with the other shelf
tools.
"""
import argparse
import hashlib
import json
import os
import platform
import re
import struct
import sys
import time
import zlib

FORMAT = "pcs-index/1"
VERSION = "index_build.py 2 (Python reference, erratum 1)"
NONE = 0xFFFFFFFF
STEP = 4096
CHUNK = 8 << 20

ROW_EXPR = struct.Struct("<BIII")
ROW_LET = struct.Struct("<II")
ROW_NAME = struct.Struct("<BIQ")
ROW_LEVEL = struct.Struct("<BII")
ROW_DECL = struct.Struct("<BIIIIII")
ROW_CONST = struct.Struct("<IIBI")
ROW_RULE = struct.Struct("<IIII")
U32 = struct.Struct("<I")
U64 = struct.Struct("<Q")

FILES = ("header.json", "expr.rows", "let.rows", "us.u32", "blob.off", "blob.dat",
         "name.rows", "name.off", "name.dat", "name.line", "level.rows", "level.line",
         "decl.rows", "decl.off", "decl.dat", "const.rows", "rule.rows", "linepos.u64",
         "exc.line", "exc.off", "exc.dat")

BINDER = {"default": 0, "implicit": 1, "strictImplicit": 2, "instImplicit": 3}
K_BVAR, K_SORT, K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA, K_NAT, K_STR = range(11)
DECL_CODE = {"thm": 0, "def": 1, "opaque": 2, "axiom": 3, "quot": 4, "inductive": 5}
DECL_KEYS = {
    "thm": {"all", "levelParams", "name", "type", "value"},
    "def": {"all", "hints", "levelParams", "name", "safety", "type", "value"},
    "opaque": {"all", "isUnsafe", "levelParams", "name", "type", "value"},
    "axiom": {"isUnsafe", "levelParams", "name", "type"},
    "quot": {"kind", "levelParams", "name", "type"},
    "inductive": {"ctors", "recs", "types"},
}
TYPE_KEYS = {"all", "ctors", "isRec", "isReflexive", "isUnsafe", "levelParams", "name",
             "numIndices", "numNested", "numParams", "type"}
CTOR_KEYS = {"cidx", "induct", "isUnsafe", "levelParams", "name", "numFields", "numParams", "type"}
REC_KEYS = {"all", "isUnsafe", "k", "levelParams", "name", "numIndices", "numMinors",
            "numMotives", "numParams", "rules", "type"}
RULE_KEYS = {"ctor", "nfields", "rhs"}

# Fast paths. Each pattern accepts only the canonical form of its line (sorted keys,
# no spaces, numbers without leading zeros, strings with nothing to escape), so a
# line it matches is guaranteed to rebuild byte for byte from the numbers it captures.
D = rb"(0|[1-9][0-9]*)"
BI = rb'"(default|implicit|strictImplicit|instImplicit)"'
DL = rb"((?:0|[1-9][0-9]*)(?:,(?:0|[1-9][0-9]*))*)?"
F_APP = re.compile(rb'\{"app":\{"arg":' + D + rb',"fn":' + D + rb'\},"ie":' + D + rb"\}").fullmatch
F_LAM = re.compile(rb'\{"ie":' + D + rb',"lam":\{"binderInfo":' + BI + rb',"body":' + D +
                   rb',"name":' + D + rb',"type":' + D + rb"\}\}").fullmatch
F_FORALL = re.compile(rb'\{"forallE":\{"binderInfo":' + BI + rb',"body":' + D + rb',"name":' + D +
                      rb',"type":' + D + rb'\},"ie":' + D + rb"\}").fullmatch
F_CONST = re.compile(rb'\{"const":\{"name":' + D + rb',"us":\[' + DL + rb'\]\},"ie":' + D +
                     rb"\}").fullmatch
F_BVAR = re.compile(rb'\{"bvar":' + D + rb',"ie":' + D + rb"\}").fullmatch
F_SORT = re.compile(rb'\{"ie":' + D + rb',"sort":' + D + rb"\}").fullmatch
F_PROJ = re.compile(rb'\{"ie":' + D + rb',"proj":\{"idx":' + D + rb',"struct":' + D +
                    rb',"typeName":' + D + rb"\}\}").fullmatch
F_LET = re.compile(rb'\{"ie":' + D + rb',"letE":\{"body":' + D + rb',"name":' + D +
                   rb',"nondep":(true|false),"type":' + D + rb',"value":' + D + rb"\}\}").fullmatch
F_NSTR = re.compile(rb'\{"in":' + D + rb',"str":\{"pre":' + D +
                    rb',"str":"([^"\\\x00-\x1f]*)"\}\}').fullmatch
F_NNUM = re.compile(rb'\{"in":' + D + rb',"num":\{"i":' + D + rb',"pre":' + D + rb"\}\}").fullmatch
DIGITS = re.compile(r"[0-9]+").fullmatch
SURROGATE = re.compile("[\ud800-\udfff]").search
BOM = b"\xef\xbb\xbf"


class Refused(Exception):
    pass


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def isint(x):
    return type(x) is int


def need(cond, why):
    if not cond:
        raise Refused(why)


def refs(*xs):
    """Erratum 1: no reference may equal the NONE marker."""
    if NONE in xs:
        raise Refused("R5: a reference equals 0xFFFFFFFF, the NONE marker")


# ------------------------------------------------------------------- JSON

def _pairs(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise Refused("R3: an object repeats a key")
    return d


def _non_integer(text):
    raise Refused("R3: a non-integer number")


def _not_json(text):
    raise ValueError(text)                          # NaN and Infinity


DECODER = json.JSONDecoder(object_pairs_hook=_pairs, parse_float=_non_integer,
                           parse_constant=_not_json)


def parse(line, rule):
    """One line's JSON, read strictly (INDEX-ERRATA.md, erratum 1). `rule` is the
    rule broken by a line that is not JSON in UTF-8."""
    if line.startswith(BOM):
        raise Refused(rule + ": a byte order mark")
    try:
        obj = DECODER.decode(line.decode("utf-8"))
    except ValueError:
        raise Refused(rule + ": not JSON in UTF-8")
    if b"\\u" in line:                              # only an escape can make a surrogate
        todo = [obj]
        while todo:
            x = todo.pop()
            if isinstance(x, str):
                need(not SURROGATE(x), "R3: a lone surrogate in a string")
            elif isinstance(x, dict):
                todo.extend(x.keys())
                todo.extend(x.values())
            elif isinstance(x, list):
                todo.extend(x)
    return obj


# ------------------------------------------------------------------ input

def lines_from_chunks(chunks, state):
    """Yield every line (without its newline). state collects bytes and sha256."""
    carry = b""
    h = hashlib.sha256()
    total = 0
    for chunk in chunks:
        h.update(chunk)
        total += len(chunk)
        data = carry + chunk if carry else chunk
        k = data.rfind(b"\n")
        if k < 0:
            carry = data
            continue
        carry = data[k + 1:]
        for line in data[:k].split(b"\n"):
            yield line
    state["bytes"], state["sha256"] = total, h.hexdigest()
    if carry:
        raise Refused("R2: the export does not end with a newline")


def file_chunks(path):
    with open(path, "rb") as f:
        while True:
            b = f.read(CHUNK)
            if not b:
                return
            yield b


def store_chunks(root, table_hash, state):
    packed = os.path.exists(os.path.join(root, "PACKED"))

    def obj(h):
        with open(os.path.join(root, "objects", h[:2], h[2:]), "rb") as f:
            b = f.read()
        if packed:
            b = zlib.decompress(b)
        if hashlib.sha256(b).hexdigest() != h:
            raise Refused("store object %s does not match its fingerprint" % h)
        return b

    t = json.loads(obj(table_hash).decode("utf-8"))
    if t.get("kind") != "pages":
        raise Refused("%s is not a page table" % table_hash)
    state["page_table"], state["pages"] = table_hash, len(t["pages"])
    n = 0
    for h in t["pages"]:
        b = obj(h)
        n += len(b)
        yield b
    if n != t["length"]:
        raise Refused("the pages hold %d bytes, the page table says %d" % (n, t["length"]))


# ----------------------------------------------------------------- output

class Out:
    """One output file, written in order, hashed as it is written."""

    def __init__(self, folder, name):
        self.f = open(os.path.join(folder, name), "wb")
        self.buf = bytearray()
        self.h = hashlib.sha256()
        self.n = 0

    def add(self, b):
        self.buf += b
        if len(self.buf) >= (4 << 20):
            self.flush()

    def flush(self):
        if self.buf:
            self.f.write(self.buf)
            self.h.update(self.buf)
            self.n += len(self.buf)
            self.buf = bytearray()

    def close(self):
        self.flush()
        self.f.close()
        return {"bytes": self.n, "sha256": self.h.hexdigest()}


class Column:
    """A string column: X.off (count + 1 offsets) and X.dat."""

    def __init__(self, folder, name):
        self.off = Out(folder, name + ".off")
        self.dat = Out(folder, name + ".dat")
        self.pos = 0
        self.count = 0
        self.off.add(U64.pack(0))

    def add(self, b):
        self.dat.add(b)
        self.pos += len(b)
        self.count += 1
        self.off.add(U64.pack(self.pos))

    def close(self):
        return self.off.close(), self.dat.close()


# ---------------------------------------------------------------- builder

class Builder:
    def __init__(self, folder):
        self.folder = folder
        o = lambda n: Out(folder, n)  # noqa: E731
        self.expr, self.let, self.us = o("expr.rows"), o("let.rows"), o("us.u32")
        self.name, self.name_line = o("name.rows"), o("name.line")
        self.level, self.level_line = o("level.rows"), o("level.line")
        self.decl, self.const, self.rule = o("decl.rows"), o("const.rows"), o("rule.rows")
        self.linepos, self.exc_line = o("linepos.u64"), o("exc.line")
        self.blob, self.names, self.decls = (Column(folder, "blob"), Column(folder, "name"),
                                             Column(folder, "decl"))
        self.excs = Column(folder, "exc")
        self.n = {"expr": 0, "let": 0, "us": 0, "name": 1, "level": 1, "decl": 0,
                  "const": 0, "rule": 0, "exc": 0}
        self.meta = None
        # row 0 of names and levels
        self.name.add(ROW_NAME.pack(0, 0, 0))
        self.names.add(b"")
        self.name_line.add(U32.pack(NONE))
        self.level.add(ROW_LEVEL.pack(0, 0, 0))
        self.level_line.add(U32.pack(NONE))

    # --------------------------------------------------------- one line
    def line(self, no, off, line):
        if no % STEP == 0:
            self.linepos.add(U64.pack(off))
        need(line, "R2: empty line")
        if no == 0:
            return self.on_meta(line)
        h = line[2:5]
        if h == b"app":
            m = F_APP(line)
            if m:
                return self.put_expr(int(m.group(3)), K_APP, 0, int(m.group(2)), int(m.group(1)), 0)
        elif h == b'ie"':
            m = F_LAM(line)
            if m:
                return self.put_expr(int(m.group(1)), K_LAM, BINDER[m.group(2).decode()],
                                     int(m.group(5)), int(m.group(3)), int(m.group(4)))
            m = F_PROJ(line)
            if m:
                return self.put_expr(int(m.group(1)), K_PROJ, 0, int(m.group(4)),
                                     int(m.group(2)), int(m.group(3)))
            m = F_SORT(line)
            if m:
                return self.put_expr(int(m.group(1)), K_SORT, 0, int(m.group(2)), 0, 0)
            m = F_LET(line)
            if m:
                return self.put_let(int(m.group(1)), int(m.group(5)), int(m.group(6)),
                                    int(m.group(2)), int(m.group(3)), m.group(4) == b"true")
        elif h == b"for":
            m = F_FORALL(line)
            if m:
                return self.put_expr(int(m.group(5)), K_FORALL, BINDER[m.group(1).decode()],
                                     int(m.group(4)), int(m.group(2)), int(m.group(3)))
        elif h == b"con":
            m = F_CONST(line)
            if m:
                us = [int(x) for x in m.group(2).split(b",")] if m.group(2) else []
                return self.put_const(int(m.group(3)), int(m.group(1)), us)
        elif h == b"bva":
            m = F_BVAR(line)
            if m:
                return self.put_expr(int(m.group(2)), K_BVAR, 0, int(m.group(1)), 0, 0)
        elif h == b'in"':
            m = F_NSTR(line)
            if m:
                s = m.group(3)
                try:
                    s.decode("utf-8")
                except UnicodeDecodeError:
                    raise Refused("R3: a name part is not valid UTF-8")
                return self.put_name(int(m.group(1)), 1, int(m.group(2)), 0, s, no)
            m = F_NNUM(line)
            if m:
                return self.put_name(int(m.group(1)), 2, int(m.group(3)), int(m.group(2)), b"", no)
        if h in (b"thm", b"def", b"opa", b"axi", b"quo", b"ind"):
            return self.on_decl(no, line)
        return self.generic(no, line)

    # ----------------------------------------------------------- meta
    def on_meta(self, line):
        obj = parse(line, "R1")
        need(isinstance(obj, dict) and list(obj) == ["meta"], "R1: line 0 is not the meta line")
        ver = (((obj["meta"] or {}).get("format") or {}).get("version")
               if isinstance(obj["meta"], dict) else None)
        need(isinstance(ver, str) and ver.startswith("3.1."),
             "R1: export format %r; this index needs lean4export 3.1.x" % (ver,))
        self.meta = line.decode("utf-8")

    # ------------------------------------------------------ generic
    def generic(self, no, line):
        obj = parse(line, "R3")
        need(isinstance(obj, dict), "R3: not a JSON object")
        if len(obj) == 1 and next(iter(obj)) in DECL_CODE:
            return self.on_decl(no, line)          # kept as its exact bytes, never an exception
        if canon(obj) != line:
            self.n["exc"] += 1
            self.exc_line.add(U32.pack(no))
            self.excs.add(line)
        keys = set(obj)
        need("meta" not in keys, "R1: a second meta line")
        if "ie" in keys:
            return self.generic_expr(obj)
        if "in" in keys:
            need(len(keys) == 2 and isint(obj["in"]), "R3: bad name line")
            if "str" in obj:
                b = obj["str"]
                need(isinstance(b, dict) and set(b) == {"pre", "str"} and isint(b["pre"])
                     and isinstance(b["str"], str), "R3: bad name line")
                return self.put_name(obj["in"], 1, b["pre"], 0, b["str"].encode("utf-8"), no)
            need("num" in obj, "R3: bad name line")
            b = obj["num"]
            need(isinstance(b, dict) and set(b) == {"i", "pre"} and isint(b["i"])
                 and isint(b["pre"]), "R3: bad name line")
            return self.put_name(obj["in"], 2, b["pre"], b["i"], b"", no)
        if "il" in keys:
            need(len(keys) == 2 and isint(obj["il"]), "R3: bad level line")
            (k,) = keys - {"il"}
            v = obj[k]
            if k == "succ":
                need(isint(v), "R3: bad succ level")
                return self.put_level(obj["il"], 1, v, 0, no)
            if k == "param":
                need(isint(v), "R3: bad param level")
                return self.put_level(obj["il"], 4, v, 0, no)
            need(k in ("max", "imax") and isinstance(v, list) and len(v) == 2
                 and all(isint(x) for x in v), "R3: unknown level kind %r" % k)
            return self.put_level(obj["il"], 2 if k == "max" else 3, v[0], v[1], no)
        raise Refused("R3: unknown line kind %r" % sorted(keys))

    def generic_expr(self, obj):
        need(len(obj) == 2 and isint(obj["ie"]), "R3: an expression line needs ie and one kind")
        (k,) = set(obj) - {"ie"}
        v = obj[k]
        ie = obj["ie"]

        def body(keys):
            need(isinstance(v, dict) and set(v) == keys, "R3: %s needs exactly %s" % (k, sorted(keys)))
            return v

        def ints(*xs):
            need(all(isint(x) for x in xs), "R3: %s has a non-integer reference" % k)

        if k == "bvar":
            ints(v)
            return self.put_expr(ie, K_BVAR, 0, v, 0, 0)
        if k == "sort":
            ints(v)
            return self.put_expr(ie, K_SORT, 0, v, 0, 0)
        if k == "const":
            b = body({"name", "us"})
            ints(b["name"])
            need(isinstance(b["us"], list), "R3: const us is not a list")
            ints(*b["us"])
            return self.put_const(ie, b["name"], b["us"])
        if k == "app":
            b = body({"arg", "fn"})
            ints(b["arg"], b["fn"])
            return self.put_expr(ie, K_APP, 0, b["fn"], b["arg"], 0)
        if k in ("lam", "forallE"):
            b = body({"binderInfo", "body", "name", "type"})
            ints(b["body"], b["name"], b["type"])
            need(b["binderInfo"] in BINDER, "R3: unknown binderInfo %r" % (b["binderInfo"],))
            return self.put_expr(ie, K_LAM if k == "lam" else K_FORALL, BINDER[b["binderInfo"]],
                                 b["type"], b["body"], b["name"])
        if k == "letE":
            b = body({"body", "name", "nondep", "type", "value"})
            ints(b["body"], b["name"], b["type"], b["value"])
            need(type(b["nondep"]) is bool, "R3: letE nondep is not true/false")
            return self.put_let(ie, b["type"], b["value"], b["body"], b["name"], b["nondep"])
        if k == "proj":
            b = body({"idx", "struct", "typeName"})
            ints(b["idx"], b["struct"], b["typeName"])
            return self.put_expr(ie, K_PROJ, 0, b["typeName"], b["idx"], b["struct"])
        if k == "mdata":
            b = body({"data", "expr"})
            ints(b["expr"])
            need(isinstance(b["data"], dict), "R3: mdata data is not an object")
            return self.put_blob_expr(ie, K_MDATA, b["expr"], canon(b["data"]))
        if k == "natVal":
            need(isinstance(v, str) and DIGITS(v) is not None, "R3: natVal is not a digit string")
            return self.put_blob_expr(ie, K_NAT, None, v.encode("ascii"))
        if k == "strVal":
            need(isinstance(v, str), "R3: strVal is not a string")
            return self.put_blob_expr(ie, K_STR, None, v.encode("utf-8"))
        raise Refused("R3: unknown expression kind %r" % k)

    # ---------------------------------------------------- tables
    def next_id(self, table, i, first):
        want = self.n[table]
        need(i == want, "R4: %s id %d where %d was due (ids must be dense and ascending from %d)"
             % (table, i, want, first))

    def put_expr(self, ie, kind, flags, a, b, c):
        self.next_id("expr", ie, 0)
        if kind == K_PROJ:
            refs(a, c)                              # b is the field index
        elif kind != K_BVAR:                        # a bvar's a is an index
            refs(a, b, c)
        self.expr.add(ROW_EXPR.pack(kind + 16 * flags, a, b, c))
        self.n["expr"] += 1

    def put_const(self, ie, name, us):
        self.next_id("expr", ie, 0)
        refs(name, *us)
        self.expr.add(ROW_EXPR.pack(K_CONST, name, self.n["us"], len(us)))
        for u in us:
            self.us.add(U32.pack(u))
        self.n["us"] += len(us)
        self.n["expr"] += 1

    def put_let(self, ie, ty, val, body, name, nondep):
        self.next_id("expr", ie, 0)
        refs(ty, val, body, name)
        self.expr.add(ROW_EXPR.pack(K_LET + 16 * (1 if nondep else 0), ty, val, self.n["let"]))
        self.let.add(ROW_LET.pack(body, name))
        self.n["let"] += 1
        self.n["expr"] += 1

    def put_blob_expr(self, ie, kind, a, blob):
        self.next_id("expr", ie, 0)
        k = self.blob.count
        if kind == K_MDATA:
            refs(a)
            self.expr.add(ROW_EXPR.pack(kind, a, k, 0))
        else:
            self.expr.add(ROW_EXPR.pack(kind, k, 0, 0))
        self.blob.add(blob)
        self.n["expr"] += 1

    def put_name(self, i, kind, pre, num, s, no):
        self.next_id("name", i, 1)
        refs(pre)
        self.name.add(ROW_NAME.pack(kind, pre, num))
        self.names.add(s)
        self.name_line.add(U32.pack(no))
        self.n["name"] += 1

    def put_level(self, i, kind, a, b, no):
        self.next_id("level", i, 1)
        refs(a, b)
        self.level.add(ROW_LEVEL.pack(kind, a, b))
        self.level_line.add(U32.pack(no))
        self.n["level"] += 1

    # ------------------------------------------------------ declarations
    def on_decl(self, no, line):
        obj = parse(line, "R3")
        need(isinstance(obj, dict) and len(obj) == 1, "R3: a declaration line needs one key")
        (kind,) = obj
        need(kind in DECL_CODE, "R3: unknown declaration kind %r" % kind)
        v = obj[kind]
        need(isinstance(v, dict) and set(v) == DECL_KEYS[kind],
             "R3: %s needs exactly %s" % (kind, sorted(DECL_KEYS[kind])))
        first_const, first_rule = self.n["const"], self.n["rule"]
        consts, rules = [], []
        if kind == "inductive":
            for part, keys, role in (("types", TYPE_KEYS, 1), ("ctors", CTOR_KEYS, 2),
                                     ("recs", REC_KEYS, 3)):
                need(isinstance(v[part], list), "R3: inductive %s is not a list" % part)
                for x in v[part]:
                    need(isinstance(x, dict) and set(x) == keys,
                         "R3: inductive %s entry needs exactly %s" % (part, sorted(keys)))
                    need(isint(x["name"]) and isint(x["type"]), "R3: bad inductive entry")
                    if role == 3:
                        rec_row = first_const + len(consts)
                        need(isinstance(x["rules"], list), "R3: rules is not a list")
                        for r in x["rules"]:
                            need(isinstance(r, dict) and set(r) == RULE_KEYS
                                 and all(isint(r[k]) for k in RULE_KEYS), "R3: bad recursor rule")
                            refs(r["ctor"], r["rhs"])
                            rules.append((rec_row, r["ctor"], r["nfields"], r["rhs"]))
                    refs(x["name"], x["type"])
                    consts.append((x["name"], role, x["type"]))
            need(v["types"], "R3: an inductive block with no types")
            name, ty, val = v["types"][0]["name"], v["types"][0]["type"], NONE
        else:
            need(isint(v["name"]) and isint(v["type"]), "R3: bad declaration")
            name, ty = v["name"], v["type"]
            val = v["value"] if "value" in v else NONE
            need(isint(val), "R3: bad declaration value")
            refs(name, ty)
            if "value" in v:
                refs(val)
            consts.append((name, 0, ty))
        d = self.n["decl"]
        self.decl.add(ROW_DECL.pack(DECL_CODE[kind], name, ty, val, no, first_const, first_rule))
        self.decls.add(line)
        for nm, role, t in consts:
            self.const.add(ROW_CONST.pack(nm, d, role, t))
        for r in rules:
            self.rule.add(ROW_RULE.pack(*r))
        self.n["decl"] += 1
        self.n["const"] += len(consts)
        self.n["rule"] += len(rules)

    # ------------------------------------------------------------ finish
    def finish(self, src, lines):
        need(self.meta is not None, "R1: no meta line")
        need(lines < 2 ** 32, "R5: too many lines")
        self.linepos.add(U64.pack(src["bytes"]))
        info = {}
        for o in (self.expr, self.let, self.us, self.name, self.name_line, self.level,
                  self.level_line, self.decl, self.const, self.rule, self.linepos, self.exc_line):
            info[os.path.basename(o.f.name)] = o.close()
        for name, col in (("blob", self.blob), ("name", self.names), ("decl", self.decls),
                          ("exc", self.excs)):
            info[name + ".off"], info[name + ".dat"] = col.close()
        header = {"counts": {"blob": self.blob.count, "const": self.n["const"],
                             "decl": self.n["decl"], "exc": self.n["exc"], "expr": self.n["expr"],
                             "let": self.n["let"], "level": self.n["level"],
                             "name": self.n["name"], "rule": self.n["rule"], "us": self.n["us"]},
                  "format": FORMAT, "linepos_step": STEP,
                  "source": {"bytes": src["bytes"], "lines": lines, "meta": self.meta,
                             "sha256": src["sha256"]}}
        hb = canon(header)
        with open(os.path.join(self.folder, "header.json"), "wb") as f:
            f.write(hb)
        info["header.json"] = {"bytes": len(hb), "sha256": hashlib.sha256(hb).hexdigest()}
        assert set(info) == set(FILES), sorted(set(info) ^ set(FILES))
        manifest = canon({"files": dict(sorted(info.items())), "format": FORMAT})
        with open(os.path.join(self.folder, "MANIFEST.json"), "wb") as f:
            f.write(manifest)
        return header, hashlib.sha256(manifest).hexdigest()


def build(out, export=None, store=None, pages=None, progress=False):
    """Build an index into folder `out`. Returns (fingerprint, header, seconds)."""
    t0 = time.time()
    if os.path.exists(out):
        if os.listdir(out):
            raise Refused("output folder %s is not empty" % out)
    else:
        os.makedirs(out)
    src = {}
    chunks = file_chunks(export) if export else store_chunks(store, pages, src)
    b = Builder(out)
    no, off = 0, 0
    try:
        for line in lines_from_chunks(chunks, src):
            err = None
            try:
                b.line(no, off, line)
            except (struct.error, OverflowError):
                err = "R5: a number does not fit its field"
            except Refused as e:
                err = str(e)
            if err:
                raise Refused("line %d: %s" % (no, err))
            off += len(line) + 1
            no += 1
            if progress and no % 50000000 == 0:
                sys.stderr.write("  %d lines, %.1f GB, %.0f s\n" % (no, off / 1e9, time.time() - t0))
    except Refused:
        for o in (b.expr, b.let, b.us, b.name, b.name_line, b.level, b.level_line, b.decl,
                  b.const, b.rule, b.linepos, b.exc_line):
            o.f.close()
        for c in (b.blob, b.names, b.decls, b.excs):
            c.off.f.close()
            c.dat.f.close()
        raise
    header, fp = b.finish(src, no)
    secs = time.time() - t0
    build_info = {"builder": VERSION, "fingerprint": fp, "python": platform.python_version(),
                  "machine": platform.system() + " " + platform.release(),
                  "input": ({"file": os.path.basename(export)} if export else
                            {"store_page_table": pages, "pages": src.get("pages")}),
                  "seconds": round(secs, 1)}
    with open(os.path.join(out, "BUILD.json"), "wb") as f:
        f.write(canon(build_info))
    return fp, header, secs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--export", help="a plain .ndjson export file")
    ap.add_argument("--store", help="a shelf folder")
    ap.add_argument("--pages", help="the export's page table hash in that shelf")
    ap.add_argument("--out", required=True)
    ap.add_argument("--progress", action="store_true")
    a = ap.parse_args(argv)
    if bool(a.export) == bool(a.store) or bool(a.store) != bool(a.pages):
        ap.error("give --export FILE, or --store ROOT with --pages HASH")
    try:
        fp, header, secs = build(a.out, a.export, a.store, a.pages, a.progress)
    except Refused as e:
        sys.stderr.write("REFUSED: %s\n" % e)
        return 2
    c = header["counts"]
    print("index %s" % fp)
    print("%d lines, %d expressions, %d names, %d declarations, %d exception lines, %.1f s"
          % (header["source"]["lines"], c["expr"], c["name"] - 1, c["decl"], c["exc"], secs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
