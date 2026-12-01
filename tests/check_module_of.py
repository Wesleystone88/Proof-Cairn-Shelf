#!/usr/bin/env python3
"""tools/lean/ModuleOf.lean must not write a lookup that two constants share.

    python -I tests/check_module_of.py

Compiles tiny modules in a temporary folder and runs ModuleOf on them. Two
controls from Codex's review of the module split: a dotted string part against two
parts (A.«b.c» and A.b.c), and a numeric part against a string of the same
digits. Needs Lean 4.33.1: set LEAN to its executable if it is not elan's default.
Prints SKIP if there is none. Standard library only.
"""
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, "tools", "lean", "ModuleOf.lean")
LEAN = os.environ.get("LEAN") or os.path.join(
    os.path.expanduser("~"), ".elan", "toolchains", "leanprover--lean4---v4.33.1", "bin",
    "lean.exe" if os.name == "nt" else "lean")

NUMERIC = """import Lean
open Lean Elab Command
def seven : Declaration := Declaration.axiomDecl
  { name := Name.num (Name.str Name.anonymous "N") 7, levelParams := [], type := Expr.sort Level.zero,
    isUnsafe := false }
run_cmd liftCoreM (addDecl seven)
"""
MODULES = {
    "P": "axiom A.«b.c» : Prop\n",
    "Q": "axiom A.b.c : Prop\n",
    "Collision": "import P\nimport Q\n",
    "M": NUMERIC,
    "S": "axiom N.«7» : Prop\n",
    "Digits": "import M\nimport S\n",
    "Plain": "axiom Alone.one : Prop\n",
}


def main():
    if not os.path.exists(LEAN):
        print("SKIP: no Lean at %s (set LEAN)" % LEAN)
        return 0
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    tmp = tempfile.mkdtemp()
    env = dict(os.environ, LEAN_PATH=tmp)
    ok = True
    try:
        for name, source in MODULES.items():
            path = os.path.join(tmp, name + ".lean")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(source)
            r = subprocess.run([LEAN, "--root=" + tmp, "-o", os.path.join(tmp, name + ".olean"), path],
                               env=env, capture_output=True)
            if r.returncode:
                print("FAIL  fixture %s does not compile: %s" % (name, r.stdout.decode("utf-8", "replace")))
                return 1

        def run(module):
            r = subprocess.run([LEAN, "--run", TOOL, module], env=env, capture_output=True)
            return r.returncode, r.stdout, r.stderr.decode("utf-8", "replace")

        def report(label, good, note):
            print("%s  %s" % ("PASS" if good else "FAIL", label))
            if not good:
                print("      " + note[:600])
            return good

        code, out, err = run("Plain")
        rows = [line for line in out.split(b"\n") if line.startswith(b"Alone.one\t")]
        ok &= report("a module without a collision is listed", code == 0 and rows == [b"Alone.one\tPlain"],
                     "exit %d %r %s" % (code, rows, err))
        for module, printed, parts in (
                ("Collision", "A.b.c", ('str "A", str "b.c"', 'str "A", str "b", str "c"')),
                ("Digits", "N.7", ('str "N", num 7', 'str "N", str "7"'))):
            code, out, err = run(module)
            good = code != 0 and out == b"" and printed in err and all(p in err for p in parts)
            ok &= report("%s: two constants printing %s are refused, both named, no rows" % (module, printed),
                         good, "exit %d, %d bytes of rows; %s" % (code, len(out), err))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
