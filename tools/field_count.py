#!/usr/bin/env python3
"""Who in a proof's cone reads each field of `OpenLiteratureStatements`, and who takes the whole structure
apart with its eliminator.

    python -I tools/field_count.py INDEX OUT.json OUT.md [--top NAME]... [--struct NAME]

Written 3 December 2026 by Claude Code, JOB 112 of prompts/CC-11-tonight.md, to the rule fixed in
results/field-count-prereg.md before this file existed. TOP defaults to riemannHypothesis.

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
VALUE ONLY (descriptive) line 1 counting only reads that occur in a value (types ignored). The JSON also
           says for every declaration whether the read is in its type, its value or both.

Standard library only (and a C compiler, for the walk). Reads the index through tools/index_read.py.
"""
import argparse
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


class Structure:
    """The structure's block, its fields and the constants a read or a take-apart is spelled with."""

    def __init__(self, ix, g, full):
        self.ix, self.full = ix, full
        self.name = ix.find_name(full)
        if self.name is None or self.name not in g.decl_of:
            sys.exit("the index defines no declaration named %r" % full)
        self.block = g.decl_of[self.name]
        consts = ix.decl_consts(self.block)
        rules = ix.decl_rules(self.block)
        if [c[2] for c in consts] != [1, 2, 3] or consts[0][0] != self.name or len(rules) != 1:
            sys.exit("%s is not a block of one type, one constructor and one recursor" % full)
        self.rec = consts[2][0]
        if ix.name_full(self.rec) != full + ".rec":
            sys.exit("the recursor of %s is named %s" % (full, ix.name_full(self.rec)))
        self.n = rules[0][2]
        children = {}
        for d in range(ix.counts["decl"]):
            nm = ix.decl(d)[1]
            if ix.name_parent(nm) == self.name:
                children[d] = nm
        self.accessor = {}                       # field index -> (name id, declaration, field name)
        for d, nm in children.items():
            i = self.projected(ix.decl(d)[3])
            if i is None:
                continue
            if i in self.accessor:
                sys.exit("two declarations under %s are `fun self => self.%d`" % (full, i))
            self.accessor[i] = (nm, d, ".".join(str(p) for p in name_parts(ix, nm)[len(name_parts(ix, self.name)):]))
        named = {ix.name_full(nm): (nm, d) for d, nm in children.items()}
        self.cases = named.get(full + ".casesOn")
        self.rec_on = named.get(full + ".recOn")
        self.fields = [self.accessor[i][2] if i in self.accessor else "#%d" % i for i in range(self.n)]

    def projected(self, value):
        """i if `value` is `fun ... self => self.i` of this structure, else None."""
        if value == IR.NONE:
            return None
        lambdas = 0
        while True:
            kind, _, a, b, c = self.ix.expr(value)
            if kind == K_MDATA:
                value = a
            elif kind == K_LAM:
                lambdas, value = lambdas + 1, b
            else:
                break
        if kind != K_PROJ or a != self.name or not lambdas:
            return None
        okind, _, oa, _, _ = self.ix.expr(c)
        return b if okind == K_BVAR and oa == 0 else None


class Reads:
    """For an expression, the set (a bit mask) of the reads and eliminators that occur anywhere in it.
    Bits: n for `proj` of field i, n for the accessor of field i, then rec, casesOn, recOn."""

    def __init__(self, ix, s):
        self.ix, self.s, self.memo = ix, s, {}
        n = s.n
        self.REC, self.CASES, self.RECON = 1 << 2 * n, 1 << 2 * n + 1, 1 << 2 * n + 2
        self.const_bits = {s.rec: self.REC}
        if s.cases:
            self.const_bits[s.cases[0]] = self.CASES
        if s.rec_on:
            self.const_bits[s.rec_on[0]] = self.RECON
        for i, (nm, _, _) in s.accessor.items():
            self.const_bits[nm] = 1 << n + i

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

    def mask(self, root):
        memo, unpack, rows = self.memo, IR.EXPR.unpack_from, self.ix.f["expr.rows"]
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
            for k in kids:
                m |= memo[k]
            if kind == K_CONST:
                m |= self.const_bits.get(a, 0)
            elif kind == K_PROJ and a == self.s.name:
                if b >= self.s.n:
                    sys.exit("expression %d projects field %d of a structure with %d" % (e, b, self.s.n))
                m |= 1 << b
            memo[e] = m
            stack.pop()
        return memo[root]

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


