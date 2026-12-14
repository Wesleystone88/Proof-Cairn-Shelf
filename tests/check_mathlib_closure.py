#!/usr/bin/env python3
"""Check tools/mathlib_closure.py on small made-up sources (no network, no Lean).

    python -I tests/check_mathlib_closure.py

 1. the imports of a file: `module`, `public import`, `meta import`, `import all` and `prelude` are read; an import
    inside a comment or after the first other command is not;
 2. a closure counts every module reached once, in Mathlib and in packages, and leaves Lean's own library out;
 3. theorems are `theorem` and `lemma` commands, private ones left out; words in comments and strings do not count;
 4. the pick holds only the areas asked for and files with at least three theorems, smallest closure first;
 5. the authors are the header's "Authors:" line.
"""
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import mathlib_closure as M  # noqa: E402

HEAD = """/-
Copyright (c) 2020 Someone. All rights reserved.
Authors: Ada Lovelace, Emmy Noether
-/
"""


def three(prefix):
    return "".join("theorem %s%d : True := trivial\n" % (prefix, i) for i in range(3))


SOURCES = {
    "Mathlib.Logic.Base": HEAD + "module\n\n" + three("a"),
    "Mathlib.Logic.Mid": HEAD + "module\n\npublic import Mathlib.Logic.Base\nimport Pkg.Tool\n\n" + three("b"),
    "Mathlib.Order.Top": "module\nprelude\npublic meta import Init.Core\nimport all Mathlib.Logic.Mid\n"
                         "import Mathlib.Logic.Base\n\n" + three("c"),
    "Mathlib.Data.Nat.Few": "import Mathlib.Logic.Base\ntheorem only : True := trivial\n",
    "Mathlib.Algebra.Out": three("d"),
    "Pkg.Tool": "import Std.Data\n",
}


def main():
    ok = True

    def report(number, good):
        nonlocal ok
        print("%s  %d" % ("PASS" if good else "FAIL", number))
        ok = ok and good

    text = ("/- import Not.This\n /- nested -/ -/\nmodule\n-- import Nor.This\nprelude\npublic import A.B\n"
            "meta import C\npublic meta import D.E\nimport all F\n\n/-! doc -/\nnamespace X\nimport Late.One\n")
    report(1, M.imports(text) == ["A.B", "C", "D.E", "F"] and M.imports("theorem t : True := trivial\n") == [])
    report(2, M.closure(SOURCES, "Mathlib.Order.Top") == {"Mathlib.Logic.Mid", "Mathlib.Logic.Base", "Pkg.Tool"}
           and M.closure(SOURCES, "Mathlib.Logic.Base") == set())
    code = ("/- theorem no : True -/\n-- lemma no2 : True\ntheorem yes : True := trivial\n"
            "@[simp] lemma yes2 : True := trivial\nprivate theorem hidden : True := trivial\n"
            "def notone : String := \"\ntheorem inside : True\"\nprotected theorem Nat.yes3 : True := trivial\n")
    report(3, [name for name, _ in M.theorems(code, "Mathlib/X.lean")] == ["yes", "yes2", "Nat.yes3"])
    got = M.pick(SOURCES, ("Mathlib.Logic.", "Mathlib.Order.", "Mathlib.Data.Nat."), 20)
    report(4, [(r["module"], r["closure"], r["theorems"]) for r in got] == [
        ("Mathlib.Logic.Base", 0, 3), ("Mathlib.Logic.Mid", 2, 3), ("Mathlib.Order.Top", 3, 3)]
        and len(M.pick(SOURCES, ("Mathlib.Logic.",), 1)) == 1)
    report(5, got[0]["authors"] == "Ada Lovelace, Emmy Noether" and got[2]["authors"] is None)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
