#!/usr/bin/env python3
"""How many constants do several declarations need together?  Reads a pcs-index/1 index.

    python -I tools/closure_count.py INDEX TOP [TOP ...] [--out OUT.json]

The rules of "needed" are those of tools/path_find.py (this subclasses it and
changes only where the walk starts). A CONSTANT is one name a declaration line
defines; an inductive block defines several, and reaching any of them reaches
the block, so all of them are counted.

Three counts:
  A  every constant reached, the tops included
  B  A without the tops
  C  A without any top that no other top reaches (counted per top constant, so
     two tops in one inductive block are both taken off)

"Some other top reaches T" is decided as "some other declaration in the walk
uses T". That is the same thing as long as dependencies have no cycles outside
an inductive block, which holds for an export a Lean kernel could accept.

Standard library only.
"""
import argparse
import json
import os
import struct
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402
import path_find as PF   # noqa: E402


class Closure(PF.Paths):
    """The breadth-first walk from several tops at once."""

    def __init__(self, ix, tops):
        self.ix = ix
        self.decl_of = {}
        for d in range(ix.counts["decl"]):
            for name, _, _, _ in ix.decl_consts(d):
                self.decl_of[name] = d
        self.top_names = [self.constant(t) for t in tops]
        self.tops = list(dict.fromkeys(self.decl_of[n] for n in self.top_names))
        self.depth = {d: 0 for d in self.tops}
        self.entry = {self.decl_of[n]: n for n in self.top_names}
        self.first_user = {}
        self.undefined = set()
        self.tops_used = set()          # tops that some other declaration uses
        self._walk()

    def _use(self, user, name, queue):
        d = self.decl_of.get(name)
        if d is not None and d != user and self.depth.get(d) == 0:
            self.tops_used.add(d)
        super()._use(user, name, queue)

    def _walk(self):
        # PF.Paths._walk, started from every top instead of one
        ix = self.ix
        expr = ix.f["expr.rows"]
        lets = ix.f["let.rows"]
        seen = bytearray(ix.counts["expr"])
        queue = deque(self.tops)
        while queue:
            d = queue.popleft()
            local = set() if ix.decl(d)[0] == PF.INDUCTIVE else None
            stack = self._roots(d)[::-1]
            while stack:
                e = stack.pop()
                if seen[e]:
                    continue
                if local is None:
                    seen[e] = 1
                elif e in local:
                    continue
                else:
                    local.add(e)
                code, a, b, c = struct.unpack_from("<BIII", expr, 13 * e)
                kind = code & 15
                if kind == PF.K_CONST:
                    self._use(d, a, queue)
                elif kind == PF.K_APP or kind == PF.K_LAM or kind == PF.K_FORALL:
                    stack += (b, a)
                elif kind == PF.K_LET:
                    body = struct.unpack_from("<II", lets, 8 * c)[0]
                    stack += (body, b, a)
                elif kind == PF.K_PROJ:
                    self._use(d, a, queue)
                    stack.append(c)
                elif kind == PF.K_MDATA:
                    stack.append(a)


def count(ix, tops):
    w = Closure(ix, tops)
    consts = lambda d: [row[0] for row in ix.decl_consts(d)]  # noqa: E731
    reached, unreached, axioms = 0, [], []
    for d in range(ix.counts["decl"]):
        names = consts(d)
        if d in w.depth:
            reached += len(names)
            if ix.decl(d)[0] == 3:
                axioms += [w.text(n) for n in names]
        else:
            kind = IR.DECL_KINDS[ix.decl(d)[0]]
            unreached += [{"name": w.text(n), "kind": kind, "declaration_line": d} for n in names]
    top_consts = set(w.top_names)
    lone = [d for d in w.tops if d not in w.tops_used]
    lone_set = set(lone)
    lone_names = [w.text(n) for n in dict.fromkeys(w.top_names) if w.decl_of[n] in lone_set]
    return {
        "fingerprint": ix.fingerprint,
        "tops": list(tops),
        "tops_reached_by_another": [w.text(n) for n in dict.fromkeys(w.top_names)
                                    if w.decl_of[n] in w.tops_used],
        "tops_reached_by_no_other": lone_names,
        "constants_total": ix.counts["const"],
        "declarations_total": ix.counts["decl"],
        "declarations_reached": len(w.depth),
        "A": reached,
        "B": reached - len(top_consts),
        "C": reached - sum(1 for n in top_consts if w.decl_of[n] in lone_set),
        "axioms": sorted(axioms),
        "undefined_names": sorted(w.text(n) for n in w.undefined),
        "unreached": unreached,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("tops", nargs="+")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        ix = IR.Index(a.index)
    except IR.BadIndex as e:
        sys.stderr.write("BAD INDEX: %s\n" % e)
        return 2
    try:
        r = count(ix, a.tops)
    except PF.NotFound as e:
        sys.stderr.write("NOT FOUND: %s\n" % e)
        return 2
    text = json.dumps(r, ensure_ascii=False, sort_keys=True, indent=1) + "\n"
    if a.out:
        with open(a.out, "wb") as f:
            f.write(text.encode("utf-8"))
        print("A %d  B %d  C %d  (of %d constants)" % (r["A"], r["B"], r["C"], r["constants_total"]))
    else:
        sys.stdout.write(text)
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
