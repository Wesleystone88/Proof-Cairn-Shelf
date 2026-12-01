#!/usr/bin/env python3
"""The spine of a proof: which declarations whole regions of it hang from.

    python -I tools/spine.py INDEX TOP [--json OUT.json] [--md OUT.md] [--top-n 20] [--tree]
    python -I tools/spine.py INDEX TOP --brute-force [--limit N]

Written 2026-11-30 from FRAMEWORK.md Addendum 6 (gap 1) by Claude in chat;
changed the same day by Claude Code after a review by Codex (brute force deletes
the top and takes the largest regions first under --limit; every child of the top
is reported; folded lists). Tested on synthetic graphs, tiny exports and
samples/translator/euclid-cone.ndjson (tests/check_spine.py).

THE PICTURE. Every route from the top down to a declaration passes through
certain declarations. Those are its dominators. A declaration's REGION is
everything it dominates, including itself: the part of the proof that exists
only to serve it. Drawn as a tree (the dominator tree), the regions nest. The
top's children in that tree split the whole proof into separate regions, and
their sizes add up to exactly the number of declarations the top reaches.

THE GRAPH is the one tools/path_find.py walks: one node per declaration line
(an inductive block is one node), and an edge "A uses B" when B's name appears
as a constant in A's type or value, or A projects a field out of structure B.
For an inductive block, the types of its constants and its recursor rules are
walked. Number and string literals are not counted as uses of Nat or String.

THE METHOD. On the real export, every declaration uses only earlier lines
(STAGE3B.md). So reading the declarations from the top towards the start of
the file, a declaration has been passed by everyone who uses it before its own
turn comes. Each declaration's immediate dominator is the meeting point, in the
tree built so far, of everyone who uses it (Cooper, Harvey and Kennedy's
"intersect"). One pass finds every node; no iteration is needed. If a use ever
points forward, the tool stops and says so rather than guess.

Each declaration's direct uses are found with a fresh walk of its own
expressions. Unlike path_find.py, shared subterms are NOT skipped across
declarations, because every user of a declaration matters here, not only the
first. That makes this slower than path_find.py on the same index.

--brute-force checks the tree against the definition. For every node d, the top
included, it deletes d, walks again from the top, and checks that the
declarations no longer reached are exactly d's region. With --limit N it does
this only for the N nodes with the LARGEST regions below the top, and says so.
It also checks that the reached set equals path_find.py's. The --json and --md
files are written only after every requested check has passed; if one
disagrees, nothing is written (a file already at that path is left as it was).

SHARES are of the declarations reached, not counting the top.

FOLDED lists group helper names with their parents, using the rule of
tools/path_find_readable.py (--fold). A group's region is the UNION of its
members' regions, each declaration counted once (nested regions overlap, so
sizes are never simply added). Groups can overlap one another: folded sizes do
not add up to the total. The top is in no group; its own helpers form a group
under its name.

Standard library only; reads the index through tools/index_read.py.
"""
import argparse
import json
import os
import struct
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA = 2, 3, 4, 5, 6, 7, 8
INDUCTIVE = 5


class ForwardUse(Exception):
    pass


# ------------------------------------------------------------------ the core
def dominators(top, order, uses):
    """Immediate dominators of a graph whose uses only point to later items of
    `order`, which starts at `top`.

    order: the nodes in an order where every user comes before what it uses
           (it may list nodes the top never reaches; they are skipped)
    uses:  node -> iterable of the nodes it uses directly
    Returns (idom, depth, reached_in_order). idom[top] is None.
    """
    idom, depth = {top: None}, {top: 0}
    position = {n: k for k, n in enumerate(order)}
    reached = []
    for u in order:
        if u not in idom:
            continue                            # the top never reaches u
        if u != top:
            depth[u] = depth[idom[u]] + 1       # final: every user of u came first
        reached.append(u)
        for v in uses(u):
            if v == u:
                continue
            if position.get(v, -1) <= position[u]:
                raise ForwardUse("%r uses %r, which does not come after it" % (u, v))
            if v not in idom:
                idom[v] = u
            else:
                idom[v] = intersect(idom[v], u, idom, depth)
    return idom, depth, reached


