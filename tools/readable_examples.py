#!/usr/bin/env python3
"""Routes to riemannHypothesis, before and after folding, and how often it matters.

    python -I tools/readable_examples.py INDEX NEEDED.json.gz OUT.md

One walk. First the ten pieces fixed before any route was looked at: the three
axioms, riemannZeta, DirichletCharacter.LFunction and Nat; then, from the needed
list, the first plain name (not private, not a helper) at 8, 16, 24 and 32 hops.
Then counts over every needed name, and ten routes chosen BECAUSE folding
changes them: seven with a helper in the middle, at about 5, 10, ... 35 hops,
and three whose piece is itself a helper, at about 8, 16 and 24 hops; each time
the first such name in alphabetical order.
"""
import gzip
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR          # noqa: E402
import path_find_readable as PR  # noqa: E402

TOP = "riemannHypothesis"
FIXED = ["propext", "Classical.choice", "Quot.sound", "riemannZeta", "DirichletCharacter.LFunction", "Nat"]
DEPTHS = (8, 16, 24, 32)
MIDDLE = (5, 10, 15, 20, 25, 30, 35)
AT_START = (8, 16, 24)


def pick_fixed(needed):
    out = list(FIXED)
    for depth in DEPTHS:
        names = sorted(x["name"] for x in needed if x["hops"] == depth)
        out.append(next(n for n in names if not n.startswith("_private.")
                        and not any(PR.HELPER.match(part) for part in n.split("."))))
    return out


def chain(p, name):
    """Paths.route_ids for a name id."""
    d = p.decl_of[name]
    if d == p.top:
        return [name]
    hop = name if name in p.first_user else p.entry[d]
    out = [name] if hop == name else [name, hop]
    while True:
        user = p.first_user[hop]
        hop = p.entry[user]
        out.append(hop)
        if user == p.top:
            return out


def survey(p):
    """Every constant of every reached declaration."""
    parent = {}

    def fold(n):
        if n not in parent:
            parent[n] = p.parent(n)
        return parent[n]

    stats = {"constants": 0, "folding_away": 0, "routes_changed": 0, "helper_in_middle": 0,
             "routes_revisiting_a_name": 0}
    mid, start, kept = {}, {}, set()
    for d in p.depth:
        for const in p.ix.decl_consts(d):
            name = const[0]
            if d == p.top:
                continue
            stats["constants"] += 1
            away = fold(name) != name
            stats["folding_away"] += away
            kept.add(fold(name))
            ids = chain(p, name)
            folded = [fold(n) for n in ids]
            joined = [n for k, n in enumerate(folded) if k == 0 or n != folded[k - 1]]
            middle = any(fold(n) != n for n in ids[1:])
            stats["helper_in_middle"] += middle
            stats["routes_changed"] += away or middle
            stats["routes_revisiting_a_name"] += len(set(joined)) < len(joined)
            hops = len(ids) - 1
            if middle and not away and hops in MIDDLE:
                mid.setdefault(hops, []).append(name)
            if away and hops in AT_START:
                start.setdefault(hops, []).append(name)
    stats["names_after_folding"] = len(kept)
    first = lambda table, h: min(p.text(n) for n in table[h]) if h in table else None  # noqa: E731
    chosen = [first(mid, h) for h in MIDDLE] + [first(start, h) for h in AT_START]
    return stats, [c for c in chosen if c is not None]


def block(names, hows):
    return ["```text", names[0]] + ["  -> %s   [%s]" % (n, h) for n, h in zip(names[1:], hows)] + ["```"]


def show(out, k, piece, before, after):
    out += ["", "### %d. `%s`" % (k, piece), "", "**Before** (%d hops)" % (len(before[0]) - 1), ""]
    out += block(*before)
    if after == before:
        out += ["", "**After:** nothing to fold."]
    else:
        out += ["", "**After folding** (%d steps)" % (len(after[0]) - 1), ""] + block(*after)


def table(results):
    out = ["| Piece | Hops before | Steps after folding | Hops via statement (before) | Via proof (before) |",
           "|---|---|---|---|---|"]
    for piece, before, after in results:
        out.append("| `%s` | %d | %d | %d | %d |" % (
            piece, len(before[0]) - 1, len(after[0]) - 1,
            before[1].count(PR.STATEMENT), before[1].count(PR.PROOF)))
    return out


def main(argv):
    index, needed_path, out_path = argv
    with gzip.open(needed_path, "rb") as f:
        needed = json.loads(f.read().decode("utf-8"))["needed"]
    ix = IR.Index(index)
    p = PR.Paths(ix, TOP)
    both = lambda pieces: [(x, p.route(x, via=True), p.route(x, via=True, fold=True)) for x in pieces]  # noqa: E731
    fixed = both(pick_fixed(needed))
    stats, chosen = survey(p)
    folded = both(chosen)
    n = lambda k: format(stats[k], ",")  # noqa: E731

    out = ["# Routes to `%s`, before and after folding" % TOP, "",
           "Made by `tools/readable_examples.py` with `tools/path_find_readable.py` (its docstring has the "
           "rules for `via statement`, `via proof` and folding). Index `%s...`." % ix.fingerprint[:16], "",
           "Read downwards: each name is used by the next. A route is the finder's one **shortest** "
           "route; others may exist. `via proof` means the name is only in the next one's body (for a "
           "definition that is its value, not a proof).", "",
           "## How often folding matters", "", "| Over every constant the top needs | |", "|---|---|",
           "| Constants | %s |" % n("constants"),
           "| Names left after folding | %s |" % n("names_after_folding"),
           "| Constants that fold into a parent | %s |" % n("folding_away"),
           "| Routes that folding changes | %s |" % n("routes_changed"),
           "| Routes with a helper somewhere after the first name | %s |" % n("helper_in_middle"),
           "| Folded routes that visit one name twice | %s |" % n("routes_revisiting_a_name"),
           "", "## Ten routes that folding changes", "",
           "**Chosen for having something to fold**, so they are not typical: seven with a helper in "
           "the middle and three starting at one (the rule is in the script's docstring).", ""]
    out += table(folded)
    for k, row in enumerate(folded, 1):
        show(out, k, *row)
    out += ["", "## The ten fixed in advance", "",
            "Picked before any route was looked at: the three axioms, `riemannZeta`, "
            "`DirichletCharacter.LFunction`, `Nat`, and the first plain name at 8, 16, 24 and 32 hops. "
            "%s" % ("**None of these routes has a helper in it**, so folding changes none of them."
                    if all(b == a for _, b, a in fixed) else ""), ""]
    out += table(fixed)
    for k, row in enumerate(fixed, 1):
        show(out, k, *row)
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode("utf-8"))
    print(json.dumps(stats))
    print("chosen: %s" % chosen)
    ix.close()


if __name__ == "__main__":
    main(sys.argv[1:])
