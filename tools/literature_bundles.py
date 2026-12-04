#!/usr/bin/env python3
"""Count the `_of_literature` theorems of an export and the ones that use their bundle.

    python -I tools/literature_bundles.py INDEX OUT.json [--tree SPINE_TREE.md]

Written 2 December 2026 by Claude Code for launch L1 (results/literature-bundles-prereg.md).
Counting rules are those of the pre-registration, not changed here:

  A literature theorem is a theorem whose name's last part ends in `_of_literature` and which
  has a binder whose type's head constant has the last name part `OpenLiteratureStatements`.
  It USES ITS BUNDLE if, following that binder through every declaration it is passed to as an
  argument (and on through their corresponding binders), some projection of it, a field, is
  reached. Also reported: how many mention the binder at all in their proof term.

HOW. For each such binder the theorem's value is walked with de Bruijn bookkeeping for the one
variable: the domains of the later leading lambdas and the body under them (the same in every
helper entered). A `proj` whose structure is exactly that variable reaches a field. A variable that is
exactly the j-th argument of an application whose head is a constant C flows into C: C's value
is walked the same way for its j-th binder (when C's value has fewer than j+1 lambdas, the
remaining arguments pass on to the head of what its body applies). Any other bare occurrence of
the variable (applied as a function, bound by a let, an argument of a non-constant head, an
argument of a constant with no value) is counted as ESCAPED and listed, not as a use. A theorem
with no field reached and something escaped is reported UNRESOLVED (uses_bundle null), never as
not using its bundle. A let alias is not followed: it escapes.
Standard library only.
"""
import argparse
import json
import os
import struct
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

K_BVAR, K_SORT, K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA = range(9)
NONE = IR.NONE
UNP = struct.Struct("<BIII").unpack_from
LETU = struct.Struct("<II").unpack_from


