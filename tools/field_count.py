#!/usr/bin/env python3
"""Who in a proof's cone reads each field of `OpenLiteratureStatements`, and who takes the whole structure
apart with its eliminator.

    python -I tools/field_count.py INDEX OUT.json OUT.md [--top NAME]... [--top-parts JSON]...
                                   [--struct NAME] [--provenance RECORD.json]

Written 3 December 2026 by Claude Code, JOB 112 of prompts/CC-11-tonight.md, to the rule fixed in
results/field-count-prereg.md before this file existed. TOP defaults to riemannHypothesis.
Changed 4 December 2026 after Codex's review C24 (lines 25-27): the pre-registered columns count as before;
beside them, "applied only" and "bare mentions"; accessors are found from the structure's own data; every
run is labelled by tree and root.

CONE       every declaration reachable from TOP through the types and values of the declarations reached
           (tools/spine_fast.py's walk: constants, and the structure of a `proj`; an inductive block is one
           declaration: its constants' types and its rules). TOP is in it.
LINE 1     per field: declarations in the cone whose own type or value holds a `proj` node of the
           structure with that field's index, or the constant of the accessor STRUCT.<field>. The accessor
           declarations are left out; "+ accessor" adds the field's own accessor if it is in the cone.
LINE 2     declarations in the cone whose type or value holds STRUCT.rec or STRUCT.casesOn, leaving out
           the declarations STRUCT.casesOn and STRUCT.recOn. Users of STRUCT.recOn are listed, not added.
NAMED      ours: after dropping a leading `_private.<module>.<n>`, no part of the name begins with `_` or
           is match_<n>, proof_<n> or eq_<n>.
           James's: the name as printed contains none of `_private`, `_proof_<n>`, `match_<n>`, `_cstage`.
ACCESSORS  field i's name is the i-th field binder of the constructor's type, and its accessor is the
           constant of that exact name under the structure. Its body is checked: one that projects another
           index is refused; one this tool cannot read is reported as such.
APPLIED / BARE (descriptive) a constant is APPLIED where it heads an application with enough arguments to
           reach the structure value (an accessor: the structure's parameters and one more; .rec: parameters,
           motives, minor premises, indices and the major premise; .casesOn, .recOn: parameters, motive,
           indices, major premise). Any other occurrence is a BARE mention: alone, passed on, or applied to
           fewer. A `proj` node is an applied read. A declaration can have both.
ROOT       --top takes a printed name; if two constants print that way, nothing is counted from it and both
           are listed by their parts. --top-parts '["A","b.c","top"]' names one by its parts.
TREE       what the index was made from is said only by a --provenance record
           {"index_fingerprint", "export_sha256", "tree"} whose two digests equal the index's; otherwise the
           run says the tree is not stated and offers no comparison.
VALUE ONLY (descriptive) line 1 counting only reads that occur in a value (types ignored). The JSON also
           says for every declaration whether the read is in its type, its value or both.

Standard library only (and a C compiler, for the walk). Reads the index through tools/index_read.py.
"""
import argparse
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402
import spine as SP       # noqa: E402
import spine_fast as SF  # noqa: E402

STRUCT = "UpperTheory.LiteratureTheorems.OpenLiteratureStatements"
K_BVAR, K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA = 0, 2, 3, 4, 5, 6, 7, 8
OURS_PART = re.compile(r"_.*|(match|proof|eq)_[0-9]+", re.S)
JAMES = re.compile(r"_private|_proof_[0-9]+|match_[0-9]+|_cstage")


def name_parts(ix, n):
    out = []
    while n:
        kind, pre, num = ix.name(n)
        out.append(ix.name_part(n).decode("utf-8") if kind == 1 else num)
        n = pre
    return out[::-1]


def named_ours(parts):
    if parts and parts[0] == "_private":
        for k, part in enumerate(parts):
            if isinstance(part, int):
                parts = parts[k + 1:]
                break
    return not any(isinstance(p, str) and OURS_PART.fullmatch(p) for p in parts)


def named_james(full):
    return not JAMES.search(full)


def triple(rows):
    return {"all": len(rows), "named_ours": sum(r["named_ours"] for r in rows),
            "named_james": sum(r["named_james"] for r in rows)}


