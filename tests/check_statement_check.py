#!/usr/bin/env python3
"""Check tools/statement_check.py on tiny hand-built exports (no real shelf is touched).

    python -I tests/check_statement_check.py

The controls are those of Codex's second review (2026-11-30), statement check:
 1. identical inputs with one extra target on one side only, both ways round, and
    an empty side against a filled one: missing coverage is reported, never a
    clean result and never a crash;
 2. a listed definition's literal changed, its name kept: that definition differs
    and the top's statement hash does not;
 3. a binder rename and a changed literal together: still a difference;
 4. an unresolved name in the saved record: the comparison says it is incomplete
    and is not clean.
Control 3 is run on the comparison only. The review's other half of it, rewriting
the binder and still seeing a mismatch, concerns an analysis that is not a tool in
this repository.
"""
import copy
import io
import json
import os
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "tests"))
import statement_check as SC                  # noqa: E402
import check_reading_list_fingerprint as T    # noqa: E402  (its tiny-export builder)


def tiny(literal="5", binder="h"):
    """def D : N := <literal>;  theorem Th : forall (<binder> : D), D."""
    x = T.Export()
    sort0 = x.expr(sort=0)
    x.decl("axiom", x.name("N"), sort0)
    n = x.const(x.name("N"))
    x.decl("def", x.name("D"), n, x.expr(natVal=literal))
    d = x.const(x.name("D"))
    ty = x.expr(forallE={"binderInfo": "default", "body": d, "name": x.name(binder), "type": d})
    x.decl("thm", x.name("Th"), ty, d)
    x.decl("thm", x.name("Other"), ty, d)
    return x.bytes()


def tiny_binder(literal="5", binder="v"):
    """def D : N -> N := fun (<binder> : N) => <literal>;  theorem Th : forall (h : D), D := D.
    The binder is inside the definition, so it can be told apart from the literal."""
    x = T.Export()
    sort0 = x.expr(sort=0)
    x.decl("axiom", x.name("N"), sort0)
    n = x.const(x.name("N"))
    dty = x.expr(forallE={"binderInfo": "default", "body": n, "name": x.name(binder), "type": n})
    dval = x.expr(lam={"binderInfo": "default", "body": x.expr(natVal=literal), "name": x.name(binder), "type": n})
    x.decl("def", x.name("D"), dty, dval)
    d = x.const(x.name("D"))
    ty = x.expr(forallE={"binderInfo": "default", "body": d, "name": x.name("h"), "type": d})
    x.decl("thm", x.name("Th"), ty, d)
    x.decl("thm", x.name("Other"), ty, d)
    return x.bytes()


def run(tmp, a, b):
    """(exit code, report) of "compare" on two saved records; a crash is exit None."""
    paths = []
    for label, record in (("a", a), ("b", b)):
        paths.append(os.path.join(tmp, label + ".json"))
        with open(paths[-1], "w", encoding="utf-8") as f:
            json.dump(record, f)
    out = io.StringIO()
    try:
        with redirect_stdout(out):
            code = SC.main(["compare"] + paths)
    except Exception as e:
        return None, type(e).__name__
    return code, json.loads(out.getvalue())


def only(record, *tops):
    r = copy.deepcopy(record)
    r["tops"] = {k: r["tops"][k] for k in tops}
    return r


def main():
    tmp = tempfile.mkdtemp(prefix="shelf-statement-")
    results = []

    def say(good, what):
        results.append(good)
        print("%s  %s" % ("PASS" if good else "FAIL", what), flush=True)

    try:
        records = {}
        for label, kw in (("base", {}), ("literal", {"literal": "6"}), ("both", {"literal": "6", "binder": "k"})):
            ix, _ = T.open_tiny(tmp, label, tiny(**kw))
            folder = ix.folder
            ix.close()
            records[label] = SC.read(folder, ["Th", "Other"])
        base = records["base"]

        code, report = run(tmp, base, base)
        say(code == 0 and list(report["Th"]["differ"]) == [], "0. identical records compare clean")

        one, two = only(base, "Th"), only(base, "Th", "Other")
        for label, a, b in (("extra target on the second side", one, two),
                            ("extra target on the first side", two, one),
                            ("empty first side", only(base), two),
                            ("both sides empty", only(base), only(base))):
            code, report = run(tmp, a, b)
            covered = code == 1 and (not (a["tops"] or b["tops"]) or "Other" in report)
            say(covered, "1. %s: not clean, and named (exit %s)" % (label, code))

        code, report = run(tmp, base, records["literal"])
        say(code == 1 and report["Th"]["differ"] == ["D"] and report["Th"]["statement_same"],
            "2. a changed literal: D differs, the statement hash does not")

        code, report = run(tmp, base, records["both"])
        say(code == 1 and "D" in report["Th"]["differ"], "3. a renamed binder and a changed literal: a difference")

        open_ended = only(base, "Th")
        open_ended["tops"]["Th"]["undefined"] = ["Missing.constant"]
        for label, a, b in (("second", only(base, "Th"), open_ended), ("first", open_ended, only(base, "Th"))):
            code, report = run(tmp, a, b)
            say(code == 1 and "Missing.constant" in json.dumps(report),
                "4. an unresolved name on the %s side is reported and not clean (exit %s)" % (label, code))

        # 5. Codex's second-round control for 3: a binder rename and a changed literal together,
        # then only the binder put back. The definition's binder is inside the definition here.
        inner = {}
        for label, kw in (("base", {}), ("literal", {"literal": "6"}),
                          ("mixed", {"literal": "6", "binder": "w"}), ("restored", {"literal": "6", "binder": "v"})):
            ix, _ = T.open_tiny(tmp, "b-" + label, tiny_binder(**kw))
            folder = ix.folder
            ix.close()
            inner[label] = SC.read(folder, ["Th", "Other"])
        code, report = run(tmp, inner["restored"], inner["literal"])
        say(code == 0 and report["Th"]["differ"] == [],
            "5a. the mixed change with only its binder put back is the literal-only change (exit %s)" % code)
        code, report = run(tmp, inner["base"], inner["restored"])
        say(code == 1 and report["Th"]["differ"] == ["D"] and report["Th"]["statement_same"],
            "5b. ... and still differs from the base in D, with the same top statement")
        code, report = run(tmp, inner["mixed"], inner["restored"])
        say(code == 1 and report["Th"]["differ"] == ["D"] and report["Th"]["statement_same"],
            "5c. the binder alone is a difference in D")
        code, report = run(tmp, inner["base"], inner["mixed"])
        say(code == 1 and report["Th"]["differ"] == ["D"], "5d. the mixed change against the base: D differs")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("OK" if all(results) else "FAILED")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
