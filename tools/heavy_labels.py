#!/usr/bin/env python3
"""Place checked labels on the readable spine.

    python -I tools/heavy_labels.py PINS.json SOURCES.json --index INDEX --tree SPINE_TREE.md --out OUT.json --md OUT.md

Written 5 December 2026 by Claude Code, JOB 151 of prompts/CC-15-L5.md. PINS.json is what tools/pin_check.py
wrote; SOURCES.json is the file it was given. A row whose first cell is one declaration name is placed (region,
depth, immediate dominator, trunk: as in tools/askianakis_crosswalk.py); any other row names a region and is
listed, not placed. Only rows whose pin held (match or near-match) are shown as labels.

A LITERATURE POINTER is a row of the report's literature group, of a REFERENCES.md, or a "literature note"; it
is kept in its own column, as the named source's attribution, not as an equivalence. Every other held row is a
LABEL. An OUTSIDE label is a label pinned outside the Lean source files. A declaration with none says so, and
its own docstring is given if it has one. Standard library only.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import askianakis_crosswalk as X  # noqa: E402
import lean_statement as LS        # noqa: E402
import pin_check as PC             # noqa: E402

FIRST = "Descriptive. Labels and citations are their authors'; this file only places them on our map."
ONE = re.compile(r"`([^`\s]+)`")
HELD = ("match", "near-match")


def parts(name):
    return tuple(int(p) if p.isdigit() else p for p in name.split("."))


def source_path(base):
    """a .lean URL's path from its source root"""
    if "/src/" in base:
        return base.split("/src/", 1)[1]
    return re.sub(r"^.*/blob/[0-9a-f]+/", "", base)


def is_literature(row):
    return row["group"] == "Literature pointers" or "REFERENCES.md" in row["source"] \
        or "literature note" in row["source"]


def shown_pin(p):
    name = p["base"].rsplit("/", 1)[-1]
    want = p["written"] or p["fragment"]
    if p["kind"] == "pages":
        at = p.get("found_on", want)
        where = "p. " + ", ".join(str(n) for n in at)
        if p.get("not_on"):
            where += " (not on p. %s)" % ", ".join(str(n) for n in p["not_on"])
    else:
        where = lines(want)
    if p.get("pin_disagrees_with_its_url"):
        # what is written and where the link goes are two things: show them apart (review C29)
        target = "p. %d" % p["fragment"][0] if p["kind"] == "pages" else lines(p["fragment"])
        return "%s, written %s ([link goes to %s](%s))" % (name, where, target, p["url"])
    return "[%s, %s](%s)" % (name, where, p["url"])


def lines(want):
    return "line %d" % want[0] if want[0] == want[1] else "lines %d-%d" % tuple(want)


def entry(row):
    p = row["pins"][0]
    return {"source": row["source"], "label": row["label"], "pin": shown_pin(p), "url": p["url"],
            "verdict": row["verdict"], "differs": p.get("differs", []),
            "in_lean_source": p["base"].endswith(".lean")}


def build(pins, sources, index, tree):
    named, regions = {}, []
    for row in pins["rows"]:
        m = ONE.fullmatch(row["declaration"])
        if m:
            named.setdefault(m.group(1), []).append(row)
        else:
            regions.append(row)
    places, facts = X.place(index, tree, sorted((parts(n) for n in named), key=repr))
    out = []
    for name, rows in named.items():
        held = [r for r in rows if r["verdict"] in HELD]
        d = {"declaration": name, "labels": [entry(r) for r in held if not is_literature(r)],
             "literature": [entry(r) for r in held if is_literature(r)]}
        where = places[parts(name)]
        d.update({k: v for k, v in where.items() if k != "declaration"})
        d["external_label"] = any(not e["in_lean_source"] for e in d["labels"])
        d["docstring"] = d["docstring_pin"] = None
        for base in dict.fromkeys(r["pins"][0]["base"] for r in rows if r["pins"][0]["base"].endswith(".lean")):
            data = sources.of_url(base)
            found = data and LS.find(data.decode("utf-8"), source_path(base), name)
            if found:
                d["docstring"] = found["docstring"]
                if found["docstring"]:
                    d["docstring_pin"] = "[%s, lines %d-%d](%s#L%d-L%d)" % (
                        (base.rsplit("/", 1)[-1],) + tuple(found["docstring_lines"]) + (base,)
                        + tuple(found["docstring_lines"]))
                break
        out.append(d)
    trunk = facts["trunk"]
    out.sort(key=lambda d: (not d.get("on_trunk"), d.get("depth", 10 ** 9) if d.get("on_trunk")
                            else -d.get("region", 0), d["declaration"]))
    res = {"descriptive": True, "report_sha256": pins["report_sha256"], "declarations": out,
           "region_rows": [dict(entry(r), declaration=r["declaration"], literature=is_literature(r))
                           for r in regions if r["verdict"] in HELD]}
    res.update(facts)
    res["trunk"] = trunk
    return res


def cell(s):
    return s.replace("|", "\\|")


def table(items):
    out = ["| source (the report's words) | pin | label | literature pointer (the source's attribution) |",
           "|---|---|---|---|"]
    for e, lit in items:
        quote = "“%s”%s" % (e["label"], " (near-match: %s)" % ", ".join(e["differs"]) if e["differs"] else "")
        out.append("| %s | %s | %s | %s |" % (cell(e["source"]), e["pin"], "" if lit else cell(quote),
                                              cell(quote) if lit else ""))
    return out


