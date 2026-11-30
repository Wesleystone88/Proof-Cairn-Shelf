#!/usr/bin/env python3
"""tools/path_find.py with easier-to-read routes.  Reads a pcs-index/1 index.

    python -I tools/path_find_readable.py INDEX TOP                 everything TOP needs
    python -I tools/path_find_readable.py INDEX TOP PIECE [PIECE ...]
                       for each PIECE: its route to TOP, every hop, or "not needed"
    add --json for machine-readable output
    add --via   to say how each hop is used
    add --fold  to fold helper names into their parents

This is a COPY of path_find.py. With --via and --fold both off it behaves the
same. The walk itself is unchanged: both options only change what is printed.

--via. For the hop "A is used by B":
    via statement   A appears in B's type (for an inductive block, in the type of
                    one of its constants), so B cannot even be stated without it
    via proof       A appears only in B's body: a theorem's proof, a definition's
                    value, a block's recursor rules
    same block      A and B are defined by one declaration line
  A route is the finder's one shortest route. Another route of the same length,
  or a longer one, might reach the top through statements.

--fold. A HELPER is a name with a part that starts with "_", or is eq_N, match_N
  or proof_N. Its parent is the longest prefix, before the first such part, that
  the export defines; with none, the name is left as it is.
  Lean spells a private declaration _private.<Module>.0.<name>. That marking is
  not a helper part: the rule is applied to <name>, and a parent is looked for
  first as a private name of the same module, then as a public one.
  In a route, neighbours that fold to the same parent become one step. With
  --via, a folded hop says "via statement" only if every hop it stands for did
  (hops inside one block aside).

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
import re
import struct
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

HELPER = re.compile(r"_|(eq|match|proof)_[0-9]+\Z")
STATEMENT, PROOF, BLOCK = "via statement", "via proof", "same block"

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

    # ------------------------------------------------------------- how used
    def _appears(self, name, roots):
        """Is the constant `name` used anywhere under these expressions?"""
        expr, lets = self.ix.f["expr.rows"], self.ix.f["let.rows"]
        seen, stack = set(), list(roots)
        while stack:
            e = stack.pop()
            if e in seen:
                continue
            seen.add(e)
            code, a, b, c = struct.unpack_from("<BIII", expr, 13 * e)
            kind = code & 15
            if kind == K_CONST:
                if a == name:
                    return True
            elif kind == K_APP or kind == K_LAM or kind == K_FORALL:
                stack += (b, a)
            elif kind == K_LET:
                stack += (struct.unpack_from("<II", lets, 8 * c)[0], b, a)
            elif kind == K_PROJ:
                if a == name:
                    return True
                stack.append(c)
            elif kind == K_MDATA:
                stack.append(a)
        return False

    def how(self, used, user):
        """How the constant `used` is used by the constant `user` (name ids)."""
        d = self.decl_of[user]
        if self.decl_of[used] == d:
            return BLOCK
        kind, _, ty = self.ix.decl(d)[:3]
        types = [c[3] for c in self.ix.decl_consts(d)] if kind == INDUCTIVE else [ty]
        return STATEMENT if self._appears(used, types) else PROOF

    # -------------------------------------------------------------- folding
    def parts(self, name):
        """[(name id of the prefix ending here, that last part), ...]"""
        out = []
        while name:
            kind, pre, num = self.ix.name(name)
            out.append((name, self.ix.name_part(name).decode("utf-8") if kind == 1 else num))
            name = pre
        return out[::-1]

    def public_ids(self):
        """{dotted name: name id} for every constant the export defines."""
        if not hasattr(self, "_ids"):
            self._ids = {self.ix.name_full(n): n for n in self.decl_of}
        return self._ids

    def parent(self, name):
        """The name id `name` folds into (itself if it is not a helper)."""
        parts = self.parts(name)
        start = 0                              # where the real name begins
        if parts and parts[0][1] == "_private":
            for k, (_, part) in enumerate(parts):
                if part == 0:                  # the numeric part ending the marking
                    start = k + 1
                    break
        first = next((k for k in range(start, len(parts))
                      if isinstance(parts[k][1], str) and HELPER.match(parts[k][1])), None)
        if first is None:
            return name
        for k in range(first - 1, start - 1, -1):
            if parts[k][0] in self.decl_of:    # same module, or plain public
                return parts[k][0]
        if start:
            for k in range(first - 1, start - 1, -1):
                public = ".".join(str(p) for _, p in parts[start:k + 1])
                if public in self.public_ids():
                    return self.public_ids()[public]
        return name

    # -------------------------------------------------------------- answers
    def text(self, name):
        return self.ix.name_full(name)

    def needed(self, fold=False):
        """[(name, kind, hops)] for every declaration the top needs, nearest first.
        An inductive block is listed under its first type."""
        out = []
        for d, hops in self.depth.items():
            if d != self.top:
                kind, name = self.ix.decl(d)[:2]
                if fold:                       # one row per parent, at its fewest hops
                    name = self.parent(name)
                    if self.decl_of[name] == self.top:
                        continue
                    kind = self.ix.decl(self.decl_of[name])[0]
                out.append((self.text(name), IR.DECL_KINDS[kind], hops))
        out.sort(key=lambda x: (x[2], x[0]))
        if fold:
            first = {}
            for row in out:
                first.setdefault(row[0], row)
            out = list(first.values())
        return out

    def route(self, piece, via=False, fold=False):
        """[piece, ..., top] where each name is used by the next, or None.
        With via, (that list, [how each hop is used])."""
        ids = self.route_ids(piece)
        if ids is None:
            return None
        hows = [self.how(a, b) if via else None for a, b in zip(ids, ids[1:])]
        if fold:
            ids, hows = self.fold_route(ids, hows)
        names = [self.text(n) for n in ids]
        return (names, hows) if via else names

    def fold_route(self, ids, hows):
        """Join neighbours that fold to the same name. A joined hop stands for the
        hop into the group and the hops inside it."""
        folded = [self.parent(n) for n in ids]
        groups = [[0]]
        for k in range(1, len(ids)):
            if folded[k] == folded[k - 1]:
                groups[-1].append(k)
            else:
                groups.append([k])
        out_hows = []
        for g in groups[1:]:
            stands_for = [hows[k - 1] for k in g]
            if stands_for[0] is None:
                out_hows.append(None)
                continue
            real = [h for h in stands_for if h != BLOCK]
            out_hows.append(BLOCK if not real else PROOF if PROOF in real else STATEMENT)
        return [folded[g[0]] for g in groups], out_hows

    def route_ids(self, piece):
        """The route as name ids, or None."""
        name = self.constant(piece)
        d = self.decl_of[name]
        if d not in self.depth:
            return None
        if d == self.top:
            return [name] if name == self.top_name else [name, self.top_name]
        # a name no outside declaration uses comes in with its block
        hop = name if name in self.first_user else self.entry[d]
        out = [name] if hop == name else [name, hop]
        while True:
            user = self.first_user[hop]
            hop = self.entry[user]
            out.append(hop)
            if user == self.top:
                return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("top")
    ap.add_argument("pieces", nargs="*")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--via", action="store_true")
    ap.add_argument("--fold", action="store_true")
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
        routes = {x: p.route(x, a.via, a.fold) for x in a.pieces}
    except NotFound as e:
        sys.stderr.write("NOT FOUND: %s\n" % e)
        return 2
    undefined = sorted(p.text(n) for n in p.undefined)
    if a.json:
        out = {"top": a.top, "undefined": undefined}
        if a.pieces:
            if a.via:
                out["routes"] = {x: r if r is None else {"route": r[0], "via": r[1]}
                                 for x, r in routes.items()}
            else:
                out["routes"] = routes
        else:
            out["needed"] = [{"name": n, "kind": k, "hops": h} for n, k, h in p.needed(a.fold)]
        print(json.dumps(out, ensure_ascii=False, sort_keys=True))
    elif a.pieces:
        for x, r in routes.items():
            hows = None
            if r is not None and a.via:
                r, hows = r
            if r is None:
                print("%s: not needed by %s" % (x, a.top))
            elif len(r) == 1:
                print("%s: %s" % (x, "folds into the top" if a.fold else "is the top"))
            else:
                print("%s: needed; route to the top (each is used by the next):" % x)
                if hows is None:
                    print("  " + "\n  -> ".join(r))
                else:
                    print("  " + r[0])
                    for how, user in zip(hows, r[1:]):
                        print("  -> %s   [%s]" % (user, how))
    else:
        need = p.needed(a.fold)
        print("%s needs %d declarations (hops, kind, name):" % (a.top, len(need)))
        for n, k, h in need:
            print("%4d  %-9s %s" % (h, k, n))
    if undefined:
        sys.stderr.write("WARNING: used but not defined in this export: %s\n" % ", ".join(undefined))
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
