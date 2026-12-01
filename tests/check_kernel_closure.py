#!/usr/bin/env python3
"""Check tools/kernel_closure.py with tools/cut_export.py, on the Euclid sample only.

    python -I tests/check_kernel_closure.py

For two tops inside samples/translator/euclid-cone.ndjson:
 1. the cut is a valid export: tools/index_build.py indexes it with no refusal;
 2. it keeps at least what tools/path_find.py says the top needs;
 3. every kernel built-in the source defines is kept;
 4. if any of the Quot package is kept, all four and Eq are;
 5. every kept declaration means exactly what it meant: its portable hash
    (tools/reading_list_fingerprint.py) is the same in the cut as in the source;
 6. cutting the cut again, from the same top, changes nothing, byte for byte.
Then, on tiny hand-built exports (inputs from Codex's review, 2026-11-30):
 7. an incomplete Quot package is refused;
 8. a literal whose helper is missing, and a constant with no declaration, are
    refused;
 9. marks made from another index are refused by --verify;
10. asking for one member of a mutual block keeps the whole block and what only
    a recursor rule uses.
It does not touch the Odd Ladder or the RH export.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import index_read as IR                 # noqa: E402
import kernel_closure as KC             # noqa: E402
import cut_export as CE                 # noqa: E402
import path_find as PF                  # noqa: E402
import reading_list_fingerprint as RF   # noqa: E402

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TOPS = ["Nat.dvd_add_right", "Sample.exists_prime_dvd"]


def build(export, out):
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                        "--export", export, "--out", out], capture_output=True, text=True)
    return r.returncode == 0


def cut_once(index_dir, top, out_file):
    ix = IR.Index(index_dir)
    dm, em, info = KC.closure(ix, [top])
    stats = CE.cut(ix, dm, em, out_file)
    kept = {ix.name_full(ix.decl(d)[1]) for d in range(ix.counts["decl"]) if dm[d]}
    consts = {ix.name_full(c[0]) for d in range(ix.counts["decl"]) if dm[d] for c in ix.decl_consts(d)}
    ix.close()
    return kept, consts, info, stats


class Export:
    """A tiny lean4export 3.1.0 file, built by hand."""

    def __init__(self):
        with open(os.path.join(REPO, "samples", "translator", "sample0-two-plus-three",
                               "two_plus_three.ndjson"), "rb") as f:
            self.lines = [f.read().split(b"\n")[0]]
        self.names, self.nexpr = {"": 0}, 0
        self.put({"il": 1, "succ": 0})
        self.sort = self.expr(sort=1)

    def put(self, obj):
        self.lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())

    def name(self, full):
        if full not in self.names:
            pre, _, last = full.rpartition(".")
            parent = self.name(pre) if pre else 0
            i = self.names[full] = len(self.names)
            self.put({"in": i, "str": {"pre": parent, "str": last}})
        return self.names[full]

    def expr(self, **obj):
        self.put(dict(obj, ie=self.nexpr))
        self.nexpr += 1
        return self.nexpr - 1

    def const(self, full):
        n = self.name(full)
        return self.expr(const={"name": n, "us": []})

    def axiom(self, full, ty=None):
        n = self.name(full)
        self.put({"axiom": {"isUnsafe": False, "levelParams": [], "name": n,
                            "type": self.sort if ty is None else ty}})

    def data(self):
        return b"\n".join(self.lines) + b"\n"


def tiny(tmp, label, x):
    src, out = os.path.join(tmp, label + ".ndjson"), os.path.join(tmp, label + ".ix")
    with open(src, "wb") as f:
        f.write(x.data())
    assert build(src, out), "tiny export did not index"
    return out


def refused(index_dir, top, *words):
    ix = IR.Index(index_dir)
    try:
        KC.closure(ix, [top])
    except SystemExit as e:
        return all(w in str(e) for w in words)
    else:
        return False
    finally:
        ix.close()


def partial_quot(tmp):
    x = Export()
    x.axiom("Quot")
    return refused(tiny(tmp, "quot", x), "Quot", "Quot.mk", "Eq")


def missing_parts(tmp):
    x = Export()
    x.axiom("Char.ofNat")
    x.axiom("T", x.expr(strVal="x"))
    a = refused(tiny(tmp, "str", x), "T", "String.ofList")
    x = Export()
    x.axiom("T", x.expr(natVal="7"))
    b = refused(tiny(tmp, "nat", x), "T", "Nat")
    x = Export()
    x.axiom("T", x.const("Missing"))
    c = refused(tiny(tmp, "missing", x), "T", "Missing")
    return a and b and c


def swapped_marks(tmp):
    dirs = []
    for label, order in (("ab", ("A", "B")), ("ba", ("B", "A"))):
        x = Export()
        for n in ("A", "B"):
            x.name(n)
        for n in order:
            x.axiom(n)
        dirs.append(tiny(tmp, label, x))
    marks = os.path.join(tmp, "marks-ab")
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "kernel_closure.py"), dirs[0], "A",
                        "--marks", marks], capture_output=True)
    own = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "kernel_closure.py"), dirs[0],
                          "--verify", marks], capture_output=True)
    other = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "kernel_closure.py"), dirs[1],
                            "--verify", marks], capture_output=True)
    return r.returncode == 0 and own.returncode == 0 and other.returncode != 0


def mutual_block(tmp):
    x = Export()
    x.axiom("D")
    x.axiom("Unused")
    i, j, ri, rj, c = (x.name(n) for n in ("I", "J", "I.rec", "J.rec", "I.mk"))
    ci, d = x.const("I"), x.const("D")

    def typ(n, ctors):
        return {"all": [i, j], "ctors": ctors, "isRec": False, "isReflexive": False, "isUnsafe": False,
                "levelParams": [], "name": n, "numIndices": 0, "numNested": 0, "numParams": 0, "type": x.sort}

    def rec(n, rules):
        return {"all": [i, j], "isUnsafe": False, "k": False, "levelParams": [], "name": n, "numIndices": 0,
                "numMinors": 1, "numMotives": 2, "numParams": 0, "rules": rules, "type": ci}

    x.put({"inductive": {
        "types": [typ(i, [c]), typ(j, [])],
        "ctors": [{"cidx": 0, "induct": i, "isUnsafe": False, "levelParams": [], "name": c,
                   "numFields": 0, "numParams": 0, "type": ci}],
        "recs": [rec(ri, []), rec(rj, [{"ctor": c, "nfields": 0, "rhs": d}])]}})
    ix = IR.Index(tiny(tmp, "mutual", x))
    out = True
    for top in ("J", "J.rec"):
        dm = KC.closure(ix, [top])[0]
        kept = {ix.name_full(row[0]) for k in range(ix.counts["decl"]) if dm[k] for row in ix.decl_consts(k)}
        out &= kept == {"I", "J", "I.mk", "I.rec", "J.rec", "D"}
    ix.close()
    return out


def review_checks(tmp):
    ok = True
    for label, fn in (("7. an incomplete Quot package is refused", partial_quot),
                      ("8. missing literal helpers and constants are refused", missing_parts),
                      ("9. --verify refuses marks from another index", swapped_marks),
                      ("10. a mutual block comes whole, with what only a rule uses", mutual_block)):
        try:
            good, extra = fn(tmp), ""
        except BaseException as e:  # noqa: BLE001  (SystemExit too)
            good, extra = False, " (raised %s: %s)" % (type(e).__name__, str(e)[:60])
        print("%s  %s%s" % ("PASS" if good else "FAIL", label, extra))
        ok &= good
    return ok


def main():
    tmp = tempfile.mkdtemp()
    ok = True
    try:
        src = os.path.join(tmp, "src")
        assert build(EUCLID, src)
        six = IR.Index(src)
        src_portable = RF.all_portable(six)
        defined = {six.name_full(c[0]) for d in range(six.counts["decl"]) for c in six.decl_consts(d)}
        builtins_in_source = [b for b in KC.BUILTINS if b in defined]
        six.close()
        for top in TOPS:
            cut1 = os.path.join(tmp, top + ".cut.ndjson")
            kept, consts, info, stats = cut_once(src, top, cut1)
            ix1dir = os.path.join(tmp, top + ".ix1")
            valid = build(cut1, ix1dir)
            checks = [("1. the cut indexes with no refusal", valid)]
            if valid:
                sx = IR.Index(src)
                need = {n for n, _, _ in PF.Paths(sx, top).needed()} | {top}
                sx.close()
                checks.append(("2. it keeps everything path_find says %s needs (%d)" % (top, len(need)),
                               need <= kept))
                cx = IR.Index(ix1dir)
                cut_portable = RF.all_portable(cx)
                cx.close()
                checks.append(("3. every built-in the source defines is kept (%d)" % len(builtins_in_source),
                               all(b in consts for b in builtins_in_source)))
                quot = [q for q in KC.QUOT if q in consts]
                checks.append(("4. the Quot package is kept whole, with Eq, or not at all",
                               not quot or (len(quot) == 4 and "Eq" in consts)))
                checks.append(("5. every kept declaration means what it meant (%d)" % len(cut_portable),
                               all(src_portable.get(n) == h for n, h in cut_portable.items())))
                cut2 = os.path.join(tmp, top + ".cut2.ndjson")
                _, _, _, stats2 = cut_once(ix1dir, top, cut2)
                checks.append(("6. cutting the cut again changes nothing", stats2["sha256"] == stats["sha256"]))
            print("%s: kept %d of %d declarations, %d of %d expressions, %d bytes"
                  % (top, info["declarations_kept"], info["declarations_total"],
                     info["expressions_kept"], info["expressions_total"], stats["bytes"]))
            for label, good in checks:
                print("  %s  %s" % ("PASS" if good else "FAIL", label))
                ok = ok and good
        ok = review_checks(tmp) and ok
    finally:
        shutil.rmtree(tmp)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