class Walker:
    def __init__(self, ix):
        self.ix = ix
        self.expr = ix.f["expr.rows"]
        self.lets = ix.f["let.rows"]
        self.decl_of = {}
        for d in range(ix.counts["decl"]):
            for c in ix.decl_consts(d):
                self.decl_of[c[0]] = d
        self.scan_memo = {}
        self.flow_memo = {}
        self.in_progress = set()

    def e(self, i):
        code, a, b, c = UNP(self.expr, 13 * i)
        return code & 15, code >> 4, a, b, c

    def strip(self, i):
        while True:
            k, _, a, _, _ = self.e(i)
            if k != K_MDATA:
                return i
            i = a

    def spine(self, i):
        """(head expression id, [argument ids]) of an application spine."""
        args = []
        i = self.strip(i)
        while True:
            k, _, a, b, _ = self.e(i)
            if k == K_APP:
                args.append(b)
                i = self.strip(a)
            else:
                return i, args[::-1]

    def lambdas(self, value):
        """([domain of each leading lambda], the body under them)."""
        domains, body = [], self.strip(value)
        while True:
            k, _, ta, tb, _ = self.e(body)
            if k != K_LAM:
                return domains, body
            domains.append(ta)
            body = self.strip(tb)

    def follow(self, value, j, via):
        """What happens to the variable bound by the j-th leading lambda of `value`: in the domains of
        the later leading lambdas (a dependent binder can name a field) and in the body. None when
        the value has no j-th lambda. Returns (fields, escaped, mention)."""
        domains, body = self.lambdas(value)
        n = len(domains)
        if j >= n:
            return None
        fields, esc, ment = set(), set(), False
        for i, term, k in [(i, domains[i], i - 1 - j) for i in range(j + 1, n)] + [(n, body, n - 1 - j)]:
            r = self.scan(term, k, via)
            fields.update(r[0])
            esc.update(r[1])
            ment = ment or r[2]
        return fields, esc, ment

    def value_of(self, name):
        d = self.decl_of.get(name)
        if d is None:
            return None, None
        row = self.ix.decl(d)
        if row[0] == 5 or row[3] == NONE:
            return d, None
        return d, row[3]

    def name_of_decl(self, d):
        return self.ix.name_full(self.ix.decl(d)[1])

    # result of a scan: (fields, escaped, mention) all frozensets/bools; fields are (via, struct, idx)
    def scan(self, i, k, via):
        key = (i, k, via)
        got = self.scan_memo.get(key)
        if got is not None:
            return got
        fields, esc, ment = set(), set(), False
        kind, flags, a, b, c = self.e(i)

        def merge(r):
            nonlocal ment
            fields.update(r[0]); esc.update(r[1]); ment = ment or r[2]

        if kind == K_BVAR:
            if a == k:
                ment = True
                esc.add("bare occurrence at the top of a scanned term")
        elif kind == K_APP:
            head, args = self.spine(i)
            hk, _, ha, _, _ = self.e(head)
            if hk == K_CONST:
                for j, arg in enumerate(args):
                    s = self.strip(arg)
                    sk, _, sa, _, _ = self.e(s)
                    if sk == K_BVAR and sa == k:
                        ment = True
                        r = self.flow(ha, j)
                        fields.update(r[0]); esc.update(r[1])
                    else:
                        merge(self.scan(arg, k, via))
            else:
                if hk == K_BVAR and ha == k:
                    ment = True
                    esc.add("the variable is applied as a function")
                else:
                    merge(self.scan(head, k, via))
                for arg in args:
                    s = self.strip(arg)
                    sk, _, sa, _, _ = self.e(s)
                    if sk == K_BVAR and sa == k:
                        ment = True
                        esc.add("passed to a head that is not a constant")
                    else:
                        merge(self.scan(arg, k, via))
        elif kind == K_LAM or kind == K_FORALL:
            merge(self.scan(a, k, via))
            merge(self.scan(b, k + 1, via))
        elif kind == K_LET:
            body = LETU(self.lets, 8 * c)[0]
            for sub, kk in ((a, k), (b, k), (body, k + 1)):
                s = self.strip(sub)
                sk, _, sa, _, _ = self.e(s)
                if sk == K_BVAR and sa == kk:
                    ment = True
                    esc.add("the variable is a let's type or value")
                else:
                    merge(self.scan(sub, kk, via))
        elif kind == K_PROJ:
            s = self.strip(c)
            sk, _, sa, _, _ = self.e(s)
            if sk == K_BVAR and sa == k:
                ment = True
                fields.add((via, self.ix.name_full(a), b))
            else:
                merge(self.scan(c, k, via))
        elif kind == K_MDATA:
            merge(self.scan(a, k, via))
        out = (frozenset(fields), frozenset(esc), ment)
        self.scan_memo[key] = out
        return out

    def flow(self, cname, j):
        """What happens to the j-th argument of constant `cname`: (fields, escaped)."""
        key = (cname, j)
        got = self.flow_memo.get(key)
        if got is not None:
            return got
        if key in self.in_progress:
            return (frozenset(), frozenset())
        self.in_progress.add(key)
        d, v = self.value_of(cname)
        fields, esc = set(), set()
        if d is None:
            esc.add("passed to %s, which the export does not define" % self.ix.name_full(cname))
        elif v is None:
            esc.add("passed to %s, which has no value (axiom, constructor, recursor, ...)"
                    % self.ix.name_full(cname))
        else:
            via = self.name_of_decl(d)
            r = self.follow(v, j, via)
            if r is not None:
                fields.update(r[0]); esc.update(r[1])
            else:
                domains, body = self.lambdas(v)
                n = len(domains)
                head, args = self.spine(body)
                hk, _, ha, _, _ = self.e(head)
                if hk == K_CONST:
                    r = self.flow(ha, len(args) + (j - n))
                    fields.update(r[0]); esc.update(r[1])
                else:
                    esc.add("%s takes %d binders and the argument was number %d" % (via, n, j))
        self.in_progress.discard(key)
        out = (frozenset(fields), frozenset(esc))
        self.flow_memo[key] = out
        return out


