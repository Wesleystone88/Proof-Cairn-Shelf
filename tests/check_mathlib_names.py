#!/usr/bin/env python3
"""Check tools/mathlib_names.py on a small made-up declaration file (no download, no network).

    python -I tests/check_mathlib_names.py

 1. only declarations in Mathlib's own modules are listed, sectioned by the second part of the module path, each line
    being module, name, kind;
 2. building twice gives the same files byte for byte;
 3. the shelf it writes passes tools/catalog.py: it loads, and every list checks OK;
 4. every item says "listed by name only: no export, no fingerprint, no check" and is marked brought in;
 5. it refuses a file whose digest is not the one asked for, a commit that is not 40 hex digits, a name holding a
    tab or a line break, and a folder that already holds the shelf.
"""
import gzip
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import catalog as C          # noqa: E402
import mathlib_names as M    # noqa: E402

COMMIT = "0123456789abcdef0123456789abcdef01234567"
SHELF = "shelves/mathlib-names@0123456789ab"
NAMES = {
    "b_thm": ("./Mathlib/Algebra/Ring/Basic.html#b_thm", "theorem"),
    "a_def": ("./Mathlib/Algebra/Ring/Basic.html#a_def", "def"),
    "Nat.z": ("./Mathlib/Algebra/Group/Z.html#Nat.z", "theorem"),
    "Logic.q": ("./Mathlib/Logic/Basic.html#Logic.q", "instance"),
    "initial": ("./Mathlib/Init.html#initial", "def"),
    "Nat.add": ("./Init/Prelude.html#Nat.add", "def"),
    "Std.thing": ("./Std/Data.html#Std.thing", "def"),
}


def data_file(folder, names=NAMES):
    path = os.path.join(folder, "declaration-data.bmp")
    record = {"declarations": {n: {"docLink": d, "kind": k} for n, (d, k) in names.items()}, "modules": {}}
    with open(path, "wb") as f:
        f.write(json.dumps(record).encode("utf-8"))
    with open(path, "rb") as f:
        return path, hashlib.sha256(f.read()).hexdigest()


def run(root, path, digest, commit=COMMIT):
    out = io.StringIO()
    with redirect_stdout(out), redirect_stderr(out):
        return M.main(["--data", path, "--sha256", digest, "--commit", commit, "--toolchain",
                       "leanprover/lean4:v4.37.0-rc2", "--fetched", "2026-12-14", "--by", "alice", "--root", root])


def files(root):
    found = {}
    for base, _, names in os.walk(os.path.join(root, "shelves")):
        for n in names:
            with open(os.path.join(base, n), "rb") as f:
                found[os.path.relpath(os.path.join(base, n), root).replace(os.sep, "/")] = f.read()
    return found


def lines(built, section):
    return gzip.decompress(built["%s/names/%s.tsv.gz" % (SHELF, section)]).decode("utf-8")


def main():
    tmp = tempfile.mkdtemp()
    ok = True

    def report(number, good):
        nonlocal ok
        print("%s  %d" % ("PASS" if good else "FAIL", number))
        ok = ok and good

    try:
        path, digest = data_file(tmp)
        one, two = os.path.join(tmp, "one"), os.path.join(tmp, "two")
        first = run(one, path, digest)
        built = files(one)
        report(1, first == 0
               and sorted(p for p in built if p.endswith(".gz")) == [
                   "%s/names/%s.tsv.gz" % (SHELF, s) for s in ("Algebra", "Init", "Logic")]
               and lines(built, "Algebra") == ("Mathlib.Algebra.Group.Z\tNat.z\ttheorem\n"
                                               "Mathlib.Algebra.Ring.Basic\ta_def\tdef\n"
                                               "Mathlib.Algebra.Ring.Basic\tb_thm\ttheorem\n")
               and lines(built, "Init") == "Mathlib.Init\tinitial\tdef\n")
        report(2, run(two, path, digest) == 0 and files(two) == built)
        shelves, items = C.load(one)
        with redirect_stdout(io.StringIO()) as said:
            bad = C.check(one)
        report(3, len(shelves) == 1 and len(items) == 3 and bad == 0 and said.getvalue().count("OK       ") == 3)
        report(4, all(it["title"].endswith(M.ONLY) and it["context"].startswith(M.ONLY) and it["origin"] == "external"
                      and it["level"] == "SINGLE-RUN" and it["item_kind"] == "names" for it in items)
               and M.ONLY == "listed by name only: no export, no fingerprint, no check")
        tabbed, tabbed_digest = data_file(tempfile.mkdtemp(dir=tmp),
                                          {"a\tb": ("./Mathlib/Logic/Basic.html#a", "def")})
        refused = [run(os.path.join(tmp, "r1"), path, "0" * 64),
                   run(os.path.join(tmp, "r2"), path, digest, commit="abc"),
                   run(os.path.join(tmp, "r3"), tabbed, tabbed_digest),
                   run(one, path, digest)]
        report(5, refused == [2, 2, 2, 2] and files(one) == built
               and not any(os.path.exists(os.path.join(tmp, r, "shelves")) for r in ("r1", "r2", "r3")))
    finally:
        shutil.rmtree(tmp)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
