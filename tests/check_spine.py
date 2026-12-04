#!/usr/bin/env python3
"""Check tools/spine.py.

    python -I tests/check_spine.py

A. Random graphs: 300 graphs of 2 to 60 nodes where every use points to a later
   node. The dominator tree from spine.dominators must agree, node by node, with
   the definition, checked by deleting each node and walking again.
B. samples/translator/euclid-cone.ndjson: index it, run the spine from
   Sample.exists_prime_above, and run the same brute-force check plus a
   comparison with path_find.py's reached set.
C. Inputs from Codex's review (2026-11-30): a limited check must delete the
   LARGEST regions; a full check must delete the top too; every child of the
   top must be reported, and again with helper names folded.
C also holds the chain and diamond graphs of Codex's review C23, line 17: the immediate dominator of v is
the nearest dominator of v other than v itself, on every route from the top TO v.
D. Two declarations sharing one expression: the direct uses, written by hand.
E. No report is published when a requested check fails: neither JSON nor
   Markdown is written if the deletion check or the comparison with path_find.py
   disagrees (Codex's second review).
Neither touches the Odd Ladder or the RH export (FRAMEWORK.md Addendum 6).
"""
import os
import random
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import spine as SP  # noqa: E402


def random_graphs(count=300, seed=20261130):
    rnd = random.Random(seed)
    bad = 0
    for _ in range(count):
        n = rnd.randint(2, 60)
        p = rnd.uniform(0.02, 0.4)
        edges = {u: {v for v in range(u + 1, n) if rnd.random() < p} for u in range(n)}
        uses = lambda u: edges[u]  # noqa: E731
        idom, depth, reached = SP.dominators(0, range(n), uses)
        if SP.brute_force(None, 0, idom, reached, uses):
            bad += 1
        size = SP.region_sizes(idom, reached)
        if sum(size[k] for k in reached if idom[k] == 0) != len(reached) - 1:
            bad += 1
    return bad


def euclid():
    out = tempfile.mkdtemp()
    try:
        ix = os.path.join(out, "ix")
        subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                        "--export", os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson"),
                        "--out", ix], check=True, capture_output=True)
        r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "spine.py"), ix,
                            "Sample.exists_prime_above", "--brute-force"], capture_output=True, text=True)
        print(r.stdout.strip())
        return r.returncode == 0
    finally:
        shutil.rmtree(out)


class Names:
    """What summary() asks of a graph, for hand-made ones."""

    class ix:
        fingerprint = "0" * 64

    undefined = set()

    def name(self, n):
        return n

    def kind(self, n):
        return "def"


def deletions(top, idom, reached, uses, limit):
    """The nodes brute_force deletes, and what each deletion loses."""
    real, seen = SP.reach, []

    def spy(top_, uses_, without=None):
        out = real(top_, uses_, without)
        seen.append((without, set(reached) - out))
        return out

    SP.reach = spy
    try:
        bad = SP.brute_force(Names(), top, idom, reached, uses, limit)
    finally:
        SP.reach = real
    return bad, seen


def check(label, good):
    print("%s  %s" % ("PASS" if good else "FAIL", label))
    return good


def largest_first():
    edges = {"T": ["A", "B", "C", "D"], "D": ["E"], "E": ["F"], "F": ["G"]}
    uses = lambda u: edges.get(u, [])  # noqa: E731
    idom, depth, reached = SP.dominators("T", ["T", "A", "B", "C", "D", "E", "F", "G"], uses)
    bad, seen = deletions("T", idom, reached, uses, 3)
    ok = check("C. a limit of 3 deletes the three largest regions (D, E, F)",
               not bad and [d for d, _ in seen] == ["D", "E", "F"]
               and [lost for _, lost in seen] == [{"D", "E", "F", "G"}, {"E", "F", "G"}, {"F", "G"}])
    s = SP.summary(Names(), "T", idom, depth, reached, 3)
    return ok & check("C. shares are of the 7 reached, not counting the top",
                      s["reached_not_counting_top"] == 7 and abs(s["largest_regions"][0]["share"] - 4 / 7) < 1e-12)


def top_alone():
    uses = lambda u: []  # noqa: E731
    idom, depth, reached = SP.dominators("T", ["T"], uses)
    bad, seen = deletions("T", idom, reached, uses, None)
    return check("C. a full check deletes the top too, and nothing is left reached",
                 not bad and seen == [("T", {"T"})])


