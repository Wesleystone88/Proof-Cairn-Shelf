#!/usr/bin/env python3
"""The release notes must describe the reading list the way its result does.

    python -I tests/check_release_claims.py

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
    for problem in problems:
        print("FAIL  " + problem)
    if not problems:
        print("PASS  the release notes call the %s entries declarations and an upper bound" % total)
    print("OK" if not problems else "FAILED")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
