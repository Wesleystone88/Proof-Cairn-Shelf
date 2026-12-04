#!/usr/bin/env python3
"""tools/field_count.py on a tiny made-up export, to the rule in results/field-count-prereg.md.

    python -I tests/check_field_count.py

The structure B (full name as in the real proof) has three fields alpha, beta, gamma. The export holds its
inductive block, the three accessors `fun (self : B) => self.i`, B.casesOn and B.recOn, and these readers,
all reached from `top` except `unreached`:
  viaproj                 a `proj` node of B, field 0                          alpha, in its value
  viaaccessor             applies the accessor B.beta                          beta, in its value
  helper / caller         helper reads beta; caller only calls helper          helper counts, caller does not
  destructures            applies B.casesOn                                    line 2 only, no field
  recurses                applies B.rec                                        line 2
  usesrecon               applies B.recOn                                      listed beside line 2, not added
  typeonly                B.gamma in its type only                             counts; not value-only
  valueonly               B.gamma in its value only                            counts; value-only
  w._proof_1, w.match_2, w.eq_3   read alpha                                   in "all"; not "named" (ours)
  _private.M.0.hidden     reads alpha                                          named by ours, dropped by James's
  w.match_1_1             reads alpha            named by ours (not `match_<n>`), dropped by James's substring
  w._cstage1              reads alpha                                          dropped by both
  foreign                 a `proj` of another structure                        nothing
  unreached               reads alpha but nothing reaches it                   not in the cone
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tiny_export   # noqa: E402

TOOL = os.path.join(os.path.dirname(HERE), "tools", "field_count.py")
S = "UpperTheory.LiteratureTheorems.OpenLiteratureStatements"
FIELDS = ("alpha", "beta", "gamma")
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def numbered(x, pre, n):
    """A numeric name part, as in `_private.M.0.hidden`."""
    key = pre + (n,)
    if key not in x.names:
        p = x.name(pre)
        x.names[key] = len(x.names)
        x.put({"in": x.names[key], "num": {"i": n, "pre": p}})
    return key


def define(x, parts, typ, value):
    n = x.name(parts)
    x.put({"def": {"all": [n], "hints": "abbrev", "levelParams": [], "name": n, "safety": "safe",
                   "type": typ, "value": value}})


def structure(x):
    st = tuple(S.split("."))
    n, mk, rec = x.name(st), x.name(st + ("mk",)), x.name(st + ("rec",))
    B, T = x.const(st), x.type_()
    mk_type = x.pi(T, x.pi(T, x.pi(T, B)))
    rec_type = x.pi(B, T)
    rhs = x.lam(T, x.lam(T, x.lam(T, x.bvar(0))))
    common = {"isUnsafe": False, "levelParams": []}
    x.put({"inductive": {
        "types": [dict(common, all=[n], ctors=[mk], isRec=False, isReflexive=False, name=n,
                       numIndices=0, numNested=0, numParams=0, type=T)],
        "ctors": [dict(common, cidx=0, induct=n, name=mk, numFields=3, numParams=0, type=mk_type)],
        "recs": [dict(common, all=[n], k=False, name=rec, numIndices=0, numMinors=1, numMotives=1,
                      numParams=0, rules=[{"ctor": mk, "nfields": 3, "rhs": rhs}], type=rec_type)]}})
    return st


def fixture():
    x = tiny_export.Export()
    x.axiom("True", x.prop())
    x.axiom("True.intro", x.const("True"))
    x.axiom("Other", x.type_())
    st = structure(x)
    B, T, I = x.const(st), x.const("True"), x.const("True.intro")
    for i, f in enumerate(FIELDS):
        x.thm(st + (f,), x.pi(B, x.type_()), x.lam(B, x.proj(st, i, x.bvar(0))))
    for f in ("casesOn", "recOn"):
        define(x, st + (f,), x.pi(B, x.type_()), x.lam(B, x.app(x.const(st + ("rec",)), x.bvar(0))))

    def acc(f, e):
        return x.app(x.const(st + (f,)), e)

    def reader(parts, value, typ=None):
        x.thm(parts, x.pi(B, T) if typ is None else typ, x.lam(B, value))
        made.append(parts)

    made = []
    p0 = x.proj(st, 0, x.bvar(0))
    reader(("viaproj",), p0)
    reader(("viaaccessor",), acc("beta", x.bvar(0)))
    reader(("helper",), x.app(I, acc("beta", x.bvar(0))))
    reader(("caller",), x.app(x.const("helper"), x.bvar(0)))
    reader(("destructures",), x.app(x.const(st + ("casesOn",)), x.bvar(0)))
    reader(("recurses",), x.app(x.const(st + ("rec",)), x.bvar(0)))
    reader(("usesrecon",), x.app(x.const(st + ("recOn",)), x.bvar(0)))
    reader(("typeonly",), I, x.pi(B, acc("gamma", x.bvar(0))))
    reader(("valueonly",), acc("gamma", x.bvar(0)))
    for last in ("_proof_1", "match_2", "eq_3", "match_1_1", "_cstage1"):
        reader(("w", last), x.app(p0, x.const(("True",))) if last == "_proof_1" else x.app(I, p0))
    numbered(x, ("_private", "M"), 0)
    reader(("_private", "M", 0, "hidden"), p0)
    reader(("foreign",), x.proj(("Other",), 0, x.bvar(0)))
    top = I
    for parts in made:
        top = x.app(top, x.const(parts))
    reader(("unreached",), p0)
    x.thm("top", T, top)
    return x


def triple(a, o, j):
    return {"all": a, "named_ours": o, "named_james": j}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        index = fixture().build(tmp)
        out, md = os.path.join(tmp, "out.json"), os.path.join(tmp, "out.md")
        cmd = [sys.executable, "-I", "-X", "utf8", TOOL, index, out, md, "--top", "top"]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        check(p.returncode == 0, "the tool runs (exit %d) %s" % (p.returncode, p.stderr[-400:]))
        if p.returncode:
            print("%d failure(s)" % len(failures))
            return 1
        res = json.load(open(out, encoding="utf-8"))
        root = res["roots"][0]
        fields = {f["field"]: f for f in root["fields"]}
        check(list(fields) == list(FIELDS), "one row per field, in field order: %s" % list(fields))

        def names(f):
            return sorted(d["name"] for d in fields[f]["declarations"])

        a = names("alpha")
        check(a == sorted(["viaproj", "w._proof_1", "w.match_2", "w.eq_3", "w.match_1_1", "w._cstage1",
                           "_private.M.0.hidden"]), "a `proj` read counts; the unreached reader and the "
              "accessor do not: %s" % a)
        # ours keeps viaproj, match_1_1, the private name; James's keeps viaproj and eq_3
        check(fields["alpha"]["line1"] == triple(7, 3, 2), "alpha line 1 %s" % fields["alpha"]["line1"])
        check(fields["alpha"]["with_accessor"] == triple(7, 3, 2),
              "alpha's accessor is not reached, so it adds nothing: %s" % fields["alpha"]["with_accessor"])
        rows = {d["name"]: d for d in fields["alpha"]["declarations"]}
        for name, ours, james in (("w._proof_1", False, False), ("w.match_2", False, False),
                                  ("w.eq_3", False, True), ("_private.M.0.hidden", True, False),
                                  ("w.match_1_1", True, False), ("w._cstage1", False, False)):
            got = rows.get(name, {})
            check((got.get("named_ours"), got.get("named_james")) == (ours, james),
                  "%s: named by ours %s, by James's %s (got %s, %s)"
                  % (name, ours, james, got.get("named_ours"), got.get("named_james")))
        check(names("beta") == ["helper", "viaaccessor"],
              "an accessor read counts; a read only through a helper is not credited to the caller: %s"
              % names("beta"))
        check(fields["beta"]["line1"] == triple(2, 2, 2), "beta line 1 %s" % fields["beta"]["line1"])
        check(fields["beta"]["with_accessor"] == triple(3, 3, 3),
              "the accessor itself is left out of line 1 and added in `+ accessor`: %s"
              % fields["beta"]["with_accessor"])
        g = {d["name"]: d for d in fields["gamma"]["declarations"]}
        check(sorted(g) == ["typeonly", "valueonly"], "gamma: %s" % sorted(g))
        check([(g[n]["in_type"], g[n]["in_value"]) for n in ("typeonly", "valueonly") if n in g]
              == [(True, False), (False, True)], "a read only in a type, and only in a value")
        check(fields["gamma"]["value_only"] == triple(1, 1, 1),
              "gamma value-only column %s" % fields["gamma"]["value_only"])
        el = sorted(d["name"] for d in root["eliminator"]["declarations"])
        check(el == ["destructures", "recurses"],
              "line 2 holds the casesOn and rec users, not casesOn or recOn themselves: %s" % el)
        check(root["eliminator"]["counts"] == triple(2, 2, 2), "line 2 %s" % root["eliminator"]["counts"])
        ro = [d["name"] for d in root["recOn"]["declarations"]]
        check(ro == ["usesrecon"], "a `.recOn` use is listed: %s" % ro)
        credited = {d["name"] for f in fields.values() for d in f["declarations"]}
        check(not credited & {"destructures", "recurses", "usesrecon", "caller", "foreign", "unreached"},
              "a destructuring credits no field; nor do rec, recOn, the caller or a foreign proj")
        text = open(md, encoding="utf-8").read() if os.path.exists(md) else ""
        check(all("| %s |" % f in text for f in FIELDS) and "usesrecon" in text,
              "the report has a row per field and lists the recOn use")
        again = subprocess.run(cmd, capture_output=True, text=True)
        check(again.returncode != 0, "an existing result is not overwritten")
        missing = [sys.executable, "-I", TOOL, index, os.path.join(tmp, "o2.json"), os.path.join(tmp, "o2.md"),
                   "--top", "top", "--top", "No.such_root"]
        p = subprocess.run(missing, capture_output=True, text=True)
        ok = p.returncode == 0 and os.path.exists(missing[4])
        if ok:
            r = json.load(open(missing[4], encoding="utf-8"))["roots"]
            ok = r[1] == {"top": "No.such_root", "in_index": False}
        check(ok, "a root that is not in the index is said to be so %s" % p.stderr[-300:])
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
