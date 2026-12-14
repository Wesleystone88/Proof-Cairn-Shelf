#!/usr/bin/env python3
"""The AI stone counter must match the list in AI-CAIRN.md, wherever it is printed.

    python -I tests/check_ai_cairn.py

Reads AI-CAIRN.md (stones under "## AI stones", candidates under "## AI stone candidates"), every current
page that prints the counter, and results/stone-ledger.md, whose rows classed "AI stone" and "AI stone
candidate" must be the same ids. Each stone names a maker and a checker from different model makers, and
every results/ path on its Receipt line exists. Dated records that give the counter of their own date are not
read. Standard library only.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ("AI-CAIRN.md", "README.md", "STONES.md", "CONTRIBUTORS.md", "CATALOG.md", "docs/index.html",
         "results/stone-ledger.md", "tools/catalog.py")
WORDS = ("Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen "
         "Seventeen Eighteen Nineteen Twenty").split()


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()


def section(text, heading):
    part = text.split("\n## %s\n" % heading, 1)
    return part[1].split("\n## ", 1)[0] if len(part) == 2 else ""


def entries(text, heading):
    """[(id, body)] for the "### ID · title" blocks of one section."""
    blocks = re.split(r"^### ", section(text, heading), flags=re.M)[1:]
    return [(block.split(" ", 1)[0], block) for block in blocks]


def problems_of(cairn, pages, ledger, exists):
    out = []
    stones, waiting = entries(cairn, "AI stones"), entries(cairn, "AI stone candidates")
    ids = [name for name, _ in stones]
    if ids != ["A%02d" % (n + 1) for n in range(len(ids))] or not ids:
        out.append("the stones are not numbered A01 onwards: %s" % ids)
    for name, body in stones:
        fields = dict(re.findall(r"^- \*\*(Made by|Checked by|Receipt)\.\*\* (.+)$", body, flags=re.M))
        makers = [re.search(r"(OpenAI|Anthropic|xAI)", fields.get(k, "")) for k in ("Made by", "Checked by")]
        if not all(makers) or makers[0].group(1) == makers[1].group(1):
            out.append("%s: no maker and checker from different model makers" % name)
        paths = re.findall(r"results/[\w./-]*\w", fields.get("Receipt", ""))
        if not paths:
            out.append("%s: no receipt" % name)
        for path in paths:
            if not exists(path):
                out.append("%s: receipt %s is not there" % (name, path))
    for rel, text in pages:
        counts = re.findall(r"AI stones: (\d+)", text)
        if not counts:
            out.append("%s prints no AI counter" % rel)
        out += ["%s says AI stones: %s; the list has %d" % (rel, n, len(ids)) for n in counts if int(n) != len(ids)]
    said = re.search(r"(\w+) named comparisons qualify", cairn)
    if not said or said.group(1) != (WORDS[len(ids)] if len(ids) < len(WORDS) else str(len(ids))):
        out.append("AI-CAIRN.md's sentence does not say %d named comparisons qualify" % len(ids))
    for label, listed in (("AI stone", ids), ("AI stone candidate", [name for name, _ in waiting])):
        rows = re.findall(r"^\| ([AP]\d\d) \|.*\| %s \|$" % label, ledger, flags=re.M)
        if rows != listed:
            out.append("the ledger's %s rows are %s; the cairn lists %s" % (label, rows, listed))
    return out


def main():
    cairn = read("AI-CAIRN.md")
    pages = [(rel, read(rel)) for rel in PAGES]
    pages += [("cairns/" + n, read("cairns/" + n)) for n in sorted(os.listdir(os.path.join(REPO, "cairns")))
              if n.endswith(".md")]
    ledger = read("results/stone-ledger.md")

    def exists(rel):
        return os.path.isfile(os.path.join(REPO, rel))

    problems = problems_of(cairn, pages, ledger, exists)
    count = len(entries(cairn, "AI stones"))
    # controls: a wrong counter on one page, a missing ledger row and a missing receipt are each refused
    wrong = [(rel, text.replace("AI stones: %d" % count, "AI stones: %d" % (count + 1)) if rel == "README.md" else text)
             for rel, text in pages]
    if not any(p.startswith("README.md says") for p in problems_of(cairn, wrong, ledger, exists)):
        problems.append("control: a wrong counter in README.md is accepted")
    short = re.sub(r"^\| A01 \|.*\n", "", ledger, flags=re.M)
    if not any("rows are" in p for p in problems_of(cairn, pages, short, exists)):
        problems.append("control: a ledger without A01's row is accepted")
    if not any("is not there" in p for p in problems_of(cairn, pages, ledger, lambda rel: False)):
        problems.append("control: a missing receipt is accepted")
    for problem in problems:
        print("FAIL  " + problem)
    if not problems:
        print("PASS  %d AI stones, %d candidates; every printed counter and ledger row agrees"
              % (count, len(entries(cairn, "AI stone candidates"))))
    print("OK" if not problems else "FAILED")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
