#!/usr/bin/env python3
"""Put the Lean statement of each atlas node beside Dot's words for it, and say which names are not where the
node list says they are.

    python -I tools/atlas_sheet.py ATLAS.md NODES.tsv --sernau GRH_CLONE --ref REF --community DIR
        --community-tree LS_TREE.txt --mathlib EnoughInjectives.lean [--earlier SHEET.md] --md OUT.md --json OUT.json

Written 8 December 2026 by Claude Code, JOB 191 of prompts/CC-19-meanwhile.md. What was expected is in
results/atlas-statements-prereg.md. Nothing is judged: whether a restatement matches its statement is not looked
at. A name is found if the listed file declares something whose full name ends in it (the reader of
tools/askianakis_crosswalk.py; not a Lean parser). Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import askianakis_crosswalk as X  # noqa: E402
import lean_statement as LS  # noqa: E402

SERNAU = "72fead102f663d5c7a407964a13dc0cf9d977207"
COMMUNITY = "60ec51a6d9b038e15970cc32f0a131a8a98a03f8"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
MFILE = "Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean"
SWEB = "https://github.com/lsernau/grh-lean/blob/%s/grh/" % SERNAU
CWEB = "https://github.com/leanprover-community/riemann-hypothesis/blob/%s/" % COMMUNITY
MWEB = "https://github.com/leanprover-community/mathlib4/blob/%s/" % MATHLIB
# section 1 of the atlas names its rows by title, not by declaration; each match is checked against the row's link
TITLES = {"Theorem C": "integral_forms_long", "Main inequality": "star_inequality",
          "Admissible-data remainder": "primeRemainder_le",
          "Large integer bound": "eventually_primeRemainder_natCast_le",
          "Large real bound": "eventually_primeRemainder_le_rpow",
          "GRH half-plane and RH": "grh,riemannHypothesis"}


def declared(text, path, name):
    """([{printed, statement, lines, scope_lines}] whose full name ends in `name`, how many declarations of the
    file the reader could not name)"""
    clean, _ = X.blank_comments(text)
    found, unread = [], 0
    commands = X.commands(clean)
    for c in commands:
        if c["kind"] != "declaration":
            continue
        got = X.declaration_at(text, c["line"], path)
        if "parts" not in got:
            unread += 1
            continue
        if str(got["parts"][-1]) != name:
            continue
        printed = X.spell(got["parts"])
        s = LS.find(text, path, printed)
        if s is None:
            unread += 1
            continue
        found.append({"printed": printed, "statement": s["statement"], "lines": s["statement_lines"],
                      "scope_lines": [k["line"] for k in commands if k["word"] in ("variable", "include", "omit")
                                      and k["line"] < s["statement_lines"][0]]})
    return found, unread


def table(lines, section):
    """(header cells, [row cells]) of the one table in the section that starts `## <section>.`"""
    start = [i for i, s in enumerate(lines) if s.startswith("## %d." % section)]
    assert len(start) == 1, "section %d" % section
    rows = []
    for s in lines[start[0] + 1:]:
        if s.startswith("## "):
            break
        if s.startswith("|") and not re.fullmatch(r"[|\-: ]+", s):
            assert s.startswith("| ") and s.endswith(" |"), s[:60]
            rows.append(s[2:-2].split(" | "))
    assert rows and all(len(r) == len(rows[0]) for r in rows), "section %d: uneven table" % section
    notes = [s for s in lines[start[0] + 1:] if s.strip()]
    return rows[0], rows[1:], notes[0]


def losses(text, names):
    """signs that a quoted cell lost symbols or underscores. A symbol missing from a well-formed formula cannot be
    seen this way."""
    out = []
    if text.count("\\(") != text.count("\\)"):
        out.append("the formula delimiters do not pair")
    for span in re.findall(r"\\\((.*?)\\\)", text):
        bare = span.replace("\\{", "").replace("\\}", "")
        if not span.strip():
            out.append("an empty formula")
        elif bare.count("{") != bare.count("}"):
            out.append("braces do not pair in `%s`" % span)
    for n in names:
        if "_" in n and n.replace("_", "") in text:
            out.append("`%s` is written without its underscores" % n)
    if re.search(r"(?<!\\)\|", text):
        out.append("a `|` in Dot's table cell is not escaped, so GitHub's view of that table cuts the cell there; "
                   "the quotation here is whole")
    return out


def restatements(atlas, nodes, titles):
    """{node name: {section, title, column, text, links, placement}} and the two sections' opening lines"""
    lines = atlas.replace("\r\n", "\n").split("\n")
    out, openings = {}, {}
    for section in (1, 2):
        header, rows, openings[section] = table(lines, section)
        for cells in rows:
            links = re.findall(r"\]\((https?://[^)\s]+)\)", cells[0])
            if section == 1:
                title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cells[0])
                names = titles[title].split(",")
            else:
                title = re.match(r"\[`([^`]+)`\]", cells[0]).group(1)
                names = [title.split(".")[-1]]
            for n in names:
                assert n in nodes and n not in out, "row %r does not match one node" % title
                out[n] = {"section": section, "title": title, "column": header[1], "text": cells[1], "links": links,
                          "placement_column": header[2] if len(header) > 2 else None,
                          "placement": cells[2] if len(cells) > 2 else None}
    return out, openings


