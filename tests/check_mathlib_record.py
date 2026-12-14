#!/usr/bin/env python3
"""The Mathlib pieces' catalogue items and results page must say what the run's own file says, and no more.

    python -I tests/check_mathlib_record.py

Reads results/mathlib-pieces-run/results.json (copied from the run), the shelf mathlib@lean-4.37.0-rc2 and
results/mathlib-easy-pieces-run.md. An item exists only for a piece where all of E1 to E8 held, its payload is the
export's sha256 and its standing is "checked by its maker". Each "Check this step" link opens the step-check issue
with the statement and source and none of the run's results. Needs no local copies. Standard library only.
"""
import json
import os
import sys
from urllib.parse import parse_qs, urlsplit

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import catalog as C  # noqa: E402
import mathlib_record as M  # noqa: E402

SHELF = "mathlib@lean-4.37.0-rc2"
VERDICT_WORDS = ("HELD", "LEAN-CONFIRMED", "accepts", "kernel", "nanoda", "checked by")


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()


def main():
    problems = []
    rows = json.loads(read("results/mathlib-pieces-run/results.json"))["pieces"]
    good = {r["export_sha256"]: r for r in rows if M.all_held(r)}
    _, items = C.load(REPO)
    mine = [it for it in items if it["_slug"] == SHELF]
    if {it["payload"] for it in mine} != set(good) or len(mine) != len(good):
        problems.append("the shelf has %d items; the run held for %d pieces" % (len(mine), len(good)))
    for it in mine:
        row = good.get(it["payload"], {})
        if it["size_bytes"] != row.get("export_bytes") or it["level"] != "LEAN-CONFIRMED":
            problems.append("%s: wrong size or level" % it["_file"])
        if C.standing(it)[0] != "checked by its maker":
            problems.append("%s: standing is %s" % (it["_file"], C.standing(it)[0]))
        if [c["method"] for c in it["checks"]] != ["lean kernel", "kernel", "reported"]:
            problems.append("%s: checks are not lean kernel, kernel, reported" % it["_file"])
        if row.get("name", "?") not in it["title"]:
            problems.append("%s: the title does not name the theorem" % it["_file"])
    page = read("results/mathlib-easy-pieces-run.md")
    links = [part.split(")")[0] for part in page.split("[Check this step](")[1:]]
    if len(links) != len(good):
        problems.append("the page has %d check links for %d pieces" % (len(links), len(good)))
    for row, link in zip([r for r in rows if M.all_held(r)], links):
        parts = urlsplit(link)
        query = parse_qs(parts.query)
        body = query.get("body", [""])[0]
        if not link.startswith("https://github.com/Wesleystone88/Proof-Cairn-Shelf/issues/new?") \
                or sorted(query) != ["body", "template", "title"] or query["template"] != ["step-check.md"]:
            problems.append("%s: not a step-check issue link" % row["name"])
        for need in ("`%s`" % row["name"], M.MATHLIB, "```lean", "**What did you check?**", "**Credit me as:**"):
            if need not in body:
                problems.append("%s: the issue body lacks %r" % (row["name"], need))
        problems += ["%s: the issue body says %r" % (row["name"], w) for w in VERDICT_WORDS if w in body]
        if len(link) > 7500:
            problems.append("%s: the link is %d characters" % (row["name"], len(link)))
    # controls: a piece with one expectation not held, or no expectations at all, gets no item
    spoiled = dict(rows[0], held=dict(rows[0]["held"], lean_kernel_accepts=False))
    if M.all_held(spoiled) or M.all_held(dict(rows[0], held={})):
        problems.append("control: a piece that did not hold would still be catalogued")
    missing = dict(rows[0], held={k: v for k, v in rows[0]["held"].items() if k != "lean_kernel_accepts"})
    if M.all_held(missing):
        problems.append("control: a piece with an expectation missing would still be catalogued")
    for problem in problems:
        print("FAIL  " + problem)
    if not problems:
        print("PASS  %d items and %d check links agree with the run's file" % (len(mine), len(links)))
    print("OK" if not problems else "FAILED")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
