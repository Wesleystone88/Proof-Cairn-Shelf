"""Proof-Cairn-Shelf stage 2: the path-receipt checker.

Given an answer from lean_ops.field_openings, check every receipt (breadcrumb
trail) by reading ONLY the export lines the receipt names, from their pages.
The checker re-derives every link itself; it never trusts the receipt's own
description of what a line says.

Assumption (stated in every check record): each id is defined on exactly one
line of the export. That is a whole-file absence claim; see STAGE2.md.
"""
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shelf as S  # noqa: E402

CHILD_KEYS = {
    "app": ("fn", "arg"), "lam": ("type", "body"), "forallE": ("type", "body"),
    "letE": ("type", "value", "body"), "proj": ("struct",), "mdata": ("expr",),
}
DECL_KINDS = ("thm", "def", "opaque", "axiom")
SCOPE = ("each listed declaration really opens the field, by a verified trail; "
         "not completeness; assumes each id is defined once in the export")


class Bad(Exception):
    pass


def _kind(obj):
    for k in obj:
        if k not in ("ie", "in"):
            return k
    return None


def _children(obj):
    k = _kind(obj)
    body = obj.get(k)
    return [body[c] for c in CHILD_KEYS.get(k, ()) if isinstance(body, dict)
            and isinstance(body.get(c), int)]


def _read_line(store, src, ent, reads):
    off, ln = ent["offset"], ent["length"]
    start = off - 1 if off > 0 else 0
    chunk = S.read_range(store, src, start, ln + (off - start), reads)
    before, line = chunk[:off - start], chunk[off - start:]
    if off > 0 and before != b"\n":
        raise Bad("line at %d does not start a line" % off)
    if not line.endswith(b"\n") or line.count(b"\n") != 1:
        raise Bad("bytes at %d are not exactly one line" % off)
    if hashlib.sha256(line).hexdigest() != ent["line_sha256"]:
        raise Bad("line at %d does not match its fingerprint" % off)
    return json.loads(line[:-1].decode("utf-8"))


def verify_receipt(store, src, r, struct, field, reads):
    if r.get("struct") != struct or r.get("field") != field:
        raise Bad("receipt is for a different structure or field")
    by_role = {}
    for ent in r["lines"]:
        by_role.setdefault(ent["role"], []).append((ent, _read_line(store, src, ent, reads)))
    names = {}
    for _, obj in by_role.get("name", []):
        if "in" not in obj:
            raise Bad("a name line is not a name")
        names[obj["in"]] = obj

    def full(nid, depth=0):
        if nid == 0:
            return ""
        if nid not in names or depth > 64:
            raise Bad("name %d is not spelled out by the receipt" % nid)
        o = names[nid]
        part = o["str"]["str"] if "str" in o else str(o["num"]["i"])
        pre = full((o.get("str") or o.get("num"))["pre"], depth + 1)
        return pre + "." + part if pre else part

    def one(role):
        xs = by_role.get(role, [])
        if len(xs) != 1:
            raise Bad("need exactly one %s line" % role)
        return xs[0]

    # the declaration
    dent, dobj = one("decl")
    kinds = [k for k in DECL_KINDS if k in dobj]
    if len(kinds) != 1:
        raise Bad("decl line is not a declaration")
    decl = dobj[kinds[0]]
    if dent["offset"] != r["offset"]:
        raise Bad("receipt offset is not the declaration line")
    dname = full(decl["name"])
    if dname != r["decl"]:
        raise Bad("declaration is %s, not %s" % (dname, r["decl"]))
    if dname == struct or dname.startswith(struct + "."):
        raise Bad("declaration belongs to the structure itself")

    # the accessor binds the field name to its index
    _, aobj = one("accessor-decl")
    akind = [k for k in DECL_KINDS if k in aobj]
    if len(akind) != 1:
        raise Bad("accessor line is not a declaration")
    acc = aobj[akind[0]]
    if full(acc["name"]) != struct + "." + field:
        raise Bad("accessor is not %s.%s" % (struct, field))
    chain = [o for _, o in by_role.get("accessor-expr", [])]
    if not chain or chain[0].get("ie") != acc.get("value"):
        raise Bad("accessor trail does not start at its value")
    for a, b in zip(chain, chain[1:]):
        if _kind(a) != "lam" or a["lam"]["body"] != b.get("ie"):
            raise Bad("accessor trail is not a chain of lambdas")
    if _kind(chain[-1]) != "proj":
        raise Bad("accessor trail does not end at a projection")
    sid, idx = chain[-1]["proj"]["typeName"], chain[-1]["proj"]["idx"]
    if full(sid) != struct:
        raise Bad("accessor projects %s, not %s" % (full(sid), struct))

    # the trail from the declaration down to the opening
    exprs = [o for _, o in by_role.get("expr", [])]
    if r["where"] not in ("value", "type"):
        raise Bad("where must be value or type")
    if not exprs or exprs[0].get("ie") != decl.get(r["where"]):
        raise Bad("trail does not start at the declaration's %s" % r["where"])
    for a, b in zip(exprs, exprs[1:]):
        if b.get("ie") not in _children(a):
            raise Bad("trail breaks between %s and %s" % (a.get("ie"), b.get("ie")))
    last = exprs[-1]
    if _kind(last) == "proj":
        if last["proj"]["typeName"] != sid or last["proj"]["idx"] != idx:
            raise Bad("trail ends at a projection of a different structure or field")
        via = "proj"
    elif _kind(last) == "const":
        if last["const"]["name"] != acc["name"]:
            raise Bad("trail ends at a different constant")
        via = "accessor"
    else:
        raise Bad("trail does not end at an opening")
    if via != r["via"]:
        raise Bad("receipt says via %s, trail is via %s" % (r["via"], via))
    return True


def check_path_receipts(store, answer_hash, contributor):
    t0 = time.perf_counter()
    a = store.get_record(answer_hash)
    q = store.get_record(a["question"])
    struct, field = q["params"]["struct"], q["params"]["field"]
    reads, details, evidence, ok = set(), [], [], True
    for r in a["receipts"]:
        src = q["inputs"][r["input_index"]]["piece"]
        if src not in evidence:
            evidence.append(src)
        try:
            verify_receipt(store, src, r, struct, field, reads)
            details.append({"decl": r["decl"], "ok": True, "lines": len(r["lines"])})
        except (Bad, S.ShelfError, KeyError, ValueError) as e:
            ok = False
            details.append({"decl": r.get("decl"), "ok": False, "why": str(e)})
    # every name the answer lists must be backed by a receipt with the right "where"
    v = a["result"]
    for where, key in (("value", "opened_in_proof"), ("type", "statement_only")):
        for name in v.get(key, []):
            if not any(r["decl"] == name and r["where"] == where for r in a["receipts"]):
                ok = False
                details.append({"decl": name, "ok": False, "why": "listed without a receipt"})
    t = S._as_pages(store, evidence[0]) if evidence else None
    rd = {"pages_read": len(reads), "pages_total": len(t["pages"]) if t else 0,
          "bytes_total": t["length"] if t else 0,
          "lines_in_receipts": sum(len(r["lines"]) for r in a["receipts"]),
          "elapsed_us": int((time.perf_counter() - t0) * 1e6)}
    rec = S._check_record([answer_hash], "lean_checks.check_path_receipts/stage2", contributor,
                          "point", SCOPE, "accept" if ok else "reject", evidence,
                          q["context"], rd, details)
    return store.put_record(rec)
