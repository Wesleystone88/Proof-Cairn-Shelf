#!/usr/bin/env python3
"""What does a declaration need, and by which route?  Reads a pcs-index/1 index.

    python -I tools/path_find.py INDEX TOP                 everything TOP needs
    python -I tools/path_find.py INDEX TOP PIECE [PIECE ...]
                       for each PIECE: its route to TOP, every hop, or "not needed"
    add --json for machine-readable output

Starting from TOP, it walks backwards through each declaration's type and value,
breadth-first, and records who first led to each declaration. So a route is a
shortest one: no route to TOP has fewer hops.

What counts as "A uses B": B's name appears as a constant in A's type or value,
or A projects a field out of structure B. For an inductive block (one line
defining types, constructors and recursors together) the types of all of them and
the recursor rules are walked, and the block is one step.

Not followed: a number or string literal is not counted as a use of Nat or
String. "Needed" means reachable from TOP in this sense. It says nothing about
whether a shorter or different proof would also work.

Standard library only; reads the index through tools/index_read.py.
"""
import argparse
import json
import os
import struct
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA = 2, 3, 4, 5, 6, 7, 8
INDUCTIVE = 5


class NotFound(Exception):
    pass


class Paths:
    """The breadth-first walk from one top declaration."""

    def __init__(self, ix, top):
        self.ix = ix
        # name id -> the declaration line that defines that constant
        self.decl_of = {}
        for d in range(ix.counts["decl"]):
            for name, _, _, _ in ix.decl_consts(d):
                self.decl_of[name] = d
        self.top_name = self.constant(top)
        self.top = self.decl_of[self.top_name]
        self.depth = {self.top: 0}              # declaration -> hops to the top
        self.entry = {self.top: self.top_name}  # declaration -> the name it was first reached by
        self.first_user = {}                    # name -> the declaration that first used it
        self.undefined = set()                  # names used but defined by no line
        self._walk()

    def constant(self, full):
        """Name id of a constant the export defines."""
        i = self.ix.find_name(full)
        if i is None or i not in self.decl_of:
            raise NotFound("the index defines no declaration named %r" % full)
        return i

    def _roots(self, d):
        kind, _, ty, value = self.ix.decl(d)[:4]
        if kind == INDUCTIVE:
            return ([c[3] for c in self.ix.decl_consts(d)]
                    + [r[3] for r in self.ix.decl_rules(d)])
        return [ty] if value == IR.NONE else [ty, value]

    def _walk(self):
        ix = self.ix
        expr = ix.f["expr.rows"]
        lets = ix.f["let.rows"]
        seen = bytearray(ix.counts["expr"])
        queue = deque([self.top])
        while queue:
            d = queue.popleft()
            # Shared subterms are walked once overall: whoever walked one first was
            # no deeper than anyone who meets it later. An inductive block uses its
            # own names, so its walk is kept apart, or a later user of a shared
            # subterm would be missed.
            local = set() if ix.decl(d)[0] == INDUCTIVE else None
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
                if kind == K_CONST:
                    self._use(d, a, queue)
                elif kind == K_APP or kind == K_LAM or kind == K_FORALL:
                    stack += (b, a)
                elif kind == K_LET:
                    body = struct.unpack_from("<II", lets, 8 * c)[0]
                    stack += (body, b, a)
                elif kind == K_PROJ:
                    self._use(d, a, queue)
                    stack.append(c)
                elif kind == K_MDATA:
                    stack.append(a)

    def _use(self, user, name, queue):
        d = self.decl_of.get(name)
        if d is None:
            self.undefined.add(name)
            return
        if d == user:
            return
        self.first_user.setdefault(name, user)
        if d not in self.depth:
            self.depth[d] = self.depth[user] + 1
            self.entry[d] = name
            queue.append(d)

    # -------------------------------------------------------------- answers
    def text(self, name):
        return self.ix.name_full(name)

    def needed(self):
        """[(name, kind, hops)] for every declaration the top needs, nearest first.
        An inductive block is listed under its first type."""
        out = []
        for d, hops in self.depth.items():
            if d != self.top:
                kind, name = self.ix.decl(d)[:2]
                out.append((self.text(name), IR.DECL_KINDS[kind], hops))
        return sorted(out, key=lambda x: (x[2], x[0]))

    def route(self, piece):
        """[piece, ..., top] where each name is used by the next, or None."""
        name = self.constant(piece)
        d = self.decl_of[name]
        if d not in self.depth:
            return None
        if d == self.top:
            return [self.text(name)] if name == self.top_name else [self.text(name),
                                                                    self.text(self.top_name)]
        # a name no outside declaration uses comes in with its block
        hop = name if name in self.first_user else self.entry[d]
        out = [self.text(name)] if hop == name else [self.text(name), self.text(hop)]
        while True:
            user = self.first_user[hop]
            hop = self.entry[user]
            out.append(self.text(hop))
            if user == self.top:
                return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("top")
    ap.add_argument("pieces", nargs="*")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        ix = IR.Index(a.index)
    except IR.BadIndex as e:
        sys.stderr.write("BAD INDEX: %s\n" % e)
        return 2
    try:
        p = Paths(ix, a.top)
        routes = {x: p.route(x) for x in a.pieces}
    except NotFound as e:
        sys.stderr.write("NOT FOUND: %s\n" % e)
        return 2
    undefined = sorted(p.text(n) for n in p.undefined)
    if a.json:
        out = {"top": a.top, "undefined": undefined}
        if a.pieces:
            out["routes"] = routes
        else:
            out["needed"] = [{"name": n, "kind": k, "hops": h} for n, k, h in p.needed()]
        print(json.dumps(out, ensure_ascii=False, sort_keys=True))
    elif a.pieces:
        for x, r in routes.items():
            if r is None:
                print("%s: not needed by %s" % (x, a.top))
            elif len(r) == 1:
                print("%s: is the top" % x)
            else:
                print("%s: needed; route to the top (each is used by the next):" % x)
                print("  " + "\n  -> ".join(r))
    else:
        need = p.needed()
        print("%s needs %d declarations (hops, kind, name):" % (a.top, len(need)))
        for n, k, h in need:
            print("%4d  %-9s %s" % (h, k, n))
    if undefined:
        sys.stderr.write("WARNING: used but not defined in this export: %s\n" % ", ".join(undefined))
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
