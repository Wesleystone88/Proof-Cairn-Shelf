#!/usr/bin/env python3
"""Run the whole test suite without writing over any file.

    python -I tests/run_suite.py [--ladder-export DIR] [--ladder-folder DIR] [--logs DIR] [--stamp TEXT]

The five ledger writers (run_all.py and run_stage*.py) get NEW names,
results/suite-STAMP-<runner>-results.md, STAMP being the date and time. If any of
those files exists, or the log folder given with --logs exists, nothing is run.
The ledger writers are then told (PCS_LEDGER_EXCLUSIVE) to create their file
exclusively, so a ledger that appears after that check, or that a second run with
the same stamp is writing, is never written over: the writer fails and so does the
suite. At most one run publishes each name.
After the run, every file that was in results/ beforehand is hashed again; a
changed or missing one makes the suite fail.

--ladder-export DIR  a folder with ladder.ndjson and ladder-index/
--ladder-folder DIR  a folder with ladder-index/ and ladder-data.json
Steps that need a folder that was not given are reported as SKIP. A step whose
test file is not on this branch is left out.
"""
import argparse
import datetime
import hashlib
import os
import re
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(REPO, "results")
SUMMARY = re.compile(r"\d+ of \d+ passed|Ran \d+ tests|^OK.*|REQUIRED.*", re.M)


def hashes():
    out = {}
    for folder, _, files in os.walk(RESULTS):
        for name in files:
            path = os.path.join(folder, name)
            with open(path, "rb") as f:
                out[os.path.relpath(path, RESULTS)] = hashlib.sha256(f.read()).hexdigest()
    return out


def steps(stamp, export, folder):
    """(name, script, arguments, name of a missing folder option or None)."""
    index = os.path.join(export, "ladder-index") if export else None
    ledger = lambda n: ["suite-%s-%s-results.md" % (stamp, n)]
    no_export = None if export else "--ladder-export"
    no_folder = None if folder else "--ladder-folder"
    return [
        ("mvp", "tests/run_all.py", ledger("mvp"), None),
        ("stage2", "tests/run_stage2.py", ledger("stage2"), None),
        ("stage3", "tests/run_stage3.py", ledger("stage3"), None),
        ("stage3b", "tests/run_stage3b.py", ledger("stage3b"), None),
        ("stage4", "tests/run_stage4.py", ledger("stage4"), None),
        ("idea", "tests/test_idea_stamp.py", [], None),
        ("builders", "tests/compare_builders.py", [], None),
        ("pathfinder", "tests/check_pathfinder.py", [folder], no_folder),
        ("readable", "tests/check_pathfinder_readable.py",
         [folder, export and os.path.join(export, "ladder.ndjson")], no_folder or no_export),
        ("readinglist", "tests/check_reading_list.py", [export], no_export),
        ("closure", "tests/check_closure_count.py", [index], no_export),
        ("spine", "tests/check_spine.py", [], None),
        ("spinebelow", "tests/check_spine_below_share.py", [], None),
        ("inlineproof", "tests/check_reading_list_inline.py", [], None),
        ("fingerprint", "tests/check_reading_list_fingerprint.py", [], None),
        ("microscope", "samples/proof-microscope/tests/test_microscope.py", [], None),
        ("kernelcut", "tests/check_kernel_closure.py", [], None),
        ("catalog", "tests/check_catalog.py", [], None),
        ("mathlibclosure", "tests/check_mathlib_closure.py", [], None),
        ("mathlibrecord", "tests/check_mathlib_record.py", [], None),
        ("spinefast", "tests/check_spine_fast.py", [index, "Ladder.odd_meets_gauss"], no_export),
        ("hostile", "tests/check_hostile.py", [], None),
        ("footprint", "tests/check_axiom_footprint.py", [], None),
        ("statementcheck", "tests/check_statement_check.py", [], None),
        ("atlassheet", "tests/check_atlas_sheet.py", [], None),
        ("modulelookup", "tests/check_module_of.py", [], None),
        ("clausewatch", "tests/check_clause_watch.py", [], None),
        ("runsuite", "tests/check_run_suite.py", [], None),
        ("namesspeed", "tests/check_names_speed.py", [], None),
        ("backgroundload", "tests/check_background_load.py", [], None),
        ("receipt", "tests/check_receipt.py", [], None),
        ("literature", "tests/check_literature_bundles.py", [], None),
        ("literaturedirect", "tests/check_literature_direct.py", [], None),
        ("factaudit", "tests/check_fact_audit.py", [], None),
        ("sourcecheck", "tests/check_source_check.py", [], None),
        ("fieldcount", "tests/check_field_count.py", [], None),
        ("askianakis", "tests/check_askianakis_crosswalk.py", [], None),
        ("pins", "tests/check_pins.py", [], None),
        ("heavylabels", "tests/check_heavy_labels.py", [], None),
        ("opensteps", "tests/check_open_steps.py", [], None),
        ("websiterh", "tests/check_website_rh.py", [], None),
        ("releaseclaims", "tests/check_release_claims.py", [], None),
        ("docs", "tools/check_docs.py", [], None),
    ]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ladder-export")
    ap.add_argument("--ladder-folder")
    ap.add_argument("--logs")
    ap.add_argument("--stamp")
    a = ap.parse_args(argv)
    stamp = a.stamp or datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", stamp):
        print("refused: --stamp may hold only letters, digits, dot, underscore and hyphen")
        return 2

    plan = [s for s in steps(stamp, a.ladder_export, a.ladder_folder)
            if os.path.exists(os.path.join(REPO, s[1]))]
    ledgers = [os.path.join(RESULTS, s[2][0]) for s in plan if s[1].startswith("tests/run_")]
    taken = [p for p in ledgers + ([a.logs] if a.logs else []) if os.path.lexists(p)]
    if taken:
        print("refused, nothing run: already there: %s" % ", ".join(taken))
        return 2
    if a.logs:
        os.makedirs(a.logs)
        logs = a.logs
    else:
        logs = tempfile.mkdtemp(prefix="suite-%s-" % stamp)

    before = hashes()
    print("suite %s; logs in %s" % (stamp, logs), flush=True)
    failed = []
    for name, script, args, missing in plan:
        if missing:
            print("SKIP %s (needs %s)" % (name, missing), flush=True)
            continue
        log = os.path.join(logs, name + ".log")
        with open(log, "xb") as f:
            code = subprocess.call([sys.executable, "-I", os.path.join(REPO, script)] + args,
                                   cwd=REPO, stdout=f, stderr=subprocess.STDOUT,
                                   env=dict(os.environ, PCS_LEDGER_EXCLUSIVE="1"))
        with open(log, "rb") as f:
            text = f.read().decode("utf-8", "replace").replace("\r", "")
        if code:
            failed.append(name)
            print("FAIL %s (exit %d)\n%s" % (name, code, "\n".join(text.rstrip().split("\n")[-8:])), flush=True)
        else:
            found = SUMMARY.search(text)
            print("PASS %s: %s" % (name, found.group(0) if found else ""), flush=True)

    after = hashes()
    touched = sorted(n for n in before if after.get(n) != before[n])
    if touched:
        failed.append("results/ kept")
        print("FAIL: changed or removed in results/: %s" % ", ".join(touched))
    else:
        print("all %d files that were in results/ are unchanged; %d new" % (len(before), len(set(after) - set(before))))
    print("SUITE %s %s" % (stamp, "HAS FAILURES: " + ", ".join(failed) if failed else "ALL PASS"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
