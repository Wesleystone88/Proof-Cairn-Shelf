#!/usr/bin/env python3
"""Run both index builders, and the path finder, on a folder of outside exports.

    python -I tools/arena_rehearsal.py FILES --out OUT.json

FILES holds good/ and bad/ folders of .ndjson exports (the Lean Kernel Arena's
layout). Every export is built by the Python builder and the compiled one into
fresh temporary folders. For an accepted good export, tools/path_find.py is run
once from its last theorem. The builders are not kernel checkers: this records
what they do, not whether a proof is right.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tests"))
import compare_builders as C  # noqa: E402  (also puts tools/ on the path)
import index_read as IR       # noqa: E402


def last_theorem(folder):
    ix = IR.Index(folder)
    found = None
    for d in range(ix.counts["decl"] - 1, -1, -1):
        kind, name = ix.decl(d)[:2]
        if IR.DECL_KINDS[kind] == "thm":
            found = ix.name_full(name)
            break
    ix.close()
    return found


def smoke(folder, top):
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "path_find.py"),
                        folder, top, "--json"], capture_output=True, timeout=300)
    if r.returncode != 0:
        return {"top": top, "ok": False, "exit": r.returncode,
                "error": r.stderr.decode("utf-8", "replace").strip()[-300:]}
    o = json.loads(r.stdout.decode("utf-8"))
    return {"top": top, "ok": True, "needed": len(o["needed"]), "undefined": o["undefined"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    exe, cc = C.CB.build()
    names = sorted(os.path.relpath(os.path.join(d, f), a.files).replace("\\", "/")
                   for d, _, fs in os.walk(a.files) for f in fs if f.endswith(".ndjson"))
    t0, rows = time.time(), []
    for k, name in enumerate(names):
        path = os.path.join(a.files, name)
        with open(path, "rb") as f:
            data = f.read()
        tmp = tempfile.mkdtemp(prefix="shelf-arena-")
        try:
            out_a, out_b = os.path.join(tmp, "py"), os.path.join(tmp, "c")
            kind_a, val_a = C.run_python(out_a, path=path)
            kind_b, val_b = C.run_compiled(exe, out_b, path=path)
            row = {"test": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                   "python": kind_a, "compiled": kind_b}
            for key, kind, val in (("python", kind_a, val_a), ("compiled", kind_b, val_b)):
                if kind == "built":
                    row[key + "_fingerprint"] = val
                else:
                    row[key + "_message"] = val
                if kind == "refused":
                    row[key + "_rule"] = C.rule_of(val)
            if kind_a == kind_b == "built":
                diff = C.differences(out_a, out_b)
                row["differences"] = diff
                row["agree"] = val_a == val_b and not diff
                row["exception_lines"] = json.loads(
                    C.read(os.path.join(out_b, "header.json")))["counts"]["exc"]
                if name.startswith("good/"):
                    top = last_theorem(out_a)
                    row["path_find"] = smoke(out_a, top) if top is not None else {"top": None}
            else:
                row["agree"] = (kind_a == kind_b == "refused"
                                and row["python_rule"] == row["compiled_rule"])
            rows.append(row)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if k % 40 == 39:
            print("%d of %d, %.0f s" % (k + 1, len(names), time.time() - t0), flush=True)
    result = {"compiler": cc, "tests": rows, "seconds": round(time.time() - t0, 1)}
    with open(a.out, "wb") as f:
        f.write((json.dumps(result, ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode("utf-8"))
    agree = sum(r["agree"] for r in rows)
    crashed = sum("crashed" in (r["python"], r["compiled"]) for r in rows)
    print("%d tests, builders agree on %d, %d with a crash, %.0f s"
          % (len(rows), agree, crashed, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
