#!/usr/bin/env python3
"""What sits below one declaration of a saved spine tree.

    python -I tools/spine_below.py INDEX TREE.md NODE OUT.md [--list N] [--children ALL.tsv]

TREE.md is what tools/spine.py --md OUT --tree writes (the report followed by the
whole spine as an indented list). Writes: NODE's children in the spine with region
sizes and shares, largest first, with the name each folds into under
tools/path_find_readable.py's rule; the trunk (from NODE, the child with the
largest region, for as long as it holds at least half of its parent's region);
and, for the three levels below NODE, every region holding at least 1% of the
whole. "The whole" is the declarations reached, not counting the top.
Standard library only.
"""
import argparse
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR          # noqa: E402
import path_find_readable as PR  # noqa: E402
import spine as SP               # noqa: E402

LINE = re.compile(r"^((?:  )*)- `(.*)` \((\d+)\)$")
HEAD = "## The spine, drawn"


def read_tree(path):
    """(names, sizes, parents) in the file's order; node 0 is the top."""
    names, sizes, parents, stack = [], [], [], []
    drawn = False
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for raw in f:
            h.update(raw)
            line = raw.decode("utf-8").rstrip("\n")
            if not drawn:
                drawn = line == HEAD
                continue
            m = LINE.match(line)
            if not m:
                if names and line:
                    raise SystemExit("unreadable line in the tree: %r" % line[:100])
                continue
            depth = len(m.group(1)) // 2
            if depth > len(stack):
                raise SystemExit("the tree skips a level at %r" % line[:100])
            del stack[depth:]
            parents.append(stack[-1] if stack else None)
            stack.append(len(names))
            names.append(m.group(2))
            sizes.append(int(m.group(3)))
    return names, sizes, parents, h.hexdigest()


