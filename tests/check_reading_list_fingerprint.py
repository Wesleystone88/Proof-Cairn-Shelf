#!/usr/bin/env python3
"""Check tools/reading_list_fingerprint.py on the Euclid sample only.

    python -I tests/check_reading_list_fingerprint.py

A. Renumbering. tests/reemit_export.py writes the same export with every id
   renumbered and the lines in another order. The portable fingerprint of the
   reading list of Sample.exists_prime_above must be identical, and so must
   every declaration's portable hash; the shelf-local fingerprint must differ.
B. Sensitivity. Flipping one binder from default to implicit in the type of a
   declaration on the list must change the portable fingerprint.
C. Determinism. Two runs give identical output.
D. Inputs from Codex's review (2026-11-30), on tiny hand-built exports: the list
   hashes cover the reading list and not the top; an opaque's value is in the
   shelf-local hash; inductive and constructor tops work; names that print alike
   are all kept; the re-emitter keeps declaration order; renumbering keeps every
   hash on awkward lines, and a changed binder name or metadata value does not.
F. --binder-blind: two exports differing only in binder names and kinds have the
   same binder-blind hashes and different strict ones, for a lambda, a forall and a
   let; a changed binder type changes both; the shelf-local fingerprint is the same
   with or without the option.
G. The two bulk modes (--all-portable, --portable-of) say which scheme made a saved
   file (Codex's fourth review): binder-blind files carry "binder_blind": true, strict
   files stay bare maps as before, and --compare refuses to set a strict file against a
   binder-blind one, even when the values coincide.
It does not touch the Odd Ladder or the RH export (FRAMEWORK.md Addendum 6).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import index_read as IR                    # noqa: E402
import reading_list_fingerprint as RF      # noqa: E402

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TOP = "Sample.exists_prime_above"


def build(export, out):
    subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                    "--export", export, "--out", out], check=True, capture_output=True)
    return IR.Index(out)


def flip_one_binder(src, dst):
    """Flip the first default binder in the type of the first `def` on the list."""
    ix = IR.Index(os.path.join(os.path.dirname(dst), "orig"))
    from reading_list import ReadingList
    p = ReadingList(ix, TOP)
    target = None
    for d in sorted(p.depth):
        if IR.DECL_KINDS[ix.decl(d)[0]] == "def":
            e = ix.decl(d)[2]
            while ix.expr(e)[0] in (4, 5) and IR.BINDERS[ix.expr(e)[1]] != "default":
                e = ix.expr(e)[4]                  # walk into the body
            if ix.expr(e)[0] in (4, 5):
                target = (ix.name_full(ix.decl(d)[1]), e)
                break
    ix.close()
    if target is None:
        raise SystemExit("no definition with a default binder on the list")
    with open(src, "rb") as f:
        lines = f.read().split(b"\n")
    for k, line in enumerate(lines):
        if line.startswith(b"{") and b'"ie":%d' % target[1] in line:
            o = json.loads(line)
            if o.get("ie") == target[1]:
                kind = "lam" if "lam" in o else "forallE"
                o[kind]["binderInfo"] = "implicit"
                lines[k] = json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
                break
    with open(dst, "wb") as f:
        f.write(b"\n".join(lines))
    return target[0]


class Export:
    """A tiny lean4export 3.1.0 file, built by hand."""

    def __init__(self):
        with open(os.path.join(REPO, "samples", "translator", "sample0-two-plus-three",
                               "two_plus_three.ndjson"), "rb") as f:
            self.lines = [f.read().split(b"\n")[0]]
        self.names, self.nlevel, self.nexpr = {(): 0}, 0, 0

    def put(self, obj):
        self.lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())

    def name(self, *parts):
        if parts not in self.names:
            pre = self.name(*parts[:-1])
            i = self.names[parts] = len(self.names)
            last = parts[-1]
            if isinstance(last, int):
                self.put({"in": i, "num": {"i": last, "pre": pre}})
            else:
                self.put({"in": i, "str": {"pre": pre, "str": last}})
        return self.names[parts]

    def level(self, **obj):
        self.nlevel += 1
        self.put(dict(obj, il=self.nlevel))
        return self.nlevel

    def expr(self, **obj):
        self.put(dict(obj, ie=self.nexpr))
        self.nexpr += 1
        return self.nexpr - 1

    def const(self, n, us=()):
        return self.expr(const={"name": n, "us": list(us)})

    def decl(self, kind, name, ty, value=None, params=()):
        body = {"levelParams": list(params), "name": name, "type": ty}
        if kind in ("thm", "def", "opaque"):
            body.update(all=[name], value=value)
        if kind == "def":
            body.update(hints="abbrev", safety="safe")
        if kind in ("axiom", "opaque"):
            body.update(isUnsafe=False)
        self.put({kind: body})

    def bytes(self):
        return b"\n".join(self.lines) + b"\n"


def open_tiny(tmp, label, data):
    src = os.path.join(tmp, label + ".ndjson")
    with open(src, "wb") as f:
        f.write(data)
    return build(src, os.path.join(tmp, label)), src


def two_theorems():
    x = Export()
    sort0 = x.expr(sort=0)
    v0, v1 = x.expr(bvar=0), x.expr(bvar=1)
    arrow = x.expr(forallE={"binderInfo": "default", "body": v1, "name": x.name("h"), "type": v0})
    ty = x.expr(forallE={"binderInfo": "default", "body": arrow, "name": x.name("p"), "type": sort0})
    inner = x.expr(lam={"binderInfo": "default", "body": v0, "name": x.name("h"), "type": v0})
    proof = x.expr(lam={"binderInfo": "default", "body": inner, "name": x.name("p"), "type": sort0})
    x.decl("thm", x.name("P"), ty, proof)
    x.decl("thm", x.name("Q"), ty, proof)
    return x.bytes()


def opaque(value_is):
    x = Export()
    sort0 = x.expr(sort=0)
    for n in ("True", "False"):
        x.decl("axiom", x.name(n), sort0)
    value = x.const(x.name(value_is))
    x.decl("opaque", x.name("O"), sort0, value)
    o = x.const(x.name("O"))
    x.decl("thm", x.name("T"), x.expr(forallE={"binderInfo": "default", "body": o, "name": x.name("h"),
                                               "type": o}), o)
    return x.bytes()


def inductive():
    x = Export()
    one = x.level(succ=0)
    sort1 = x.expr(sort=one)
    i, c, r = x.name("I"), x.name("I", "c"), x.name("I", "rec")
    ci = x.const(i)
    x.put({"inductive": {
        "types": [{"all": [i], "ctors": [c], "isRec": False, "isReflexive": False, "isUnsafe": False,
                   "levelParams": [], "name": i, "numIndices": 0, "numNested": 0, "numParams": 0,
                   "type": sort1}],
        "ctors": [{"cidx": 0, "induct": i, "isUnsafe": False, "levelParams": [], "name": c,
                   "numFields": 0, "numParams": 0, "type": ci}],
        "recs": [{"all": [i], "isUnsafe": False, "k": False, "levelParams": [], "name": r,
                  "numIndices": 0, "numMinors": 1, "numMotives": 1, "numParams": 0,
                  "rules": [{"ctor": c, "nfields": 0, "rhs": ci}], "type": ci}]}})
    return x.bytes()


def look_alike():
    x = Export()
    sort0 = x.expr(sort=0)
    for parts in (("A.B",), ("A", "B"), ("N", 1), ("N", "1")):
        x.decl("axiom", x.name(*parts), sort0)
    return x.bytes()


def a_then_t():
    x = Export()
    a = x.name("A")
    sort0 = x.expr(sort=0)
    x.decl("axiom", a, sort0)
    t_ = x.name("T")
    x.decl("axiom", t_, x.const(a))
    return x.bytes()


def awkward(binder="x", meta=1):
    x = Export()
    u, v = x.name("u"), x.name("v")
    lu, lv = x.level(param=u), x.level(param=v)
    top = x.level(max=[lu, lv])
    s = x.expr(sort=top)
    body = x.expr(bvar=0)
    lam = x.expr(lam={"binderInfo": "default", "body": body, "name": x.name(binder, 3), "type": s})
    md = x.expr(mdata={"data": {"name": meta}, "expr": lam})
    nat = x.expr(natVal="1")
    string = x.expr(strVal="1")
    app = x.expr(app={"arg": nat, "fn": md})
    app2 = x.expr(app={"arg": string, "fn": app})
    x.decl("def", x.name("W"), s, app2, params=[u, v])
    x.decl("axiom", x.name("Z"), x.const(x.name("W"), [lu, lv]), params=[u, v])
    return x.bytes()


def reemit(src, dst):
    subprocess.run([sys.executable, "-I", os.path.join(REPO, "tests", "reemit_export.py"), src, dst], check=True)


def review_checks(tmp):
    out = []

    def attempt(label, fn):
        try:
            out.append((label, fn()))
        except Exception as e:  # noqa: BLE001
            out.append(("%s (raised %s: %s)" % (label, type(e).__name__, str(e)[:60]), False))

    def empty_lists():
        ix, _ = open_tiny(tmp, "pq", two_theorems())
        p, q = RF.fingerprints(ix, "P"), RF.fingerprints(ix, "Q")
        ix.close()
        return (p["declarations"] == q["declarations"] == 0 and p["portable"] == q["portable"]
                and p["shelf_local"] == q["shelf_local"] and p["top_portable"] != q["top_portable"])

    def opaque_value():
        a, _ = open_tiny(tmp, "o1", opaque("True"))
        b, _ = open_tiny(tmp, "o2", opaque("False"))
        fa, fb = RF.fingerprints(a, "T"), RF.fingerprints(b, "T")
        a.close()
        b.close()
        return fa["shelf_local"] != fb["shelf_local"] and fa["portable"] != fb["portable"]

    def inductive_tops():
        ix, _ = open_tiny(tmp, "ind", inductive())
        a, b = RF.fingerprints(ix, "I"), RF.fingerprints(ix, "I.c")
        ix.close()
        return a["top_portable"] == b["top_portable"] and a["portable"] == b["portable"]

    def alike():
        ix, _ = open_tiny(tmp, "alike", look_alike())
        n = len(RF.all_portable(ix))
        ix.close()
        return n == 4

    def order():
        ix, src = open_tiny(tmp, "at", a_then_t())
        ix.close()
        dst = os.path.join(tmp, "at-re.ndjson")
        reemit(src, dst)
        with open(dst, "rb") as f:
            lines = [json.loads(line) for line in f.read().split(b"\n")[:-1]]
        names = {o["in"]: o["str"]["str"] for o in lines if "in" in o}
        return [names[o["axiom"]["name"]] for o in lines if "axiom" in o] == ["A", "T"]

    def renumber_awkward():
        a, src = open_tiny(tmp, "aw", awkward())
        dst = os.path.join(tmp, "aw-re.ndjson")
        reemit(src, dst)
        b = build(dst, os.path.join(tmp, "aw-re-ix"))
        same = RF.all_portable(a) == RF.all_portable(b) and a.fingerprint != b.fingerprint
        base = RF.all_portable(a)
        a.close()
        b.close()
        changed = []
        for label, data in (("aw-binder", awkward(binder="y")), ("aw-meta", awkward(meta=2))):
            c, _ = open_tiny(tmp, label, data)
            h = RF.all_portable(c)
            c.close()
            changed.append(h["W"] != base["W"] and h["Z"] == base["Z"])
        return same and all(changed)

    attempt("D. two theorems with empty reading lists share the list hashes", empty_lists)
    attempt("D. an opaque's changed value changes the shelf-local hash", opaque_value)
    attempt("D. an inductive top and its constructor both work", inductive_tops)
    attempt("D. names that print alike are all kept (4 of 4)", alike)
    attempt("D. the re-emitter keeps declarations in order", order)
    attempt("D. renumbering awkward lines keeps hashes; binder name and metadata do not", renumber_awkward)
    return out


def binders(name="h", kind="default", let_name="y", bound_type="N"):
    """def D : forall (name : T), N := fun (name : T) => let let_name : N := name; let_name"""
    x = Export()
    sort0 = x.expr(sort=0)
    for n in ("N", "M"):
        x.decl("axiom", x.name(n), sort0)
    n, t = x.const(x.name("N")), x.const(x.name(bound_type))
    v0 = x.expr(bvar=0)
    ty = x.expr(forallE={"binderInfo": kind, "body": n, "name": x.name(name), "type": t})
    let = x.expr(letE={"body": v0, "name": x.name(let_name), "nondep": False, "type": n, "value": v0})
    x.decl("def", x.name("D"), ty, x.expr(lam={"binderInfo": kind, "body": let, "name": x.name(name), "type": t}))
    x.decl("thm", x.name("T"), x.expr(forallE={"binderInfo": kind, "body": x.const(x.name("D")),
                                               "name": x.name(name), "type": x.const(x.name("D"))}), n)
    return x.bytes()


def binder_blind(tmp):
    """The cases of F. Returns True when all hold."""
    made = {}
    for label, kw in (("base", {}), ("name", {"name": "k"}), ("kind", {"kind": "implicit"}),
                      ("let", {"let_name": "z"}), ("type", {"bound_type": "M"})):
        ix, _ = open_tiny(tmp, "bb-" + label, binders(**kw))
        made[label] = {"strict": RF.portable_of(ix, ["D"])["D"], "blind": RF.portable_of(ix, ["D"], True)["D"],
                       "list": RF.fingerprints(ix, "T"), "list_blind": RF.fingerprints(ix, "T", True)}
        ix.close()
    base, good = made["base"], True
    for label, what in (("name", "a binder's name"), ("kind", "a binder's kind"), ("let", "a let's name")):
        m = made[label]
        ok = (m["strict"] != base["strict"] and m["blind"] == base["blind"]
              and m["list"]["portable"] != base["list"]["portable"]
              and m["list_blind"]["portable"] == base["list_blind"]["portable"])
        print("%s  F. changing %s: strict hashes differ, binder-blind ones do not" % ("PASS" if ok else "FAIL", what))
        good &= ok
    m = made["type"]
    ok = (m["strict"] != base["strict"] and m["blind"] != base["blind"]
          and m["list_blind"]["portable"] != base["list_blind"]["portable"])
    print("%s  F. changing a binder's type: both differ" % ("PASS" if ok else "FAIL"))
    good &= ok
    ok = (base["list"]["shelf_local"] == base["list_blind"]["shelf_local"] and "binder_blind" not in base["list"]
          and base["list_blind"]["binder_blind"] is True and base["strict"] != base["blind"])
    print("%s  F. the option changes only the portable hashes, and says so" % ("PASS" if ok else "FAIL"))
    return good & ok


def cli(*args):
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "reading_list_fingerprint.py")]
                       + list(args), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def bulk_schemes(tmp):
    """The cases of G. Returns True when all hold."""
    names = os.path.join(tmp, "g-names.json")
    with open(names, "w", encoding="utf-8") as f:
        json.dump(["N", "D"], f)
    out, api = {}, {}
    for label, kw in (("base", {}), ("name", {"name": "k"})):
        ix, _ = open_tiny(tmp, "g-" + label, binders(**kw))
        folder = ix.folder
        api[label] = {"all": RF.all_portable(ix), "all_blind": RF.all_portable(ix, True),
                      "of": RF.portable_of(ix, ["N", "D"]), "of_blind": RF.portable_of(ix, ["N", "D"], True)}
        ix.close()
        for mode in ("all", "of"):
            for blind in (False, True):
                path = os.path.join(tmp, "g-%s-%s-%s.json" % (label, mode, "blind" if blind else "strict"))
                args = [folder, "--all-portable", path] if mode == "all" else [folder, "--portable-of", names,
                                                                              "--out", path]
                code, text = cli(*(args + (["--binder-blind"] if blind else [])))
                if code:
                    print("FAIL  G. the command failed: %s" % text[-300:])
                    return False
                out[(label, mode, blind)] = path
    good = True

    def report(ok, what):
        nonlocal good
        print("%s  G. %s" % ("PASS" if ok else "FAIL", what))
        good &= ok

    for mode in ("all", "of"):
        strict = load_json(out[("base", mode, False)])
        blind = load_json(out[("base", mode, True)])
        report(strict == api["base"][mode], "%s: strict output is still the bare map" % mode)
        report(isinstance(blind, dict) and blind.get("binder_blind") is True
               and blind.get("hashes") == api["base"][mode + "_blind"],
               "%s: binder-blind output says so, and holds the blind hashes" % mode)
        hashes = blind.get("hashes", {})
        report(strict["N"] == hashes.get("N") and strict["D"] != hashes.get("D"),
               "%s: the binder-free declaration has one value in both schemes, the other differs" % mode)
        code, text = cli("--compare", out[("base", mode, False)], out[("base", mode, True)])
        report(code != 0 and "mixed" in text, "%s: strict against binder-blind is refused (exit %s)" % (mode, code))
        code, text = cli("--compare", out[("base", mode, True)], out[("name", mode, True)])
        report(code == 0 and "differ 0" in text, "%s: blind against blind, a renamed binder: no difference" % mode)
        code, text = cli("--compare", out[("base", mode, False)], out[("name", mode, False)])
        want = "differ 2" if mode == "all" else "differ 1"       # D and T hold the binder; only D is asked for
        report(code == 0 and want in text, "%s: strict against strict, a renamed binder: %s" % (mode, want))
    code, text = cli(os.path.join(tmp, "g-base"), "--portable-of", out[("base", "all", True)], "--out",
                     os.path.join(tmp, "g-from-wrapped.json"))
    report(code == 0 and load_json(os.path.join(tmp, "g-from-wrapped.json")) == api["base"]["all"],
           "a binder-blind bulk file can name the declarations to hash")
    return good


def main():
    tmp = tempfile.mkdtemp()
    ok = True
    try:
        a = build(EUCLID, os.path.join(tmp, "orig"))
        fa = RF.fingerprints(a, TOP)
        pa = RF.all_portable(a)
        fa2 = RF.fingerprints(a, TOP)
        a.close()
        re = os.path.join(tmp, "re.ndjson")
        subprocess.run([sys.executable, "-I", os.path.join(REPO, "tests", "reemit_export.py"), EUCLID, re],
                       check=True)
        b = build(re, os.path.join(tmp, "re"))
        fb = RF.fingerprints(b, TOP)
        pb = RF.all_portable(b)
        b.close()
        checks = [
            ("A. the re-emitted export has a different index fingerprint", fa["index_fingerprint"] != fb["index_fingerprint"]),
            ("A. portable fingerprint unchanged by renumbering", fa["portable"] == fb["portable"]),
            ("A. every declaration's portable hash unchanged (%d)" % len(pa), pa == pb),
            ("A. shelf-local fingerprint changed by renumbering", fa["shelf_local"] != fb["shelf_local"]),
            ("C. two runs give identical output", fa == fa2),
        ]
        mutated = os.path.join(tmp, "mutated.ndjson")
        name = flip_one_binder(EUCLID, mutated)
        c = build(mutated, os.path.join(tmp, "mut"))
        fc = RF.fingerprints(c, TOP)
        pc = RF.all_portable(c)
        c.close()
        checks.append(("B. one binder flipped in %s changes the portable fingerprint" % name,
                       fc["portable"] != fa["portable"] and pc[name] != pa[name]))
        checks += review_checks(tmp)
        six = IR.Index(os.path.join(tmp, "orig"))
        some = sorted(pa)[::9]
        alone = RF.portable_of(six, some)
        try:
            RF.portable_of(six, ["No.Such.Name"])
            refused = False
        except IR.BadIndex:
            refused = True
        six.close()
        checks.append(("E. names-only hashes equal the whole-export ones (%d); an unknown name is refused" % len(some),
                       alone == {n: pa[n] for n in some} and refused))
        checks.append(("F. binder-blind hashes ignore binder names and kinds and nothing else", binder_blind(tmp)))
        checks.append(("G. the bulk modes identify their scheme", bulk_schemes(tmp)))
        for label, good in checks:
            print("%s  %s" % ("PASS" if good else "FAIL", label))
            ok = ok and good
        print("reading list: %d declarations, %d lines; portable %s" % (fa["declarations"], fa["lines"], fa["portable"][:16]))
    finally:
        shutil.rmtree(tmp)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
