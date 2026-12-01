#!/usr/bin/env python3
"""Which axioms does every declaration rest on? One pass over a pcs-index/1 index, no Lean.

    python -I tools/axiom_footprint.py INDEX [--top NAME ...] [--tsv OUT.tsv] [--json OUT.json] [--md OUT.md]

`#print axioms` answers this for one declaration, inside a built Lean project.
"The Axiom Profile of Mathlib" (Zenodo 20710920, June 2026) and gonzalgo do it
for a whole library, also from inside Lean. This does it from the export file
alone, so it works where nobody has the build: the RH export, for one.

For every declaration it records three axiom sets:

  uses      every axiom it rests on, through anything it uses (what `#print axioms`
            reports, with the difference below)
  direct    the axioms named in its own terms. A declaration with a non-empty
            direct set is where that axiom ENTERS the library: the frontier.
  statement the axioms its type alone rests on (what you must accept to read the
            statement, as opposed to the proof)

THE RULE. The same "uses" as tools/path_find.py: a declaration's type and value
(an opaque's value too); an inductive block as one unit (all its types,
constructors, recursors and recursor rules); a projection uses its structure.
Lean's CollectAxioms (src/Lean/Util/CollectAxioms.lean) walks constant by
constant and skips recursor rules, so for a mutual block it can report less than
this. For a declaration outside mutual blocks the two agree.

HOW. Declarations are taken in file order, and each expression's axiom set is
computed once and kept. That is right because a lean4export export defines
everything before it is used (results/stage3b-order.md checked this on the RH
export). The one exception is an inductive block naming itself inside its own
types: those expressions are kept only while their block is worked on, so later
users see the block's real set. A file Lean writes has no other use before a
definition. Another file might (one re-emitted in a different order, say): such
uses are counted under "forward_references", and the pass is then repeated, each
time with the previous pass's sets, until no set changes ("passes" says how many).

An axiom is in its own "uses" set. Its "statement" set is only what its type
reaches, so it holds the axiom itself only if the type does.

For an inductive block, "statement" is the same as "uses": the whole block is
treated as its own statement.

Written 2026-11-30 by Claude in chat; reviewed the same day by Claude Code
(the tool unchanged but for this note; its test strengthened). Tested by
tests/check_axiom_footprint.py. Standard library only. On the RH export it needs
one byte per expression (about 1.1 GB) and one long pass.
"""
import argparse
import json
import os
import struct
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

AXIOM, INDUCTIVE = 3, 5
K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA = 2, 3, 4, 5, 6, 7, 8


