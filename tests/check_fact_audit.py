#!/usr/bin/env python3
"""tools/fact_audit.py must not join constants by how their names print: review C15, line 17.

    python -I tests/check_fact_audit.py

The name list (tools/lean/ModuleOf.lean) writes names part by part with no quoting, so the constant
A.«b.c» (parts "A", "b.c") and a different constant A.b.c print the same. Fixture: the list holds
"A.b.c" (standing for A.«b.c») and the audited export holds a distinct A.b.c : Fact P. It must
survive in the count or be reported as unresolved, never silently excluded. Two constants of one
export that print alike must not silently take the last of two spine regions either.
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import tiny_export          # noqa: E402
import fact_audit as FA     # noqa: E402

failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def main():
    x = tiny_export.Export()
    x.axiom("Fact", x.pi(x.prop(), x.prop()))
    x.axiom("P", x.prop())
    fact_p = x.app(x.const("Fact"), x.const("P"))
    x.axiom(("A", "b", "c"), fact_p)
    x.axiom(("A", "x.y"), fact_p)
    x.axiom(("A", "x", "y"), fact_p)
    x.axiom(("Solo",), fact_p)
    with tempfile.TemporaryDirectory() as tmp:
        index = x.build(tmp)
        tsv, tree = os.path.join(tmp, "list.tsv"), os.path.join(tmp, "tree.md")
        with open(tsv, "w", encoding="utf-8", newline="\n") as f:
            f.write("A.b.c\tReference\n")
        with open(tree, "w", encoding="utf-8", newline="\n") as f:
            f.write("- `Top` (13)\n  - `A.x.y` (5)\n  - `Solo` (7)\n  - `A.x.y` (1)\n")
        res = FA.run(index, tsv, os.path.join(tmp, "out.json"), tree)
        rows = res["rows"]
        unresolved = res.get("unresolved_by_spelling", [])
        names = [r["name"] for r in rows]
        check("A.b.c" in names or "A.b.c" in [r["name"] for r in unresolved],
              "the distinct A.b.c survives or is reported unresolved (rows %s)" % names)
        both = [r for r in rows if r["name"] == "A.x.y"]
        check(len(both) == 2, "both constants that print A.x.y are counted (%d)" % len(both))
        check(all(r.get("region") is None and r.get("tree_unresolved") for r in both),
              "neither silently takes a region (%s)" % [r.get("region") for r in both])
        solo = [r for r in rows if r["name"] == "Solo"]
        check(len(solo) == 1 and solo[0].get("region") == 7, "a uniquely spelled constant keeps its region")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
