#!/usr/bin/env python3
"""Record the run of the five Mathlib pieces: copy its small records, write the shelf and its items, write the page.

    python -I tools/mathlib_record.py RUN_DIR MATHLIB_GIT_DIR

RUN_DIR is the unpacked run artifact. Every export on disk must have the size and sha256 that results.json gives.
An item is written only for a piece where all of E1 to E8 held (results/mathlib-easy-pieces-prereg.md). The
statements are cut from Mathlib's source at the pinned commit, read with git. Standard library only.
"""
import json
import os
import re
import subprocess
import sys
from urllib.parse import quote, urlencode

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import catalog as C  # noqa: E402

MATHLIB = "8c740df8d725e8bfa3274974892f27f0d4e6b6cf"
LEAN_COMMIT = "97c12b4b3a30da846df0acb6ea9bedffa21428ea"
TOOLCHAIN = "leanprover/lean4:v4.37.0-rc2"
SLUG = "mathlib@lean-4.37.0-rc2"
RUN_ID = "49318073737"
RUN_COMMIT = "2d37b0dd98f023280a4511701564c9fd19de59cd"
ARTIFACT_SHA256 = "e0365706779d94c00852dfea50ba6495e3b16d4c18b5d51b7f272863a3055f93"
SHELF_WEB = "https://github.com/Wesleystone88/Proof-Cairn-Shelf"
SOURCE_WEB = "https://github.com/leanprover-community/mathlib4/blob/%s/" % MATHLIB
RUN_URL = "%s/actions/runs/%s" % (SHELF_WEB, RUN_ID)
DATE = "2026-12-14"
EXPECTATIONS = ("exported", "both_builders_same", "same_statements", "cut_again_same", "axioms_allowed",
                "nanoda_accepts", "lean_kernel_accepts", "nanoda_rejects_damaged", "lean_kernel_rejects_damaged")
RECORDS = ("pieces/results.json", "pieces.receipt.json", "cache-get.receipt.json", "toolchain.txt", "machine.txt",
           "resources.log", "summary.txt")
OUT = "results/mathlib-pieces-run"
EVIDENCE = "results/mathlib-easy-pieces-run.md"
PAGE = "mathlib-easy-pieces-run.md"
# name: (source file, first line, last line of the statement, authors named in the file, plain words: ours, unchecked)
PIECES = {
    "List.Palindrome.reverse_eq": ("Mathlib/Data/List/Palindrome.lean", 54, 54, "Chris Wong",
                                   "reversing a palindrome gives the same list"),
    "Nat.two_mul_ne_two_mul_add_one": (
        "Mathlib/Data/Nat/Init.lean", 89, 89,
        "Floris van Doorn, Leonardo de Moura, Jeremy Avigad, Mario Carneiro",
        "twice a number is never one more than twice a number"),
    "lt_of_lt_of_le": ("Mathlib/Order/Defs/PartialOrder.lean", 92, 92, "Leonardo de Moura",
                       "in a preorder, a < b and b ≤ c give a < c"),
    "List.length_lookmap": (
        "Mathlib/Data/List/Lookmap.lean", 92, 92,
        "Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro",
        "`lookmap`, which changes items of a list, keeps its length"),
    "PLift.down_inj": ("Mathlib/Logic/Function/ULift.lean", 30, 30, "Johannes Hölzl, Mario Carneiro",
                       "two wrapped values are equal exactly when their contents are"),
}


def all_held(row):
    held = row.get("held", {})
    return set(held) == set(EXPECTATIONS) and all(held[k] is True for k in EXPECTATIONS)


def need(ok, what):
    if not ok:
        raise SystemExit("mathlib_record: " + what)


