#!/usr/bin/env python3
"""What tools/reading_list.py does with a proof written inline in a definition, and with the same proof
declared as a theorem: the paired fixture of Codex's review C23, line 16.

    python -I tests/check_reading_list_inline.py

A made-up export (not type-correct Lean; the index only checks the format):
  top       theorem, statement `Rel inline separate`, proved by Z
  inline    definition whose value passes a proof written inline, one that refers to X, to `use`
  separate  definition whose value passes the theorem `lemma` to `use`
  lemma     theorem whose proof is the same inline proof, referring to Y instead of X
Expected: X is met (the inline proof is walked with the rest of the definition's value); `lemma` is
listed among the theorems met and not entered, so Y is not met at all; Z, in the top theorem's own
proof, is not met either.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiny_export   # noqa: E402

TOOL = os.path.join(os.path.dirname(HERE), "tools", "reading_list.py")


def define(x, name, typ, value):
    n = x.name((name,))
    x.put({"def": {"all": [n], "hints": "abbrev", "levelParams": [], "name": n, "safety": "safe",
                   "type": typ, "value": value}})


def fixture():
    x = tiny_export.Export()
    x.axiom("P", x.prop())
    x.axiom("A", x.type_())
    P, A = x.const("P"), x.const("A")
    for name in ("X", "Y", "Z"):
        x.axiom(name, P)
    x.axiom("use", x.pi(P, A))
    x.axiom("Rel", x.pi(A, x.pi(A, x.prop())))
    identity = x.lam(P, x.bvar(0))                       # fun (h : P) => h
    x.thm("lemma", P, x.app(identity, x.const("Y")))
    define(x, "inline", A, x.app(x.const("use"), x.app(identity, x.const("X"))))
    define(x, "separate", A, x.app(x.const("use"), x.const("lemma")))
    x.thm("top", x.app(x.app(x.const("Rel"), x.const("inline")), x.const("separate")), x.const("Z"))
    return x


def main():
    with tempfile.TemporaryDirectory() as tmp:
        index = fixture().build(tmp)
        p = subprocess.run([sys.executable, "-I", TOOL, index, "top", "--json"],
                           capture_output=True, text=True, encoding="utf-8")
        if p.returncode:
            print("FAIL the tool exits %d: %s" % (p.returncode, p.stderr[-300:]))
            return 1
        res = json.loads(p.stdout)
    reading = sorted(r["name"] for r in res["reading"])
    theorems = sorted(r["name"] for r in res["theorems_not_entered"])
    print("reading list:            ", ", ".join(reading))
    print("theorems met, not entered:", ", ".join(theorems))
    failures = 0
    for ok, what in (
            ({"inline", "separate", "Rel", "A", "use", "P", "X"} <= set(reading),
             "X, referred to only by the inline proof, is on the reading list"),
            ("lemma" in theorems and "lemma" not in reading, "the separate theorem is listed as met, not entered"),
            ("Y" not in reading + theorems, "Y, referred to only by that theorem's proof, is not met"),
            ("Z" not in reading + theorems, "Z, in the top theorem's own proof, is not met"),
            (reading == ["A", "P", "Rel", "X", "inline", "separate", "use"] and theorems == ["lemma"],
             "and nothing else is met")):
        print(("ok   " if ok else "FAIL ") + what)
        failures += not ok
    print("%d failure(s)" % failures)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