def spell(parts):
    return ".".join(str(p) for p in parts)


def printing_as(ix, g, wanted):
    """{printed name: [name ids of the constants that print that way]} for the names asked for"""
    tails = {w: w.encode("utf-8") for w in wanted}
    found = {w: [] for w in wanted}
    for n in g.decl_of:
        part = ix.name_part(n)
        for w, bytes_ in tails.items():
            if bytes_.endswith(part) and ix.name_full(n) == w:
                found[w].append(n)
    return found


class Structure:
    """The structure's block, its fields and the constants a read or a take-apart is spelled with."""

    def __init__(self, ix, g, full):
        self.ix, self.full = ix, full
        hits = printing_as(ix, g, [full])[full]
        if not hits:
            sys.exit("the index defines no declaration named %r" % full)
        if len(hits) > 1:
            sys.exit("%d constants print as %r: %s" % (len(hits), full, [name_parts(ix, n) for n in hits]))
        self.name = hits[0]
        self.block = g.decl_of[self.name]
        consts = ix.decl_consts(self.block)
        if [c[2] for c in consts] != [1, 2, 3] or consts[0][0] != self.name:
            sys.exit("%s is not a block of one type, one constructor and one recursor" % full)
        data = json.loads(ix.decl_line(self.block).decode("utf-8"))["inductive"]
        kind, ctor, rec = data["types"][0], data["ctors"][0], data["recs"][0]
        self.rec = consts[2][0]
        own = name_parts(ix, self.name)
        if name_parts(ix, self.rec) != own + ["rec"]:
            sys.exit("the recursor of %s is named %s" % (full, ix.name_full(self.rec)))
        self.params, self.n = ctor["numParams"], ctor["numFields"]
        indices = kind["numIndices"]
        if kind["numParams"] != self.params:
            sys.exit("%s: the type and its constructor give different parameter counts" % full)
        binders = self.binder_names(consts[1][3])
        if len(binders) < self.params + self.n:
            sys.exit("%s: the constructor's type has %d binders" % (full, len(binders)))
        field_parts = [name_parts(ix, b) for b in binders[self.params:self.params + self.n]]
        if any(not p for p in field_parts) or len({tuple(p) for p in field_parts}) != self.n:
            sys.exit("%s: the constructor's field binders are not %d distinct names: %s" % (full, self.n, field_parts))
        self.fields = [spell(p) for p in field_parts]
        wanted = {tuple(own + p): i for i, p in enumerate(field_parts)}
        extra = {tuple(own + [k]): k for k in ("casesOn", "recOn")}
        self.accessor, self.cases, self.rec_on = {}, None, None
        tails = {str(k[-1]) for k in list(wanted) + list(extra)}
        for nm, d in g.decl_of.items():
            if ix.name_part(nm).decode("utf-8") not in tails and ix.name(nm)[0] == 1:
                continue
            key = tuple(name_parts(ix, nm))
            if key in wanted:
                i = wanted[key]
                self.accessor[i] = (nm, d, self.fields[i])
            elif key in extra:
                if extra[key] == "casesOn":
                    self.cases = (nm, d)
                else:
                    self.rec_on = (nm, d)
        self.body_check = {}
        for i, (nm, d, field) in self.accessor.items():
            got = self.projected(ix.decl(d)[3])
            if got is not None and got != i:
                sys.exit("the accessor %s.%s is field %d by the structure's data, but its body projects %d"
                         % (full, field, i, got))
            self.body_check[i] = "projects field %d" % i if got == i else "body not of a form this tool reads"
        # how many arguments reach the structure value
        needed = [self.params + 1] * self.n
        needed.append(self.params + rec["numMotives"] + rec["numMinors"] + rec["numIndices"] + 1)
        needed += [self.params + 1 + indices + 1] * 2
        self.needed = needed                     # accessors by field index, then rec, casesOn, recOn

    def binder_names(self, ty):
        out = []
        while True:
            kind, _, a, b, c = self.ix.expr(ty)
            if kind == K_MDATA:
                ty = a
            elif kind == K_FORALL:
                out.append(c)
                ty = b
            else:
                return out

    def strip(self, e):
        while True:
            kind, _, a, _, _ = self.ix.expr(e)
            if kind != K_MDATA:
                return e
            e = a

    def projected(self, value):
        """i if `value` is `fun ... self => self.i` of this structure (metadata aside), else None."""
        if value == IR.NONE:
            return None
        lambdas = 0
        while True:
            kind, _, a, b, c = self.ix.expr(self.strip(value))
            if kind != K_LAM:
                break
            lambdas, value = lambdas + 1, b
        if kind != K_PROJ or a != self.name or not lambdas:
            return None
        okind, _, oa, _, _ = self.ix.expr(self.strip(c))
        return b if okind == K_BVAR and oa == 0 else None


