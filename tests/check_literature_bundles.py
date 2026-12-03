#!/usr/bin/env python3
"""tools/literature_bundles.py on a tiny made-up export: Codex's controls of review C15, lines 9 and 10.

    python -I tests/check_literature_bundles.py

The bundle `OpenLiteratureStatements` has a proposition field, projection 0 (written O.P here).
  dependent_of_literature     fun (O : B) (_ : O.P) => True.intro       the field is in a LATER lambda's domain
  independent_of_literature   fun (O : B) (_ : True) => True.intro      no occurrence: resolved, no field
  inhelper_of_literature      fun (O : B) => helper O                   the helper's later domain names O.P
  direct_of_literature        fun (O : B) => O.P
  aliased_of_literature       fun (O : B) => let copy := O; copy.P      the same field, or unresolved
  ignoring_of_literature      fun (O : B) => ignores O                  resolved: no field
  nolambda_of_literature      True.intro                                no lambda to follow: unresolved
A theorem whose flow could not be followed must never be reported as "no field used" (uses_bundle False).
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import tiny_export                 # noqa: E402
import literature_bundles as LB    # noqa: E402

failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def fixture():
    x = tiny_export.Export()
    x.axiom("OpenLiteratureStatements", x.type_())
    x.axiom("True", x.prop())
    x.axiom("True.intro", x.const("True"))
    B, T, I = x.const("OpenLiteratureStatements"), x.const("True"), x.const("True.intro")

    def P(i):
        return x.proj(("OpenLiteratureStatements",), 0, x.bvar(i))

    x.thm("helper", x.pi(B, x.pi(P(0), T)), x.lam(B, x.lam(P(0), I)))
    x.thm("ignores", x.pi(B, T), x.lam(B, I))
    x.thm("dependent_of_literature", x.pi(B, x.pi(P(0), T)), x.lam(B, x.lam(P(0), I)))
    x.thm("independent_of_literature", x.pi(B, x.pi(T, T)), x.lam(B, x.lam(T, I)))
    x.thm("inhelper_of_literature", x.pi(B, T), x.lam(B, x.app(x.const("helper"), x.bvar(0))))
    x.thm("direct_of_literature", x.pi(B, T), x.lam(B, P(0)))
    x.thm("aliased_of_literature", x.pi(B, T), x.lam(B, x.let(B, x.bvar(0), P(0))))
    x.thm("ignoring_of_literature", x.pi(B, T), x.lam(B, x.app(x.const("ignores"), x.bvar(0))))
    x.thm("nolambda_of_literature", x.pi(B, T), I)
    return x


def main():
    with tempfile.TemporaryDirectory() as tmp:
        index = fixture().build(tmp)
        res = LB.run(index, os.path.join(tmp, "out.json"), None)
        rows = {r["name"].replace("_of_literature", ""): r for r in res["theorems"]}
        check(len(rows) == 7, "seven literature theorems selected (%d)" % len(rows))
        d = rows["dependent"]
        check(d["uses_bundle"] is True and d["mentions"], "a later lambda domain naming O.P counts (%r)" % d["uses_bundle"])
        i = rows["independent"]
        check(i["uses_bundle"] is False and not i["mentions"] and not i["escaped"], "an independent domain does not")
        h = rows["inhelper"]
        check(h["uses_bundle"] is True, "a dependent domain inside a called helper counts (%r)" % h["uses_bundle"])
        check(rows["direct"]["uses_bundle"] is True, "a direct projection counts")
        a = rows["aliased"]
        check(a["uses_bundle"] is True or (a["uses_bundle"] is None and a["escaped"]),
              "a let alias is followed or unresolved, never 'no field used' (%r)" % a["uses_bundle"])
        g = rows["ignoring"]
        check(g["uses_bundle"] is False and not g["escaped"], "a helper that ignores its argument: resolved, no field")
        n = rows["nolambda"]
        check(n["uses_bundle"] is None, "a value with no lambda to follow is unresolved (%r)" % n["uses_bundle"])
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
