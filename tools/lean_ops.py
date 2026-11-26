"""Proof-Cairn-Shelf stage 2: operations on Lean kernel exports (lean4export 3.x ndjson).

Same contract as shelf_ops.py, so the stage-1 runner can execute it unchanged:

    python -I lean_ops.py OP PARAMS_JSON OUT_PATH EXPORT_PATH

Operations
  field_openings  {"struct": "T.S", "field": "a"}   receipt answer
      value:    {"opened_in_proof": [names], "statement_only": [names]}
      receipts: one breadcrumb trail per declaration (see STAGE2.md)
  field_unopened  {"struct": "T.S", "field": "c"}   absence answer
      value:    "UNOPENED" if no declaration opens the field in its proof, else "OPENED"
  duplicate_ids   {}                                 absence answer (whole file)
      value:    [["ie", id], ...] ids defined on more than one line, or []

Fixture-scale: the whole export is read into memory. Written independently of
export-audit; shares no code with it. Standard library only.
"""
import hashlib
import json
import sys

CHILD_KEYS = {
    "app": ("fn", "arg"),
    "lam": ("type", "body"),
    "forallE": ("type", "body"),
    "letE": ("type", "value", "body"),
    "proj": ("struct",),
    "mdata": ("expr",),
}
DECL_KINDS = ("thm", "def", "opaque", "axiom")


def canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def expr_kind(obj):
    for k in obj:
        if k != "ie":
            return k
    return None


def children(obj):
    k = expr_kind(obj)
    body = obj.get(k)
    if not isinstance(body, dict):
        return []
    return [body[c] for c in CHILD_KEYS.get(k, ()) if isinstance(body.get(c), int)]


class Export:
    def __init__(self, data: bytes):
        self.names, self.exprs, self.decls = {}, {}, []
        off = 0
        while off < len(data):
            end = data.find(b"\n", off)
            stop = len(data) if end < 0 else end + 1
            line = data[off:stop]
            text = line.rstrip(b"\n")
            if text:
                obj = json.loads(text.decode("utf-8"))
                loc = (off, len(line))
                if "in" in obj:
                    self.names[obj["in"]] = (obj, loc)
                elif "ie" in obj:
                    self.exprs[obj["ie"]] = (obj, loc)
                else:
                    for k in DECL_KINDS:
                        if k in obj:
                            self.decls.append((k, obj[k], loc))
            off = stop
        self.data = data
        self._full = {}

    def full_name(self, nid):
        if nid == 0:
            return ""
        if nid in self._full:
            return self._full[nid]
        obj, _ = self.names[nid]
        if "str" in obj:
            pre, part = obj["str"]["pre"], obj["str"]["str"]
        else:
            pre, part = obj["num"]["pre"], str(obj["num"]["i"])
        p = self.full_name(pre)
        self._full[nid] = (p + "." + part) if p else part
        return self._full[nid]

    def name_lines(self, nid):
        out = []
        while nid != 0:
            obj, loc = self.names[nid]
            out.append(loc)
            nid = (obj.get("str") or obj.get("num"))["pre"]
        return out

    def name_id(self, full):
        for nid in self.names:
            if self.full_name(nid) == full:
                return nid
        return None


def receipt_line(exp, loc, role):
    off, ln = loc
    b = exp.data[off:off + ln]
    return {"offset": off, "length": ln, "line_sha256": hashlib.sha256(b).hexdigest(),
            "role": role}


def find_field(exp, struct, field):
    """Return (struct_name_id, field_index, accessor_name_id, accessor_decl_loc,
    accessor_expr_chain) using the accessor declaration struct.field."""
    sid = exp.name_id(struct)
    aid = exp.name_id(struct + "." + field)
    if sid is None or aid is None:
        raise SystemExit("unknown structure or field: %s.%s" % (struct, field))
    for kind, d, loc in exp.decls:
        if d.get("name") == aid and "value" in d:
            chain, e = [], d["value"]
            while True:
                obj, eloc = exp.exprs[e]
                chain.append((e, eloc))
                k = expr_kind(obj)
                if k == "lam":
                    e = obj["lam"]["body"]
                elif k == "proj":
                    if obj["proj"]["typeName"] != sid:
                        raise SystemExit("accessor does not project the structure")
                    return sid, obj["proj"]["idx"], aid, loc, chain
                else:
                    raise SystemExit("accessor body is not lam*.proj")
    raise SystemExit("no accessor declaration for %s.%s" % (struct, field))


