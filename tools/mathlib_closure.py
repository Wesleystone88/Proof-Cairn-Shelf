#!/usr/bin/env python3
"""Which Mathlib modules pull in the fewest others, read from the source alone (no build).

    python -I tools/mathlib_closure.py --repo mathlib4=DIR@COMMIT --repo batteries=DIR@REV ...
        [--data declaration-data.bmp] --out OUT.md

Each --repo is a git folder holding that commit: Mathlib and the packages its lake-manifest.json names. A module's
closure is every module it imports, and they import, among those sources; Lean's own library (Init, Std, Lean, Lake)
is left out. A theorem is a `theorem` or `lemma` command that is not private; declarations that attributes generate
are not written in the file and are not counted. The pick is the modules of the areas below with at least three
theorems, smallest closure first, ties by module name. Three example statements per module: the shortest, as the
source writes them. The source reader is tools/askianakis_crosswalk.py's, with its limits. Standard library only.
"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import askianakis_crosswalk as X  # noqa: E402
import lean_statement as LS        # noqa: E402

AREAS = ("Mathlib.Logic.", "Mathlib.Order.", "Mathlib.Data.Nat.", "Mathlib.Data.List.")
ROOTS = ("Mathlib", "Batteries", "Aesop", "Qq", "ProofWidgets", "Plausible", "LeanSearchClient", "ImportGraph", "Cli")
CORE = ("Init", "Std", "Lean", "Lake", "Leanc")
IMPORT = re.compile(r"(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([^\s]+)")


def imports(text):
    """The modules a file's header imports: after comments, an optional `module` and `prelude`, the import lines."""
    clean, _ = X.blank_comments(text)
    found, i = [], 0
    while True:
        i = re.compile(r"\s*").match(clean, i).end()
        word = re.compile(r"(?:module|prelude)(?![\w.])").match(clean, i)
        if word:
            i = word.end()
            continue
        got = IMPORT.match(clean, i)
        if not got:
            return found
        found.append(got.group(1).replace("«", "").replace("»", ""))
        i = got.end()


def closure(sources, module, direct=None):
    direct = {} if direct is None else direct
    seen, todo = set(), [module]
    while todo:
        m = todo.pop()
        if m not in direct:
            direct[m] = imports(sources[m])
        for name in direct[m]:
            if name in sources:
                if name not in seen:
                    seen.add(name)
                    todo.append(name)
            elif name.split(".")[0] not in CORE:
                raise SystemExit("%s imports %s, which is in none of the sources" % (m, name))
    seen.discard(module)
    return seen


def theorems(text, path):
    """[(name, line)] of the public `theorem` and `lemma` commands, in file order."""
    clean, _ = X.blank_comments(text)
    found = []
    for c in X.commands(clean):
        if c["kind"] != "declaration" or c["word"] not in ("theorem", "lemma"):
            continue
        got = X.declaration_at(text, c["line"], path)
        if "parts" in got and not got["private"]:
            found.append((X.spell(got["parts"]), c["line"]))
    return found


def authors(text):
    head = re.match(r"\s*/-(.*?)-/", text, re.S)
    got = head and re.search(r"^Authors?:\s*(.+?)(?:\n\s*\n|\Z)", head.group(1).strip() + "\n\n", re.M | re.S)
    return " ".join(got.group(1).split()) if got else None


def pick(sources, areas, count):
    direct, sizes = {}, []
    for module in sources:
        if module.startswith(areas):
            inside = closure(sources, module, direct)
            sizes.append((len(inside), module, sum(x.startswith("Mathlib") for x in inside)))
    out = []
    for size, module, mathlib in sorted(sizes):
        found = theorems(sources[module], module.replace(".", "/") + ".lean")
        if len(found) >= 3:
            out.append({"module": module, "closure": size, "closure_mathlib": mathlib, "theorems": len(found),
                        "names": found, "authors": authors(sources[module])})
            if len(out) == count:
                break
    return out


def examples(text, module, names, count=3):
    """The `count` shortest statements among `names`, with their lines."""
    path = module.replace(".", "/") + ".lean"
    got = []
    for name, line in names:
        s = LS.find(text, path, name)
        if s is not None:
            got.append((len(s["statement"]), line, name, s["statement"], s["statement_lines"]))
    return [(name, statement, lines) for _, _, name, statement, lines in sorted(got)[:count]]


