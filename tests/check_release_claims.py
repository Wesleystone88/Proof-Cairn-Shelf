#!/usr/bin/env python3
"""The release notes must describe the reading list the way its result does.

    python -I tests/check_release_claims.py

Codex's batch 4 document check (docs.md) adds: the README says the same about the 2,448
entries; neither document credits a stone that the stone rule has not earned (zero human
stones so far: a human stone needs a check by another person; AI stones are counted apart,
7 December 2026, and CONTRIBUTORS.md must print both counts, 0 human and 14 AI since 14 December); the README says the six cuts read
LEAN-CONFIRMED as checked by their maker; the release notes say v0.1.0 was folded in.

Codex's fourth review: the sentence about the 2,448 entries must compare with the by-kind
inventory and the upper-bound sentence in results/reading-list-rh.md. It must say
declarations (the list holds axioms, inductive blocks, opaques and quotient entries as
well as definitions), must call the number an upper bound, and must stay true if a
shorter sufficient list exists. Reads the notes and the result only. Standard library only.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()


def contributor_problems(contributors):
    problems = []
    if "Every stage so far" in contributors or "Stones |" in contributors:
        problems.append("CONTRIBUTORS.md credits a stone column or 'every stage so far'")
    if "**Human stones: 0 · AI stones: 14**" not in contributors:
        problems.append("CONTRIBUTORS.md must print the whole counter: Human stones: 0, AI stones: 14")
    if ("open for its first independently checked contribution" not in contributors
            or "Founder" not in contributors.replace("founder", "Founder")):
        problems.append("CONTRIBUTORS.md must say no human stone is laid yet, and keep the founder's credit")
    return problems


def main():
    result = read("results/reading-list-rh.md")
    total = re.search(r"Declarations to read \| \*\*([\d,]+)\*\*", result).group(1)
    kinds = dict(re.findall(r"(axiom|def|inductive|opaque|quot) (\d[\d,]*\d|\d)", result.split("By kind")[1][:120]))
    bound = "upper bound" in result
    notes = read("results/release-v0.2.0-notes.md")
    lines = [line for line in notes.splitlines() if "Routes and reading lists" in line]
    line = lines[0] if len(lines) == 1 else ""
    problems = []
    if not (bound and total == "2,448" and kinds.get("def") == "2,064" and kinds.get("axiom") == "2"):
        problems.append("the reading-list result no longer says what this check expects: %s %s" % (total, kinds))
    if not line:
        problems.append("the notes have no single 'Routes and reading lists' line")
    if "%s definitions" % total in line:
        problems.append("the notes call the %s entries definitions" % total)
    if "%s declarations" % total not in line:
        problems.append("the notes do not call the %s entries declarations" % total)
    if "upper bound" not in line:
        problems.append("the notes do not say the number is an upper bound")
    if re.search(r"you read|you must read|to read", line):
        problems.append("the notes say the reader must read them all")
    readme = read("README.md")
    rows = [r for r in readme.splitlines() if r.startswith("| Reading list |")]
    row = rows[0] if len(rows) == 1 else ""
    if "%s definitions" % total in readme:
        problems.append("the README calls the %s entries definitions" % total)
    if not (row and "%s declarations" % total in row and "upper bound" in row):
        problems.append("the README's reading-list row does not say declarations and an upper bound")
    if "definitions you must read" in readme.lower():
        problems.append("the README says definitions you must read")
    cat = [r for r in readme.splitlines() if r.startswith("| Catalogue and cairns |")]
    if not (len(cat) == 1 and "LEAN-CONFIRMED" in cat[0] and "checked by their maker" in cat[0]):
        problems.append("the README's catalogue row does not say the six cuts are LEAN-CONFIRMED, checked by their maker")
    contributors = read("CONTRIBUTORS.md")
    problems += contributor_problems(contributors)
    # control: a copy with only the AI count changed must be refused
    for wrong in ("99", "141"):
        copy = contributors.replace("AI stones: 14**", "AI stones: %s**" % wrong)
        if copy == contributors or not contributor_problems(copy):
            problems.append("control: this check accepts a contributor page that says AI stones: %s" % wrong)
    if "v0.1.0 was never published" not in notes:
        problems.append("the release notes do not say v0.1.0 was folded in")
    for problem in problems:
        print("FAIL  " + problem)
    if not problems:
        print("PASS  the release notes call the %s entries declarations and an upper bound" % total)
    print("OK" if not problems else "FAILED")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
