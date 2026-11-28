#!/usr/bin/env python3
"""Stage 4 step 3: do the two index builders agree?

    python tests/compare_builders.py

Builds the compiled builder (tools/index_build_c/), then gives the same inputs
to it and to the Python reference (tools/index_build.py), used here only as a
black box, in fresh temporary folders.

REQUIRED (the exit code depends on these):
  A. every build input of the stage-4 tests, its non-canonical variant, and two
     extra exports that use every line kind and the line-position boundaries:
     every index file, MANIFEST.json and the fingerprint are byte-identical;
  B. the same through shelf pages: Python reads the store, the compiled builder
     reads tools/shelf_cat.py on stdin;
  C. every refusal control of the stage-4 tests: both refuse, same rule;
  D. a non-empty output folder: both refuse;
  E. erratum 1 (INDEX-ERRATA.md): both refuse each of the six probes, and every
     other listed place, under the same rule; near misses build identically.
PROBES (reported, not counted): inputs where INDEX.md leaves a choice open.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import shutil

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
sys.path.insert(0, os.path.join(REPO, "tools", "index_build_c"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage4"))
import build as CB           # noqa: E402
import erratum1 as E1          # noqa: E402
import index_build as IB     # noqa: E402
import make_synth            # noqa: E402
import shelf_stream as SS    # noqa: E402

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TWO = os.path.join(REPO, "samples", "translator", "sample0-two-plus-three", "two_plus_three.ndjson")
EXAMPLE_300 = os.path.join(REPO, "fixtures", "lean4export-example", "Nat.add_succ.ndjson")


def read(p):
    with open(p, "rb") as f:
        return f.read()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def j(lines):
    return b"\n".join(lines) + b"\n"


META = read(TWO).split(b"\n")[0]


# ---------------------------------------------------------------- inputs

def every_kind():
    """A small export using every line kind, every binderInfo, odd strings,
    big numbers and a block with several types, constructors and recursors."""
    lines = [META]
    odd = 'q"\\\b\f\n\r\t\x01\x1f\x7f /é \U0001d54f'
    n = 0
    for part in ["Nat", "", odd, "x"]:
        n += 1
        lines.append(canon({"in": n, "str": {"pre": 0, "str": part}}))
    for num in [0, 7, 2 ** 32, 2 ** 64 - 1]:
        n += 1
        lines.append(canon({"in": n, "num": {"i": num, "pre": 1}}))
    for k, lv in enumerate([{"succ": 0}, {"max": [0, 1]}, {"imax": [1, 2]}, {"param": 1}], 1):
        lines.append(canon(dict(lv, il=k)))
    exprs = [{"bvar": 0}, {"bvar": 4294967295}, {"sort": 1},
             {"const": {"name": 1, "us": []}}, {"const": {"name": 1, "us": [0, 1, 2]}},
             {"app": {"fn": 0, "arg": 1}}]
    for bi in ["default", "implicit", "strictImplicit", "instImplicit"]:
        exprs.append({"lam": {"binderInfo": bi, "body": 0, "name": 1, "type": 2}})
        exprs.append({"forallE": {"binderInfo": bi, "body": 2, "name": 4, "type": 0}})
    exprs += [{"letE": {"body": 1, "name": 2, "nondep": True, "type": 3, "value": 4}},
              {"const": {"name": 2, "us": [3]}},
              {"letE": {"body": 5, "name": 1, "nondep": False, "type": 0, "value": 2}},
              {"proj": {"idx": 3, "struct": 0, "typeName": 1}},
              {"mdata": {"data": {}, "expr": 0}},
              {"mdata": {"data": {"b": [1, -2, True, False, None, {"z": odd, "a": 10 ** 30}],
                                  "a": "é", "é": 0, "Z": []}, "expr": 1}},
              {"natVal": "0"}, {"natVal": "123456789012345678901234567890"},
              {"strVal": ""}, {"strVal": odd}]
    for i, e in enumerate(exprs):
        lines.append(canon(dict(e, ie=i)))
    base = {"levelParams": [1], "name": 1, "type": 2}
    lines.append(canon({"thm": dict(base, all=[1], value=3)}))
    lines.append(canon({"def": dict(base, all=[1], hints={"regular": 10 ** 25}, safety="safe", value=4)}))
    lines.append(canon({"opaque": dict(base, all=[1], isUnsafe=False, value=5)}))
    lines.append(canon({"axiom": dict(base, isUnsafe=False)}))
    lines.append(canon({"quot": dict(base, kind="type")}))
    lines.append(b'{"thm": {"value": 1, "type": 2, "name": 3, "levelParams": ["x"], "all": []}}')

    def typ(name, t):
        return {"all": [1], "ctors": [2], "isRec": False, "isReflexive": False, "isUnsafe": False,
                "levelParams": [], "name": name, "numIndices": 0, "numNested": 0, "numParams": 0,
                "type": t}

    def ctor(name, t):
        return {"cidx": 0, "induct": 1, "isUnsafe": False, "levelParams": [], "name": name,
                "numFields": 0, "numParams": 0, "type": t}

    def rec(name, t, rules):
        return {"all": [1], "isUnsafe": False, "k": False, "levelParams": [], "name": name,
                "numIndices": 0, "numMinors": 0, "numMotives": 1, "numParams": 0,
                "rules": rules, "type": t}

    lines.append(canon({"inductive": {
        "types": [typ(1, 2), typ(2, 3)], "ctors": [ctor(3, 4), ctor(4, 5), ctor(5, 6)],
        "recs": [rec(6, 7, [{"ctor": 3, "nfields": 0, "rhs": 1}, {"ctor": 4, "nfields": 2, "rhs": 2}]),
                 rec(7, 8, []), rec(8, 9, [{"ctor": 5, "nfields": 1, "rhs": 3}])]}}))
    lines.append(canon({"inductive": {"types": [typ(1, 2)], "ctors": [], "recs": []}}))
    return j(lines)


def exactly_lines(total):
    """meta plus total-1 expression lines."""
    return j([META] + [canon({"bvar": i % 7, "ie": i}) for i in range(total - 1)])


def non_canonical_euclid():
    """The stage-4 test H8 variant: reordered keys and an escaped letter."""
    lines = read(EUCLID).split(b"\n")[:-1]
    e = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"app"'))
    n = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"in"') and b'"str":"Nat"' in ln)
    o = json.loads(lines[e])
    lines[e] = b'{"ie":%d,"app":{"fn":%d,"arg":%d}}' % (o["ie"], o["app"]["fn"], o["app"]["arg"])
    lines[n] = lines[n].replace(b'"Nat"', b'"\\u004eat"')
    return j(lines)


def build_inputs():
    out = [("euclid", read(EUCLID)), ("two_plus_three", read(TWO))]
    for seed, n in ((7, 1500), (11, 3000), (23, 400)):
        out.append(("synthetic seed %d" % seed, make_synth.build(decls=n, seed=seed, first_ie=0)[0]))
    out.append(("euclid, non-canonical (H8)", non_canonical_euclid()))
    out.append(("every line kind", every_kind()))
    out.append(("meta line only", META + b"\n"))
    for total in (4095, 4096, 4097, 8192, 8193):
        out.append(("exactly %d lines" % total, exactly_lines(total)))
    return out


def refusal_controls():
    """The stage-4 test H7 cases."""
    data = make_synth.build(decls=400, seed=23, first_ie=0)[0]
    lines = data.split(b"\n")[:-1]
    e = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"app"'))
    ie = json.loads(lines[e])["ie"]
    swap = lambda new: j(lines[:e] + [new] + lines[e + 1:])  # noqa: E731
    return [
        ("R1: lean4export 3.0.0 example", read(EXAMPLE_300), "R1"),
        ("R1: a second meta line", j(lines + [lines[0]]), "R1"),
        ("R2: no final newline", data[:-1], "R2"),
        ("R2: an empty line", j(lines[:5] + [b""] + lines[5:]), "R2"),
        ("R3: unknown expression kind", swap(b'{"fvar":1,"ie":%d}' % ie), "R3"),
        ("R3: an extra key", swap(lines[e].replace(b'"fn"', b'"x":1,"fn"')), "R3"),
        ("R3: true where a number belongs", swap(b'{"bvar":true,"ie":%d}' % ie), "R3"),
        ("R3: a declaration with a missing key",
         j([ln.replace(b'"levelParams":[],', b"", 1) if ln.startswith(b'{"thm"') else ln
            for ln in lines]), "R3"),
        ("R4: expressions numbered from 1", make_synth.build(decls=50, seed=3, first_ie=1)[0], "R4"),
        ("R4: an id defined twice",
         make_synth.build(decls=50, seed=3, first_ie=0, forge_dup=True)[0], "R4"),
        ("R5: a number too big for 4 bytes", swap(b'{"bvar":4294967296,"ie":%d}' % ie), "R5"),
    ]


def probes():
    one = lambda *ls: j([META] + list(ls))  # noqa: E731
    thm = b'{"thm":{"all":[],"levelParams":[],"name":%s,"type":0,"value":0}}'
    return [
        ("empty file", b""),
        ("meta line with spaces", b'{ "meta": {"format": {"version": "3.1.0"}} }\n'),
        ("meta line with a second top-level key", b'{"meta":{"format":{"version":"3.1.0"}},"x":1}\n'),
        ("format version 3.1 (no third part)", b'{"meta":{"format":{"version":"3.1"}}}\n'),
        ("format version 3.10.0", b'{"meta":{"format":{"version":"3.10.0"}}}\n'),
        ("meta key on a later line with another key", one(b'{"bvar":0,"ie":0,"meta":1}')),
        ("mdata data is a list", one(b'{"ie":0,"mdata":{"data":[],"expr":0}}')),
        ("negative reference", one(b'{"bvar":-1,"ie":0}')),
        ("reference -0", one(b'{"bvar":-0,"ie":0}')),
        ("reference 1.0", one(b'{"bvar":1.0,"ie":0}')),
        ("numeric name part 2^64", one(b'{"in":1,"num":{"i":18446744073709551616,"pre":0}}')),
        ("id 2^64", one(b'{"bvar":0,"ie":18446744073709551616}')),
        ("wrong id and number too big", one(b'{"bvar":4294967296,"ie":5}')),
        ("wrong id and bad shape", one(b'{"bvar":true,"ie":5}')),
        ("two kinds on one line", one(b'{"bvar":0,"ie":0,"sort":0}')),
        ("declaration plus another key", one(thm[:-1] % b"1" + b',"x":1}')),
        ("natVal empty", one(b'{"ie":0,"natVal":""}')),
        ("natVal with a sign", one(b'{"ie":0,"natVal":"-1"}')),
        ("natVal with leading zeros", one(b'{"ie":0,"natVal":"007"}')),
        ("natVal with non-ASCII digits", one('{"ie":0,"natVal":"٣"}'.encode("utf-8"))),
        ("invalid UTF-8", one(b'{"ie":0,"strVal":"\xff"}')),
        ("max with three levels", one(b'{"il":1,"max":[0,0,0]}')),
        ("unknown binderInfo", one(b'{"ie":0,"lam":{"binderInfo":"x","body":0,"name":0,"type":0}}')),
        ("nondep is 1", one(b'{"ie":0,"letE":{"body":0,"name":0,"nondep":1,"type":0,"value":0}}')),
        ("inductive with no types", one(b'{"inductive":{"ctors":[],"recs":[],"types":[]}}')),
        ("not JSON", one(b"hello")),
        ("a list as a line", one(b"[]")),
        ("CRLF line endings", read(TWO).replace(b"\n", b"\r\n")),
        ("escaped slash", one(b'{"ie":0,"strVal":"\\/"}')),
        ("uppercase hex escape", one(b'{"ie":0,"strVal":"\\u001F"}')),
        ("-0 inside mdata data", one(b'{"ie":0,"mdata":{"data":{"a":-0},"expr":0}}')),
    ]


# ---------------------------------------------------------------- running

def index_files(folder):
    return {n: read(os.path.join(folder, n)) for n in os.listdir(folder) if n != "BUILD.json"}


def run_python(out, path=None, store=None, pages=None):
    """("built", fingerprint) / ("refused", message) / ("crashed", type)."""
    try:
        if store:
            fp = IB.build(out, store=store, pages=pages)[0]
        else:
            fp = IB.build(out, export=path)[0]
        return "built", fp
    except IB.Refused as e:
        return "refused", str(e)
    except Exception as e:  # noqa: BLE001  (report it, don't print its source)
        return "crashed", type(e).__name__


def run_compiled(exe, out, path=None, data=None):
    r = subprocess.run([exe, "--out", out, path if path else "-"], input=data,
                       capture_output=True)
    if r.returncode == 0:
        return "built", r.stdout.decode().strip()
    msg = r.stderr.decode("utf-8", "replace").strip()
    if r.returncode == 2:
        return "refused", msg
    return "crashed", "exit %d %s" % (r.returncode, msg)


def rule_of(msg):
    m = re.search(r"\bR[1-5]\b", msg)
    return m.group(0) if m else "?"


def line_of(msg):
    m = re.search(r"\bline (\d+)", msg)
    return m.group(1) if m else "-"


def differences(a, b):
    fa, fb = index_files(a), index_files(b)
    out = ["only in one: %s" % n for n in sorted(set(fa) ^ set(fb))]
    out += ["differs: %s" % n for n in sorted(set(fa) & set(fb)) if fa[n] != fb[n]]
    return out


def describe(kind, value):
    if kind == "built":
        return "builds " + value[:12]
    if kind == "refused":
        return "refuses %s (line %s)" % (rule_of(value), line_of(value))
    return "CRASHES " + value[:60]


def main():
    exe, cc = CB.build()
    print("compiler: %s" % cc)
    tmp = tempfile.mkdtemp(prefix="shelf-cmp-")
    failed, count = [], [0]
    folder = lambda: os.path.join(tmp, "d%d" % (count.__setitem__(0, count[0] + 1) or count[0]))  # noqa: E731

    def check(label, ok, detail):
        print("  %-4s %-44s %s" % ("ok" if ok else "FAIL", label, detail))
        if not ok:
            failed.append(label)

    def source(data):
        p = folder() + ".ndjson"
        with open(p, "wb") as f:
            f.write(data)
        return p

    try:
        print("A. build inputs: every file and the fingerprint")
        for label, data in build_inputs():
            p, a, b = source(data), folder(), folder()
            ka, va = run_python(a, path=p)
            kb, vb = run_compiled(exe, b, path=p)
            if ka == kb == "built":
                diff = differences(a, b)
                fp = hashlib.sha256(read(os.path.join(b, "MANIFEST.json"))).hexdigest()
                ok = not diff and va == vb == fp
                exc = json.loads(read(os.path.join(b, "header.json")))["counts"]["exc"]
                check(label, ok, "%s  %d files, %d exception lines %s" % (
                    vb[:16], len(index_files(b)), exc, "; ".join(diff)))
            else:
                check(label, False, "python %s; compiled %s" % (describe(ka, va), describe(kb, vb)))

        print("B. through shelf pages (compiled builder fed by shelf_cat.py)")
        for page_size in (512, 4096, 65536):
            store = folder()
            st = SS.PackedStore(store)
            ing = SS.ingest(st, EUCLID, page_size)
            a, b = folder(), folder()
            ka, va = run_python(a, store=st.root, pages=ing["page_table"])
            cat = subprocess.Popen([sys.executable, "-I", os.path.join(REPO, "tools", "shelf_cat.py"),
                                    "--store", st.root, "--pages", ing["page_table"]],
                                   stdout=subprocess.PIPE)
            r = subprocess.run([exe, "--out", b, "--expect-sha256",
                                hashlib.sha256(read(EUCLID)).hexdigest(), "-"],
                               stdin=cat.stdout, capture_output=True)
            cat.stdout.close()
            cat_rc = cat.wait()
            ok = (ka == "built" and r.returncode == 0 and cat_rc == 0
                  and va == r.stdout.decode().strip() and not differences(a, b))
            check("euclid, %d-byte pages" % page_size, ok, va[:16] if ok else
                  "python %s; compiled exit %d, cat exit %d" % (describe(ka, va), r.returncode, cat_rc))

        print("C. refusal controls: both refuse under the same rule")
        for label, data, rule in refusal_controls():
            p, a, b = source(data), folder(), folder()
            ka, va = run_python(a, path=p)
            kb, vb = run_compiled(exe, b, path=p)
            ok = (ka == kb == "refused" and rule_of(va) == rule_of(vb) == rule
                  and not os.path.exists(os.path.join(b, "MANIFEST.json")))
            check(label, ok, "python %s; compiled %s" % (describe(ka, va), describe(kb, vb)))

        print("D. output folder")
        p = source(read(TWO))
        outcomes = []
        for run in (run_python, lambda o, path: run_compiled(exe, o, path=path)):
            busy = folder()
            os.makedirs(busy)
            with open(os.path.join(busy, "keep.txt"), "wb") as f:
                f.write(b"x")
            kind = run(busy, path=p)[0]
            outcomes.append((kind, os.listdir(busy) == ["keep.txt"]))
        check("non-empty folder refused and left alone",
              outcomes == [("refused", True), ("refused", True)], str(outcomes))
        empty = folder()
        os.makedirs(empty)
        k = run_compiled(exe, empty, path=p)[0]
        check("compiled builder accepts an empty folder", k == "built", k)

        print("E. erratum 1: the six probes, then the other places, then near misses")
        for label, data, rule in E1.SIX + E1.MORE:
            p, a, b = source(data), folder(), folder()
            ka, va = run_python(a, path=p)
            kb, vb = run_compiled(exe, b, path=p)
            ok = (ka == kb == "refused" and rule_of(va) == rule_of(vb) == rule
                  and not os.path.exists(os.path.join(b, "MANIFEST.json")))
            check(label, ok, "python %s; compiled %s" % (describe(ka, va), describe(kb, vb)))
        for label, data in E1.STILL_BUILDS:
            p, a, b = source(data), folder(), folder()
            ka, va = run_python(a, path=p)
            kb, vb = run_compiled(exe, b, path=p)
            ok = ka == kb == "built" and va == vb and not differences(a, b)
            check("builds: " + label, ok, "python %s; compiled %s" % (describe(ka, va), describe(kb, vb)))

        print("PROBES (not counted): where INDEX.md leaves a choice")
        differing = 0
        for label, data in probes():
            p, a, b = source(data), folder(), folder()
            ka, va = run_python(a, path=p)
            kb, vb = run_compiled(exe, b, path=p)
            if ka == kb == "built":
                agree = va == vb and not differences(a, b)
            elif ka == kb == "refused":
                agree = rule_of(va) == rule_of(vb)
            else:
                agree = False
            differing += not agree
            print("  %-6s %-44s python %-26s compiled %s" % (
                "same" if agree else "DIFFER", label, describe(ka, va), describe(kb, vb)))

        print("\nREQUIRED: %s" % ("all identical" if not failed else
                                  "%d FAILED: %s" % (len(failed), ", ".join(failed))))
        print("PROBES: %d of %d differ" % (differing, len(probes())))
        return 1 if failed else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
