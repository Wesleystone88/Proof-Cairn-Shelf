#!/usr/bin/env python3
"""tools/background_load.py on a tiny made-up export with two roots: review C18, line 42 and its SHOULD.

    python -I tests/check_background_load.py

The export has two roots, Top and Other. Shared and Hidden are in module Lib.A, Second in Lib.B.
Top uses Shared. Other uses Shared, Hidden and Second.
1. A dependency reached only from the second root stays in the index and out of Top's counts: Lib.A
   reached 1 of 2 with one outside user (Top, not Other), Lib.B reached 0 with no outside user.
2. The three input joins must fail out loud, not rank silently: a reached declaration missing from the
   module list; a reached declaration missing from the spine tree; a name listed twice in the module
   list with two modules; two reached declarations that print alike.
Needs a C compiler for tools/spine_c (the Lean toolchain's clang will do).
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "tools"))
import tiny_export          # noqa: E402
import index_read as IR     # noqa: E402

failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


MODULES = "Hidden\tLib.A\nOther\tLib.Roots\nSecond\tLib.B\nShared\tLib.A\nTop\tLib.Roots\n"
TREE = "- `Top` (1)\n  - `Shared` (1)\n"
KNOWN = ("# x\n\n## Known results\n\n| result | file | further files |\n|---|---|---|\n"
         "| first | `Lib/A` | |\n| second | `Lib/B` | |\n")


def fixture(alike=False):
    x = tiny_export.Export()
    p = x.prop()
    for n in ("Shared", "Hidden", "Second"):
        x.axiom(n, p)
    top = x.const("Shared")
    if alike:
        x.axiom(("D", "x.y"), p)
        x.axiom(("D", "x", "y"), p)
        top = x.app(x.app(top, x.const(("D", "x.y"))), x.const(("D", "x", "y")))
    x.thm("Top", p, top)
    x.thm("Other", p, x.app(x.app(x.const("Shared"), x.const("Hidden")), x.const("Second")))
    return x


def run(tmp, tag, index, modules=MODULES, tree=TREE):
    paths = {}
    for name, text in (("m.tsv", modules), ("t.md", tree), ("INDEX.md", KNOWN)):
        paths[name] = os.path.join(tmp, tag + "-" + name)
        with open(paths[name], "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    out = os.path.join(tmp, tag + ".json")
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "background_load.py"), index,
                        paths["m.tsv"], paths["t.md"], paths["INDEX.md"], "Top", out],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    rows = None
    if r.returncode == 0:
        with open(out, encoding="utf-8") as f:
            rows = {row["file"]: row for row in json.load(f)["rows"]}
    return r, rows


def refused(r, word):
    return r.returncode != 0 and word in (r.stderr + r.stdout) and "Traceback" not in r.stderr


def main():
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "one"))
        index = fixture().build(os.path.join(tmp, "one"))
        r, rows = run(tmp, "base", index)
        check(r.returncode == 0, "two roots: the tool runs (%s)" % r.stderr[-200:].strip())
        if rows:
            ix = IR.Index(index, check=False)
            check("Second" in ix.find_names(["Second"]), "the second root's dependency is in the index")
            a, b = rows["Lib/A"], rows["Lib/B"]
            check(a["defined"] == 2 and a["reached"] == 1, "Lib/A: 2 defined, 1 reached from Top")
            check(a["outside_use"] == 1, "Lib/A: only Top counts as an outside user (%d)" % a["outside_use"])
            check(b["reached"] == 0 and b["outside_use"] == 0, "Lib/B: nothing reached, no outside user")
        r, _ = run(tmp, "nomodule", index, modules=MODULES.replace("Shared\tLib.A\n", ""))
        check(refused(r, "module list"), "a reached declaration missing from the module list is an error")
        r, _ = run(tmp, "notree", index, tree="- `Top` (1)\n")
        check(refused(r, "spine tree"), "a reached declaration missing from the tree is an error")
        r, _ = run(tmp, "twice", index, modules=MODULES + "Shared\tLib.B\n")
        check(refused(r, "twice"), "a name with two modules is an error")
        os.makedirs(os.path.join(tmp, "two"))
        other = fixture(alike=True).build(os.path.join(tmp, "two"))
        r, _ = run(tmp, "alike", other, modules=MODULES + "D.x.y\tLib.A\n",
                   tree="- `Top` (3)\n  - `Shared` (1)\n  - `D.x.y` (1)\n  - `D.x.y` (1)\n")
        check(refused(r, "print alike"), "two reached declarations that print alike are an error")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
