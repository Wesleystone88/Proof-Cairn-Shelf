"""Proof-Cairn-Shelf stage 3: checker for breadcrumb-trail receipts from
lean_stream.py, on payloads of any size.

For each receipt it reads ONLY the export lines the receipt names (from the
pages that hold them, each page checked against its fingerprint) and re-derives
every link itself:
  * the declaration line, and the root the receipt names inside it
    (e.g. ["thm","value"] or ["inductive","ctors",0,"type"]);
  * a chain of expression lines from that root down to the opening, each one a
    child of the one before;
  * the opening: `proj` on the structure at the field's index, or `const` of
    the field's accessor;
  * the accessor's own declaration and lambda chain, which tie the field's NAME
    to its index (not needed for fields named "#i");
  * name lines spelling out the declaration, structure and accessor names.

Assumption (stated in every check record): each id is defined on exactly one
line of the export. That is a whole-file absence claim; see STAGE2.md and the
duplicate_ids question.
"""
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shelf as S  # noqa: E402

CHILD_KEYS = {"app": ("fn", "arg"), "lam": ("type", "body"), "forallE": ("type", "body"),
              "letE": ("type", "value", "body"), "proj": ("struct",), "mdata": ("expr",)}
DECL_KINDS = ("thm", "def", "opaque", "axiom", "quot", "inductive")
SCOPE = ("each listed declaration opens the field, by a verified trail of export lines; "
         "not completeness; assumes each id is defined once in the export")


class Bad(Exception):
    pass


class Reader:
    """Random access to one paged payload, with a small page cache."""

    def __init__(self, store, table_hash, cache_pages=32):
        self.store = store
        t = store.get_record(table_hash)
        if t["kind"] != "pages":
            raise Bad("input is not a page table")
        self.ps, self.length, self.pages = t["page_size"], t["length"], t["pages"]
        self.cache, self.cache_pages, self.read_set = {}, cache_pages, set()

    def page(self, i):
        b = self.cache.get(i)
        if b is None:
            b = self.store.get(self.pages[i])        # verified against its fingerprint
            self.read_set.add(i)
            if len(self.cache) >= self.cache_pages:
                self.cache.pop(next(iter(self.cache)))
            self.cache[i] = b
        return b

    def read(self, off, n):
        if off < 0 or n < 0 or off + n > self.length:
            raise Bad("range outside the payload")
        out = []
        while n > 0:
            i, s = divmod(off, self.ps)
            b = self.page(i)[s:s + n]
            out.append(b)
            off += len(b)
            n -= len(b)
        return b"".join(out)

    def line(self, ent):
        off, ln = ent["offset"], ent["length"]
        if off > 0 and self.read(off - 1, 1) != b"\n":
            raise Bad("line at %d does not start a line" % off)
        b = self.read(off, ln)
        if not b.endswith(b"\n") or b.count(b"\n") != 1:
            raise Bad("bytes at %d are not exactly one line" % off)
        if ent.get("line_sha256") and hashlib.sha256(b).hexdigest() != ent["line_sha256"]:
            raise Bad("line at %d does not match its fingerprint" % off)
        return json.loads(b[:-1].decode("utf-8"))


def _kind(obj):
    for k in obj:
        if k not in ("ie", "in"):
            return k
    return None


def _children(obj):
    k = _kind(obj)
    body = obj.get(k)
    if not isinstance(body, dict):
        return []
    return [body[c] for c in CHILD_KEYS.get(k, ()) if isinstance(body.get(c), int)]


def _at(obj, path):
    for p in path:
        obj = obj[p]
    return obj


