#!/usr/bin/env python3
"""Cuts inside the RH export (results/rh-inner-cut-prereg.md).

    python -I tools/rh_inner_cut.py INDEX WORKDIR OUT.json TOP [TOP ...]

The same checks as tools/ladder_cut_test.py, arranged so that INDEX, which is too
big to hash whole, is walked as little as possible:

  1. for each TOP: mark (kernel_closure.py), --verify, write (cut_export.py);
     (a) both builders index the cut, every file identical;
     (d) cutting the cut again from TOP gives the same bytes;
     (b) nanoda accepts it, strict (nanoda_check.py);
  2. (c) every kept declaration has the portable hash it has in INDEX: one pass of
     --portable-of for all cuts together;
  3. extra: each cut holds everything path_find.py says TOP needs in INDEX.

OUT.json is rewritten after every step, so a stop keeps what was done. WORKDIR
must not exist; nothing is overwritten.
"""
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "tests"))
import compare_builders as C              # noqa: E402
import index_read as IR                   # noqa: E402
import ladder_cut_test as LC              # noqa: E402
import nanoda_check as NC                 # noqa: E402
import path_find as PF                    # noqa: E402
import reading_list_fingerprint as RF     # noqa: E402

AXIOM = IR.DECL_KINDS.index("axiom")


def say(text):
    print("%s %s" % (time.strftime("%H:%M:%S"), text), flush=True)


def run(tool, *args):
    """Run one tool as its own process. {seconds, peak_working_set}."""
    if shutil.disk_usage("C:\\" if os.name == "nt" else "/").free < 25e9:
        raise SystemExit("stopping: under 25 GB free on C:")
    t0 = time.time()
    p = subprocess.Popen([sys.executable, "-I", os.path.join(HERE, tool)] + list(args),
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    err = p.communicate()[1]
    if p.returncode != 0:
        raise SystemExit("%s failed (exit %d): %s" % (tool, p.returncode, err.decode("utf-8", "replace")[-800:]))
    cost = {"seconds": round(time.time() - t0, 1), "peak_working_set": NC.peak_memory(p)}
    say("  %s %s" % (tool, cost))
    return cost


def cut(index, top, folder):
    marks, out = os.path.join(folder, "marks"), os.path.join(folder, "cut.ndjson")
    info, stats = os.path.join(folder, "closure.json"), os.path.join(folder, "cut-stats.json")
    os.makedirs(folder)
    cost = {"mark": run("kernel_closure.py", index, top, "--marks", marks, "--json", info),
            "verify": run("kernel_closure.py", index, "--verify", marks),
            "write": run("cut_export.py", index, marks, out, "--stats", stats)}
    return LC.load(info), LC.load(stats), out, cost


def main(argv):
    index, work, out_path, tops = argv[0], argv[1], argv[2], argv[3:]
    os.makedirs(work)
    exe, _ = C.CB.build()
    source = IR.Index(index, check=False)
    whole = {"declarations": source.counts["decl"], "expressions": source.counts["expr"],
             "bytes": source.source["bytes"], "sha256": source.source["sha256"],
             "fingerprint": source.fingerprint}
    source.close()
    rows, mine = [], []
    result = {"source": whole, "tops": rows}

    def save():
        with open(out_path, "wb") as f:
            f.write((json.dumps(result, ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    for k, top in enumerate(tops, 1):
        say("cut %d: %s" % (k, top))
        folder = os.path.join(work, "%d-%s" % (k, top))
        info, stats, cut_file, cost = cut(index, top, folder)
        row = {"top": top, "closure": info, "cut": stats, "cost": cost}
        rows.append(row)
        save()
        py, comp = os.path.join(folder, "index-python"), os.path.join(folder, "index-compiled")
        kind_a, val_a = C.run_python(py, path=cut_file)
        kind_b, val_b = C.run_compiled(exe, comp, path=cut_file)
        built = kind_a == kind_b == "built"
        row.update(python=[kind_a, val_a], compiled=[kind_b, val_b], a_both_build=built,
                   a_same_files=built and val_a == val_b and not C.differences(py, comp))
        say("  (a) %s" % row["a_same_files"])
        save()
        row["b_nanoda"] = NC.check(cut_file, os.path.join(folder, "nanoda-config.json"), True)
        say("  (b) exit %s, %s" % (row["b_nanoda"]["exit_code"], row["b_nanoda"]["output"][-200:]))
        save()
        hashes = {}
        if built:
            ix = IR.Index(py)
            hashes = RF.all_portable(ix)
            row["kept_declarations"] = ix.counts["decl"]
            row["axioms"] = sorted(ix.name_full(ix.decl(d)[1]) for d in range(ix.counts["decl"])
                                   if ix.decl(d)[0] == AXIOM)
            row["constants"] = ix.counts["const"]
            row["route"] = LC.route(ix, top)
            ix.close()
            _, again, _, _ = cut(py, top, os.path.join(folder, "again"))
            row["d_sha256_again"] = again["sha256"]
            row["d_same_bytes"] = again["sha256"] == stats["sha256"]
            say("  (d) %s" % row["d_same_bytes"])
        mine.append(hashes)
        save()

    say("(c): hashing the kept declarations in the source")
    t0 = time.time()
    source = IR.Index(index, check=False)
    there = RF.portable_of(source, sorted(set().union(*mine)))
    result["c_seconds"] = round(time.time() - t0, 1)
    for row, hashes in zip(rows, mine):
        differing = sorted(n for n, h in hashes.items() if there.get(n) != h)
        row["c_compared"], row["c_differing"] = len(hashes), differing[:20]
        row["c_same_meaning"] = bool(hashes) and not differing
        say("  (c) %s: %d compared, %d differing" % (row["top"], len(hashes), len(differing)))
    save()

    say("extra: path_find.py on the source")
    for row, hashes in zip(rows, mine):
        t0 = time.time()
        p = PF.Paths(source, row["top"])
        need = [n for n, _, _ in p.needed()] + [p.text(source.decl(p.top)[1])]
        missing = sorted(n for n in need if n not in hashes)
        row["path_find"] = {"needed_with_top": len(need), "missing_from_cut": missing[:20],
                            "holds_all": bool(hashes) and not missing, "seconds": round(time.time() - t0, 1)}
        say("  %s: %s" % (row["top"], row["path_find"]))
        del p
        save()
    source.close()


if __name__ == "__main__":
    main(sys.argv[1:])