class Reads:
    """For an expression, a bit mask of what occurs anywhere in it. With n fields and the targets k = the n
    accessors, then rec, casesOn, recOn: bit i for a `proj` of field i; bit n+k for any occurrence of target
    k's constant; bit 2n+3+k for it applied far enough to reach the structure value; bit 3n+6+k for a bare
    mention. An expression that is itself such a constant applied to too few arguments is held PENDING: an
    application above it may complete it; anything else that holds it makes it bare."""

    def __init__(self, ix, s):
        self.ix, self.s, self.memo, self.pending = ix, s, {}, {}
        n = s.n
        self.n = n
        self.const_target = {s.rec: n}
        if s.cases:
            self.const_target[s.cases[0]] = n + 1
        if s.rec_on:
            self.const_target[s.rec_on[0]] = n + 2
        for i, (nm, _, _) in s.accessor.items():
            self.const_target[nm] = i
        self.REC, self.CASES, self.RECON = self.occurs(n), self.occurs(n + 1), self.occurs(n + 2)

    def occurs(self, k):
        return 1 << self.n + k

    def applied(self, k):
        return 1 << 2 * self.n + 3 + k

    def bare(self, k):
        return 1 << 3 * self.n + 6 + k

    def children(self, kind, a, b, c):
        if kind in (K_APP, K_LAM, K_FORALL):
            return (a, b)
        if kind == K_LET:
            return (a, b, IR.LET.unpack_from(self.ix.f["let.rows"], 8 * c)[0])
        if kind == K_PROJ:
            return (c,)
        if kind == K_MDATA:
            return (a,)
        return ()

    def closed(self, e):
        """e's mask when e is not the head of a further application"""
        m = self.memo[e]
        p = self.pending.get(e)
        return m if p is None else m | self.bare(p[0])

    def mask(self, root):
        memo, pending, unpack, rows = self.memo, self.pending, IR.EXPR.unpack_from, self.ix.f["expr.rows"]
        stack = [root]
        while stack:
            e = stack[-1]
            if e in memo:
                stack.pop()
                continue
            code, a, b, c = unpack(rows, 13 * e)
            kind = code & 15
            kids = self.children(kind, a, b, c)
            waiting = [k for k in kids if k not in memo]
            if waiting:
                stack += waiting
                continue
            m = 0
            if kind == K_APP:
                m = memo[a] | self.closed(b)
                p = pending.get(a)
                if p is not None:
                    k, given = p[0], p[1] + 1
                    if given >= self.s.needed[k]:
                        m |= self.applied(k)
                    else:
                        pending[e] = (k, given)
            elif kind == K_MDATA:
                m = memo[a]
                if a in pending:
                    pending[e] = pending[a]
            else:
                for k in kids:
                    m |= self.closed(k)
            if kind == K_CONST:
                k = self.const_target.get(a)
                if k is not None:
                    m |= self.occurs(k)
                    pending[e] = (k, 0)
            elif kind == K_PROJ and a == self.s.name:
                if b >= self.n:
                    sys.exit("expression %d projects field %d of a structure with %d" % (e, b, self.n))
                m |= 1 << b
            memo[e] = m
            stack.pop()
        return self.closed(root)

    def of_decl(self, d):
        """(mask of the declaration's types, mask of its values)"""
        kind, _, ty, value = self.ix.decl(d)[:4]
        if kind == SP.INDUCTIVE:
            types = [c[3] for c in self.ix.decl_consts(d)]
            values = [r[3] for r in self.ix.decl_rules(d)]
        else:
            types, values = [ty], [] if value == IR.NONE else [value]
        t = v = 0
        for r in types:
            t |= self.mask(r)
        for r in values:
            v |= self.mask(r)
        return t, v