def intersect(a, b, idom, depth):
    while a != b:
        while depth[a] > depth[b]:
            a = idom[a]
        while depth[b] > depth[a]:
            b = idom[b]
        if a != b:
            a, b = idom[a], idom[b]
    return a


def region_sizes(idom, reached):
    """{node: size of its region, itself included}. Children come after parents
    in `reached`, so walking it backwards adds each child into its parent."""
    size = {n: 1 for n in reached}
    for n in reversed(reached):
        p = idom[n]
        if p is not None:
            size[p] += size[n]
    return size


# ------------------------------------------------------------ on an index
class IndexGraph:
    """path_find.py's graph, with every user of every declaration kept."""

    def __init__(self, ix):
        self.ix = ix
        self.expr = ix.f["expr.rows"]
        self.lets = ix.f["let.rows"]
        self.decl_of = {}
        for d in range(ix.counts["decl"]):
            for name, _, _, _ in ix.decl_consts(d):
                self.decl_of[name] = d
        self.undefined = set()

    def roots(self, d):
        kind, _, ty, value = self.ix.decl(d)[:4]
        if kind == INDUCTIVE:
            return ([c[3] for c in self.ix.decl_consts(d)]
                    + [r[3] for r in self.ix.decl_rules(d)])
        return [ty] if value == IR.NONE else [ty, value]

    def uses(self, d):
        found, seen = set(), set()
        stack = self.roots(d)[::-1]
        unpack = struct.Struct("<BIII").unpack_from
        while stack:
            e = stack.pop()
            if e in seen:
                continue
            seen.add(e)
            code, a, b, c = unpack(self.expr, 13 * e)
            kind = code & 15
            if kind == K_CONST or kind == K_PROJ:
                t = self.decl_of.get(a)
                if t is None:
                    self.undefined.add(a)
                elif t != d:
                    found.add(t)
                if kind == K_PROJ:
                    stack.append(c)
            elif kind == K_APP or kind == K_LAM or kind == K_FORALL:
                stack += (b, a)
            elif kind == K_LET:
                stack += (struct.unpack_from("<II", self.lets, 8 * c)[0], b, a)
            elif kind == K_MDATA:
                stack.append(a)
        return found

    def top_decl(self, full):
        i = self.ix.find_name(full)
        if i is None or i not in self.decl_of:
            raise SystemExit("the index defines no declaration named %r" % full)
        return self.decl_of[i]

    def name(self, d):
        return self.ix.name_full(self.ix.decl(d)[1])

    def kind(self, d):
        return IR.DECL_KINDS[self.ix.decl(d)[0]]


def spine(ix, top_full, keep=False):
    """keep=True keeps every node's uses in memory (for --brute-force only)."""
    g = IndexGraph(ix)
    top = g.top_decl(top_full)
    cache = {}

    def uses(d):
        if not keep:
            return g.uses(d)
        if d not in cache:
            cache[d] = g.uses(d)
        return cache[d]

    # every use points to an earlier line, so the top down to 0 is a valid order
    idom, depth, reached = dominators(top, range(top, -1, -1), uses)
    return g, top, idom, depth, reached, cache


def reach(top, uses, without=None):
    if without is not None and without == top:
        return set()
    seen, stack = {top}, [top]
    while stack:
        u = stack.pop()
        for v in uses(u):
            if v != without and v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def to_delete(g, top, idom, reached, limit=None):
    """Every node, the top included; or the `limit` largest regions below the top."""
    if limit is None:
        return list(reached)
    size = region_sizes(idom, reached)
    name = g.name if g is not None else (lambda n: n)
    return sorted((n for n in reached if n != top), key=lambda n: (-size[n], name(n)))[:limit]


def brute_force(g, top, idom, reached, uses, limit=None):
    """[(node, expected region, found unreached)] for every checked node that disagrees."""
    children = {}
    for n in reached:
        if idom[n] is not None:
            children.setdefault(idom[n], []).append(n)

    def region(n):
        out, stack = set(), [n]
        while stack:
            x = stack.pop()
            out.add(x)
            stack += children.get(x, [])
        return out

    everything = set(reached)
    bad = []
    for d in to_delete(g, top, idom, reached, limit):
        lost = everything - reach(top, uses, without=d)
        if lost != region(d):
            bad.append((d, region(d), lost))
    return bad