class Footprint:
    def __init__(self, ix, progress=False):
        self.ix = ix
        n = ix.counts["decl"]
        self.decl_of = {}
        for d in range(n):
            for row in ix.decl_consts(d):
                self.decl_of[row[0]] = d
        self.axiom_bit = {}          # declaration -> bit
        self.axiom_names = []        # bit index -> name
        self.uses = [0] * n
        self.direct = [0] * n
        self.statement = [0] * n
        self.forward_references = 0
        self.passes = 0
        for d in range(n):
            if ix.decl(d)[0] == AXIOM:
                self.axiom_bit[d] = len(self.axiom_names)
                self.axiom_names.append(ix.name_full(ix.decl(d)[1]))
                self.uses[d] = 1 << self.axiom_bit[d]
        self._table = [None]         # interned (uses, direct); index 0 = not computed
        self._index = {}
        while True:
            self._mark = bytearray(ix.counts["expr"])
            before = list(self.uses)
            self._run(progress)
            self.passes += 1
            if self.forward_references == 0 or self.uses == before:
                break

    def _intern(self, pair):
        k = self._index.get(pair)
        if k is None:
            k = len(self._table)
            if k > 255:
                raise RuntimeError("more than 255 different axiom combinations; widen the memo")
            self._table.append(pair)
            self._index[pair] = k
        return k

    def _roots(self, d):
        kind, _, ty, value = self.ix.decl(d)[:4]
        if kind == INDUCTIVE:
            return ([c[3] for c in self.ix.decl_consts(d)]
                    + [r[3] for r in self.ix.decl_rules(d)])
        return [ty] if value == IR.NONE else [ty, value]

    def _expr(self, root, d, local):
        """(uses, direct) of expression `root`, seen from declaration d."""
        ix, mark, table = self.ix, self._mark, self._table
        rows, lets = ix.f["expr.rows"], ix.f["let.rows"]
        decl_of, uses, axiom_bit = self.decl_of, self.uses, self.axiom_bit

        def known(e):
            return mark[e] != 0 or e in local

        def value(e):
            return table[mark[e]] if mark[e] else local[e][:2]

        stack = [root]
        while stack:
            e = stack[-1]
            if known(e):
                stack.pop()
                continue
            code, a, b, c = struct.unpack_from("<BIII", rows, 13 * e)
            kind = code & 15
            if kind in (K_APP, K_LAM, K_FORALL):
                kids = (a, b)
            elif kind == K_LET:
                kids = (a, b, struct.unpack_from("<II", lets, 8 * c)[0])
            elif kind == K_PROJ:
                kids = (c,)
            elif kind == K_MDATA:
                kids = (a,)
            else:
                kids = ()
            waiting = [k for k in kids if not known(k)]
            if waiting:
                stack.extend(waiting)
                continue
            stack.pop()
            u = dr = 0
            tainted = False
            for k in kids:
                ku, kd = value(k)
                u |= ku
                dr |= kd
                tainted = tainted or (not mark[k] and local[k][2])
            if kind == K_CONST or kind == K_PROJ:
                target = decl_of.get(a)
                if target is not None:
                    if kind == K_CONST and target in axiom_bit:
                        dr |= 1 << axiom_bit[target]
                    if target == d:
                        tainted = True
                    else:
                        u |= uses[target]
                        if target > d and self.passes == 0:
                            self.forward_references += 1
            if tainted:
                local[e] = (u, dr, True)
            else:
                mark[e] = self._intern((u, dr))
        return value(root)

    def _run(self, progress):
        ix, t0 = self.ix, time.time()
        for d in range(ix.counts["decl"]):
            kind = ix.decl(d)[0]
            local = {}
            roots = self._roots(d)
            u = dr = 0
            for k, r in enumerate(roots):
                ru, rd = self._expr(r, d, local)
                u |= ru
                dr |= rd
                if k == 0 and kind != INDUCTIVE:
                    self.statement[d] = ru
            if kind == AXIOM:
                u |= 1 << self.axiom_bit[d]       # in "uses"; "statement" stays the type's own
            if kind == INDUCTIVE:
                self.statement[d] = u
            self.uses[d] = u
            self.direct[d] = dr
            if progress and d % 100000 == 0 and d:
                sys.stderr.write("  %d declarations, %.0f s\n" % (d, time.time() - t0))
                sys.stderr.flush()

    def names(self, mask):
        return sorted(self.axiom_names[i] for i in range(len(self.axiom_names)) if mask >> i & 1)

    def by_name(self, name):
        n = self.ix.find_name(name)
        if n is None or n not in self.decl_of:
            raise SystemExit("not defined in this export: %s" % name)
        return self.decl_of[n]

    def summary(self, tops=()):
        ix = self.ix
        profile, by_kind, frontier = Counter(), Counter(), Counter()
        for d in range(ix.counts["decl"]):
            key = " + ".join(self.names(self.uses[d])) or "(none)"
            profile[key] += 1
            by_kind[(IR.DECL_KINDS[ix.decl(d)[0]], key)] += 1
            for a in self.names(self.direct[d]):
                frontier[a] += 1
        n = ix.counts["decl"]
        out = {
            "format": "pcs-axiom-footprint/0",
            "index_fingerprint": ix.fingerprint,
            "declarations": n,
            "axioms_in_export": sorted(self.axiom_names),
            "forward_references": self.forward_references,
            "passes": self.passes,
            "profile": [{"axioms": k, "declarations": v, "percent": round(100.0 * v / n, 2)}
                        for k, v in sorted(profile.items(), key=lambda kv: (-kv[1], kv[0]))],
            "profile_by_kind": [{"kind": k, "axioms": a, "declarations": v}
                                for (k, a), v in sorted(by_kind.items())],
            "frontier": [{"axiom": a, "declarations_naming_it": frontier.get(a, 0)}
                         for a in sorted(self.axiom_names)],
            "tops": [],
        }
        for t in tops:
            d = self.by_name(t)
            out["tops"].append({"top": t, "uses": self.names(self.uses[d]),
                                "statement": self.names(self.statement[d]),
                                "direct": self.names(self.direct[d])})
        return out

    def rows(self):
        ix = self.ix
        for d in range(ix.counts["decl"]):
            kind = IR.DECL_KINDS[ix.decl(d)[0]]
            for row in ix.decl_consts(d):
                yield (ix.name_full(row[0]), kind, ",".join(self.names(self.uses[d])),
                       ",".join(self.names(self.direct[d])), ",".join(self.names(self.statement[d])))


def markdown(s):
    out = ["# Axiom footprint", "",
           "Index `%s`. %s declarations. Made by `tools/axiom_footprint.py` from the index alone."
           % (s["index_fingerprint"][:16], format(s["declarations"], ",")), ""]
    if s["forward_references"]:
        out += ["This file uses %d names before defining them (Lean's own exports never do), so the "
                "pass was repeated until nothing changed: %d passes." % (s["forward_references"], s["passes"]), ""]
    for t in s["tops"]:
        out += ["**`%s`** rests on: %s. Its statement alone: %s." % (
            t["top"], ", ".join(t["uses"]) or "no axioms", ", ".join(t["statement"]) or "no axioms"), ""]
    out += ["## Profile", "", "| Axioms rested on | Declarations | Share |", "|---|---|---|"]
    out += ["| %s | %s | %.2f%% |" % (p["axioms"], format(p["declarations"], ","), p["percent"])
            for p in s["profile"]]
    out += ["", "## Where each axiom enters", "",
            "Declarations that name the axiom in their own terms. Everything else that rests on it "
            "reaches it through one of these.", "", "| Axiom | Declarations naming it |", "|---|---|"]
    out += ["| %s | %s |" % (f["axiom"], format(f["declarations_naming_it"], ",")) for f in s["frontier"]]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("--top", action="append", default=[])
    ap.add_argument("--tsv")
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--progress", action="store_true")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ix = IR.Index(a.index)
    f = Footprint(ix, a.progress)
    s = f.summary(a.top)
    if a.tsv:
        with open(a.tsv, "w", encoding="utf-8", newline="\n") as out:
            out.write("name\tkind\tuses\tdirect\tstatement\n")
            for r in f.rows():
                out.write("\t".join(r) + "\n")
    if a.json:
        with open(a.json, "w", encoding="utf-8", newline="\n") as out:
            json.dump(s, out, ensure_ascii=False, indent=1, sort_keys=True)
            out.write("\n")
    if a.md:
        with open(a.md, "w", encoding="utf-8", newline="\n") as out:
            out.write(markdown(s))
    if not (a.json or a.md):
        sys.stdout.write(markdown(s))
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