def cites(links, path, lines):
    """one of the row's links points into the file at lines that meet the statement's"""
    for u in links:
        m = re.search(r"#L(\d+)(?:-L(\d+))?$", u)
        if m and u.split("#")[0].endswith(path):
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            if a <= lines[1] and lines[0] <= b:
                return True
    return False


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("atlas")
    ap.add_argument("nodes")
    for opt in ("sernau", "ref", "community", "community-tree", "mathlib", "md", "json"):
        ap.add_argument("--" + opt, required=True)
    ap.add_argument("--earlier")
    ap.add_argument("--titles", action="append", help="TITLE=name[,name] for section 1 (default: the atlas's own)")
    a = ap.parse_args(argv)
    titles = dict(t.split("=", 1) for t in a.titles) if a.titles else TITLES

    def read(path):
        with open(path, "rb") as f:
            return f.read()

    def show(path):
        p = subprocess.run(["git", "-c", "safe.directory=" + a.sernau.replace("\\", "/"), "-C", a.sernau, "show",
                            "%s:%s" % (a.ref, path)], capture_output=True)
        return p.stdout if p.returncode == 0 else None

    atlas_raw, nodes_raw = read(a.atlas), read(a.nodes)
    nodes = [s.split("\t") for s in nodes_raw.decode("utf-8").replace("\r\n", "\n").split("\n") if s]
    names = [n for n, _ in nodes]
    assert len(set(names)) == len(names), "a name is listed twice"
    said, openings = restatements(atlas_raw.decode("utf-8"), set(names), titles)
    tree = {s.split("\t")[1]: s.split()[2] for s in read(a.community_tree).decode("utf-8").split("\n") if "\t" in s}
    earlier = {}
    if a.earlier:
        for row, name in re.findall(r"^## Row (\d+): `([^`]+)`", read(a.earlier).decode("utf-8"), re.M):
            earlier[name.split(".")[-1]] = int(row)
    manifest = show("grh/lake-manifest.json")
    mathlib_pin = next((p["rev"] for p in json.loads(manifest)["packages"] if p["name"] == "mathlib"), None) \
        if manifest else None

    def look(data, path, name, web):
        if data is None:
            return {"found": False, "why": "no such file", "declarations": [], "url": web, "unread": 0}
        got, unread = declared(data.decode("utf-8"), path, name)
        return {"found": bool(got), "declarations": got, "unread": unread, "url": web,
                "sha256": hashlib.sha256(data).hexdigest(),
                "why": None if got else "no declaration of that name in the file"}

    rows, uncited = [], []
    for name, path in nodes:
        row = {"name": name, "path": path, "community": None}
        if path == "-":
            first = look(read(a.mathlib), MFILE, name, MWEB + MFILE)
        else:
            assert path.startswith("src/") and ".." not in path, path
            first = look(show("grh/" + path), path[len("src/"):], name, SWEB + path)
            local = os.path.join(a.community, *path.split("/"))
            data = read(local) if os.path.isfile(local) else None
            if data is not None:
                assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == tree[path], \
                    "community %s is not the file in the tree" % path
            else:
                assert path not in tree, "community %s is in the tree but was not fetched" % path
            row["community"] = look(data, path[len("src/"):], name, CWEB + path)
        row["sernau"] = first
        r = said.get(name)
        row["restatement"] = r
        row["notes"] = losses(r["text"] + " " + (r["placement"] or ""), names) if r else []
        row["earlier_row"] = None if r else earlier.get(name)
        if r and first["found"] and not any(cites(r["links"], path if path != "-" else MFILE, d["lines"])
                                            for d in first["declarations"]):
            uncited.append(name)
        rows.append(row)

    misses = [(r["name"], r["path"], pin, r[pin]["why"], r[pin]["unread"]) for r in rows
              for pin in ("sernau", "community") if r[pin] and not r[pin]["found"]]
    total_c = sum(1 for r in rows if r["community"])
    summary = {"verdict": "HELD" if not misses else "NOT HELD",
               "sernau_found": sum(r["sernau"]["found"] for r in rows), "sernau_total": len(rows),
               "community_found": sum(r["community"]["found"] for r in rows if r["community"]),
               "community_total": total_c,
               "restated": sum(1 for r in rows if r["restatement"]),
               "rows_with_notes": [r["name"] for r in rows if r["notes"]],
               "restatements_whose_link_misses_the_statement": uncited}
    inputs = {"atlas_sha256": hashlib.sha256(atlas_raw).hexdigest(),
              "nodes_sha256": hashlib.sha256(nodes_raw).hexdigest(),
              "sernau": SERNAU, "community": COMMUNITY, "mathlib": MATHLIB,
              "mathlib_in_sernau_manifest": mathlib_pin}
    with open(a.json, "x", encoding="utf-8", newline="\n") as f:
        json.dump(dict(summary, inputs=inputs, rows=rows), f, indent=1, ensure_ascii=False)
        f.write("\n")

    out = ["# The atlas nodes: Dot's words beside the Lean statements", "",
           "Side by side, not judged. The Lean text is the source; the restatements are Dot's (GPT, Noesis scout)",
           "reading, reported by Dot. Whether they match is Codex's review.", "",
           "8 December 2026, Claude Code (JOB 191). Tool: `tools/atlas_sheet.py`. Expected beforehand:",
           "`results/atlas-statements-prereg.md`. Nothing was built or checked by Lean.", "",
           "- Atlas sha256 `%s`" % inputs["atlas_sha256"],
           "- Node list sha256 `%s`" % inputs["nodes_sha256"],
           "- Sernau `%s`, folder `grh/`" % SERNAU, "- Community `%s`" % COMMUNITY,
           "- Mathlib `%s`, one file (Sernau's own manifest pins `%s`)" % (MATHLIB, mathlib_pin), "",
           "## Verdict on the pre-registered claim: %s" % summary["verdict"], "",
           "- Sernau's pin: %d of %d names declared in the listed file." % (summary["sernau_found"], len(rows)),
           "- Community pin: %d of %d names declared in the same path." % (summary["community_found"], total_c), "",
           "## Misses", ""]
    out += ["- `%s`, `%s`, %s pin: %s%s." % (n, p, "Sernau" if pin == "sernau" else "community", why,
            " (%d declarations in it could not be named by the reader)" % unread if unread else "")
            for n, p, pin, why, unread in misses] or ["None."]
    out += ["", "## How to read a row", "",
            "- The statement is the file's own text from the line of the declaration's keyword to its `:=` (or `where`).",
            "  Section variables are not part of that text: each row lists the lines above it that start with",
            "  `variable`, `include` or `omit` (which of them are in scope is not worked out).",
            "- Dot's words are quoted in a code block so that no symbol is lost to Markdown.",
            "- The note looks for formula delimiters or braces that do not pair, node names written without their",
            "  underscores and unescaped `|`. It cannot see a symbol missing from a well-formed formula.",
            "- Sections 1 and 2 of the atlas restate %d of the %d nodes." % (summary["restated"], len(rows))]
    if uncited:
        out += ["- Dot's link does not reach the statement's lines for: %s." % ", ".join("`%s`" % n for n in uncited)]
    for section in sorted(openings):
        out += ["", "## The atlas's opening lines of section %d" % section, "", "````text", openings[section], "````"]
    for i, r in enumerate(rows, 1):
        out += ["", "## %d. `%s`" % (i, r["name"]), "",
                "Listed file: `%s`" % (r["path"] if r["path"] != "-" else MFILE + "` (Mathlib; listed as `-")]
        first = r["sernau"]
        if not first["found"]:
            out += ["", "**NOT FOUND** at the first pin: %s." % first["why"]]
        for d in first["declarations"]:
            url = "%s#L%d-L%d" % (first["url"], d["lines"][0], d["lines"][1])
            out += ["", "`%s`, [lines %d-%d](%s)%s" % (d["printed"], d["lines"][0], d["lines"][1], url,
                    "; scope lines above: %s" % ", ".join(map(str, d["scope_lines"])) if d["scope_lines"] else ""),
                    "", "````lean", d["statement"], "````"]
        c = r["community"]
        if c:
            out += ["", "Community pin: " + (", ".join("[lines %d-%d](%s#L%d-L%d)" % (
                d["lines"][0], d["lines"][1], c["url"], d["lines"][0], d["lines"][1]) for d in c["declarations"])
                if c["found"] else "**NOT FOUND** (%s)" % c["why"]) + "."]
        said_here = r["restatement"]
        if said_here:
            out += ["", "**Dot, atlas section %d**, row \"%s\", column \"%s\":" % (
                said_here["section"], said_here["title"], said_here["column"]), "",
                "````text", said_here["text"], "````"]
            if said_here["placement"]:
                out += ["", "Column \"%s\":" % said_here["placement_column"], "",
                        "````text", said_here["placement"], "````"]
            out += ["", "Note: %s." % ("; ".join(r["notes"]) if r["notes"] else "no lost symbol or underscore seen")]
        else:
            out += ["", "**No restatement in sections 1 or 2 of the atlas.**" + (
                " Dot's earlier restatement is row %d of [heavy-branch-statements.md](heavy-branch-statements.md)."
                % r["earlier_row"] if r["earlier_row"] else "")]
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("%s: Sernau %d of %d, community %d of %d, restated %d, rows with a note %d" % (
        summary["verdict"], summary["sernau_found"], len(rows), summary["community_found"], total_c,
        summary["restated"], len(summary["rows_with_notes"])))
    for n, p, pin, why, _ in misses:
        print("  miss (%s): %s in %s: %s" % (pin, n, p, why))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