def literature_theorems(ix, w, any_name=False):
    found = []
    for d in range(ix.counts["decl"]):
        kind, nm, ty, value = ix.decl(d)[:4]
        if kind != 0:
            continue
        if not any_name and not ix.name_part(nm).endswith(b"_of_literature"):
            # the last part may be numeric; name_part is empty then, which does not end that way
            continue
        # binders of the type
        binders, t, idx = [], w.strip(ty), 0
        while True:
            k, _, a, b, _ = w.e(t)
            if k != K_FORALL:
                break
            head, _ = w.spine(a)
            hk, _, ha, _, _ = w.e(head)
            if hk == K_CONST and ix.name_part(ha) == b"OpenLiteratureStatements":
                binders.append(idx)
            idx += 1
            t = w.strip(b)
        found.append((d, binders, value))
    return found


def run(index, out, tree, any_name=False):
    ix = IR.Index(index, check=False)
    w = Walker(ix)
    result = {"index_fingerprint": ix.fingerprint, "theorems": []}
    suffix = []
    for d, binders, value in literature_theorems(ix, w, any_name):
        name = w.name_of_decl(d)
        suffix.append(name)
        if not binders:
            continue
        row = {"name": name, "binders": binders, "fields": [], "escaped": [], "mentions": False}
        if value == NONE:
            row["escaped"].append("no value")
        else:
            for b in binders:
                r = w.follow(value, b, name)
                if r is None:
                    row["escaped"].append("binder %d is not a lambda of the value" % b)
                    continue
                row["fields"] += [list(f) for f in r[0]]
                row["escaped"] += sorted(r[1])
                row["mentions"] = row["mentions"] or r[2]
        row["fields"] = sorted(map(list, {tuple(f) for f in row["fields"]}))
        # True: a field is reached. False: the flow was followed everywhere and none is.
        # None: UNRESOLVED, some occurrence could not be followed; never "no field used".
        row["uses_bundle"] = True if row["fields"] else (None if row["escaped"] else False)
        result["theorems"].append(row)
    result["names_ending_of_literature"] = len(suffix)
    result["names_ending_of_literature_list"] = sorted(suffix)
    if tree:
        wanted = {r["name"] for r in result["theorems"]}
        reached = {}
        with open(tree, encoding="utf-8") as f:
            for line in f:
                s = line.lstrip(" ")
                if not s.startswith("- `"):
                    continue
                name, _, rest = s[3:].rpartition("` (")
                if name in wanted:
                    reached[name] = {"region": int(rest.rstrip(")\n")), "depth": (len(line) - len(s)) // 2}
        result["spine"] = reached
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return result


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("index")
    ap.add_argument("out")
    ap.add_argument("--tree")
    ap.add_argument("--any-name", action="store_true",
                    help="descriptive variant: every theorem with a bundle binder, whatever its name")
    a = ap.parse_args(argv)
    box = {}

    def go():
        box["r"] = run(a.index, a.out, a.tree, a.any_name)

    sys.setrecursionlimit(100000)
    threading.stack_size(64 * 1024 * 1024)
    t = threading.Thread(target=go)
    t.start()
    t.join()
    r = box.get("r")
    if r is None:
        return 1
    th = r["theorems"]
    print("names ending _of_literature:", r["names_ending_of_literature"])
    print("literature theorems (with a bundle binder):", len(th))
    print("use the bundle:", sum(1 for x in th if x["uses_bundle"]))
    print("mention the binder:", sum(1 for x in th if x["mentions"]))
    print("unresolved (no field reached, but some occurrence not followed):",
          sum(1 for x in th if x["uses_bundle"] is None))
    return 0


if __name__ == "__main__":
    sys.exit(main())