def count(ix, g, s, reads, top_full):
    top = g.top_decl(top_full)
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
        proj, acc = 1 << i, 1 << s.n + i
        both = proj | acc
        rows = []
        for d in candidates:
            t, v = found[d]
            if d in accessor_decls or not (t | v) & both:
                continue
            rows.append(row(d, in_type=bool(t & both), in_value=bool(v & both),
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
                       "declarations": rows})

    own_wrappers = {x[1] for x in (s.cases, s.rec_on) if x}
    eliminator = []
    for d in candidates:
        t, v = found[d]
        if d in own_wrappers or not (t | v) & (reads.REC | reads.CASES):
            continue
        eliminator.append(row(d, rec=bool((t | v) & reads.REC), cases_on=bool((t | v) & reads.CASES),
                              in_type=bool(t & (reads.REC | reads.CASES)),
                              in_value=bool(v & (reads.REC | reads.CASES))))
    rec_on = []
    for d in candidates:
        t, v = found[d]
        if (t | v) & reads.RECON and not (s.rec_on and d == s.rec_on[1]):
            rec_on.append(row(d, in_type=bool(t & reads.RECON), in_value=bool(v & reads.RECON)))
    for rows in (eliminator, rec_on):
        rows.sort(key=lambda r: r["name"])
    others = [row(d) for d in sorted(own_wrappers) if d in cone]
    return {"top": top_full, "in_index": True, "cone_declarations": len(cone),
            "structure_in_cone": s.block in cone, "declarations_walked_for_reads": len(candidates),
            "fields": fields,
            "eliminator": {"counts": triple(eliminator), "declarations": eliminator,
                           "left_out_wrappers_in_cone": [r["name"] for r in others]},
            "recOn": {"counts": triple(rec_on), "declarations": rec_on}}


def cells(t):
    return "%d | %d | %d" % (t["all"], t["named_ours"], t["named_james"])


def report(res):
    out = ["# Per-field reads of `OpenLiteratureStatements`", "",
           "Rule: [field-count-prereg.md](field-count-prereg.md), committed before the counter was written.",
           "Tool: `tools/field_count.py`. Every number counts declarations (an inductive block is one).", "",
           "- Structure: `%s`" % res["structure"],
           "- Lean version of the export: %s" % res["lean_version"],
           "- Tree: %s" % res["tree"],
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
        out += ["Cone: %d declarations." % r["cone_declarations"], "",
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
        for title, rows in (("Eliminator users", r["eliminator"]["declarations"]),
                            ("`.recOn` users", r["recOn"]["declarations"])):
            out += ["", "%s:" % title, ""]
            out += ["- `%s`" % d["name"] for d in rows[:200]] or ["- none"]
            if len(rows) > 200:
                out.append("- and %d more, in the JSON" % (len(rows) - 200))
        out += ["", "The declarations behind every line-1 number are listed in the JSON."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("json")
    ap.add_argument("md")
    ap.add_argument("--top", action="append")
    ap.add_argument("--struct", default=STRUCT)
    a = ap.parse_args(argv)
    taken = [p for p in (a.json, a.md) if os.path.lexists(p)]
    if taken:
        sys.exit("refused: already there: %s" % ", ".join(taken))
    ix = IR.Index(a.index, check=False)
    g = SP.IndexGraph(ix)
    s = Structure(ix, g, a.struct)
    reads = Reads(ix, s)
    roots = []
    for top in a.top or ["riemannHypothesis"]:
        n = ix.find_name(top)
        if n is None or n not in g.decl_of:
            roots.append({"top": top, "in_index": False})
        else:
            roots.append(count(ix, g, s, reads, top))
    meta = json.loads(ix.source["meta"]).get("meta", {})
    res = {"structure": a.struct, "index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"],
           "lean_version": meta.get("lean", {}).get("version", "not recorded in the export"),
           "tree": "the full export the index was built from; nothing extracted or rewritten",
           "fields_in_structure": s.n,
           "accessors": [{"field": s.fields[i], "index": i, "decl": s.accessor[i][1]} for i in sorted(s.accessor)],
           "roots": roots}
    with open(a.json, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write(report(res))
    for r in roots:
        if not r["in_index"]:
            print("%s: not in the index" % r["top"])
            continue
        print("%s: cone %d" % (r["top"], r["cone_declarations"]))
        for f in r["fields"]:
            print("  %-32s line 1 %s   + accessor %s   value only %s"
                  % (f["field"], f["line1"], f["with_accessor"]["all"], f["value_only"]["all"]))
        print("  eliminator %s   recOn %s" % (r["eliminator"]["counts"], r["recOn"]["counts"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
