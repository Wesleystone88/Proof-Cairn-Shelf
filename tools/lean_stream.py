#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 3: streaming tool for full-size Lean kernel exports.

Reads a lean4export ndjson payload straight from a shelf's page store (no
temporary copy of a 61 GB file), checking every page against its fingerprint,
and answers a whole BATCH of questions in ONE pass.

    python -I lean_stream.py --store ROOT --pages PAGE_TABLE_HASH \
                             --batch BATCH.json --out OUT.json [--stats STATS.json]

BATCH is a JSON list of {"op": ..., "params": {...}}. OUT is a canonical JSON
list, one {"value": ..., "receipts": [...]} per batch item, in order.

Operations
  survey          {}                                     counts: bytes, lines, declarations by kind
  duplicate_ids   {}                                     ids ("ie", "in", "il") defined twice; order
  field_openings  {"struct": S, "field": F, "idx": I [, "own_structs": [...]]}
                                                         receipt answer, one trail per declaration
  field_unopened  same params                            absence answer: "UNOPENED" / "OPENED"
  struct_fields   {"struct": S}                          {"numFields": n, "fields": {name: index}}:
                                                         S's fields as its accessors in the export
                                                         define them (to set up later questions)

Field rule (chosen to match export-audit's definitions exactly, so the two
independent tools can be compared answer for answer):
  * a node "opens" field I of S if it is `proj` on S at index I, or `const` S.F
    (F's accessor);
  * for thm/def/opaque/axiom the statement root is `type` and the proof root is
    `value`; for an inductive block the statement roots are every type, ctor
    and recursor type and the proof roots are the recursor rules' right-hand
    sides, and the block is named after its first type;
  * declarations named after, or inside the namespace of, a structure listed
    in the question's "own_structs" (default: just the question's own
    structure) are that structure's own and are not reported. export-audit
    treats every structure audited in the same run as own; pass the same list
    to compare with it.
F = "#i" means "field number i" when there is no accessor to name it.

Memory is bounded by the number of marked expressions (those containing an
opening), not by the size of the export. Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import zlib
from array import array

VERSION = "lean_stream stage3 (id order fix)"
CHILD_KEYS = {"app": ("fn", "arg"), "lam": ("type", "body"), "forallE": ("type", "body"),
              "letE": ("type", "value", "body"), "proj": ("struct",), "mdata": ("expr",)}


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


# ------------------------------------------------------------------ pages

class Pages:
    """Read-only view of one paged payload in a shelf folder."""

    def __init__(self, root, table_hash, cache_pages=24):
        self.root = root
        self.packed = os.path.exists(os.path.join(root, "PACKED"))
        t = json.loads(self.obj(table_hash).decode("utf-8"))
        if t.get("kind") != "pages":
            raise SystemExit("%s is not a page table" % table_hash)
        self.page_size, self.length, self.pages = t["page_size"], t["length"], t["pages"]
        self.cache, self.cache_pages, self.random_reads = {}, cache_pages, set()

    def obj(self, h):
        with open(os.path.join(self.root, "objects", h[:2], h[2:]), "rb") as f:
            b = f.read()
        if self.packed:
            b = zlib.decompress(b)
        if hashlib.sha256(b).hexdigest() != h:
            raise SystemExit("object %s does not match its fingerprint" % h)
        return b

    def page(self, i):
        b = self.cache.get(i)
        if b is None:
            b = self.obj(self.pages[i])
            self.random_reads.add(i)
            if len(self.cache) >= self.cache_pages:
                self.cache.pop(next(iter(self.cache)))
            self.cache[i] = b
        return b

    def read(self, off, n):
        out, ps = [], self.page_size
        while n > 0:
            i, s = divmod(off, ps)
            b = self.page(i)[s:s + n]
            if not b:
                raise SystemExit("read past the end of the payload")
            out.append(b)
            off += len(b)
            n -= len(b)
        return b"".join(out)


# ---------------------------------------------------------------- regexes

