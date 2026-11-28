#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 4: read a pcs-index/1 index (INDEX.md).

    python -I tools/index_read.py verify   DIR             check every file against MANIFEST.json
    python -I tools/index_read.py regen    DIR OUT         rebuild the export, byte for byte
    python -I tools/index_read.py survey   DIR             counts, as stage 3's survey answer
    python -I tools/index_read.py openings DIR STRUCT FIELD IDX [OWN ...]
                                                           stage 3's field_openings value
    python -I tools/index_read.py line     DIR N           line N's offset, length, sha256, text

Written from INDEX.md alone: it decodes the layout the spec describes and does
not import the builder. Standard library only.
"""
import argparse
import bisect
import hashlib
import heapq
import json
import mmap
import os
import struct
import sys
from array import array

FORMAT = "pcs-index/1"
NONE = 0xFFFFFFFF
FILES = ("header.json", "expr.rows", "let.rows", "us.u32", "blob.off", "blob.dat",
         "name.rows", "name.off", "name.dat", "name.line", "level.rows", "level.line",
         "decl.rows", "decl.off", "decl.dat", "const.rows", "rule.rows", "linepos.u64",
         "exc.line", "exc.off", "exc.dat")
EXPR, LET, NAME, LEVEL = (struct.Struct(f) for f in ("<BIII", "<II", "<BIQ", "<BII"))
DECL, CONST, RULE = (struct.Struct(f) for f in ("<BIIIIII", "<IIBI", "<IIII"))
U32, U64 = struct.Struct("<I"), struct.Struct("<Q")
BINDERS = ("default", "implicit", "strictImplicit", "instImplicit")
DECL_KINDS = ("thm", "def", "opaque", "axiom", "quot", "inductive")
T_META, T_NAME, T_LEVEL, T_DECL = range(4)


class BadIndex(Exception):
    pass


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def jstr(s):
    return json.dumps(s, ensure_ascii=False).encode("utf-8")


class Index:
    def __init__(self, folder, check=True):
        self.folder = folder
        mp = os.path.join(folder, "MANIFEST.json")
        if not os.path.exists(mp):
            raise BadIndex("no MANIFEST.json: the index is incomplete")
        with open(mp, "rb") as f:
            self.manifest_bytes = f.read()
        self.manifest = json.loads(self.manifest_bytes.decode("utf-8"))
        if self.manifest.get("format") != FORMAT or set(self.manifest["files"]) != set(FILES):
            raise BadIndex("MANIFEST.json is not a %s manifest" % FORMAT)
        self.fingerprint = hashlib.sha256(self.manifest_bytes).hexdigest()
        if check:
            self.verify()
        self._maps, self._files = [], []
        self.f = {n: self._load(n) for n in FILES}
        self.header = json.loads(bytes(self.f["header.json"]).decode("utf-8"))
        self.counts = self.header["counts"]
        self.source = self.header["source"]
        self.step = self.header["linepos_step"]
        self._check_sizes()
        self._full = {0: ""}
        self._nonexpr = None

    # ------------------------------------------------------------ files
    def _load(self, name):
        p = os.path.join(self.folder, name)
        size = os.path.getsize(p)
        if size == 0:
            return b""
        if size < (64 << 20):
            with open(p, "rb") as f:
                return f.read()
        f = open(p, "rb")
        m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        self._files.append(f)
        self._maps.append(m)
        return m

    def close(self):
        for m in self._maps:
            m.close()
        for f in self._files:
            f.close()
        self._maps, self._files = [], []

    def verify(self):
        """Every file's size and SHA-256 must equal MANIFEST.json's."""
        for name in FILES:
            want = self.manifest["files"][name]
            p = os.path.join(self.folder, name)
            if not os.path.exists(p):
                raise BadIndex("%s is missing" % name)
            h, n = hashlib.sha256(), 0
            with open(p, "rb") as f:
                while True:
                    b = f.read(8 << 20)
                    if not b:
                        break
                    h.update(b)
                    n += len(b)
            if n != want["bytes"] or h.hexdigest() != want["sha256"]:
                raise BadIndex("%s does not match MANIFEST.json" % name)
        return self.fingerprint

    def _check_sizes(self):
        c = self.counts
        want = {"expr.rows": 13 * c["expr"], "let.rows": 8 * c["let"], "us.u32": 4 * c["us"],
                "blob.off": 8 * (c["blob"] + 1), "name.rows": 13 * c["name"],
                "name.off": 8 * (c["name"] + 1), "name.line": 4 * c["name"],
                "level.rows": 9 * c["level"], "level.line": 4 * c["level"],
                "decl.rows": 25 * c["decl"], "decl.off": 8 * (c["decl"] + 1),
                "const.rows": 13 * c["const"], "rule.rows": 16 * c["rule"],
                "exc.line": 4 * c["exc"], "exc.off": 8 * (c["exc"] + 1),
                "linepos.u64": 8 * (-(-self.source["lines"] // self.step) + 1)}
        for name, n in want.items():
            if len(self.f[name]) != n:
                raise BadIndex("%s holds %d bytes; the header's counts need %d"
                               % (name, len(self.f[name]), n))
        if self.header.get("format") != FORMAT:
            raise BadIndex("header.json is not %s" % FORMAT)

    # ------------------------------------------------------------- rows
    def expr(self, i):
        code, a, b, c = EXPR.unpack_from(self.f["expr.rows"], 13 * i)
        return code & 15, code >> 4, a, b, c

    def _str(self, col, k):
        off = self.f[col + ".off"]
        s, e = U64.unpack_from(off, 8 * k)[0], U64.unpack_from(off, 8 * k + 8)[0]
        return bytes(self.f[col + ".dat"][s:e])

    def blob(self, k):
        return self._str("blob", k)

    def name(self, i):
        return NAME.unpack_from(self.f["name.rows"], 13 * i)

    def name_part(self, i):
        return self._str("name", i)

    def name_full(self, i):
        out = self._full.get(i)
        if out is not None:
            return out
        parts, j = [], i
        while j and j not in self._full:
            kind, pre, num = self.name(j)
            parts.append(self.name_part(j).decode("utf-8") if kind == 1 else str(num))
            j = pre
        s = self._full[j]
        for p in reversed(parts):
            s = (s + "." + p) if s else p
        self._full[i] = s
        return s

    def name_parent(self, i):
        return self.name(i)[1]

    def find_names(self, fulls):
        """{full dotted name: name id} for those of `fulls` the export has, in one scan."""
        want = {}
        for full in fulls:
            want.setdefault(full.rsplit(".", 1)[-1].encode("utf-8"), set()).add(full)
        found = {}
        off, dat = self.f["name.off"], self.f["name.dat"]
        offs = memoryview(off).cast("Q") if len(off) else []
        for i in range(1, self.counts["name"]):
            s, e = offs[i], offs[i + 1]
            if s != e:
                part = bytes(dat[s:e])
                if part in want:
                    full = self.name_full(i)
                    if full in want[part]:
                        found.setdefault(full, i)
        return found

    def find_name(self, full):
        """Name id of a full dotted name, or None."""
        return self.find_names([full]).get(full)

    def level(self, i):
        return LEVEL.unpack_from(self.f["level.rows"], 9 * i)

    def decl(self, d):
        return DECL.unpack_from(self.f["decl.rows"], 25 * d)

    def decl_line(self, d):
        return self._str("decl", d)

    def decl_consts(self, d):
        first = self.decl(d)[5]
        end = self.decl(d + 1)[5] if d + 1 < self.counts["decl"] else self.counts["const"]
        return [CONST.unpack_from(self.f["const.rows"], 13 * k) for k in range(first, end)]

    def decl_rules(self, d):
        first = self.decl(d)[6]
        end = self.decl(d + 1)[6] if d + 1 < self.counts["decl"] else self.counts["rule"]
        return [RULE.unpack_from(self.f["rule.rows"], 16 * k) for k in range(first, end)]

    # ------------------------------------------------------ rebuilding
    def expr_line(self, i):
        kind, flags, a, b, c = self.expr(i)
        if kind == 0:
            return b'{"bvar":%d,"ie":%d}' % (a, i)
        if kind == 1:
            return b'{"ie":%d,"sort":%d}' % (i, a)
        if kind == 2:
            us = ",".join(str(U32.unpack_from(self.f["us.u32"], 4 * k)[0])
                          for k in range(b, b + c)).encode()
            return b'{"const":{"name":%d,"us":[%s]},"ie":%d}' % (a, us, i)
        if kind == 3:
            return b'{"app":{"arg":%d,"fn":%d},"ie":%d}' % (b, a, i)
        if kind == 4:
            return b'{"ie":%d,"lam":{"binderInfo":"%s","body":%d,"name":%d,"type":%d}}' % (
                i, BINDERS[flags].encode(), b, c, a)
        if kind == 5:
            return b'{"forallE":{"binderInfo":"%s","body":%d,"name":%d,"type":%d},"ie":%d}' % (
                BINDERS[flags].encode(), b, c, a, i)
        if kind == 6:
            body, nm = LET.unpack_from(self.f["let.rows"], 8 * c)
            return (b'{"ie":%d,"letE":{"body":%d,"name":%d,"nondep":%s,"type":%d,"value":%d}}'
                    % (i, body, nm, b"true" if flags & 1 else b"false", a, b))
        if kind == 7:
            return b'{"ie":%d,"proj":{"idx":%d,"struct":%d,"typeName":%d}}' % (i, b, c, a)
        if kind == 8:
            return b'{"ie":%d,"mdata":{"data":%s,"expr":%d}}' % (i, self.blob(b), a)
        if kind == 9:
            return b'{"ie":%d,"natVal":"%s"}' % (i, self.blob(a))
        if kind == 10:
            return b'{"ie":%d,"strVal":%s}' % (i, jstr(self.blob(a).decode("utf-8")))
        raise BadIndex("expression %d has unknown kind %d" % (i, kind))

    def name_line_bytes(self, i):
        kind, pre, num = self.name(i)
        if kind == 1:
            return b'{"in":%d,"str":{"pre":%d,"str":%s}}' % (
                i, pre, jstr(self.name_part(i).decode("utf-8")))
        if kind == 2:
            return b'{"in":%d,"num":{"i":%d,"pre":%d}}' % (i, num, pre)
        raise BadIndex("name %d has unknown kind %d" % (i, kind))

    def level_line_bytes(self, i):
        kind, a, b = self.level(i)
        if kind == 1:
            return b'{"il":%d,"succ":%d}' % (i, a)
        if kind == 2:
            return b'{"il":%d,"max":[%d,%d]}' % (i, a, b)
        if kind == 3:
            return b'{"il":%d,"imax":[%d,%d]}' % (i, a, b)
        if kind == 4:
            return b'{"il":%d,"param":%d}' % (i, a)
        raise BadIndex("level %d has unknown kind %d" % (i, kind))

    def _non_expression_lines(self):
        """Sorted line numbers of every non-expression line, with what each one is."""
        if self._nonexpr is not None:
            return self._nonexpr
        nl, ll = self.f["name.line"], self.f["level.line"]

        def ascending(gen, what):
            last = -1
            for no, tag, row in gen:
                if no <= last:
                    raise BadIndex("%s line numbers are not ascending" % what)
                last = no
                yield no, tag, row

        names = ascending(((U32.unpack_from(nl, 4 * i)[0], T_NAME, i)
                           for i in range(1, self.counts["name"])), "name")
        levels = ascending(((U32.unpack_from(ll, 4 * i)[0], T_LEVEL, i)
                            for i in range(1, self.counts["level"])), "level")
        decls = ascending(((self.decl(d)[4], T_DECL, d) for d in range(self.counts["decl"])),
                          "declaration")
        lines, tags, rows = array("Q", [0]), array("B", [T_META]), array("Q", [0])
        for no, tag, row in heapq.merge(names, levels, decls):
            if no <= lines[-1]:
                raise BadIndex("two tables claim line %d" % no)
            lines.append(no)
            tags.append(tag)
            rows.append(row)
        self._nonexpr = (lines, tags, rows)
        return self._nonexpr

    def iter_lines(self, start=0, stop=None):
        """Rebuilt lines start..stop-1, without their newlines."""
        L = self.source["lines"]
        stop = L if stop is None else stop
        lines, tags, rows = self._non_expression_lines()
        exc = self.f["exc.line"]
        nexc = self.counts["exc"]
        exc_lines = [U32.unpack_from(exc, 4 * k)[0] for k in range(nexc)]
        j = bisect.bisect_left(lines, start)
        e = bisect.bisect_left(exc_lines, start)
        eid = start - j
        for no in range(start, stop):
            if j < len(lines) and lines[j] == no:
                tag, row = tags[j], rows[j]
                j += 1
                if tag == T_META:
                    out = self.source["meta"].encode("utf-8")
                elif tag == T_NAME:
                    out = self.name_line_bytes(row)
                elif tag == T_LEVEL:
                    out = self.level_line_bytes(row)
                else:
                    out = self.decl_line(row)
            else:
                if eid >= self.counts["expr"]:
                    raise BadIndex("line %d: more expression lines than expressions" % no)
                out = self.expr_line(eid)
                eid += 1
            if e < nexc and exc_lines[e] == no:
                out = self._str("exc", e)
                e += 1
            yield out
        if stop == L and (eid != self.counts["expr"] or j != len(lines)):
            raise BadIndex("the tables do not account for every line exactly once")

    def regen(self, write, progress=None):
        """Rebuild the whole export through write(bytes); returns (sha256, bytes)."""
        h, n, buf = hashlib.sha256(), 0, []
        size = 0
        for k, line in enumerate(self.iter_lines()):
            if progress and k % 100000000 == 0 and k:
                progress("  rebuilt %d lines" % k)
            buf.append(line)
            buf.append(b"\n")
            size += len(line) + 1
            if size >= (4 << 20):
                b = b"".join(buf)
                h.update(b)
                write(b)
                n += len(b)
                buf, size = [], 0
        b = b"".join(buf)
        h.update(b)
        write(b)
        n += len(b)
        return h.hexdigest(), n

    def line_at(self, k):
        """(byte offset, line bytes) of line k, from the index alone."""
        if not 0 <= k < self.source["lines"]:
            raise IndexError(k)
        block = k // self.step
        off = U64.unpack_from(self.f["linepos.u64"], 8 * block)[0]
        for line in self.iter_lines(block * self.step, k):
            off += len(line) + 1
        return off, next(self.iter_lines(k, k + 1))

    # --------------------------------------------------------- answers
    def survey(self):
        by = {}
        for d in range(self.counts["decl"]):
            k = DECL_KINDS[self.decl(d)[0]]
            by[k] = by.get(k, 0) + 1
        return {"by_kind": dict(sorted(by.items())), "bytes": self.source["bytes"],
                "declarations": self.counts["decl"], "lines": self.source["lines"]}

    def field_openings(self, questions, progress=None):
        """questions: [{"struct", "field", "idx", "own_structs"?}]. Returns one
        {"opened_in_proof": [...], "statement_only": [...]} per question, with
        stage 3's rule (lean_stream.py, OUTSIDER.md section 3)."""
        proj_bits, const_bits, own_bits, accessor_of = {}, {}, {}, {}
        wanted = set()
        for q in questions:
            wanted.add(q["struct"])
            if not q["field"].startswith("#"):
                wanted.add(q["struct"] + "." + q["field"])
            wanted.update(q.get("own_structs", [q["struct"]]))
        ids = self.find_names(wanted)
        for t, q in enumerate(questions):
            bit = 1 << t
            sid = ids.get(q["struct"])
            if sid is not None:
                key = (sid, int(q["idx"]))
                proj_bits[key] = proj_bits.get(key, 0) | bit
            if not q["field"].startswith("#"):
                aid = ids.get(q["struct"] + "." + q["field"])
                accessor_of[bit] = aid
                if aid is not None:
                    const_bits[aid] = const_bits.get(aid, 0) | bit
            for o in q.get("own_structs", [q["struct"]]):
                oid = ids.get(o)
                if oid is not None:
                    own_bits[oid] = own_bits.get(oid, 0) | bit
        marks = {}
        get = marks.get
        for i, (code, a, b, c) in enumerate(EXPR.iter_unpack(self.f["expr.rows"])):
            if progress and i % 100000000 == 0 and i:
                progress("  swept %d expressions" % i)
            kind = code & 15
            m = 0
            if kind == 3 or kind == 4 or kind == 5:
                m = get(a, 0) | get(b, 0)
            elif kind == 2:
                m = const_bits.get(a, 0)
            elif kind == 7:
                m = proj_bits.get((a, b), 0) | get(c, 0)
            elif kind == 6:
                m = get(a, 0) | get(b, 0) | get(LET.unpack_from(self.f["let.rows"], 8 * c)[0], 0)
            elif kind == 8:
                m = get(a, 0)
            if m:
                marks[i] = m
        found = [({}, {}) for _ in questions]

        def own(n):
            m, k = 0, 0
            while n and k < 10000:
                m |= own_bits.get(n, 0)
                n = self.name_parent(n)
                k += 1
            return m

        for d in range(self.counts["decl"]):
            kind, name, ty, val, _, _, _ = self.decl(d)
            if kind == 5:
                troots = [x[3] for x in self.decl_consts(d)]
                vroots = [r[3] for r in self.decl_rules(d)]
            else:
                troots = [ty]
                vroots = [] if val == NONE else [val]
            tm = 0
            for r in troots:
                tm |= get(r, 0)
            vm = 0
            for r in vroots:
                vm |= get(r, 0)
            rest = (tm | vm) & ~own(name)
            while rest:
                bit = rest & -rest
                rest ^= bit
                t = bit.bit_length() - 1
                found[t][0 if vm & bit else 1][self.name_full(name)] = True
        out = []
        for t, q in enumerate(questions):
            bit = 1 << t
            if bit in accessor_of and accessor_of[bit] is None and (found[t][0] or found[t][1]):
                raise BadIndex("field %s.%s is opened but its accessor is not in the export; "
                               "ask for it as #%d" % (q["struct"], q["field"], q["idx"]))
            out.append({"opened_in_proof": sorted(found[t][0]),
                        "statement_only": sorted(found[t][1])})
        return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("op", choices=["verify", "regen", "survey", "openings", "line"])
    ap.add_argument("dir")
    ap.add_argument("args", nargs="*")
    a = ap.parse_args(argv)
    try:
        ix = Index(a.dir, check=(a.op == "verify"))
        if a.op == "verify":
            print("ok: index %s" % ix.fingerprint)
        elif a.op == "regen":
            with open(a.args[0], "wb") as f:
                sha, n = ix.regen(f.write)
            same = sha == ix.source["sha256"] and n == ix.source["bytes"]
            print("%s %d bytes, sha256 %s" % ("IDENTICAL" if same else "DIFFERENT", n, sha))
            return 0 if same else 1
        elif a.op == "survey":
            sys.stdout.buffer.write(canon(ix.survey()) + b"\n")
        elif a.op == "openings":
            q = {"struct": a.args[0], "field": a.args[1], "idx": int(a.args[2])}
            if len(a.args) > 3:
                q["own_structs"] = a.args[3:]
            sys.stdout.buffer.write(canon(ix.field_openings([q])[0]) + b"\n")
        elif a.op == "line":
            off, line = ix.line_at(int(a.args[0]))
            print("offset %d, length %d, sha256 %s" % (
                off, len(line) + 1, hashlib.sha256(line + b"\n").hexdigest()))
            sys.stdout.buffer.write(line + b"\n")
        ix.close()
    except BadIndex as e:
        sys.stderr.write("BAD INDEX: %s\n" % e)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
