#!/usr/bin/env python3
"""tools/literature_direct.py on a tiny made-up export: Codex's controls of review C20, lines 7, 8 and 9
(and, for its line 11, a binder of another structure and a value that cannot be lined up).

    python -I tests/check_literature_direct.py

The bundle B has three fields, each with a projection function `fun (self : B) => self.i`.
  B.helper                a theorem NAMED under the structure, reading a field: in the set, and a direct user
  asreceiver              fun O => B.localLanglandsExists O other      O is the receiver: direct, with a witness
  asargument              fun O => B.localLanglandsExists other O      another value is the receiver: not direct for O
  laterdomain             fun O (_ : B.localLanglandsExists O) => True.intro      the read is in a LATER domain: direct
  independentdomain       fun O (_ : True) => True.intro                          not direct
  rawproj                 fun O => O.2 (a `proj` node of B)             direct, field number 1
  foreignproj             binder of Other.OpenLiteratureStatements, `proj` of that structure: not a read of B
  unaligned               let z := True.intro; fun O => ...             no leading lambda: unresolved, not "no read"
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiny_export   # noqa: E402

TOOL = os.path.join(os.path.dirname(HERE), "tools", "literature_direct.py")
S = "UpperTheory.LiteratureTheorems.OpenLiteratureStatements"
FIELDS = ("localLanglandsExists", "galoisRepOfPolarizedPairLit", "caraianiLocalGlobalDual")
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def fixture():
    x = tiny_export.Export()
    x.axiom(S, x.type_())
    x.axiom("Other.OpenLiteratureStatements", x.type_())
    x.axiom("True", x.prop())
    x.axiom("True.intro", x.const("True"))
    x.axiom("other", x.const(S))
    B, T, I, other = x.const(S), x.const("True"), x.const("True.intro"), x.const("other")
    F = x.const("Other.OpenLiteratureStatements")
    struct = tuple(S.split("."))
    for i, f in enumerate(FIELDS):
        # as in the real export, where the fields are propositions: each projection is a theorem
        x.thm("%s.%s" % (S, f), x.pi(B, x.type_()), x.lam(B, x.proj(struct, i, x.bvar(0))))

    def read(receiver):
        return x.app(x.const("%s.%s" % (S, FIELDS[0])), receiver)

    x.thm(S + ".helper", x.pi(B, T), x.lam(B, read(x.bvar(0))))
    x.thm("asreceiver", x.pi(B, T), x.lam(B, x.app(read(x.bvar(0)), other)))
    x.thm("asargument", x.pi(B, T), x.lam(B, x.app(read(other), x.bvar(0))))
    x.thm("laterdomain", x.pi(B, x.pi(read(x.bvar(0)), T)), x.lam(B, x.lam(read(x.bvar(0)), I)))
    x.thm("independentdomain", x.pi(B, x.pi(T, T)), x.lam(B, x.lam(T, I)))
    x.thm("rawproj", x.pi(B, T), x.lam(B, x.proj(struct, 1, x.bvar(0))))
    x.thm("foreignproj", x.pi(F, T), x.lam(F, x.proj(("Other", "OpenLiteratureStatements"), 0, x.bvar(0))))
    x.thm("unaligned", x.pi(B, T), x.let(T, I, x.lam(B, read(x.bvar(0)))))
    return x


def main():
    with tempfile.TemporaryDirectory() as tmp:
        index = fixture().build(tmp)
        out = os.path.join(tmp, "out.json")
        p = subprocess.run([sys.executable, "-I", TOOL, index, out], capture_output=True, text=True)
        check(p.returncode == 0, "the tool runs (exit %d) %s" % (p.returncode, p.stderr[-300:]))
        if p.returncode:
            print("%d failure(s)" % len(failures))
            return 1
        res = json.load(open(out, encoding="utf-8"))
        users = {u["name"]: u for u in res["users"]}
        # line 7
        omitted = res.get("omitted")
        check(omitted == sorted("%s.%s" % (S, f) for f in FIELDS),
              "line 7: exactly the three projection declarations are left out, and listed (%r)" % omitted)
        check(S + ".helper" in users, "line 7: a theorem named under the structure stays in and counts")
        check(res["set_size"] == 8, "line 7: the set has the 8 theorems (%d)" % res["set_size"])
        # line 8
        check("asreceiver" in users, "line 8: the binder as receiver is a direct read")
        check("asargument" not in users, "line 8: the binder in another argument slot, with another receiver, is not")
        wit = users.get("asreceiver", {}).get("witnesses") or [{}]
        w = wit[0]
        check(w.get("field") == FIELDS[0] and w.get("binder") == 0 and w.get("receiver_slot") == 0
              and w.get("where") == "body" and "other" in w.get("subterm", ""),
              "line 8: the term witness names field, binder, receiver slot, place and subterm (%r)" % w)
        check(all(u.get("witnesses") for u in res["users"]), "line 8: every reported theorem has a witness")
        # line 9
        later = users.get("laterdomain", {}).get("witnesses") or [{}]
        check(later[0].get("where") == "domain of lambda 1", "line 9: a read in a later leading domain counts")
        check("independentdomain" not in users, "line 9: an independent domain does not")
        # line 11
        r = users.get("rawproj", {}).get("witnesses") or [{}]
        check(r[0].get("field") == FIELDS[1], "a raw proj of the structure counts, with its field (%r)" % r[0])
        check("foreignproj" not in users, "line 11: a field of another structure with the same last name does not")
        un = [u["name"] for u in res.get("unresolved", [])]
        check(un == ["unaligned"] and "unaligned" not in users,
              "line 11: a value whose binder cannot be lined up is unresolved, not silently 'no read' (%r)" % un)
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
