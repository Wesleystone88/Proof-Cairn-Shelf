#!/usr/bin/env python3
"""Check tools/clause_watch.py on tiny hand-built exports.

    python -I tests/check_clause_watch.py

Two controls from Codex's review of the rehearsal, each run both ways round:

1. Two declarations that differ only in a binder being explicit or implicit, over a
   shared subterm that is huge when written out. The hashes must differ, both
   forms must be emitted whole, and the two flags must be readable in them.
2. A name that two declaration lines print alike on ONE shelf only. It must be
   set aside and listed, with its lines counted, whichever shelf it is on.

A form is the declaration line with ids replaced; an expression is its hash, and
"expressions" maps each hash to that node, whose children are hashes again.
Standard library only.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOUBLINGS = 20      # e_k = app e_(k-1) e_(k-1): 2^21 nodes written out


def export(path, flag, collision):
    """D : forall x : e_20, Prop, with the binder `flag`; and, if `collision`,
    two axioms that both print A.b.c: A."b.c" and A."b"."c"."""
    lines = [{"meta": {"format": {"version": "3.1.0"}}},
             {"in": 1, "str": {"pre": 0, "str": "D"}}, {"in": 2, "str": {"pre": 0, "str": "x"}},
             {"in": 3, "str": {"pre": 0, "str": "A"}}, {"in": 4, "str": {"pre": 3, "str": "b.c"}},
             {"in": 5, "str": {"pre": 3, "str": "b"}}, {"in": 6, "str": {"pre": 5, "str": "c"}},
             {"ie": 0, "sort": 0}]
    for k in range(1, DOUBLINGS + 1):
        lines.append({"ie": k, "app": {"fn": k - 1, "arg": k - 1}})
    binder = DOUBLINGS + 1
    lines.append({"ie": binder, "forallE": {"binderInfo": flag, "name": 2, "type": DOUBLINGS, "body": 0}})

    def axiom(name, ty):
        return {"axiom": {"isUnsafe": False, "levelParams": [], "name": name, "type": ty}}

    lines.append(axiom(1, binder))
    if collision:
        lines += [axiom(4, 0), axiom(6, 0)]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for line in lines:
            f.write(json.dumps(line, sort_keys=True, separators=(",", ":")) + "\n")


def run(tmp, a, b, name):
    out = os.path.join(tmp, name)
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "clause_watch.py"),
                        os.path.join(tmp, a), os.path.join(tmp, b), "--out", out], capture_output=True)
    if r.returncode:
        raise SystemExit("clause_watch failed: %s" % r.stderr.decode("utf-8", "replace")[-600:])
    with open(out, encoding="utf-8") as f:
        return json.load(f)


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def whole_form(result, root):
    """Every node under `root`, read back from the table: (nodes met, binder flags)."""
    table, seen, flags, stack = result["expressions"], set(), [], [root]
    while stack:
        h = stack.pop()
        if h in seen:
            continue
        seen.add(h)
        node = table[h]
        if hashlib.sha256(canon(node)).hexdigest() != h:
            raise KeyError("node does not hash to its key")
        if node[0] == "app":
            stack += node[1:3]
        elif node[0] in ("lam", "forallE"):
            flags.append(node[1])
            stack += node[3:5]
        elif node[0] not in ("sort", "bvar"):
            raise KeyError("unexpected node %r" % node[0])
    return len(seen), flags


def flags_check(result, first, second):
    entry = [e for e in result["changed_entries"] if e["name"] == "D"]
    if len(entry) != 1 or entry[0]["hash_a"] == entry[0]["hash_b"]:
        return "D is not reported as changed with two hashes"
    for side, flag in (("form_a", first), ("form_b", second)):
        try:
            count, flags = whole_form(result, entry[0][side]["axiom"]["type"])
        except (KeyError, TypeError) as e:
            return "%s cannot be read back whole: %r" % (side, e)
        if count != DOUBLINGS + 2 or flags != [flag]:
            return "%s: %d nodes, binder flags %r" % (side, count, flags)
    return None


def collision_check(result, side):
    other = "b" if side == "a" else "a"
    total = result[side]["declaration_lines"]
    problems = []
    if result["set_aside_printed_by_two_lines"] != ["A.b.c"]:
        problems.append("set aside: %r" % result["set_aside_printed_by_two_lines"])
    if result["shared"] != 1:
        problems.append("shared %d" % result["shared"])
    got = (result.get("set_aside_lines_%s" % side), result.get("set_aside_lines_%s" % other),
           result["only_in_%s" % side])
    if got != (2, 0, 0) or total != 3:
        problems.append("set-aside lines here, there, and lines only here: %r of %d" % (got, total))
    return "; ".join(problems) or None


def main():
    tmp = tempfile.mkdtemp()
    ok = True

    def report(label, problem):
        print("%s  %s" % ("FAIL" if problem else "PASS", label))
        if problem:
            print("      " + problem)
        return not problem

    try:
        for name, flag, collision in (("explicit", "default", False), ("implicit", "implicit", False),
                                      ("twice", "default", True)):
            path = os.path.join(tmp, name + ".ndjson")
            export(path, flag, collision)
            subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                            "--export", path, "--out", os.path.join(tmp, name)], check=True, capture_output=True)
        ok &= report("1. explicit against implicit: both forms whole, flags readable",
                     flags_check(run(tmp, "explicit", "implicit", "ab.json"), "default", "implicit"))
        ok &= report("1. the other way round",
                     flags_check(run(tmp, "implicit", "explicit", "ba.json"), "implicit", "default"))
        ok &= report("2. a collision on the first shelf only is set aside and counted",
                     collision_check(run(tmp, "twice", "explicit", "c1.json"), "a"))
        ok &= report("2. a collision on the second shelf only",
                     collision_check(run(tmp, "explicit", "twice", "c2.json"), "b"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