def report(res, pins):
    decls = res["declarations"]
    rows = pins["rows"]
    all_pins = [p for r in rows for p in r["pins"]]
    out = [FIRST, "", "# Labels on the heavy branch of the readable edition", "",
           "5 December 2026, Claude Code (JOBs 150 and 151). Tools: `tools/pin_check.py`, `tools/heavy_labels.py`.",
           "Full output: [heavy-branch-labels.json](heavy-branch-labels.json) and "
           "[heavy-branch-pins.json](heavy-branch-pins.json).",
           "The rows come from a report by Dot (GPT), Noesis scout (sha256 `%s`);" % res["report_sha256"],
           "each pin was checked against our copy of the source or a pinned download. We make no judgment on whether",
           "a label is right, or that a quoted line is about the declaration it is listed under. Not pre-registered.",
           "",
           "Map: the spine of `riemannHypothesis` on the readable edition (index fingerprint",
           "`%s`, tree sha256 `%s`)." % (res["index_fingerprint"], res["tree_sha256"]),
           "A region is itself and everything only it leads to; depth counts from `riemannHypothesis`; the trunk",
           "follows the largest child while it holds at least half of its parent's region.", "",
           "## Where the declarations sit", "",
           "| declaration | region | depth | immediate dominator | on trunk | outside label | labels | literature |",
           "|---|---:|---:|---|---|---|---:|---:|"]
    for d in decls:
        if d.get("in_cone"):
            where = "%s | %d | `%s` | %s" % (format(d["region"], ","), d["depth"], d["immediate_dominator"],
                                             "yes" if d["on_trunk"] else "no")
        else:
            where = "%s | | | " % ("not in the cone" if d.get("in_cone") is False else
                                   "not placed: %s" % d.get("map", d.get("reason")))
        out.append("| `%s` | %s | %s | %d | %d |" % (d["declaration"], where, "yes" if d["external_label"] else
                   "no external label found", len(d["labels"]), len(d["literature"])))
    out += ["", "\"Outside label\" means a held label pinned outside the Lean source files (a repository document or",
            "an exposition). Many of those name a module, a topic or a counterpart in another edition: the source",
            "column carries that scope.", "", "## Labels by declaration"]
    for d in decls:
        out += ["", "### `%s`" % d["declaration"], ""]
        if not d["external_label"]:
            out += ["**No external label found.** " + ("In-source docstring, %s:" % d["docstring_pin"]
                    if d["docstring"] else "No in-source docstring either."), ""]
            if d["docstring"]:
                out += ["```lean", d["docstring"], "```", ""]
        out += table([(e, False) for e in d["labels"]] + [(e, True) for e in d["literature"]])
    out += ["", "## Rows that name a region, not a declaration", "",
            "Held pins that the report attaches to a region or topic. They are not placed.", "",
            "| what the report names | source | pin | label |", "|---|---|---|---|"]
    out += ["| %s | %s | %s | “%s” |" % (cell(r["declaration"]), cell(r["source"]), r["pin"], cell(r["label"]))
            for r in res["region_rows"]]
    tally = lambda items: ", ".join("%d %s" % (sum(i["verdict"] == v for i in items), v)
                                    for v in dict.fromkeys(i["verdict"] for i in items))
    out += ["", "## The pin check", "",
            "%d rows with %d pins. Rows (by their first pin): %s. All pins: %s." % (len(rows), len(all_pins),
                                                                              tally(rows), tally(all_pins)),
            "\"Match\" reads runs of white space and line breaks as one space and folds nothing else.", "",
            "Rows that did not hold at their pin:", ""]
    for r in rows:
        for p in r["pins"]:
            if p["verdict"] not in HELD:
                want = p["written"] or p["fragment"]
                out.append("- report line %d, %s, “%s”: %s at %s %s of [%s](%s)%s%s" % (
                    r["report_line"], r["declaration"], r["label"], p["verdict"], p["kind"],
                    "-".join(str(n) for n in want), p["base"].rsplit("/", 1)[-1], p["url"],
                    "; the words are at line %s" % ", ".join(p["elsewhere"]) if p.get("elsewhere") else "",
                    "; the pin's written %s and its link differ" % p["kind"] if p.get("pin_disagrees_with_its_url")
                    else ""))
    some = [(r, p) for r in rows for p in r["pins"] if p["verdict"] in HELD and p.get("not_on")]
    out += ["", "%d PDF pins name several pages and the quote is on only some of them (it counts as held):" % len(some), ""]
    out += ["- report line %d, “%s”: on p. %s, not on p. %s" % (
        r["report_line"], r["label"], ", ".join(map(str, p["found_on"])), ", ".join(map(str, p["not_on"])))
        for r, p in some]
    h = pins["hashes"]
    out += ["", "## The listed sha256 values", "", "%d listed: %s." % (len(h), tally(h)), ""]
    out += ["- %s: `%s`" % (x["verdict"], x["name"]) for x in h if x["verdict"] != "equal"]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pins")
    ap.add_argument("sources")
    for opt in ("index", "tree", "out", "md"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args(argv)
    taken = [p for p in (a.out, a.md) if os.path.lexists(p)]
    if taken:
        sys.exit("refused: already there: %s" % ", ".join(taken))
    with open(a.pins, encoding="utf-8") as f:
        pins = json.load(f)
    with open(a.sources, encoding="utf-8") as f:
        sources = PC.Sources(json.load(f))
    res = build(pins, sources, a.index, a.tree)
    with open(a.out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write(report(res, pins))
    d = res["declarations"]
    print("declarations %d, in cone %d, on trunk %d, without an outside label %d; region rows %d" % (
        len(d), sum(bool(x.get("in_cone")) for x in d), sum(bool(x.get("on_trunk")) for x in d),
        sum(not x["external_label"] for x in d), len(res["region_rows"])))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