def git(folder, *args, **kw):
    return subprocess.run(["git", "-c", "safe.directory=*", "-C", folder] + list(args), capture_output=True,
                          check=True, **kw).stdout


def read_repo(folder, commit):
    """{module: text} of the library files of one repository at one commit."""
    wanted = []
    for entry in git(folder, "ls-tree", "-r", "-z", commit).decode("utf-8").split("\0"):
        if not entry:
            continue
        meta, path = entry.split("\t", 1)
        if path.endswith(".lean") and path[:-5].split("/")[0] in ROOTS:
            wanted.append((meta.split()[2], path[:-5].replace("/", ".")))
    blob = git(folder, "cat-file", "--batch", input="".join(h + "\n" for h, _ in wanted).encode())
    out, at = {}, 0
    for _, module in wanted:
        end = blob.index(b"\n", at)
        size = int(blob[at:end].split()[2])
        out[module] = blob[end + 1:end + 1 + size].decode("utf-8")
        at = end + 2 + size
    return out


def listed_theorems(data_path, modules):
    """How many theorems the documentation data lists for each module."""
    with open(data_path, encoding="utf-8") as f:
        record = json.load(f)
    out = dict.fromkeys(modules, 0)
    for entry in record["declarations"].values():
        page = entry["docLink"].split(".html#", 1)[0]
        module = page[2:].replace("/", ".")
        if entry["kind"] == "theorem" and module in out:
            out[module] += 1
    return out


def report(picked, sources, commit, listed):
    web = "https://github.com/leanprover-community/mathlib4/blob/%s/" % commit
    out = ["# Mathlib's easy pieces: twenty modules that pull in little", "",
           "Made by `tools/mathlib_closure.py` from the source at `%s`, without building anything. It is a list, not a "
           "check: nothing here is exported, fingerprinted or checked by the shelf. Mathlib's maintainers reviewed "
           "these files into Mathlib (others' check, reported; not a shelf stone)." % commit, "",
           "- **Closure** is the number of modules the file imports, directly or through them, in Mathlib and in the "
           "packages Mathlib depends on. Lean's own library is not counted.",
           "- **Written** counts the public `theorem` and `lemma` commands in the file. **Listed** counts what the "
           "documentation site calls theorems in that module, which includes generated ones.",
           "- The areas searched: %s. A module needs three written theorems." % ", ".join(
               "`%s*`" % a for a in AREAS), "",
           "Mathlib is under the Apache License 2.0. Each module's authors, as its header names them, are below; the "
           "statements quoted are theirs.", "",
           "| # | Module | Closure (of which Mathlib) | Written | Listed |", "|---:|---|---:|---:|---:|"]
    for k, r in enumerate(picked, 1):
        out.append("| %d | [`%s`](%s%s.lean) | %d (%d) | %d | %s |" % (
            k, r["module"], web, r["module"].replace(".", "/"), r["closure"], r["closure_mathlib"], r["theorems"],
            listed.get(r["module"], "-")))
    out += ["", "## Three statements from each", "",
            "The three shortest, copied from the keyword to `:=`. Variables declared earlier in a file are not copied, "
            "so a statement may use names that are introduced above it."]
    for k, r in enumerate(picked, 1):
        link = web + r["module"].replace(".", "/") + ".lean"
        out += ["", "### %d. `%s`" % (k, r["module"]), "",
                "Authors: %s." % r["authors"] if r["authors"] else "Its header names no authors."]
        for name, statement, lines in examples(sources[r["module"]], r["module"], r["names"]):
            out += ["", "[`%s`, lines %d to %d](%s#L%d-L%d):" % (name, lines[0], lines[1], link, lines[0], lines[1]),
                    "", "```lean", statement, "```"]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", action="append", required=True, metavar="NAME=DIR@COMMIT")
    ap.add_argument("--data")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    sources, commits = {}, {}
    for spec in a.repo:
        name, rest = spec.split("=", 1)
        folder, commits[name] = rest.rsplit("@", 1)
        sources.update(read_repo(folder, commits[name]))
    picked = pick(sources, AREAS, 20)
    listed = listed_theorems(a.data, [r["module"] for r in picked]) if a.data else {}
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(report(picked, sources, commits["mathlib4"], listed))
    print("%d modules read; picked %d, closures %d to %d" % (
        len(sources), len(picked), picked[0]["closure"], picked[-1]["closure"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
