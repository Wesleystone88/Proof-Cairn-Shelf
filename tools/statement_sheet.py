#!/usr/bin/env python3
"""Put the Lean source beside a report's restatements of eleven declarations and three handoffs.

    python -I tools/statement_sheet.py REPORT.md --repo GRH_CLONE --ref REF --shelf SHELF_REPO --md OUT.md

Written 5 December 2026 by Claude Code, JOB 155 of prompts/CC-15-L5.md. Nothing is judged. The report's lines
are quoted as they are; each statement is the declaration's own text in Sernau's file (tools/lean_statement.py).
The report as received names the sources of its handoffs by link title only, without targets: the line ranges
shown for them were found by Claude Code and are listed below, each with a piece of text it must contain.
Standard library only.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lean_statement as LS  # noqa: E402

FIRST = ("Dot (OpenAI) supplied the restatements. Claude Code (Anthropic) compared the listed file hashes "
         "and displayed the Lean text. Codex’s review of the wording was read-only.\n\n"
         "The [recorded output digest](heavy-branch-statements.receipt.json) applies to "
         "[the generated sheet at dbe7aec](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/dbe7aec/results/heavy-branch-statements.md). "
         "This copy includes a later attribution edit.")
SERNAU = "72fead102f663d5c7a407964a13dc0cf9d977207"
WEB = "https://github.com/lsernau/grh-lean/blob/%s/" % SERNAU
SRC = "grh/src/"
GR = "New/Congruences/GaloisRepresentations/"
# (the row's number, the declaration, its file under grh/src/)
ROWS = [
    (1, "New.Data.integral_forms_long", "New/Determinant/Twist/LongForms.lean"),
    (2, "New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div", "New/Determinant/Twist/LongForms.lean"),
    (3, "New.exists_isRegularFamily", "New/Congruences/FitTwistsExist.lean"),
    (4, "New.Selmer.exists_mFoldTwist_hasDenominatorsLe", "New/Congruences/FitTwistsExist.lean"),
    (5, "New.GaloisRep.sphericalCompat_of_odd", "Lib/GaloisRep/Main/OddRank.lean"),
    (6, "New.GaloisRep.sphericalCompat_of_split", "Lib/GaloisRep/Main/SplitCase.lean"),
    (7, "_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight",
     "Lib/GaloisRep/Main/SplitCase.lean"),
    (8, "New.GaloisRep.exists_rep_of_cuspidal_type", "Lib/GaloisRep/Main/SeedRepresentation.lean"),
    (9, "_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding",
     "Lib/GaloisRep/Main/SeedRepresentation.lean"),
    (10, "_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel",
     "Lib/GaloisRep/Main/SeedRepresentation.lean"),
    (11, "New.Variety.Model.exists_galois_rep", "Lib/Shimura/Eigenspace.lean"),
]
# (start of the report's paragraph, [(the link title it gives, file, first line, last line, must contain)])
HANDOFFS = [
    ("Representations → denominator bounds.", [
        ("Row construction", GR + "RowsFromEigensystems.lean", 475, 485, "theorem exists_isMainSummand_descentPair"),
        ("Row construction (its call of all-rank compatibility)", GR + "RowsFromEigensystems.lean", 521, 522,
         "sphericalCompat_std"),
        ("odd-rank call", "Lib/GaloisRep/Main/AllRanks.lean", 386, 397, "sphericalCompat_of_odd ht_odd w"),
        ("trace identity", GR + "SelmerHypotheses.lean", 609, 614, "def HasLiftTrace"),
        ("joint twisting theorem", "New/Congruences/FitTwistsExist.lean", None, None,
         "New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le"),
        ("clearing calls (space of lifts)", "New/Congruences/FitTwistsExist.lean", 429, 434,
         "refine denominatorLe_clearingBound"),
        ("clearing calls (line of a main pair)", "New/Congruences/FitTwistsExist.lean", 458, 462,
         "refine denominatorLe_clearingBound")]),
    ("Denominators → single and chained Gram determinants.", [
        ("Single lift (statement)", "New/OneLift/LiftVolumeHeight.lean", 722, 732, "lemma heightLe_liftDeterminant_ratio"),
        ("Single lift (the identity and the two bounds in its proof)", "New/OneLift/LiftVolumeHeight.lean", 740, 753,
         "normDet ^ 2 * (liftCompression"),
        ("chained factorization", "New/Determinant/Twist/LongForms.lean", 153, 172,
         "lemma exists_chainDeterminant_one_div_eq"),
        ("chained height", "New/Determinant/Twist/LongForms.lean", 174, 204, "lemma heightLe_chainDeterminant_one_div")]),
    ("Theorem C → prime remainder.", [
        ("Exact consumer", "New/Reduction/MainInequality.lean", 96, 156, "integral_forms_long h_indep h_many h_index h_cov")]),
]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for opt in ("report",):
        ap.add_argument(opt)
    for opt in ("repo", "ref", "shelf", "md"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args(argv)

    def show(repo, ref, path):
        return subprocess.run(["git", "-c", "safe.directory=" + repo, "-C", repo, "show", "%s:%s" % (ref, path)],
                              capture_output=True, check=True).stdout

    with open(a.report, "rb") as f:
        raw = f.read()
    report = raw.decode("utf-8").replace("\r\n", "\n").split("\n")

    def line_of(start):
        hits = [i for i, s in enumerate(report) if s.startswith(start)]
        if len(hits) != 1:
            sys.exit("the report has %d lines starting %r" % (len(hits), start))
        return hits[0]

    files = {}

    def source(path):
        if path not in files:
            files[path] = show(a.repo, a.ref, SRC + path).decode("utf-8")
        return files[path]

    listed = []
    for s in report[line_of("Source SHA-256") + 1:]:
        m = re.fullmatch(r"([0-9a-f]+)\s+(.+?)\s*", s)
        if not m:
            continue
        name = m.group(2)
        if name.startswith("grh/"):
            data = show(a.repo, a.ref, name)
        elif name.startswith("Shelf "):
            data = show(a.shelf, "93078c4edece517f474e1419aede8d6e10272ddc", name[len("Shelf "):])
        else:
            sys.exit("a listed file this tool does not know: %s" % name)
        ours = hashlib.sha256(data).hexdigest()
        listed.append((name, m.group(1), ours))
    equal = sum(x == y for _, x, y in listed)

    def block(path, first, last):
        lines = source(path).split("\n")[first - 1:last]
        return ["[`%s%s`, lines %d-%d](%s%s%s#L%d-L%d)" % (SRC, path, first, last, WEB, SRC, path, first, last), "",
                "```lean"] + lines + ["```", ""]

    derivation = line_of("Dot's derivation, unverified")
    out = [FIRST, "", "# Eleven statements on the heavy branch, and three handoffs", "",
           "5 December 2026, Claude Code (JOB 155). Tool: `tools/statement_sheet.py`. The report is",
           "`dot-L5-statements-2026-12-05.md` (sha256 `%s`), from Dot (GPT), Noesis scout. Lean text:" %
           hashlib.sha256(raw).hexdigest(),
           "`lsernau/grh-lean` at `%s`, folder `grh/`. Nothing was built or checked by Lean." % SERNAU, "",
           "**The report as received carries no link targets.** Its tables name a \"Pin\" column and its handoffs name",
           "sources by title, but no URL, file or line survives in the file. For the eleven declarations the statement is",
           "found by name. For the handoffs there are no cited lines to copy: what is shown there are lines **located by",
           "Claude Code** from the titles, not Dot's citations.", "",
           "The report also has a section \"Dot's derivation, unverified\" (its lines %d-%d); it is left out here." %
           (derivation + 1, derivation + 2), "",
           "## The listed files", "", "%d of %d listed sha256 values equal ours." % (equal, len(listed)), ""]
    out += ["- `%s`: %s" % (n, "equal" if x == y else "DIFFERS: listed `%s`, ours `%s`" % (x, y)) for n, x, y in listed]
    start = line_of("What crosses into Theorem C")
    out += ["", "## The report's notation", "", "Its lines %d-%d, as they are:" % (start + 1, start + 2), "",
            "> " + report[start], ">", "> " + report[start + 1], ""]
    for number, name, path in ROWS:
        i = line_of("%d. " % number)
        got = LS.find(source(path), path, name)
        if got is None:
            sys.exit("%s is not in %s" % (name, path))
        out += ["## Row %d: `%s`" % (number, name), "", "**Dot's restatement** (report lines %d-%d):" % (i + 1, i + 2),
                "", "> " + report[i], ">", "> " + report[i + 1], ""]
        if number == 2:
            j = line_of("The height in row 2")
            out += ["His note on the height used here (report line %d):" % (j + 1), "", "> " + report[j], ""]
        first = got["docstring_lines"][0] if got["docstring_lines"] else got["statement_lines"][0]
        out += ["**The Lean source**, docstring and statement:", ""] + block(path, first, got["statement_lines"][1])
    out += ["## The three handoffs", ""]
    for start, pins in HANDOFFS:
        i = line_of(start)
        out += ["### %s" % start.rstrip("."), "", "**Dot's paragraph** (report line %d):" % (i + 1), "",
                "> " + report[i], "", "**Lines Dot cites:** not in the file as received (titles only).", "",
                "**Lines located by Claude Code from his titles:**", ""]
        for title, path, first, last, must in pins:
            if first is None:
                got = LS.find(source(path), path, must)
                if got is None:
                    sys.exit("%s is not in %s" % (must, path))
                first = (got["docstring_lines"] or got["statement_lines"])[0]
                last = got["statement_lines"][1]
            elif must not in "\n".join(source(path).split("\n")[first - 1:last]):
                sys.exit("%s lines %d-%d do not hold %r" % (path, first, last, must))
            out += ["*%s*" % title, ""] + block(path, first, last)
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("rows %d, handoffs %d, listed files %d, equal %d" % (len(ROWS), len(HANDOFFS), len(listed), equal))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
