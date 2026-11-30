#!/usr/bin/env python3
"""Check tools/closure_count.py on the Odd Ladder index.

    python -I tests/check_closure_count.py LADDER_INDEX

1. With one top (every Ladder.* constant and 60 others), the reached set and hop
   counts equal tools/path_find.py's.
2. With five tops, the reached set equals the union of path_find's five, and
   "reached by another top" equals what those five separate walks say.
"""
import os
import random
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import index_read as IR       # noqa: E402
import path_find as PF        # noqa: E402
import closure_count as CC    # noqa: E402


def main(folder):
    ix = IR.Index(folder)
    names = [ix.name_full(row[0]) for d in range(ix.counts["decl"]) for row in ix.decl_consts(d)]
    # each walk costs about a second, so not all constants: every Ladder.* one and a sample
    rng = random.Random(1)
    ours = [n for n in names if n.startswith("Ladder.")]
    picked = ours + rng.sample([n for n in names if not n.startswith("Ladder.")], 60)
    walks, wrong = {}, []
    for n in picked:
        p = walks[n] = PF.Paths(ix, n)
        c = CC.Closure(ix, [n])
        if c.depth != p.depth or c.undefined != p.undefined or c.tops_used:
            wrong.append(n)
    print("one top:   %d constants as the top (%d Ladder.*), %d differ from path_find"
          % (len(picked), len(ours), len(wrong)), flush=True)
    names = picked

    big = sorted(names, key=lambda n: -len(walks[n].depth))[:30]   # these often reach each other
    trials, bad, with_reach, without = 40, 0, 0, 0
    for t in range(trials):
        tops = rng.sample(big if t % 2 else names, 5)
        c = CC.Closure(ix, tops)
        union = set()
        for n in tops:
            union |= set(walks[n].depth)
        lines = {n: walks[n].top for n in tops}
        truth = {lines[n] for n in tops
                 if any(lines[n] in walks[m].depth for m in tops if lines[m] != lines[n])}
        bad += set(c.depth) != union or c.tops_used != truth
        with_reach += bool(truth)
        without += len(truth) < len(set(lines.values()))
    print("five tops: %d trials, %d differ (%d had a top reached by another, %d had one that was not)"
          % (trials, bad, with_reach, without))
    ok = not wrong and not bad
    print("OK" if ok else "FAILED")
    ix.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