# ----------------------------------------------------------------- folding
def folder_of(g, reached):
    """{node: the name of the group it folds into}."""
    ix = getattr(g, "ix", None)
    if not hasattr(g, "decl_of"):
        return {n: g.name(n) for n in reached}
    import path_find_readable as PR
    p = PR.Paths.__new__(PR.Paths)              # its folding rule, without its walk
    p.ix, p.decl_of = ix, g.decl_of
    return {n: ix.name_full(p.parent(ix.decl(n)[1])) for n in reached}


def folded_regions(top, idom, reached, group, size):
    """{group: (size of the union of its members' regions, members)}."""
    children = {}
    for n in reached:
        if n != top:
            children.setdefault(idom[n], []).append(n)
    union, members, active = {}, {}, {}
    stack = [(n, False) for n in children.get(top, [])]
    while stack:
        n, leaving = stack.pop()
        key = group[n]
        if leaving:
            active[key] -= 1
            continue
        members[key] = members.get(key, 0) + 1
        if not active.get(key):                 # no ancestor in the same group
            union[key] = union.get(key, 0) + size[n]
        active[key] = active.get(key, 0) + 1
        stack.append((n, True))
        stack += [(c, False) for c in children.get(n, [])]
    return {k: (union[k], members[k]) for k in union}


# ------------------------------------------------------------------ report
def summary(g, top, idom, depth, reached, top_n):
    size = region_sizes(idom, reached)
    total = len(reached) - 1
    kids = sorted((n for n in reached if idom[n] == top), key=lambda n: (-size[n], g.name(n)))
    biggest = sorted((n for n in reached if n != top), key=lambda n: (-size[n], g.name(n)))[:top_n]
    group = folder_of(g, reached)
    folded = folded_regions(top, idom, reached, group, size)
    frow = lambda k: {"name": k, "region": folded[k][0], "members": folded[k][1],  # noqa: E731
                      "share": folded[k][0] / total if total else 0.0}
    by_size = lambda k: (-folded[k][0], k)  # noqa: E731
    row = lambda n: {"name": g.name(n), "kind": g.kind(n), "region": size[n],  # noqa: E731
                     "share": size[n] / total if total else 0.0, "spine_depth": depth[n]}
    return {
        "top": g.name(top),
        "fingerprint": g.ix.fingerprint,
        "reached_not_counting_top": total,
        "top_children": len(kids),
        "top_children_regions_sum": sum(size[n] for n in kids),
        "spine_depth": max(depth.values()),
        "children_of_top": [row(n) for n in kids],
        "largest_regions": [row(n) for n in biggest],
        "folded_children_of_top": [frow(k) for k in sorted({group[n] for n in kids}, key=by_size)],
        "folded_largest_regions": [frow(k) for k in sorted(folded, key=by_size)[:top_n]],
        "undefined": sorted(g.ix.name_full(n) for n in g.undefined),
    }


def markdown(s):
    out = ["# Spine of `%s`" % s["top"], "",
           "Made by `tools/spine.py`. Index `%s...`." % s["fingerprint"][:16], "",
           "| | |", "|---|---|",
           "| Declarations reached, not counting the top | %s |" % format(s["reached_not_counting_top"], ","),
           "| Children of the top in the spine | %s |" % format(s["top_children"], ","),
           "| Their regions add up to | %s |" % format(s["top_children_regions_sum"], ","),
           "| Depth of the spine | %d |" % s["spine_depth"],
           "| Names used but not defined in the export | %s |"
           % (", ".join("`%s`" % n for n in s["undefined"]) or "none"), "",
           "A declaration's **region** is itself and everything only it leads to. Shares are of the "
           "declarations reached, not counting the top.", ""]

    def plain(title, rows):
        return ["## %s" % title, "", "| Region | Share | Spine depth | Kind | Name |", "|---|---|---|---|---|"] + [
            "| %s | %.2f%% | %d | %s | `%s` |" % (format(r["region"], ","), 100 * r["share"],
                                                  r["spine_depth"], r["kind"], r["name"]) for r in rows] + [""]

    def folded(title, rows):
        return ["## %s" % title, "", "| Region (union) | Share | Members | Name |", "|---|---|---|---|"] + [
            "| %s | %.2f%% | %d | `%s` |" % (format(r["region"], ","), 100 * r["share"], r["members"],
                                             r["name"]) for r in rows] + [""]

    out += plain("Children of the top", s["children_of_top"])
    out += plain("Largest regions", s["largest_regions"])
    out += ["Folded: helper names grouped with their parents. A group's region is the union of its "
            "members' regions, so folded sizes do not add up.", ""]
    out += folded("Children of the top, folded", s["folded_children_of_top"])
    out += folded("Largest regions, folded", s["folded_largest_regions"])
    return "\n".join(out)


