#!/usr/bin/env python3
"""Where the steps that sources call open sit.

    python -I tools/open_steps.py REPORT.md --ledger operations.csv --crosswalk CROSSWALK.json --tex DIR
        --manuscript main.pdf --holtz PAPER.pdf --spot 6.1,8.3,14.2 --out OUT.json --md OUT.md

Written 5 December 2026 by Claude Code, JOB 152 of prompts/CC-15-L5.md. The ledger's rows are those whose
reconstruction_status is exactly one of STATUSES. A row whose anchors are in the indexed tree takes its placement
from tools/askianakis_crosswalk.py's output; anchors elsewhere are recorded as pointers. The report's table of
manuscript hypotheses and its third pointer are copied as pointers; --spot names the hypotheses whose pins are
read here. A document may be given as a .pdf (read with pdftotext) or as text with form feeds between pages.
Whether anything is open is not examined. Standard library only.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys

FIRST = ("Descriptive. 'Open' is each source's own word; this file only records where those steps sit, not whether "
         "they are open.")
STATUSES = ("open", "scope", "open at stated scope")
LINK = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^()\s]*)\)")
PLACE = ("declaration", "resolved", "in_index", "in_cone", "region", "depth", "immediate_dominator", "on_trunk")


def read(path):
    with open(path, "rb") as f:
        return f.read()


def table(lines, heading):
    """the rows of the first table under the heading that starts with `heading`, as lists of cells"""
    at = next(i for i, s in enumerate(lines) if s.startswith(heading))
    i = next(i for i in range(at + 1, len(lines)) if lines[i].startswith("|"))
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append([c.strip() for c in lines[i].strip("|").split(" | ")])
        i += 1
    return rows[2:], i


def link(cell):
    m = LINK.search(cell)
    if not m:
        sys.exit("no link in the report's cell %r" % cell)
    return m.group(1), m.group(2)


def pages(path):
    data = read(path)
    if path.lower().endswith(".pdf"):
        exe = shutil.which("pdftotext")
        if not exe:
            sys.exit("pdftotext is not on the path")
        data = subprocess.run([exe, "-layout", "-enc", "UTF-8", path, "-"], capture_output=True, check=True).stdout
    return data.decode("utf-8", "replace").replace("\r", "").split("\f")


def askianakis(lines, ledger_bytes, cross):
    reader = csv.DictReader(io.StringIO(ledger_bytes.decode("utf-8-sig"), newline=""))
    ours = []
    for rec in reader:
        if rec["reconstruction_status"] in STATUSES:
            ours.append((reader.line_num, rec))
    theirs = {}
    for cells in table(lines, "## B1.")[0]:
        status, url = link(cells[2])
        theirs[cells[0]] = {"status": status.split(",")[0].strip("`"), "line": int(url.rsplit("#L", 1)[1]),
                            "appendix": cells[3], "producer": link(cells[4])[1], "consumer": link(cells[5])[1]}
    anchors = {(a["id"], a["column"]): a for a in cross["anchors"]}
    prefix = "/riemann-hypothesis/blob/%s/" % cross["commit"]
    rows, disagreements = [], []
    for line, rec in ours:
        ident = rec["id"]
        said = theirs.get(ident)
        row = {"id": ident, "title": rec["name"], "status": rec["reconstruction_status"], "ledger_line": line,
               "appendix_b": said and said["appendix"]}
        if said:
            for key, mine in (("status", rec["reconstruction_status"]), ("line", line),
                              ("producer", rec["producer_source"]), ("consumer", rec["consumer_source"])):
                if said[key] != mine:
                    disagreements.append("%s %s: the report has %r, the ledger %r" % (ident, key, said[key], mine))
        for column in ("producer", "consumer"):
            url = rec[column + "_source"]
            at = {"url": url, "indexed_tree": prefix in url}
            if at["indexed_tree"]:
                path, frag = url.split(prefix, 1)[1].split("#L")
                a = anchors.get((ident, column))
                if a is None or (a["path"], a["line"]) != (path, int(frag.split("-")[0])):
                    disagreements.append("%s %s: no anchor of the crosswalk is at %s" % (ident, column, url))
                else:
                    at.update({k: a[k] for k in PLACE if k in a})
            row[column] = at
        row["placed"] = any("region" in row[c] for c in ("producer", "consumer"))
        rows.append(row)
    return {"statuses": list(STATUSES), "rows": rows, "ids": [r["id"] for r in rows], "report_ids": list(theirs),
            "ids_equal_the_reports": [r["id"] for r in rows] == list(theirs), "disagreements": disagreements}


def justrh(lines, tex, manuscript, spot):
    cells_of, end = table(lines, "## B2.")
    rows = []
    for c in cells_of:
        number, at = link(c[0])
        shown, pin = link(c[3])
        rows.append({"hypothesis": number, "page_url": at, "tex_label": c[1].strip("`"), "marker": c[2].strip("`"),
                     "pin_text": shown.strip("`"), "pin_url": pin, "direct_lean_declaration": c[4],
                     "ledger_role": link(c[5])[0], "ledger_url": link(c[5])[1]})
    rest = lines[end:]
    holders = [{"manuscript": link(c[0])[0], "manuscript_url": link(c[0])[1], "lean": link(c[1])[0],
                "lean_url": link(c[1])[1]} for c in table(["#"] + rest, "#")[0]]
    book = pages(manuscript)
    checks = []
    for number in spot:
        r = next(x for x in rows if x["hypothesis"] == number)
        base, frag = r["pin_url"].split("#L")
        a, b = (int(n) for n in frag.split("-L"))
        name = base.rsplit("/", 1)[1]
        part = read(os.path.join(tex, name)).decode("utf-8").replace("\r", "").split("\n")[a - 1:b]
        page = int(r["page_url"].rsplit("#page=", 1)[1])
        got = {"hypothesis": number, "file": name, "lines": [a, b], "page": page,
               "begins": "\\begin{hypothesis}[\\%s]" % r["marker"] in part[0],
               "ends": "\\end{hypothesis}" in part[-1],
               "label": "\\label{%s}" % r["tex_label"] in "\n".join(part),
               "number_on_page": page <= len(book) and bool(re.search(r"Hypothesis\s+%s(?![\d.]\d|\d)"
                                                                      % re.escape(number), book[page - 1])),
               "text": "\n".join(part)}
        got["holds"] = got["begins"] and got["ends"] and got["label"] and got["number_on_page"]
        checks.append(got)
    return {"rows": rows, "lean_placeholders": holders, "spot_checks": checks}


def holtz(lines, path):
    cells = table(lines, "## B3.")[0][0]
    links = LINK.findall(cells[1])
    at = [int(url.rsplit("#page=", 1)[1]) for _, url in links]
    book = pages(path)
    first, second = book[at[0] - 1], book[at[1] - 1]
    got = {"pointer": cells[0], "pins": [{"text": t, "url": u} for t, u in links], "description": cells[2],
           "tag_on_page": bool(re.search(r"\(A\)[ \t]*$", first, re.M)), "corollary_on_page": "Corollary 5.2" in second}
    got["holds"] = got["tag_on_page"] and got["corollary_on_page"]
    return got


def hashes(lines, files):
    listed = {}
    for s in lines:
        m = re.fullmatch(r"([0-9a-f]+)\s+(\S.*?)\s*", s)
        if m:
            listed[m.group(2)] = m.group(1)
    out = []
    for name, path in files:
        ours = hashlib.sha256(read(path)).hexdigest()
        out.append({"name": name, "listed": listed.get(name), "ours": ours,
                    "verdict": "not listed" if name not in listed else "equal" if listed[name] == ours else "DIFFERS"})
    return out


def where(at):
    if not at["indexed_tree"]:
        return "pointer only (tree not indexed)"
    if "region" not in at:
        return "not placed: %s" % ("not in the cone" if at.get("in_cone") is False else "no placement in the crosswalk")
    return "`%s`: region %s, depth %d, under `%s`, %s" % (
        at["declaration"], format(at["region"], ","), at["depth"], at["immediate_dominator"],
        "on the trunk" if at["on_trunk"] else "off the trunk")


def short(url):
    base, _, frag = url.partition("#")
    return "[%s %s](%s)" % (base.rsplit("/", 1)[1], frag, url)


def report(res):
    a, j, h = res["askianakis"], res["justrh"], res["holtz"]
    out = [FIRST, "", "# Where the open steps sit", "",
           "5 December 2026, Claude Code (JOB 152). Tool: `tools/open_steps.py`. Full output:",
           "[open-steps.json](open-steps.json). The pointers come from a report by Dot (GPT), Noesis scout",
           "(sha256 `%s`). Not pre-registered. Nothing was built or checked by Lean." % res["report_sha256"], "",
           "## Askianakis: ledger rows marked `open`, `scope` or `open at stated scope`", "",
           "Ledger `operations.csv` at `5368c189` (sha256 `%s`). %d rows: %s." % (
               res["ledger_sha256"], len(a["rows"]), ", ".join(a["ids"])),
           "These IDs %s the report's list. Disagreements between the report's rows and the ledger: %s." % (
               "equal" if a["ids_equal_the_reports"] else "DIFFER from", "; ".join(a["disagreements"]) or "none"), "",
           "Placements are copied from [askianakis-crosswalk.json](askianakis-crosswalk.json): the spine of",
           "`riemannHypothesis` in the original archive (index fingerprint `%s`," % res["index_fingerprint"],
           "tree sha256 `%s`). A placement is of the declaration at the ledger's anchor line;" % res["tree_sha256"],
           "it does not say that the declaration is the step.", "",
           "| ID | ledger line | status | title | producer | consumer |", "|---|---:|---|---|---|---|"]
    for r in a["rows"]:
        out.append("| %s | %d | `%s` | %s | %s: %s | %s: %s |" % (
            r["id"], r["ledger_line"], r["status"], r["title"].replace("|", "\\|"), short(r["producer"]["url"]),
            where(r["producer"]), short(r["consumer"]["url"]), where(r["consumer"])))
    only = [r["id"] for r in a["rows"] if not any(r[c]["indexed_tree"] for c in ("producer", "consumer"))]
    out += ["", "%s: both anchors point outside the indexed tree (into `grh-compact/`, which we have not indexed)." %
            (", ".join(only) or "No row"), "They are recorded as pointers only.", "",
            "## JustRH: manuscript hypotheses marked open", "",
            "%d hypotheses, as listed in the report; the count was not repeated here. They name no Lean declaration in" %
            len(j["rows"]),
            "a tree we have indexed, so none of them is placed.", "",
            "| hypothesis | TeX label | marker | manuscript pin | ledger pointer (by role, not identity) |",
            "|---|---|---|---|---|"]
    for r in j["rows"]:
        out.append("| [%s](%s) | `%s` | `%s` | [%s](%s) | [%s](%s) |" % (
            r["hypothesis"], r["page_url"], r["tex_label"], r["marker"], r["pin_text"], r["pin_url"],
            r["ledger_role"], r["ledger_url"]))
    out += ["", "### Spot checks", "",
            "| hypothesis | pinned lines begin and end the environment | label | number on the pinned page |",
            "|---|---|---|---|"]
    yes = lambda b: "yes" if b else "NO"
    for s in j["spot_checks"]:
        out.append("| %s (`%s`, lines %d-%d, p. %d) | %s | %s | %s |" % (
            s["hypothesis"], s["file"], s["lines"][0], s["lines"][1], s["page"], yes(s["begins"] and s["ends"]),
            yes(s["label"]), yes(s["number_on_page"])))
    out += ["", "Separate Lean placeholders listed by the report, \"not extra manuscript hypotheses\" in its words;",
            "pointers only, not read here:", ""]
    out += ["- [%s](%s): [%s](%s)" % (x["manuscript"], x["manuscript_url"], x["lean"], x["lean_url"])
            for x in j["lean_placeholders"]]
    out += ["", "## Holtz: %s" % h["pointer"], "",
            "%s. The report's description: \"%s\"" % ("; ".join("[%s](%s)" % (p["text"], p["url"]) for p in h["pins"]),
                                                     h["description"]),
            "Spot check: equation tag \"(A)\" on the first pinned page: %s; \"Corollary 5.2\" on the second: %s." % (
                yes(h["tag_on_page"]), yes(h["corollary_on_page"])),
            "It names no Lean declaration in a tree we have indexed, so it is not placed.", "",
            "## sha256 of the files read, against the report's list", ""]
    out += ["- %s: `%s`" % (x["verdict"], x["name"]) for x in res["hashes"]]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("report")
    for opt in ("ledger", "crosswalk", "tex", "manuscript", "holtz", "spot", "out", "md"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args(argv)
    taken = [p for p in (a.out, a.md) if os.path.lexists(p)]
    if taken:
        sys.exit("refused: already there: %s" % ", ".join(taken))
    raw = read(a.report)
    lines = raw.decode("utf-8").replace("\r\n", "\n").split("\n")
    ledger = read(a.ledger)
    cross = json.loads(read(a.crosswalk).decode("utf-8"))
    if hashlib.sha256(ledger).hexdigest() != cross["ledger_sha256"]:
        sys.exit("the crosswalk was made from another ledger")
    j = justrh(lines, a.tex, a.manuscript, a.spot.split(","))
    h = holtz(lines, a.holtz)
    files = [("operations.csv", a.ledger)]
    files += [("JustRH/" + n, os.path.join(a.tex, n)) for n in dict.fromkeys(s["file"] for s in j["spot_checks"])]
    files += [("JustRH/main.pdf", a.manuscript), ("https://arxiv.org/pdf/2612.03144v1", a.holtz)]
    res = {"descriptive": True, "report_sha256": hashlib.sha256(raw).hexdigest(),
           "ledger_sha256": cross["ledger_sha256"], "index_fingerprint": cross["index_fingerprint"],
           "tree_sha256": cross["tree_sha256"], "askianakis": askianakis(lines, ledger, cross), "justrh": j,
           "holtz": h, "hashes": hashes(lines, files)}
    with open(a.out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write(report(res))
    k = res["askianakis"]
    print("ledger rows %d (ids equal: %s, disagreements %d), placed %d; hypotheses %d, spot checks %d of %d hold; "
          "holtz %s; hashes %s" % (len(k["rows"]), k["ids_equal_the_reports"], len(k["disagreements"]),
                                   sum(r["placed"] for r in k["rows"]), len(j["rows"]),
                                   sum(s["holds"] for s in j["spot_checks"]), len(j["spot_checks"]), h["holds"],
                                   ", ".join(x["verdict"] for x in res["hashes"])))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
