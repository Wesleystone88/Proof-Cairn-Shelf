#!/usr/bin/env python3
"""The cut test on the ladder export (results/ladder-cut-prereg.md).

    python -I tools/ladder_cut_test.py INDEX WORKDIR OUT.json TOP [TOP ...]

For each TOP: mark with kernel_closure.py, verify, write the cut with
cut_export.py, then check it: both builders index it (a), every kept declaration
has the portable hash it had in INDEX (c), and cutting the cut again from TOP
gives the same bytes (d). A kernel check (b) is NOT done here: no checker is
available on this machine. WORKDIR must not exist; nothing is overwritten.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "tests"))
import compare_builders as C              # noqa: E402
import index_read as IR                   # noqa: E402
import path_find_readable as PR           # noqa: E402
import reading_list_fingerprint as RF     # noqa: E402

AXIOM = IR.DECL_KINDS.index("axiom")


def run(tool, *args):
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, tool)] + list(args), capture_output=True)
    if r.returncode != 0:
        raise SystemExit("%s failed: %s" % (tool, r.stderr.decode("utf-8", "replace")[-500:]))


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cut(index, top, folder):
    """Mark, verify, write. Returns (closure info, cut stats, cut path)."""
    marks, out = os.path.join(folder, "marks"), os.path.join(folder, "cut.ndjson")
    info, stats = os.path.join(folder, "closure.json"), os.path.join(folder, "cut-stats.json")
    os.makedirs(folder)
    run("kernel_closure.py", index, top, "--marks", marks, "--json", info)
    run("kernel_closure.py", index, "--verify", marks)
    run("cut_export.py", index, marks, out, "--stats", stats)
    return load(info), load(stats), out


def route(ix, top):
    """One route, to the farthest declaration the top needs (first in the alphabet)."""
    p = PR.Paths(ix, top)
    need = p.needed()
    far = max(h for _, _, h in need)
    piece = min(n for n, _, h in need if h == far)
    names, hows = p.route(piece, via=True, fold=True)
    return {"piece": piece, "hops_unfolded": far, "route": names, "via": hows}


def main(argv):
    index, work, out_path, tops = argv[0], argv[1], argv[2], argv[3:]
    os.makedirs(work)
    exe, _ = C.CB.build()
    source = IR.Index(index)
    portable = RF.all_portable(source)
    whole = {"declarations": source.counts["decl"], "expressions": source.counts["expr"],
             "bytes": source.source["bytes"], "fingerprint": source.fingerprint}
    source.close()
    rows = []
    for k, top in enumerate(tops, 1):
        folder = os.path.join(work, "%d-%s" % (k, top))
        info, stats, cut_file = cut(index, top, folder)
        py, comp = os.path.join(folder, "index-python"), os.path.join(folder, "index-compiled")
        kind_a, val_a = C.run_python(py, path=cut_file)
        kind_b, val_b = C.run_compiled(exe, comp, path=cut_file)
        built = kind_a == kind_b == "built"
        row = {"top": top, "closure": info, "cut": stats, "python": [kind_a, val_a], "compiled": [kind_b, val_b],
               "a_both_build": built, "a_same_files": built and val_a == val_b and not C.differences(py, comp)}
        if built:
            ix = IR.Index(py)
            mine = RF.all_portable(ix)
            row["kept_declarations"] = ix.counts["decl"]
            row["axioms"] = sorted(ix.name_full(ix.decl(d)[1]) for d in range(ix.counts["decl"])
                                   if ix.decl(d)[0] == AXIOM)
            differing = sorted(n for n, h in mine.items() if portable.get(n) != h)
            row["c_compared"], row["c_differing"] = len(mine), differing[:20]
            row["c_same_meaning"] = not differing
            row["route"] = route(ix, top)
            ix.close()
            _, again, _ = cut(py, top, os.path.join(folder, "again"))
            row["d_sha256_again"] = again["sha256"]
            row["d_same_bytes"] = again["sha256"] == stats["sha256"]
        rows.append(row)
        print("%s: %s declarations, %d bytes, a=%s c=%s d=%s" % (
            top, row.get("kept_declarations"), stats["bytes"], row["a_same_files"],
            row.get("c_same_meaning"), row.get("d_same_bytes")), flush=True)
    with open(out_path, "wb") as f:
        f.write((json.dumps({"source": whole, "tops": rows}, ensure_ascii=False, sort_keys=True,
                            indent=1) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