def share(n, of):
    """n of `of` as a percentage. The cutoffs are tested on the integers before anything is rounded;
    a share below 1% that two decimals would print as 1.00% is given to four, rounded down."""
    if 10000 * n < of:
        return "under 0.01%"
    text = "%.2f%%" % (100.0 * n / of)
    if 100 * n < of and text >= "0.99":
        t = n * 1000000 // of
        return "%d.%04d%% (below 1%%)" % (t // 10000, t % 10000)
    return text


def check_tree(sizes, parents):
    """Every region must be 1 plus its children's regions."""
    total = [1] * len(sizes)
    for i in range(len(sizes) - 1, 0, -1):
        total[parents[i]] += total[i]
    if total != sizes:
        raise SystemExit("the tree's sizes do not add up")


def folder(index_dir, wanted):
    """{printed name: the printed name it folds into}, for the names in `wanted`."""
    ix = IR.Index(index_dir, check=False)
    g = SP.IndexGraph(ix)
    p = PR.Paths.__new__(PR.Paths)
    p.ix, p.decl_of = ix, g.decl_of
    ids = {}
    for d in range(ix.counts["decl"]):
        n = ix.decl(d)[1]
        full = ix.name_full(n)
        if full in wanted:
            if full in ids:
                raise SystemExit("two declaration lines print as %s" % full)
            ids[full] = n
    missing = wanted - set(ids)
    if missing:
        raise SystemExit("not in the index: %s" % sorted(missing)[:5])
    out = {full: ix.name_full(p.parent(n)) for full, n in ids.items()}
    ix.close()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("index")
    ap.add_argument("tree")
    ap.add_argument("node")
    ap.add_argument("out")
    ap.add_argument("--children", help="write every child of NODE, with its region, to this file")
    ap.add_argument("--list", type=int, default=50, help="how many of NODE's children to list one by one")
    a = ap.parse_args(argv)
    names, sizes, parents, digest = read_tree(a.tree)
    check_tree(sizes, parents)
    whole = len(names) - 1
    found = [i for i, n in enumerate(names) if n == a.node]
    if len(found) != 1:
        raise SystemExit("%d nodes print as %s" % (len(found), a.node))
    node = found[0]
    children = {}
    for i in range(1, len(names)):
        children.setdefault(parents[i], []).append(i)
    order = lambda kids: sorted(kids, key=lambda i: (-sizes[i], names[i]))  # noqa: E731

    kids = order(children.get(node, []))
    trunk, at = [node], node
    while children.get(at):
        big = order(children[at])[0]
        if 2 * sizes[big] < sizes[at]:
            break
        trunk.append(big)
        at = big
    stopped = order(children.get(at, []))
    levels, row = [], [node]
    for _ in range(3):
        row = [c for p in row for c in children.get(p, [])]
        levels.append(order([c for c in row if 100 * sizes[c] >= whole]))

    shown = kids[:a.list]
    wanted = {names[i] for i in shown + trunk + [i for lv in levels for i in lv] + stopped[:1]}
    fold = folder(a.index, wanted)
    pct = share
    cell = lambda i: "`%s`" % names[i]  # noqa: E731
    into = lambda i: "`%s`" % fold[names[i]] if fold[names[i]] != names[i] else "(itself)"  # noqa: E731
    num = lambda n: format(n, ",")  # noqa: E731

    out = ["# Below `%s` in the spine of `%s`" % (a.node, names[0]), "",
           "**A region is structure, not a mathematical argument.** It says which declarations every route "
           "from the top to another declaration passes through. A large region is not by itself an important idea, and nothing here "
           "checks the mathematics.", "",
           "A declaration's region is itself and everything only it leads to. \"Whole\" is the %s declarations "
           "reached, not counting the top. \"Folds into\" is the parent a helper name belongs to under "
           "`tools/path_find_readable.py`'s rule." % num(whole), "",
           "Read from the saved tree (sha256 `%s`) by `tools/spine_below.py`. Every region in it equals 1 plus "
           "its children's regions." % digest, "",
           "`%s` holds %s declarations, %s of the whole." % (a.node, num(sizes[node]), pct(sizes[node], whole)), "",
           "## Its own children in the spine", "",
           "%s children; with `%s` itself their regions make up its %s." % (num(len(kids)), a.node, num(sizes[node])),
           ""]
    if len(kids) > len(shown):
        rest = kids[len(shown):]
        alone = sum(1 for i in kids if sizes[i] == 1)
        out += ["The %d largest are listed. The other %s hold %s declarations together, and the largest of them "
                "holds %s. Of all the children, %s have only themselves."
                % (len(shown), num(len(rest)), num(sum(sizes[i] for i in rest)), num(sizes[rest[0]]), num(alone)), ""]
    out += ["| Region | Of the whole | Of `%s` | Name | Folds into |" % a.node, "|---|---|---|---|---|"]
    out += ["| %s | %s | %s | %s | %s |" % (num(sizes[i]), pct(sizes[i], whole), pct(sizes[i], sizes[node]),
                                          cell(i), into(i)) for i in shown]

    out += ["", "## The trunk", "",
            "From `%s`, follow the child with the largest region while it holds at least half of its parent's "
            "region." % a.node, "",
            "| Step | Region | Of its parent | Of the whole | Name | Folds into |", "|---|---|---|---|---|---|"]
    for step, i in enumerate(trunk):
        out.append("| %d | %s | %s | %s | %s | %s |" % (
            step, num(sizes[i]), pct(sizes[i], sizes[parents[i]]), pct(sizes[i], whole), cell(i), into(i)))
    if stopped:
        i = stopped[0]
        out += ["", "It stops there: the largest of the %s children of `%s` is %s, with a region of %s, %s of "
                "its parent." % (num(len(stopped)), names[at], cell(i), num(sizes[i]), pct(sizes[i], sizes[at]))]
    else:
        out += ["", "It stops there: `%s` has no children." % names[at]]

    out += ["", "## Three levels below, every region of at least 1% of the whole", "",
            "Level 1 is the children of `%s`. Regions on one level do not overlap; a region contains the ones "
            "below it." % a.node, "",
            "| Level | Region | Of the whole | Name | Hangs from | Folds into |", "|---|---|---|---|---|---|"]
    for k, lv in enumerate(levels, 1):
        out += ["| %d | %s | %s | %s | %s | %s |" % (k, num(sizes[i]), pct(sizes[i], whole), cell(i),
                                                   cell(parents[i]), into(i)) for i in lv]
        if not lv:
            out.append("| %d | none | | | | |" % k)
    if a.children:
        with open(a.children, "w", encoding="utf-8", newline=chr(10)) as f:
            for row in [("region", "name")] + [(str(sizes[i]), names[i]) for i in kids]:
                print(*row, sep=chr(9), file=f)
        out += ["", "Every one of the %s children, with its region, is in [%s](%s)."
                % (num(len(kids)), os.path.basename(a.children), os.path.basename(a.children))]
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("%d nodes; %s has %d children; trunk of %d steps; levels %s"
          % (len(names), a.node, len(kids), len(trunk) - 1, [len(lv) for lv in levels]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