def tiny_export(path, nodes):
    """nodes: [(name, [names it uses])] in file order, each an axiom whose type
    applies the constants it uses. A name with a dot becomes two name parts."""
    meta = open(os.path.join(REPO, "samples", "translator", "sample0-two-plus-three",
                             "two_plus_three.ndjson"), "rb").read().split(b"\n")[0].decode()
    lines, ids, consts, exprs = [meta], {"": 0}, {}, [0]

    def name(full):
        if full not in ids:
            pre, _, last = full.rpartition(".")
            parent = name(pre) if pre else 0
            ids[full] = len(ids)
            lines.append('{"in":%d,"str":{"pre":%d,"str":"%s"}}' % (ids[full], parent, last))
        return ids[full]

    def expr(body):
        i = exprs[0]
        exprs[0] += 1
        lines.append(body(i))
        return i

    lines.append('{"il":1,"succ":0}')
    sort = None
    for who, used in nodes:
        n = name(who)
        if sort is None:
            sort = expr(lambda i: '{"ie":%d,"sort":1}' % i)
        e = None
        for u in used:
            if u not in consts:                      # one expression per constant, shared
                consts[u] = expr(lambda i, u=u: '{"const":{"name":%d,"us":[]},"ie":%d}' % (name(u), i))
            e = consts[u] if e is None else expr(
                lambda i, a=e, b=consts[u]: '{"app":{"arg":%d,"fn":%d},"ie":%d}' % (b, a, i))
        lines.append('{"axiom":{"isUnsafe":false,"levelParams":[],"name":%d,"type":%d}}'
                     % (n, sort if e is None else e))
    with open(path, "wb") as f:
        f.write(("\n".join(lines) + "\n").encode())


def on_index(nodes, fn):
    out = tempfile.mkdtemp()
    try:
        src, ix = os.path.join(out, "x.ndjson"), os.path.join(out, "ix")
        tiny_export(src, nodes)
        subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                        "--export", src, "--out", ix], check=True, capture_output=True)
        index = SP.IR.Index(ix)
        try:
            return fn(index)
        finally:
            index.close()
    finally:
        shutil.rmtree(out)


def children_and_folding():
    nodes = [("X", []), ("D", ["X"]), ("D._proof_1", []), ("E", []), ("T", ["D", "D._proof_1", "E"])]

    def run(ix):
        g, top, idom, depth, reached, _ = SP.spine(ix, "T")
        return SP.summary(g, top, idom, depth, reached, 1)

    s = on_index(nodes, run)
    ok = check("C. every child of the top is reported, whatever --top-n is",
               sorted(r["name"] for r in s["children_of_top"]) == ["D", "D._proof_1", "E"])
    folded = {r["name"]: r["region"] for r in s.get("folded_children_of_top", [])}
    ok &= check("C. folded: D._proof_1 joins D (region 3 of D, X and the helper); E stays 1",
                folded == {"D": 3, "E": 1})
    big = s.get("folded_largest_regions", [])
    return ok & check("C. folded largest region is D with 3", bool(big) and (big[0]["name"], big[0]["region"]) == ("D", 3))


def shared_expression():
    nodes = [("X", []), ("A", ["X"]), ("B", ["X"]), ("T", ["A", "B"])]

    def run(ix):
        g, top, idom, depth, reached, _ = SP.spine(ix, "T")
        edges = {g.name(d): sorted(g.name(u) for u in g.uses(d)) for d in reached}
        return edges, {g.name(n): (None if idom[n] is None else g.name(idom[n])) for n in reached}

    edges, idom = on_index(nodes, run)
    return check("D. both users of a shared expression keep their edge; X hangs from T",
                 edges == {"T": ["A", "B"], "A": ["X"], "B": ["X"], "X": []}
                 and idom == {"T": None, "A": "T", "B": "T", "X": "T"})