R_APP = re.compile(rb'\{"app":\{"arg":(\d+),"fn":(\d+)\},"ie":(\d+)\}$')
R_FORALL = re.compile(rb'\{"forallE":\{"binderInfo":"\w+","body":(\d+),"name":\d+,"type":(\d+)\},"ie":(\d+)\}$')
R_LAM = re.compile(rb'\{"ie":(\d+),"lam":\{"binderInfo":"\w+","body":(\d+),"name":\d+,"type":(\d+)\}\}$')
R_CONST = re.compile(rb'\{"const":\{"name":(\d+),"us":\[[\d,]*\]\},"ie":(\d+)\}$')
R_PROJ = re.compile(rb'\{"ie":(\d+),"proj":\{"idx":(\d+),"struct":(\d+),"typeName":(\d+)\}\}$')
R_LET = re.compile(rb'\{"ie":(\d+),"letE":\{"body":(\d+),"name":\d+,"nondep":(?:true|false),"type":(\d+),"value":(\d+)\}\}$')
R_BVAR = re.compile(rb'\{"bvar":\d+,"ie":(\d+)\}$')
R_SORT = re.compile(rb'\{"ie":(\d+),"sort":\d+\}$')
R_IL = re.compile(rb'\{"il":(\d+),')
DECL_KINDS = (b"thm", b"def", b"ind", b"opa", b"axi", b"quo")