def cone_of(uses, top):
    seen, stack = {top}, [top]
    while stack:
        d = stack.pop()
        if d not in uses:
            sys.exit("the walk has no record for declaration row %d, which is in the cone" % d)
        for t in uses[d]:
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def count(ix, g, s, reads, top):
    uses = SF.walk(ix, top)
    cone = cone_of(uses, top)
    # only a declaration that uses the block, an accessor, casesOn or recOn can hold one of the constants
    # or a `proj` of the structure; the block itself is read too, since its use of itself is not listed
    targets = {s.block} | {d for _, d, _ in s.accessor.values()}
    targets |= {x[1] for x in (s.cases, s.rec_on) if x}
    candidates = sorted(d for d in cone if d == s.block or not targets.isdisjoint(uses[d]))
    found = {d: reads.of_decl(d) for d in candidates}

    def row(d, **more):
        nm = ix.decl(d)[1]
        full = ix.name_full(nm)
        out = {"name": full, "decl": d, "kind": g.kind(d), "named_ours": named_ours(name_parts(ix, nm)),
               "named_james": named_james(full)}
        out.update(more)
        return out

    accessor_decls = {d for _, d, _ in s.accessor.values()}
    fields = []
    for i in range(s.n):
        proj, acc = 1 << i, reads.occurs(i)
        both = proj | acc
        rows = []
        for d in candidates:
            t, v = found[d]
            if d in accessor_decls or not (t | v) & both:
                continue
            rows.append(row(d, in_type=bool(t & both), in_value=bool(v & both),
                            applied=bool((t | v) & (proj | reads.applied(i))), bare=bool((t | v) & reads.bare(i)),
                            via=[w for w, bit in (("proj", proj), ("accessor", acc)) if (t | v) & bit]))
        rows.sort(key=lambda r: r["name"])
        own = s.accessor.get(i)
        extra = []
        if own and own[1] in cone and (found[own[1]][0] | found[own[1]][1]) & both:
            extra = [row(own[1])]
        fields.append({"field": s.fields[i], "index": i, "line1": triple(rows),
                       "with_accessor": triple(rows + extra), "accessor_in_cone": bool(extra),
                       "value_only": triple([r for r in rows if r["in_value"]]),
                       "in_value_and_not_type": triple([r for r in rows if r["in_value"] and not r["in_type"]]),
                       "applied_only": triple([r for r in rows if r["applied"]]),
                       "bare_mentions": triple([r for r in rows if r["bare"]]),
                       "declarations": rows})

    own_wrappers = {x[1] for x in (s.cases, s.rec_on) if x}
    eliminator = []
    for d in candidates:
        t, v = found[d]
        if d in own_wrappers or not (t | v) & (reads.REC | reads.CASES):
            continue
        eliminator.append(row(d, rec=bool((t | v) & reads.REC), cases_on=bool((t | v) & reads.CASES),
                              in_type=bool(t & (reads.REC | reads.CASES)),
                              in_value=bool(v & (reads.REC | reads.CASES)),
                              applied=bool((t | v) & (reads.applied(s.n) | reads.applied(s.n + 1))),
                              bare=bool((t | v) & (reads.bare(s.n) | reads.bare(s.n + 1)))))
    rec_on = []
    for d in candidates:
        t, v = found[d]
        if (t | v) & reads.RECON and not (s.rec_on and d == s.rec_on[1]):
            rec_on.append(row(d, in_type=bool(t & reads.RECON), in_value=bool(v & reads.RECON),
                              applied=bool((t | v) & reads.applied(s.n + 2)), bare=bool((t | v) & reads.bare(s.n + 2))))
    for rows in (eliminator, rec_on):
        rows.sort(key=lambda r: r["name"])
    others = [row(d) for d in sorted(own_wrappers) if d in cone]
    def split(rows):
        return {"counts": triple(rows), "applied_only": triple([r for r in rows if r["applied"]]),
                "bare_mentions": triple([r for r in rows if r["bare"]]), "declarations": rows}

    return {"cone_declarations": len(cone),
            "structure_in_cone": s.block in cone, "declarations_walked_for_reads": len(candidates),
            "fields": fields,
            "eliminator": dict(split(eliminator), left_out_wrappers_in_cone=[r["name"] for r in others]),
            "recOn": split(rec_on)}


