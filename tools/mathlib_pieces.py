#!/usr/bin/env python3
"""The verified step for a few theorems: export each one's cone, cut it, and have two kernels check the cut.

    python -I tools/mathlib_pieces.py --pieces PIECES.json --out DIR --nanoda PATH --leanchecker PATH
        --exporter "lake env leanexport" --project MATHLIB_DIR

PIECES.json is a list of {"name": declaration, "module": module to import}. For each piece: the exporter writes what
the declaration needs; tools/ladder_cut_test.py marks, cuts and checks the cut (both index builders give the same
files; every kept declaration has the portable hash it had in the export; cutting again gives the same bytes);
nanoda (strict) and Lean's own kernel (leanchecker) each check the cut; and each must reject a damaged copy, in
which one theorem's proof is replaced by its own statement. DIR must not exist. It writes DIR/results.json and
exits 0 only if every expectation held for every piece. It compiles no Lean; the index builder in C is compiled by
the cut test. Standard library only.
"""
import argparse
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXPECTATIONS = ("exported", "both_builders_same", "same_statements", "cut_again_same", "axioms_allowed",
                "nanoda_accepts", "lean_kernel_accepts", "nanoda_rejects_damaged", "lean_kernel_rejects_damaged")


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def damage(cut, out):
    """A copy of the cut in which the last theorem's proof is its own statement. False if there is no theorem."""
    with open(cut, "rb") as f:
        lines = f.read().split(b"\n")
    for k in range(len(lines) - 1, -1, -1):
        if lines[k].startswith(b'{"thm":'):
            record = json.loads(lines[k])
            record["thm"]["value"] = record["thm"]["type"]
            lines[k] = json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
            with open(out, "wb") as f:
                f.write(b"\n".join(lines))
            return True
    return False


def run(command, cwd=None, out=None, timeout=3600):
    """(exit code, the last of what it printed). With `out`, standard output goes to that file."""
    started = time.time()
    if out:
        with open(out, "wb") as f:
            p = subprocess.run(command, cwd=cwd, stdout=f, stderr=subprocess.PIPE, timeout=timeout)
        said = p.stderr
    else:
        p = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        said = p.stdout
    return p.returncode, said.decode("utf-8", "replace").strip()[-800:], round(time.time() - started, 1)


def tool(name, *args):
    return [sys.executable, "-I", os.path.join(HERE, name)] + list(args)


def one(a, number, piece, folder):
    os.makedirs(folder)
    row = {"name": piece["name"], "module": piece["module"], "held": dict.fromkeys(EXPECTATIONS, False)}
    held = row["held"]
    export = os.path.join(folder, "export.ndjson")
    exporter = shlex.split(a.exporter)
    code, said, row["export_seconds"] = run(exporter + [piece["module"], "--", piece["name"]], cwd=a.project,
                                            out=export)
    held["exported"] = code == 0 and os.path.getsize(export) > 0
    if not held["exported"]:
        row["stopped"] = "export: " + said
        return row
    row["export_sha256"], row["export_bytes"] = sha_file(export), os.path.getsize(export)

    index, work = os.path.join(folder, "index"), os.path.join(folder, "work")
    tested = os.path.join(folder, "cut-test.json")
    for command in (tool("index_build.py", "--export", export, "--out", index),
                    tool("ladder_cut_test.py", index, work, tested, piece["name"])):
        code, said, _ = run(command)
        if code:
            row["stopped"] = said
            return row
    with open(tested, encoding="utf-8") as f:
        got = json.load(f)["tops"][0]
    held["both_builders_same"] = bool(got.get("a_same_files"))
    held["same_statements"] = bool(got.get("c_same_meaning"))
    held["cut_again_same"] = bool(got.get("d_same_bytes"))
    held["axioms_allowed"] = "axioms" in got and set(got["axioms"]) <= ALLOWED
    row["axioms"], row["kept_declarations"] = got.get("axioms"), got.get("kept_declarations")
    cut = os.path.join(work, "1-%s" % piece["name"], "cut.ndjson")
    row["cut_sha256"], row["cut_bytes"] = sha_file(cut), os.path.getsize(cut)

    bad = os.path.join(folder, "damaged.ndjson")
    damaged = damage(cut, bad)
    for label, path, want in (("", cut, True), ("damaged", bad, False)):
        if label and not damaged:
            continue
        for kind, command in (("nanoda", tool("nanoda_check.py", path, "--config",
                                              os.path.join(folder, "nanoda%s.json" % label), "--strict",
                                              "--nanoda", a.nanoda)),
                              ("lean_kernel", [a.leanchecker, "--from-export", path])):
            code, said, seconds = run(command)
            key = kind + ("_rejects_damaged" if label else "_accepts")
            held[key] = (code == 0) == want
            row[key + "_said"], row[key + "_seconds"] = said[-300:], seconds
    return row


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("pieces", "out", "nanoda", "leanchecker", "exporter", "project"):
        ap.add_argument("--" + name, required=True)
    a = ap.parse_args(argv)
    with open(a.pieces, encoding="utf-8") as f:
        pieces = json.load(f)
    a.project = os.path.abspath(a.project)
    os.makedirs(a.out)
    rows = []
    for number, piece in enumerate(pieces, 1):
        row = one(a, number, piece, os.path.join(os.path.abspath(a.out), "piece-%d" % number))
        rows.append(row)
        print("%s: %s" % (piece["name"], "all held" if all(row["held"].values()) else
                          "NOT HELD: " + ", ".join(k for k, v in row["held"].items() if not v)), flush=True)
    with open(os.path.join(a.out, "results.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"pieces": rows}, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    return 0 if rows and all(all(r["held"].values()) for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