class Scan:
    def __init__(self, batch):
        self.batch = batch
        self.do_dups = any(b["op"] == "duplicate_ids" for b in batch)
        # targets: one per distinct (struct, field, idx)
        self.targets = []
        tindex = {}
        for b in batch:
            if b["op"] in ("field_openings", "field_unopened"):
                p = b["params"]
                key = (p["struct"], p["field"], int(p["idx"]),
                       tuple(sorted(p.get("own_structs", [p["struct"]]))))
                if key not in tindex:
                    tindex[key] = len(self.targets)
                    self.targets.append(key)
        self.tindex = tindex
        self.sf_structs = {b["params"]["struct"] for b in batch if b["op"] == "struct_fields"}
        self.sf_sid = {}                            # name id -> struct full name
        self.sf_proj = {}                           # expr id -> (struct id, idx) for proj/lam chains
        self.sf_numfields = {}
        self.sf_fields = {}
        self.struct_names = {s for s, _, _, _ in self.targets}
        self.struct_bits = {}                       # struct full name -> [(bit, idx)]
        self.accessor_bit = {}                      # accessor full name -> bits
        self.own_full_bits = {}                     # own-structure full name -> bits
        for t, (s, f, i, owns) in enumerate(self.targets):
            self.struct_bits.setdefault(s, []).append((1 << t, i))
            if not f.startswith("#"):
                self.accessor_bit[s + "." + f] = self.accessor_bit.get(s + "." + f, 0) | (1 << t)
            for o in owns:
                self.own_full_bits[o] = self.own_full_bits.get(o, 0) | (1 << t)
        self.watch_last = {}                        # last component -> full names to check
        for full in (list(self.struct_names) + list(self.accessor_bit) + list(self.own_full_bits)
                     + list(self.sf_structs)):
            self.watch_last.setdefault(full.rsplit(".", 1)[-1], set()).add(full)
        self.struct_id = {}                         # full -> name id
        self.own_bits = {}                          # name id -> bits for which it is "own"
        self.proj_bits = {}                         # (typeName id, idx) -> bits
        self.const_bits = {}                        # name id -> bits
        self.accessor_name_of_bit = {}              # bit -> name id
        # names
        self.parent, self.strid = array("I"), array("I")
        self.noff, self.nlen = array("Q"), array("I")
        self.strings, self.string_id, self.numvals = [""], {"": 0}, {}
        # marks: expr id -> (mask, off, len, sha, nexts{bit: child or -1}, selfkind)
        self.marked = {}
        self.found = {}                             # bit -> list of found records
        self.accessor_decl = {}                     # bit -> (off, len, sha, root id, kind)
        self.accessor_bad = {}
        # survey / dup state
        self.lines = 0
        self.by_kind = {}
        # -1, not 0: lean4export numbers expressions from 0 (names and levels from 1)
        self.last_id = {"ie": -1, "in": -1, "il": -1}
        self.monotonic = {"ie": True, "in": True, "il": True}
        self.bitmaps = {"ie": bytearray(), "in": bytearray(), "il": bytearray()}
        self.dups = []
        self.dup_count = 0
        self.fallback = 0

    # ---------------------------------------------------------- id checks
    def seen_id(self, kind, i):
        if i <= self.last_id[kind]:
            self.monotonic[kind] = False
        else:
            self.last_id[kind] = i
        if not self.do_dups:
            return
        bm = self.bitmaps[kind]
        byte = i >> 3
        if byte >= len(bm):
            bm.extend(bytes(max(byte + 1 - len(bm), len(bm))))
        bit = 1 << (i & 7)
        if bm[byte] & bit:
            self.dup_count += 1
            if len(self.dups) < 50:
                self.dups.append([kind, i])
        else:
            bm[byte] |= bit

    # -------------------------------------------------------------- names
    def full_name(self, n):
        parts = []
        while n:
            s = self.strid[n]
            parts.append(self.strings[s] if s else str(self.numvals.get(n, "?")))
            n = self.parent[n]
        return ".".join(reversed(parts))

    def on_name(self, line, off):
        j = json.loads(line)
        n = j["in"]
        self.seen_id("in", n)
        if "str" in j:
            pre, s = j["str"]["pre"], j["str"]["str"]
            sid = self.string_id.get(s)
            if sid is None:
                sid = len(self.strings)
                self.strings.append(s)
                self.string_id[s] = sid
        else:
            pre, s, sid = j["num"]["pre"], None, 0
            self.numvals[n] = j["num"]["i"]
        while len(self.parent) <= n:
            grow = max(1024, len(self.parent))
            zeros = array("I", [0]) * grow
            self.parent.extend(zeros)
            self.strid.extend(zeros)
            self.noff.extend(array("Q", [0]) * grow)
            self.nlen.extend(zeros)
        self.parent[n], self.strid[n] = pre, sid
        self.noff[n], self.nlen[n] = off, len(line) + 1
        if s is not None and s in self.watch_last:
            full = self.full_name(n)
            if full in self.struct_names:
                self.struct_id[full] = n
                for bit, idx in self.struct_bits[full]:
                    self.proj_bits[(n, idx)] = self.proj_bits.get((n, idx), 0) | bit
            if full in self.own_full_bits:
                self.own_bits[n] = self.own_bits.get(n, 0) | self.own_full_bits[full]
            if full in self.sf_structs:
                self.sf_sid[n] = full
            if full in self.accessor_bit:
                bits = self.accessor_bit[full]
                self.const_bits[n] = self.const_bits.get(n, 0) | bits
                rest = bits
                while rest:
                    bit = rest & -rest
                    rest ^= bit
                    self.accessor_name_of_bit[bit] = n

    def own_mask(self, n):
        m, k = 0, 0
        while n and k < 10000:
            m |= self.own_bits.get(n, 0)
            n = self.parent[n]
            k += 1
        return m

    # -------------------------------------------------------- expressions
    def on_expr(self, ie, children, selfbits, selfkind, line, off):
        if self.do_dups:
            self.seen_id("ie", ie)
        else:
            if ie <= self.last_id["ie"]:
                self.monotonic["ie"] = False
            else:
                self.last_id["ie"] = ie
        m = selfbits
        marked = self.marked
        for c in children:
            e = marked.get(c)
            if e is not None:
                m |= e[0]
        if not m:
            return
        if m & (m - 1) == 0:                       # one target: store the next child directly
            if selfbits:
                nexts = -1
            else:
                nexts = next(c for c in children if marked.get(c) is not None and marked[c][0] & m)
        else:
            nexts = {}
            rest = m
            while rest:
                bit = rest & -rest
                rest ^= bit
                if selfbits & bit:
                    nexts[bit] = -1
                else:
                    for c in children:
                        e = marked.get(c)
                        if e is not None and e[0] & bit:
                            nexts[bit] = c
                            break
        marked[ie] = (m, off, len(line) + 1, hashlib.sha256(line + b"\n").digest(),
                      nexts, selfkind if selfbits else None)

    def generic(self, line, off):
        self.fallback += 1
        j = json.loads(line)
        if "ie" not in j:
            return
        kind = next(k for k in j if k != "ie")
        body = j[kind]
        kids = [body[k] for k in CHILD_KEYS.get(kind, ()) if isinstance(body, dict)
                and isinstance(body.get(k), int)]
        sb, sk = 0, None
        if kind == "proj":
            sb = self.proj_bits.get((body["typeName"], body["idx"]), 0)
            sk = "proj"
        elif kind == "const":
            sb = self.const_bits.get(body["name"], 0)
            sk = "const"
        self.on_expr(j["ie"], kids, sb, sk, line, off)

    # ------------------------------------------------------- declarations
    def on_decl(self, line, off):
        j = json.loads(line)
        kind = next(iter(j))
        body = j[kind]
        self.by_kind[kind] = self.by_kind.get(kind, 0) + 1
        if kind == "inductive":
            types = body.get("types", [])
            name = types[0]["name"] if types else 0
            troots = [(["inductive", "types", i, "type"], t["type"]) for i, t in enumerate(types)]
            troots += [(["inductive", "ctors", i, "type"], c["type"])
                       for i, c in enumerate(body.get("ctors", []))]
            troots += [(["inductive", "recs", i, "type"], r["type"])
                       for i, r in enumerate(body.get("recs", []))]
            vroots = [(["inductive", "recs", i, "rules", k, "rhs"], ru["rhs"])
                      for i, r in enumerate(body.get("recs", []))
                      for k, ru in enumerate(r.get("rules", []))]
        else:
            name = body.get("name", 0)
            troots = [([kind, "type"], body["type"])] if "type" in body else []
            vroots = [([kind, "value"], body["value"])] if "value" in body else []
        if self.sf_sid:
            if kind == "inductive" and name in self.sf_sid and body.get("ctors"):
                self.sf_numfields[self.sf_sid[name]] = body["ctors"][0].get("numFields")
            elif vroots and self.parent[name] in self.sf_sid if name < len(self.parent) else False:
                hit = self.sf_proj.get(vroots[0][1])
                if hit is not None and hit[0] == self.parent[name]:
                    self.sf_fields.setdefault(self.sf_sid[hit[0]], {})[
                        self.strings[self.strid[name]]] = hit[1]
        marked = self.marked
        tm = 0
        for _, r in troots:
            e = marked.get(r)
            if e is not None:
                tm |= e[0]
        vm = 0
        for _, r in vroots:
            e = marked.get(r)
            if e is not None:
                vm |= e[0]
        if not (tm | vm):
            return
        sha = hashlib.sha256(line + b"\n").digest()
        for bit, an in self.accessor_name_of_bit.items():
            if an == name and vroots:
                root = vroots[0][1]
                e = marked.get(root)
                if e is not None and e[0] & bit:
                    self.accessor_decl[bit] = (off, len(line) + 1, sha, root, kind)
        rest = (tm | vm) & ~self.own_mask(name)
        while rest:
            bit = rest & -rest
            rest ^= bit
            where = "value" if vm & bit else "type"
            roots = vroots if where == "value" else troots
            path, root = next((p, r) for p, r in roots
                              if marked.get(r) is not None and marked[r][0] & bit)
            self.found.setdefault(bit, []).append({
                "name": name, "kind": kind, "where": where, "also": bool(tm & bit),
                "root_path": path, "root": root, "off": off, "len": len(line) + 1, "sha": sha})

    # -------------------------------------------------------------- pass
    def run(self, pages):
        t0 = time.time()
        off, carry, total_pages = 0, b"", len(pages.pages)
        R_app, R_forall, R_lam, R_const = R_APP.match, R_FORALL.match, R_LAM.match, R_CONST.match
        R_proj, R_let, R_bvar, R_sort = R_PROJ.match, R_LET.match, R_BVAR.match, R_SORT.match
        on_expr, const_bits, proj_bits = self.on_expr, self.const_bits, self.proj_bits
        sf_proj, sf_sid = self.sf_proj, self.sf_sid
        n = 0
        for pi in range(total_pages):
            chunk = pages.obj(pages.pages[pi])
            data = carry + chunk if carry else chunk
            k = data.rfind(b"\n")
            if k < 0:
                carry = data
                continue
            carry = data[k + 1:]
            for line in data[:k].split(b"\n"):
                ln = len(line)
                if ln:
                    n += 1
                    h = line[2:5]
                    if h == b"app":
                        mm = R_app(line)
                        if mm:
                            on_expr(int(mm.group(3)), (int(mm.group(2)), int(mm.group(1))),
                                    0, None, line, off)
                        else:
                            self.generic(line, off)
                    elif h == b"ie\"":
                        mm = R_lam(line)
                        if mm:
                            if sf_proj:
                                hit = sf_proj.get(int(mm.group(2)))
                                if hit is not None:
                                    sf_proj[int(mm.group(1))] = hit
                            on_expr(int(mm.group(1)), (int(mm.group(3)), int(mm.group(2))),
                                    0, None, line, off)
                        else:
                            mm = R_proj(line)
                            if mm:
                                if sf_sid and int(mm.group(4)) in sf_sid:
                                    sf_proj[int(mm.group(1))] = (int(mm.group(4)), int(mm.group(2)))
                                sb = proj_bits.get((int(mm.group(4)), int(mm.group(2))), 0)
                                on_expr(int(mm.group(1)), (int(mm.group(3)),), sb,
                                        "proj" if sb else None, line, off)
                            else:
                                mm = R_sort(line)
                                if mm:
                                    on_expr(int(mm.group(1)), (), 0, None, line, off)
                                else:
                                    mm = R_let(line)
                                    if mm:
                                        on_expr(int(mm.group(1)), (int(mm.group(3)),
                                                int(mm.group(4)), int(mm.group(2))),
                                                0, None, line, off)
                                    else:
                                        self.generic(line, off)
                    elif h == b"for":
                        mm = R_forall(line)
                        if mm:
                            on_expr(int(mm.group(3)), (int(mm.group(2)), int(mm.group(1))),
                                    0, None, line, off)
                        else:
                            self.generic(line, off)
                    elif h == b"con":
                        mm = R_const(line)
                        if mm:
                            sb = const_bits.get(int(mm.group(1)), 0)
                            on_expr(int(mm.group(2)), (), sb, "const" if sb else None, line, off)
                        else:
                            self.generic(line, off)
                    elif h == b"bva":
                        mm = R_bvar(line)
                        if mm:
                            on_expr(int(mm.group(1)), (), 0, None, line, off)
                        else:
                            self.generic(line, off)
                    elif h == b"in\"":
                        self.on_name(line, off)
                    elif h == b"il\"":
                        mm = R_IL.match(line)
                        if mm:
                            self.seen_id("il", int(mm.group(1)))
                    elif h in DECL_KINDS:
                        self.on_decl(line, off)
                    elif h == b"met":
                        pass
                    else:
                        self.generic(line, off)
                off += ln + 1
        if carry:
            raise SystemExit("payload does not end with a newline")
        self.lines, self.bytes, self.seconds = n, off, time.time() - t0
        if off != pages.length:
            raise SystemExit("byte count %d does not match the page table (%d)" % (off, pages.length))

    # ----------------------------------------------------------- answers
    def receipts_for(self, pages, bit, field, struct, idx):
        recs = []
        acc = self.accessor_decl.get(bit)
        acc_name = self.accessor_name_of_bit.get(bit)
        sid = self.struct_id.get(struct)
        name_cache = {}

        def name_lines(n):
            out = []
            while n:
                if n not in name_cache:
                    off, ln = self.noff[n], self.nlen[n]
                    b = pages.read(off, ln)
                    name_cache[n] = {"offset": off, "length": ln, "role": "name",
                                     "line_sha256": hashlib.sha256(b).hexdigest()}
                out.append(name_cache[n])
                n = self.parent[n]
            return out

        def trail(root, role):
            out, e_id = [], root
            for _ in range(100000):
                e = self.marked[e_id]
                out.append({"offset": e[1], "length": e[2], "role": role,
                            "line_sha256": e[3].hex()})
                nxt = e[4] if isinstance(e[4], int) else e[4][bit]
                if nxt == -1:
                    return out, e[5]
                e_id = nxt
            raise SystemExit("trail too long")

        for f in sorted(self.found.get(bit, []), key=lambda r: self.full_name(r["name"])):
            lines = [{"offset": f["off"], "length": f["len"], "role": "decl",
                      "line_sha256": f["sha"].hex()}]
            tl, kind_end = trail(f["root"], "expr")
            lines += tl
            seen = set()
            if acc is not None:
                lines.append({"offset": acc[0], "length": acc[1], "role": "accessor-decl",
                              "line_sha256": acc[2].hex()})
                atl, _ = trail(acc[3], "accessor-expr")
                lines += atl
            for n in (f["name"], sid, acc_name if acc is not None else None):
                if n:
                    for nl in name_lines(n):
                        if nl["offset"] not in seen:
                            seen.add(nl["offset"])
                            lines.append(nl)
            recs.append({"decl": self.full_name(f["name"]), "kind": f["kind"], "where": f["where"],
                         "also_in_statement": f["also"], "root": f["root_path"],
                         "via": "proj" if kind_end == "proj" else "accessor",
                         "offset": f["off"], "length": f["len"], "input_index": 0,
                         "struct": struct, "field": field, "idx": idx, "lines": lines})
        return recs

    def answers(self, pages):
        out, built = [], {}
        for b in self.batch:
            op, p = b["op"], b.get("params", {})
            if op == "survey":
                out.append({"value": {"bytes": self.bytes, "lines": self.lines,
                                      "declarations": sum(self.by_kind.values()),
                                      "by_kind": dict(sorted(self.by_kind.items()))}})
            elif op == "duplicate_ids":
                out.append({"value": {"duplicate_count": self.dup_count,
                                      "duplicates": sorted(self.dups),
                                      "monotonic": dict(sorted(self.monotonic.items()))}})
            elif op == "struct_fields":
                st = p["struct"]
                out.append({"value": {"fields": dict(sorted(self.sf_fields.get(st, {}).items())),
                                      "numFields": self.sf_numfields.get(st)}})
            elif op in ("field_openings", "field_unopened"):
                key = (p["struct"], p["field"], int(p["idx"]),
                       tuple(sorted(p.get("own_structs", [p["struct"]]))))
                bit = 1 << self.tindex[key]
                fs = self.found.get(bit, [])
                proof = sorted({self.full_name(f["name"]) for f in fs if f["where"] == "value"})
                stmt = sorted({self.full_name(f["name"]) for f in fs if f["where"] == "type"})
                if op == "field_unopened":
                    out.append({"value": "OPENED" if proof else "UNOPENED"})
                    continue
                if key not in built:
                    if not key[1].startswith("#") and bit not in self.accessor_name_of_bit and fs:
                        raise SystemExit("field %s.%s is opened but its accessor is not in the "
                                         "export; ask for it as #%d" % (key[0], key[1], key[2]))
                    built[key] = self.receipts_for(pages, bit, key[1], key[0], key[2])
                out.append({"value": {"opened_in_proof": proof, "statement_only": stmt},
                            "receipts": built[key]})
            else:
                raise SystemExit("unknown operation: %s" % op)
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
    pages = Pages(a.store, a.pages)
    scan = Scan(batch)
    scan.run(pages)
    result = scan.answers(pages)
    with open(a.out, "wb") as f:
        f.write(canon(result))
    if a.stats:
        st = {"lines": scan.lines, "bytes": scan.bytes, "seconds": round(scan.seconds, 1),
              "marked_expressions": len(scan.marked), "fallback_lines": scan.fallback,
              "pages": len(pages.pages), "random_page_reads": len(pages.random_reads),
              "version": VERSION}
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