def write(rel, data):
    path = os.path.join(REPO, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def statement_of(git_dir, name):
    source, first, last = PIECES[name][:3]
    data = subprocess.run(["git", "-c", "safe.directory=*", "-C", git_dir, "show", "%s:%s" % (MATHLIB, source)],
                          stdout=subprocess.PIPE, check=True).stdout.decode("utf-8")
    lines = data.split("\n")[first - 1:last]
    text = "\n".join(lines).split(":=")[0].rstrip()
    text = re.sub(r"^@\[[^\]]*\]\s*", "", text)
    need(re.match(r"(theorem|lemma) ", text) and name.split(".")[-1] in text, "no statement of %s at %s:%d"
         % (name, source, first))
    return text


def source_url(name):
    source, first, last = PIECES[name][:3]
    return "%s%s#L%d%s" % (SOURCE_WEB, source, first, "-L%d" % last if last != first else "")


def check_link(name, statement):
    """The step-check template, filled in with the statement and source and nothing about the run."""
    with open(os.path.join(REPO, ".github", "ISSUE_TEMPLATE", "step-check.md"), encoding="utf-8") as f:
        body = f.read().split("\n---\n", 1)[1].strip("\n") + "\n"
    for old, new in (("(the declaration's name)", "`%s`" % name),
                     ("(the repository and the full commit the statement comes from)",
                      "leanprover-community/mathlib4 at `%s`" % MATHLIB),
                     ("(the link to its lines)", source_url(name)),
                     ("(same, or the repository and commit of the proof edition)", "same"),
                     ("paste the statement here", statement)):
        need(body.count(old) == 1, "the issue template no longer has %r once" % old)
        body = body.replace(old, new)
    query = [("template", "step-check.md"), ("title", "Check a step: %s" % name), ("body", body)]
    return SHELF_WEB + "/issues/new?" + urlencode(query, quote_via=quote)


def shelf_record():
    return {"schema": 1, "kind": "shelf", "slug": SLUG, "toolchain": TOOLCHAIN,
            "title": "Mathlib: small theorems, each exported with what it needs",
            "source": {"repository": "https://github.com/leanprover-community/mathlib4", "mathlib_commit": MATHLIB,
                       "lean_commit": LEAN_COMMIT, "exporter": "leanexport in the toolchain, format 3.1.0",
                       "run": RUN_URL, "run_commit": RUN_COMMIT}}


def item_record(row, shelf_hash, location):
    name = row["name"]
    source, _, _, authors, _ = PIECES[name]
    ran = {"contributor": "Wesleystone88", "date": DATE, "evidence": EVIDENCE, "outcome": "accept"}
    return {
        "schema": 1, "kind": "manifest", "shelf": shelf_hash, "item_kind": "export",
        "payload": row["export_sha256"], "size_bytes": row["export_bytes"], "media_type": "application/x-ndjson",
        "title": "%s with everything it needs" % name, "contributor": "Wesleystone88", "date": DATE,
        "context": "Mathlib %s, module %s. Authors named in the file: %s. Apache License 2.0. Exporting again "
                   "changes nothing: the export is its own cut." % (MATHLIB[:8], row["module"], authors),
        "run": None, "inputs": [],
        "locations": [{"path": location},
                      {"url": RUN_URL, "note": "run artifact; needs sign-in; expires 14 March 2027"}],
        "level": "LEAN-CONFIRMED",
        "checks": [
            dict(ran, method="lean kernel", scope="leanchecker --from-export, Lean 4.37.0-rc2; it rejected a "
                                                  "damaged copy"),
            dict(ran, method="kernel", scope="nanoda from the toolchain, strict; it rejected a damaged copy and "
                                             "reported one pretty-printer error on this one"),
            {"contributor": "Mathlib maintainers", "date": DATE, "method": "reported", "outcome": "accept",
             "evidence": SOURCE_WEB + source,
             "scope": "others' check: reviewed into Mathlib by its maintainers (reported, not a shelf stone)"},
        ],
    }


def page(rows, statements, run_dir):
    def load(rel):
        with open(os.path.join(run_dir, rel), encoding="utf-8") as f:
            return f.read()

    receipt = json.loads(load("pieces.receipt.json"))
    fetch = json.loads(load("cache-get.receipt.json"))
    log = [re.findall(r"=(\d+)", line) for line in load("resources.log").splitlines() if "mem_available" in line]
    need(log and "STOPPED" not in load("resources.log"), "the resource log is empty or says STOPPED")
    memory, disk = min(int(a) for a, _ in log) / 2 ** 20, min(int(b) for _, b in log) / 2 ** 20
    tools = [line.split() for line in load("toolchain.txt").splitlines()[1:]]
    good = [r for r in rows if all_held(r)]
    out = ["# Five small Mathlib theorems: what the run found", "",
           "14 December 2026, Claude Code. Memo 20261214-007. Expectations written before the run: "
           "[mathlib-easy-pieces-prereg.md](mathlib-easy-pieces-prereg.md). Timmy approved the run.", "",
           "## Result", "",
           "E1 to E8 **HELD** for %d of %d pieces. E9 **HELD**." % (len(good), len(rows)), "",
           "| Declaration | E1 to E8 | Export bytes | Declarations kept | Axioms | Export sha256 |",
           "|---|---|---:|---:|---|---|"]
    for r in rows:
        missed = [k for k in EXPECTATIONS if not r["held"].get(k)]
        out.append("| `%s` | %s | %s | %s | %s | `%s…` |" % (
            r["name"], "HELD" if not missed else "NOT HELD: " + ", ".join(missed), format(r["export_bytes"], ","),
            format(r["kept_declarations"], ","), ", ".join("`%s`" % a for a in r["axioms"]) or "none",
            r["export_sha256"][:16]))
    out += ["", "E9: the lowest memory seen was %.1f GiB available and the lowest disk %.1f GiB free, sampled every "
                "5 seconds; the checking step took %.0f s and the download of prebuilt files %.0f s."
                % (memory, disk, receipt["wall_seconds"], fetch["wall_seconds"]), "",
            "## What was seen", "",
            "- Each export is byte for byte the same as its cut, so each piece has one catalogue item.",
            "- nanoda accepted all %d with no type-checking error, and printed one pretty-printer error each "
            "(\"Unable to print axioms\"). The axioms in the table come from the cut test, not from that print."
            % len(good),
            "- Both kernels rejected every damaged copy, in which one line differs: the last theorem's proof is its "
            "own statement. nanoda rejects by stopping with an assertion failure.",
            "- No Mathlib was compiled: the runner downloaded Mathlib's prebuilt files for the five modules.", "",
            "## What this means, and what it does not", "",
            "LEAN-CONFIRMED here means only that this export is a well-formed proof of the statement it holds, as "
            "Lean's kernel reads it. The checks are run by the maker, so **none of these is a stone**, and no person "
            "has checked them for the shelf. Mathlib's maintainers reviewed the files into Mathlib (others' check, "
            "reported). The statements are Mathlib's, under the Apache License 2.0.", "",
            "## Check a step", "",
            "Read one statement and its proof yourself and say what you found. The link opens an issue on this "
            "repository with the statement and the source filled in. The plain words are ours and unchecked; the "
            "Lean statement is what counts."]
    for r in good:
        name = r["name"]
        authors, words = PIECES[name][3:]
        out += ["", "### `%s`" % name, "", "In plain words: %s. Authors named in the file: %s." % (words, authors), "",
                "```lean", statements[name], "```", "",
                "[Source](%s) · [Check this step](%s)" % (source_url(name), check_link(name, statements[name]))]
    out += ["", "## Where it ran", "",
            "- [Run %s](%s) of the workflow at commit `%s`, on a GitHub runner (%s, %d threads)."
            % (RUN_ID, RUN_URL, RUN_COMMIT[:7], receipt["machine"]["cpu_model"], receipt["machine"]["threads"]),
            "- Its artifact, downloaded by Timmy, has sha256 `%s`, the value GitHub records for it."
            % ARTIFACT_SHA256,
            "- Lean 4.37.0-rc2, commit `%s`. Checker files:" % LEAN_COMMIT[:12],
            ] + ["  - `%s` sha256 `%s`" % (path.rsplit("/", 1)[-1], digest) for digest, path in tools] + [
            "- Run records, copied unchanged: [results](mathlib-pieces-run/results.json), "
            "[checking receipt](mathlib-pieces-run/pieces.receipt.json), "
            "[download receipt](mathlib-pieces-run/cache-get.receipt.json), "
            "[toolchain](mathlib-pieces-run/toolchain.txt), [machine](mathlib-pieces-run/machine.txt), "
            "[memory and disk](mathlib-pieces-run/resources.log).",
            "- The exports are not in the repository. The sha256 values above identify them.", ""]
    return "\n".join(out)


def main(argv):
    run_dir, git_dir = argv
    with open(os.path.join(run_dir, "pieces", "results.json"), "rb") as f:
        rows = json.loads(f.read().decode("utf-8"))["pieces"]
    need([r["name"] for r in rows] == list(PIECES), "the run's pieces are not the five expected")
    exports = {}
    for number, row in enumerate(rows, 1):
        path = os.path.join(os.path.abspath(run_dir), "pieces", "piece-%d" % number, "export.ndjson")
        need(os.path.getsize(path) == row["export_bytes"] and C.sha_file(path) == row["export_sha256"],
             "%s: the export on disk is not the one in results.json" % row["name"])
        need(row["export_sha256"] == row["cut_sha256"], "%s: the cut differs from the export: two items needed"
             % row["name"])
        exports[row["name"]] = path.replace("\\", "/")
    for rel in RECORDS:
        with open(os.path.join(run_dir, rel), "rb") as f:
            write("%s/%s" % (OUT, rel.rsplit("/", 1)[-1]), f.read())
    shelf = C.canon(shelf_record())
    write("shelves/%s/shelf.json" % SLUG, shelf)
    good = [r for r in rows if all_held(r)]
    for row in good:
        item = item_record(row, C.sha_bytes(shelf), exports[row["name"]])
        write("shelves/%s/items/export-%s.json" % (SLUG, row["export_sha256"][:12]), C.canon(item))
    statements = {r["name"]: statement_of(git_dir, r["name"]) for r in good}
    write("results/" + PAGE, page(rows, statements, run_dir).encode("utf-8"))
    print("recorded %d of %d pieces" % (len(good), len(rows)))


if __name__ == "__main__":
    main(sys.argv[1:])