def path_to_target(exp, root, is_target):
    """Shortest path of expression ids from root to a target node (BFS)."""
    if root is None or root not in exp.exprs:
        return None
    prev, queue, seen = {root: None}, [root], {root}
    while queue:
        nxt = []
        for e in queue:
            obj, _ = exp.exprs[e]
            if is_target(obj):
                path = []
                while e is not None:
                    path.append(e)
                    e = prev[e]
                return list(reversed(path))
            for c in children(obj):
                if c not in seen and c in exp.exprs:
                    seen.add(c)
                    prev[c] = e
                    nxt.append(c)
        queue = nxt
    return None


def openings(exp, struct, field):
    sid, idx, aid, acc_loc, acc_chain = find_field(exp, struct, field)

    def is_target(obj):
        if "proj" in obj:
            return obj["proj"]["typeName"] == sid and obj["proj"]["idx"] == idx
        if "const" in obj:
            return obj["const"]["name"] == aid
        return False

    found = []
    for kind, d, loc in exp.decls:
        name = exp.full_name(d["name"])
        if name == struct or name.startswith(struct + "."):
            continue
        path_v = path_to_target(exp, d.get("value"), is_target)
        path_t = path_to_target(exp, d.get("type"), is_target)
        if path_v is None and path_t is None:
            continue
        where, path = ("value", path_v) if path_v is not None else ("type", path_t)
        last = exp.exprs[path[-1]][0]
        via = "proj" if "proj" in last else "accessor"
        lines = [receipt_line(exp, loc, "decl")]
        lines += [receipt_line(exp, exp.exprs[e][1], "expr") for e in path]
        lines.append(receipt_line(exp, acc_loc, "accessor-decl"))
        lines += [receipt_line(exp, l, "accessor-expr") for _, l in acc_chain]
        seen = set()
        for nid in (d["name"], sid, aid):
            for nl in exp.name_lines(nid):
                if nl not in seen:
                    seen.add(nl)
                    lines.append(receipt_line(exp, nl, "name"))
        found.append({"decl": name, "where": where, "via": via,
                      "offset": loc[0], "length": loc[1], "input_index": 0,
                      "struct": struct, "field": field, "lines": lines})
    found.sort(key=lambda r: r["decl"])
    return found


def op_field_openings(params, inputs):
    exp = Export(open(inputs[0], "rb").read())
    rs = openings(exp, params["struct"], params["field"])
    value = {"opened_in_proof": [r["decl"] for r in rs if r["where"] == "value"],
             "statement_only": [r["decl"] for r in rs if r["where"] == "type"]}
    return {"value": value, "receipts": rs}


def op_field_unopened(params, inputs):
    exp = Export(open(inputs[0], "rb").read())
    rs = openings(exp, params["struct"], params["field"])
    return {"value": "OPENED" if any(r["where"] == "value" for r in rs) else "UNOPENED"}


def op_duplicate_ids(params, inputs):
    """Absence claim about the whole file: ids ("ie" expressions, "in" names)
    defined on more than one line. The path checker assumes there are none."""
    data = open(inputs[0], "rb").read()
    seen, dup = set(), set()
    for raw in data.split(b"\n"):
        if not raw.strip():
            continue
        obj = json.loads(raw.decode("utf-8"))
        for key in ("ie", "in"):
            if key in obj:
                k = (key, obj[key])
                if k in seen:
                    dup.add(k)
                seen.add(k)
    return {"value": [[k, i] for k, i in sorted(dup)]}


OPS = {name[3:]: fn for name, fn in globals().items() if name.startswith("op_")}


def main(argv):
    op, params, out, inputs = argv[1], json.loads(argv[2]), argv[3], argv[4:]
    if op not in OPS:
        sys.stderr.write("unknown operation: %s\n" % op)
        return 2
    result = OPS[op](params, inputs)
    with open(out, "wb") as f:
        f.write(canon(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