def cells(t):
    return "%d | %d | %d" % (t["all"], t["named_ours"], t["named_james"])


def report(res):
    out = ["# Per-field reads of `OpenLiteratureStatements`", "",
           "Rule: [field-count-prereg.md](field-count-prereg.md), committed before the counter was written.",
           "Tool: `tools/field_count.py`. Every number counts declarations (an inductive block is one).", "",
           "- Structure: `%s`" % res["structure"],
           "- Lean version of the export: %s" % res["lean_version"],
           "- Tree: %s" % res["tree"]["label"],
           "- Index fingerprint: `%s`" % res["index_fingerprint"],
           "- Export sha256: `%s`" % res["export_sha256"], "",
           "\"Named (ours)\" and \"named (James's filter)\" are the two filters of the pre-registration.",
           "James's filter is the one stated in its addendum 2 (`_private`, `_proof_<n>`, `match_<n>`,",
           "`_cstage`); no exact list had been received. Under the pre-registration, a comparison with James's",
           "named-only numbers uses the \"James's filter\" column."]
    for r in res["roots"]:
        out += ["", "## From `%s`" % r["top"], ""]
        if not r["in_index"]:
            out += ["This name is not in the index, so there is no count and no comparison from it."]
            continue
        if "fields" not in r:
            out += ["%d constants print this way, so nothing was counted from this name. By their parts:"
                    % len(r["print_alike"]), ""]
            out += ["- `%s`" % json.dumps(p, ensure_ascii=False) for p in r["print_alike"]]
            continue
        out += ["Root, by its parts: `%s`." % json.dumps(r["parts"], ensure_ascii=False),
                "Comparison with another counter: %s." % r["comparison"], "",
                "Cone: %d declarations." % r["cone_declarations"], "",
                "Line 1, declarations that directly read the field (accessor declarations left out):", "",
                "| field | all | named (ours) | named (James's) | + accessor: all | named (ours) | named (James's) "
                "| value only: all | named (ours) | named (James's) |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for f in r["fields"]:
            out.append("| %s | %s | %s | %s |" % (f["field"], cells(f["line1"]), cells(f["with_accessor"]),
                                                  cells(f["value_only"])))
        out += ["", "\"+ accessor\" includes the field's own accessor declaration. \"Value only\" (descriptive) "
                "counts a declaration when the read occurs in its value; reads in types are ignored.", "",
                "Line 2, declarations invoking the whole-structure eliminator (`.rec` or `.casesOn`; the "
                "declarations `.casesOn` and `.recOn` themselves left out):", "",
                "| line | all | named (ours) | named (James's) |", "|---|---:|---:|---:|",
                "| eliminator | %s |" % cells(r["eliminator"]["counts"]),
                "| `.recOn` users (listed, not added) | %s |" % cells(r["recOn"]["counts"])]
        out += ["", "Descriptive, added after review C24: reads and invocations that are applied to a structure "
                "value, and bare mentions of the same constants (a declaration can be in both).", "",
                "| line | applied only: all | named (ours) | named (James's) | bare mentions: all | named (ours) "
                "| named (James's) |", "|---|---:|---:|---:|---:|---:|---:|"]
        for f in r["fields"]:
            out.append("| %s | %s | %s |" % (f["field"], cells(f["applied_only"]), cells(f["bare_mentions"])))
        for label, key in (("eliminator", "eliminator"), ("`.recOn` users", "recOn")):
            out.append("| %s | %s | %s |" % (label, cells(r[key]["applied_only"]), cells(r[key]["bare_mentions"])))
        for title, rows in (("Eliminator users", r["eliminator"]["declarations"]),
                            ("`.recOn` users", r["recOn"]["declarations"])):
            out += ["", "%s:" % title, ""]
            out += ["- `%s`" % d["name"] for d in rows[:200]] or ["- none"]
            if len(rows) > 200:
                out.append("- and %d more, in the JSON" % (len(rows) - 200))
        out += ["", "The declarations behind every line-1 number are listed in the JSON."]
    return "\n".join(out) + "\n"


def tree_record(ix, path):
    if not path:
        return {"stated": False, "index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"],
                "label": "not stated: no provenance record was given for this index, so what its export holds "
                         "(a full proof, an extraction, a rewrite) is not claimed here"}
    with open(path, "rb") as f:
        data = f.read()
    rec = json.loads(data.decode("utf-8"))
    for key, have in (("index_fingerprint", ix.fingerprint), ("export_sha256", ix.source["sha256"])):
        if rec.get(key) != have:
            sys.exit("refused: the provenance record's %s is %s, the index's is %s" % (key, rec.get(key), have))
    if not isinstance(rec.get("tree"), str) or not rec["tree"].strip():
        sys.exit("refused: the provenance record gives no tree")
    return {"stated": True, "index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"],
            "label": rec["tree"], "record_sha256": hashlib.sha256(data).hexdigest()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("json")
    ap.add_argument("md")
    ap.add_argument("--top", action="append", default=[])
    ap.add_argument("--top-parts", action="append", default=[])
    ap.add_argument("--struct", default=STRUCT)
    ap.add_argument("--provenance")
    a = ap.parse_args(argv)
    taken = [p for p in (a.json, a.md) if os.path.lexists(p)]
    if taken:
        sys.exit("refused: already there: %s" % ", ".join(taken))
    ix = IR.Index(a.index, check=False)
    tree = tree_record(ix, a.provenance)
    g = SP.IndexGraph(ix)
    s = Structure(ix, g, a.struct)
    reads = Reads(ix, s)
    asked = [("name", t) for t in a.top] + [("parts", json.loads(t)) for t in a.top_parts]
    asked = asked or [("name", "riemannHypothesis")]
    spelled = printing_as(ix, g, sorted({t if how == "name" else spell(t) for how, t in asked}))
    roots = []
    for how, t in asked:
        printed = t if how == "name" else spell(t)
        alike = spelled[printed]
        if how == "parts":
            hits = [n for n in alike if name_parts(ix, n) == t]
        else:
            hits = alike
        if not hits:
            roots.append({"top": printed, "in_index": False, "comparison": "unavailable: the root is not in the index"})
        elif len(hits) > 1:
            roots.append({"top": printed, "in_index": True,
                          "comparison": "unavailable: %d constants print as this name" % len(hits),
                          "print_alike": sorted(name_parts(ix, n) for n in hits)})
        else:
            r = {"top": printed, "in_index": True, "parts": name_parts(ix, hits[0]),
                 "root_chosen_by": how, "constants_printing_alike": len(alike),
                 "comparison": "available" if tree["stated"] else "unavailable: the tree is not stated"}
            r.update(count(ix, g, s, reads, g.decl_of[hits[0]]))
            roots.append(r)
    meta = json.loads(ix.source["meta"]).get("meta", {})
    res = {"structure": a.struct, "index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"],
           "lean_version": meta.get("lean", {}).get("version", "not recorded in the export"),
           "tree": tree, "fields_in_structure": s.n,
           "accessors": [{"field": s.fields[i], "index": i, "decl": s.accessor[i][1],
                          "body_check": s.body_check[i]} for i in sorted(s.accessor)],
           "fields_with_no_accessor_in_the_export": [s.fields[i] for i in range(s.n) if i not in s.accessor],
           "arguments_needed_to_be_applied": dict(zip(s.fields + ["rec", "casesOn", "recOn"], s.needed)),
           "roots": roots}
    with open(a.json, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write(report(res))
    for r in roots:
        if "fields" not in r:
            print("%s: %s" % (r["top"], r["comparison"]))
            continue
        print("%s: cone %d" % (r["top"], r["cone_declarations"]))
        for f in r["fields"]:
            print("  %-32s line 1 %s   applied %d   bare %d"
                  % (f["field"], f["line1"], f["applied_only"]["all"], f["bare_mentions"]["all"]))
        print("  eliminator %s   applied %d   bare %d" % (
            r["eliminator"]["counts"], r["eliminator"]["applied_only"]["all"], r["eliminator"]["bare_mentions"]["all"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