def unions(count=300, seed=7):
    """folded_regions against the definition, on random graphs and random groups."""
    rnd = random.Random(seed)
    bad = 0
    for _ in range(count):
        n = rnd.randint(2, 50)
        p = rnd.uniform(0.02, 0.4)
        edges = {u: {v for v in range(u + 1, n) if rnd.random() < p} for u in range(n)}
        idom, depth, reached = SP.dominators(0, range(n), lambda u: edges[u])
        size = SP.region_sizes(idom, reached)
        group = {k: rnd.randrange(5) for k in reached}

        def under(a):
            out = set()
            for x in reached:
                y = x
                while y is not None and y != a:
                    y = idom[y]
                if y == a:
                    out.add(x)
            return out

        want = {}
        for k in reached:
            if k != 0:
                u, m = want.get(group[k], (set(), 0))
                want[group[k]] = (u | under(k), m + 1)
        got = SP.folded_regions(0, idom, reached, group, size)
        bad += got != {g: (len(u), m) for g, (u, m) in want.items()}
    return check("C. folded union sizes equal the definition on %d random graphs" % count, not bad)


def immediate_dominators():
    """Chain and diamonds. idom(v) is the closest OTHER node to v that every route from the top to v passes
    through: routes that never reach v do not matter, and it need not use v directly."""
    ok = True
    for label, edges, want in (
            ("a chain T -> A -> V with a short side route T -> B", {"T": ["A", "B"], "A": ["V"]}, "A"),
            ("a diamond T -> A, B -> V: the top, which does not use V", {"T": ["A", "B"], "A": ["V"], "B": ["V"]}, "T"),
            ("a diamond below M: M, the nearest, not the top",
             {"T": ["M"], "M": ["A", "B"], "A": ["V"], "B": ["V"]}, "M")):
        nodes = ["T", "M", "A", "B", "V"]
        uses = lambda u, edges=edges: edges.get(u, [])  # noqa: E731
        idom, depth, reached = SP.dominators("T", nodes, uses)

        def reachable(without):
            seen, todo = set(), [] if without == "T" else ["T"]
            while todo:
                u = todo.pop()
                if u not in seen:
                    seen.add(u)
                    todo += [v for v in uses(u) if v != without]
            return seen

        strict = [d for d in reached if d != "V" and "V" not in reachable(d)]
        # the nearest is the one every other strict dominator of V also dominates
        nearest = [d for d in strict if all(o == d or d not in reachable(o) for o in strict)]
        ok &= check("C. %s (idom %s)" % (label, idom["V"]), idom["V"] == want and nearest == [want])
    return ok


def nested():
    """Run every added check, so one failure does not hide the next."""
    results = []
    for f in (largest_first, top_alone, immediate_dominators, children_and_folding, shared_expression, unions):
        try:
            results.append(f())
        except Exception as e:  # noqa: BLE001
            results.append(check("%s raised %s: %s" % (f.__name__, type(e).__name__, e), False))
    return all(results)


def no_report_on_failure():
    """A forced disagreement in each check; the report paths must stay absent."""
    import contextlib
    import io
    import path_find as PF
    nodes = [("X", []), ("A", ["X"]), ("T", ["A"])]

    def run(ix):
        out = tempfile.mkdtemp()

        def attempt(label):
            j, m = os.path.join(out, label + ".json"), os.path.join(out, label + ".md")
            with contextlib.redirect_stdout(io.StringIO()):
                code = SP.main([ix.folder, "T", "--json", j, "--md", m, "--brute-force"])
            return code, os.path.exists(j), os.path.exists(m)

        real_brute, real_paths = SP.brute_force, PF.Paths
        try:
            good = attempt("good")
            SP.brute_force = lambda g, top, *a, **k: [(top, set(), set())]
            deletion = attempt("deletion")
            SP.brute_force = real_brute

            class Fewer:
                def __init__(self, *a):
                    self.depth = {}

            PF.Paths = Fewer
            compared = attempt("compared")
        finally:
            SP.brute_force, PF.Paths = real_brute, real_paths
            shutil.rmtree(out)
        return good, deletion, compared

    good, deletion, compared = on_index(nodes, run)
    ok = check("E. when both checks pass, both reports are written", good == (0, True, True))
    ok &= check("E. a deletion-check disagreement leaves no report", deletion == (1, False, False))
    return ok & check("E. a path_find.py disagreement leaves no report", compared == (1, False, False))


def main():
    bad = random_graphs()
    print("random graphs: %s" % ("all 300 match" if not bad else "%d DISAGREE" % bad))
    ok = euclid()
    ok = nested() and ok
    ok = no_report_on_failure() and ok
    print("OK" if not bad and ok else "FAILED")
    return 0 if not bad and ok else 1


if __name__ == "__main__":
    sys.exit(main())