def verify_receipt(rd, r, struct, field, idx, own_structs=None):
    if (r.get("struct"), r.get("field"), r.get("idx")) != (struct, field, idx):
        raise Bad("receipt is for a different structure or field")
    by_role = {}
    for ent in r["lines"]:
        by_role.setdefault(ent["role"], []).append(rd.line(ent))
    names = {o["in"]: o for o in by_role.get("name", []) if "in" in o}

    def full(n, depth=0):
        if n == 0:
            return ""
        if n not in names or depth > 256:
            raise Bad("name %s is not spelled out by the receipt" % n)
        o = names[n]
        part = o["str"]["str"] if "str" in o else str(o["num"]["i"])
        pre = full((o.get("str") or o.get("num"))["pre"], depth + 1)
        return pre + "." + part if pre else part

    def one(role):
        xs = by_role.get(role, [])
        if len(xs) != 1:
            raise Bad("need exactly one %s line" % role)
        return xs[0]

    # declaration and root
    dobj = one("decl")
    kinds = [k for k in DECL_KINDS if k in dobj]
    if len(kinds) != 1:
        raise Bad("decl line is not a declaration")
    kind = kinds[0]
    if [x for x in r["root"][:1]] != [kind] or r["kind"] != kind:
        raise Bad("root does not belong to this declaration kind")
    try:
        root_id = _at(dobj, r["root"])
    except (KeyError, IndexError, TypeError):
        raise Bad("root path does not exist in the declaration")
    if not isinstance(root_id, int):
        raise Bad("root path does not name an expression")
    where = "value" if r["root"][-1] in ("value", "rhs") else "type"
    if where != r["where"]:
        raise Bad("receipt says %s but its root is a %s root" % (r["where"], where))
    body = dobj[kind]
    dname = body["types"][0]["name"] if kind == "inductive" else body["name"]
    if r["offset"] != r["lines"][0]["offset"] or r["lines"][0]["role"] != "decl":
        raise Bad("receipt offset is not its declaration line")
    if full(dname) != r["decl"]:
        raise Bad("declaration is %s, not %s" % (full(dname), r["decl"]))
    for o in (own_structs or [struct]):
        if r["decl"] == o or r["decl"].startswith(o + "."):
            raise Bad("declaration belongs to %s itself" % o)

    # accessor binds name to index (not for "#i" fields)
    acc_name_id = None
    sid = None
    if not field.startswith("#"):
        aobj = one("accessor-decl")
        ak = [k for k in DECL_KINDS if k in aobj]
        if len(ak) != 1 or ak[0] == "inductive":
            raise Bad("accessor line is not a definition")
        acc = aobj[ak[0]]
        if full(acc["name"]) != struct + "." + field:
            raise Bad("accessor is not %s.%s" % (struct, field))
        chain = by_role.get("accessor-expr", [])
        if not chain or chain[0].get("ie") != acc.get("value"):
            raise Bad("accessor trail does not start at its value")
        for a, b in zip(chain, chain[1:]):
            if _kind(a) != "lam" or a["lam"]["body"] != b.get("ie"):
                raise Bad("accessor trail is not a chain of lambdas")
        if _kind(chain[-1]) != "proj" or chain[-1]["proj"]["idx"] != idx:
            raise Bad("accessor does not project index %d" % idx)
        sid = chain[-1]["proj"]["typeName"]
        acc_name_id = acc["name"]
    elif field != "#%d" % idx:
        raise Bad("field label does not match its index")

    # trail
    exprs = by_role.get("expr", [])
    if not exprs or exprs[0].get("ie") != root_id:
        raise Bad("trail does not start at the receipt's root")
    for a, b in zip(exprs, exprs[1:]):
        if b.get("ie") not in _children(a):
            raise Bad("trail breaks between %s and %s" % (a.get("ie"), b.get("ie")))
    last = exprs[-1]
    if _kind(last) == "proj":
        if last["proj"]["idx"] != idx:
            raise Bad("trail ends at a projection of a different field")
        if sid is None:
            sid = last["proj"]["typeName"]
        elif last["proj"]["typeName"] != sid:
            raise Bad("trail ends at a projection of a different structure")
        via = "proj"
    elif _kind(last) == "const":
        if acc_name_id is None or last["const"]["name"] != acc_name_id:
            raise Bad("trail ends at a constant that is not the field's accessor")
        via = "accessor"
    else:
        raise Bad("trail does not end at an opening")
    if full(sid) != struct:
        raise Bad("structure is %s, not %s" % (full(sid), struct))
    if via != r["via"]:
        raise Bad("receipt says via %s, trail is via %s" % (r["via"], via))
    return True


def check_answer(store, answer_hash, contributor):
    """Point-check every receipt of a field_openings answer; store a check record."""
    t0 = time.perf_counter()
    a = store.get_record(answer_hash)
    q = store.get_record(a["question"])
    p = q["params"]
    struct, field, idx = p["struct"], p["field"], int(p["idx"])
    src = q["inputs"][0]["piece"]
    rd = Reader(store, src)
    ok, details = True, []
    for r in a["receipts"]:
        try:
            verify_receipt(rd, r, struct, field, idx, p.get("own_structs"))
            details.append({"decl": r["decl"], "ok": True, "lines": len(r["lines"])})
        except (Bad, S.ShelfError, KeyError, ValueError, TypeError) as e:
            ok = False
            details.append({"decl": r.get("decl"), "ok": False, "why": str(e)})
    v = a["result"]
    for where, key in (("value", "opened_in_proof"), ("type", "statement_only")):
        for name in v.get(key, []):
            if not any(r["decl"] == name and r["where"] == where for r in a["receipts"]):
                ok = False
                details.append({"decl": name, "ok": False, "why": "listed without a receipt"})
    reads = {"pages_read": len(rd.read_set), "pages_total": len(rd.pages),
             "bytes_total": rd.length, "receipts": len(a["receipts"]),
             "lines_in_receipts": sum(len(r["lines"]) for r in a["receipts"]),
             "elapsed_us": int((time.perf_counter() - t0) * 1e6)}
    rec = S._check_record([answer_hash], "path_check/stage3", contributor, "point", SCOPE,
                          "accept" if ok else "reject", [src], q["context"], reads, details)
    return store.put_record(rec)