def tree(g, top, idom, reached):
    """The spine as an indented list, larger regions first."""
    size = region_sizes(idom, reached)
    children = {}
    for n in reached:
        if n != top:
            children.setdefault(idom[n], []).append(n)
    out = ["## The spine, drawn", "", "Indented under the declaration it hangs from; the number is its "
           "region's size.", ""]
    stack = [(top, 0)]
    while stack:
        n, depth = stack.pop()
        out.append("%s- `%s` (%d)" % ("  " * depth, g.name(n), size[n]))
        kids = sorted(children.get(n, []), key=lambda c: (-size[c], g.name(c)))
        stack += [(c, depth + 1) for c in reversed(kids)]
    return "\n".join(out) + "\n"


def publish(files):
    """[(path, text)]: each is written beside its target first, then moved into place."""
    for path, text in files:
        with open(path + ".part", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    for path, _ in files:
        os.replace(path + ".part", path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("top")
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--top-n", type=int, default=20)
    ap.add_argument("--tree", action="store_true", help="add the spine as an indented list to --md")
    ap.add_argument("--brute-force", action="store_true")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    t0 = time.time()
    ix = IR.Index(a.index)
    try:
        g, top, idom, depth, reached, cache = spine(ix, a.top, keep=a.brute_force)
    except ForwardUse as e:
        sys.stderr.write("FORWARD USE: %s\n" % e)
        return 2
    s = summary(g, top, idom, depth, reached, a.top_n)
    s["seconds"] = round(time.time() - t0, 1)
    if s["top_children_regions_sum"] != s["reached_not_counting_top"]:
        sys.stderr.write("INTERNAL ERROR: the top's regions do not add up\n")
        return 3
    reports = []                                # written only once every check has passed
    if a.json:
        reports.append((a.json, json.dumps(s, ensure_ascii=False, sort_keys=True, indent=1)))
    if a.md:
        reports.append((a.md, markdown(s) + ("\n" + tree(g, top, idom, reached) if a.tree else "")))
    print("%s: %d reached, %d children of the top, spine depth %d, %.1f s"
          % (s["top"], s["reached_not_counting_top"], s["top_children"], s["spine_depth"], s["seconds"]))
    for r in s["largest_regions"][:10]:
        print("  %9s  %6.2f%%  %s" % (format(r["region"], ","), 100 * r["share"], r["name"]))
    if a.brute_force:
        import path_find as PF
        same = set(reached) == set(PF.Paths(ix, a.top).depth)
        print("reached set equals path_find.py's: %s" % ("yes" if same else "NO"))
        bad = brute_force(g, top, idom, reached, lambda d: cache[d] if d in cache else g.uses(d), a.limit)
        checked = len(to_delete(g, top, idom, reached, a.limit))
        scope = ("all %d nodes, the top included" % checked if a.limit is None
                 else "only the %d largest regions below the top" % checked)
        print("brute force, %s: %s" % (scope, "every node checked matches" if not bad
                                       else "%d DISAGREE" % len(bad)))
        for d, want, got in bad[:5]:
            print("  %s: region %d, lost %d" % (g.name(d), len(want), len(got)))
        if bad or not same:
            if reports:
                print("a check disagrees: no report written")
            return 1
    publish(reports)
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
