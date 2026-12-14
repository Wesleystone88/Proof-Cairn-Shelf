#!/usr/bin/env python3
"""The Proof Microscope's data for a chain of declarations in a large index, with captions.

Used through build_data.py:

    python -I samples/proof-microscope/build_data.py --index D:\\sernau-export\\index
        --roots samples/proof-microscope/rh-roots.tsv --sources D:\\grh-lean-check
        --modules D:\\sernau-spine\\sernau-modules.tsv --mathlib D:\\atlas-pins\\EnoughInjectives.lean

Holds the roots and the declarations on one shortest route from the first root (the top) to each of them,
never a whole region and never the whole proof. Nodes, edges, hops, routes and receipts come from the shelf's
tools, as for the ladder. Captions are quotations: the source's own statement text, other people's labels,
Dot's restatements and Codex's verdict words. Nothing here checks any of them.

What is in the data is written down in DATA-CONTRACT.md. Standard library only. Output depends only on the
inputs: no clock, no local paths.
"""
import hashlib
import json
import os
import re
import subprocess
from urllib.parse import quote, urlencode

import build_data as B
import index_read as IR
import path_find as PF
import path_find_readable as PR
import atlas_sheet as AS

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TOOLS = os.path.join(REPO, "tools")

SERNAU = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
SERNAU_WEB = "https://github.com/lsernau/grh-lean/blob/%s/grh/src/" % SERNAU
MATHLIB_WEB = "https://github.com/leanprover-community/mathlib4/blob/%s/" % MATHLIB
LEAN_WEB = "https://github.com/leanprover/lean4/blob/%s/src/"
SHELF_WEB = "https://github.com/Wesleystone88/Proof-Cairn-Shelf"
SHELF_FILE = SHELF_WEB + "/blob/main/"
SHELF_PIN = "6229250d43ad0e6e0d55c7bd9ff141fe442d6b01"      # the published commit the quoted sheets and reports are read at
SHELF_PINNED = SHELF_WEB + "/blob/%s/" % SHELF_PIN
PREREG_PIN = "ddd21499653d212f000d10e949742f8f7ef9ac46"     # the commit that adds this update's pre-registration
CITED = "samples/proof-microscope/cited-files.json"         # cited files that have no fixed version
RECORD = (  # (what the link says, file in results/, commit or None for main)
    ("The first build: written before it", "microscope-rh-prereg.md", SHELF_PIN),
    ("The first build: what happened", "microscope-rh.md", SHELF_PIN),
    ("Fixes after Codex's review: written before them", "microscope-rh-fixes-prereg.md", SHELF_PIN),
    ("Fixes after Codex's review: what happened", "microscope-rh-fixes.md", SHELF_PIN),
    ("Second fixes: written before them", "microscope-rh-fixes2-prereg.md", SHELF_PIN),
    ("Second fixes: what happened", "microscope-rh-fixes2.md", SHELF_PIN),
    ("Publishing the page: what happened", "microscope-rh-publish.md", SHELF_PIN),
    ("The plainer wording: written before it", "microscope-rh-plain-prereg.md", PREREG_PIN),
    ("The plainer wording: what happened", "microscope-rh-plain.md", None),
)
REVIEW_FILES = {"C30": "results/codex-reviews/C30.md", "C37": "results/codex-reviews/C37-atlas-review.md"}
TEMPLATE = "step-check.md"
OWN = ("Main", "Statements", "New", "Lib")
LINK_LIMIT = 7500
TOOL_FILES = B.TOOL_FILES + ("atlas_sheet.py", "lean_statement.py", "askianakis_crosswalk.py")
DOT_HEADING = "Dot's restatement, reported by Dot, not yet rerun"
INPUTS = ("results/atlas-statements.json", "results/heavy-branch-labels.json",
          "results/heavy-branch-statements.md", "samples/proof-microscope/codex-verdicts.json",
          "samples/proof-microscope/codex-limits.json", CITED)


def text_of(path):
    with open(path, "rb") as f:
        return f.read().replace(b"\r\n", b"\n")


def sha_text(path):
    return B.sha(text_of(path))


def read_roots(path):
    rows = []
    for line in text_of(path).decode("utf-8").split("\n"):
        if line and not line.startswith("#"):
            number, role, name, dominator, region = line.split("\t")
            rows.append({"atlas": int(number), "role": role, "name": name,
                         "dominator": None if dominator == "-" else dominator, "region": int(region)})
    return rows


def public(name):
    """The name a `_private` marking wraps; other names unchanged."""
    m = re.match(r"_private\..+?\.0\.(.+)$", name)
    return m.group(1) if m else name


def modules_of(path, wanted):
    """({constant: module} for `wanted`, SHA-256 of the whole list)."""
    found, whole = {}, hashlib.sha256()
    with open(path, "rb") as f:
        for line in f:
            whole.update(line)
            name, _, module = line.rstrip(b"\r\n").partition(b"\t")
            name = name.decode("utf-8")
            if name in wanted:
                found[name] = module.decode("utf-8")
    return found, whole.hexdigest()


class Sources:
    """The readable edition's own files, as committed at the pin."""

    def __init__(self, repo):
        self.repo, self.seen = repo, {}
        if self.git("rev-parse", "pinned").decode().strip() != SERNAU:
            raise B.Refused("the sources' ref `pinned` is not %s" % SERNAU)

    def git(self, *args):
        p = subprocess.run(["git", "-c", "safe.directory=" + self.repo.replace("\\", "/"), "-C", self.repo]
                           + list(args), capture_output=True)
        if p.returncode:
            raise B.Refused("git %s failed in the sources" % args[0])
        return p.stdout

    def file(self, module):
        if module not in self.seen:
            self.seen[module] = self.git("show", "pinned:grh/src/%s.lean" % module.replace(".", "/")).decode("utf-8")
        return self.seen[module]


def file_url(module, lean_commit):
    head, path = module.split(".")[0], module.replace(".", "/") + ".lean"
    if head in OWN:
        return SERNAU_WEB + path
    if head == "Mathlib":
        return MATHLIB_WEB + path
    if head in ("Init", "Std", "Lean"):
        return LEAN_WEB % lean_commit + path
    return None


def dot_rows(markdown):
    """{full name: (row number, report lines, text)} from results/heavy-branch-statements.md."""
    out = {}
    for block in re.split(r"^## ", markdown, flags=re.M):
        head = re.match(r"Row (\d+): `([^`]+)`", block)
        said = re.search(r"^\*\*Dot's restatement\*\* \(report lines ([\d-]+)\):\n\n((?:>[^\n]*\n)+)", block, re.M)
        if head and said:
            body = "\n".join(re.sub(r"^> ?", "", x) for x in said.group(2).rstrip("\n").split("\n"))
            out[head.group(2)] = (int(head.group(1)), said.group(1), body)
    return out


def codex_of(verdicts, key, short):
    """Codex's verdict word for a declaration, its sentence of reason, and where that sits in its review."""
    review = verdicts[key]
    word = review["verdicts"].get(short)
    why = review["reasons"].get(short)
    return {"codex": word, "codex_review": key,
            "codex_reason": why["text"] if why else None,
            "codex_url": SHELF_PINNED + REVIEW_FILES[key] + ("#L%d" % why["line"] if why else "") if word else None}


def limit_of(limits, name, link):
    """Codex's BATCH-20 limitation for this declaration's restatement, if it asked for one: its words, where they
    are in its review, and the source lines it names."""
    one = limits["limits"].get(name)
    if one is None:
        return {}
    first, last = one["source_lines"]
    return {"limit": {"text": one["text"], "by": "Codex, in its review of this page (BATCH-20, must item M1)",
                      "review_url": SHELF_PINNED + limits["review"] + "#L%d" % one["review_line"],
                      "source_url": link.split("#")[0] + "#L%d-L%d" % (first, last)}}


def copy_of(cited, label, url):
    """For a label that quotes a file with no fixed version: which copy the words were read from, what the address
    held later, and on which page the words were in each. {} for every other label."""
    base, _, fragment = url.partition("#page=")
    for one in cited["files"]:
        if one["url"] == base:
            return {"copy": {"read": one["read"], "again": one["fetched_again"], "page": int(fragment),
                             "page_again": one["words_now_on_page"][label]}}
    return {}


def check_link(name, source_url, statement, statement_note):
    """(the link that opens a pre-filled issue, whether the statement is in it)."""
    found = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/([0-9a-f]{40})/", source_url or "")
    edition = "lsernau/grh-lean at `%s`, the readable edition" % SERNAU

    def make(shown):
        lines = ["This is a report of a check, not an award of a stone. Please report what you found, including "
                 "uncertainty or disagreement. A copied statement or an AI answer alone is not a check.", "",
                 "**Step (full declaration name):**", "`%s`" % name, "",
                 "**Source repository and commit:**",
                 "%s at `%s`" % found.groups() if found else "no source link for this declaration", "",
                 "**Source lines:**", source_url or "no source link for this declaration", "",
                 "**Proof edition repository and commit (if different):**",
                 "same" if found and found.group(1) == "lsernau/grh-lean" else edition, ""]
        if shown and statement:
            lines += ["**Statement fragment:**", "```lean", statement, "```", "",
                      "This is a source fragment. Earlier variables, assumptions, notation and definitions may be "
                      "needed to read it. They are in the linked source."]
        elif statement:
            lines += ["**Statement fragment:**", "Left out: the statement is too long for this link. It is at the "
                      "source link above. Do not guess it."]
        else:
            lines += ["**Statement fragment:**", statement_note + " Do not guess it."]
        lines += ["", "## Your own reading", "",
                  "**Before writing this report, had you seen any summary, label, verdict or verdict reason for "
                  "this step, here or elsewhere?**", "Yes / No / Unsure. If yes, say what you saw and when.", "",
                  "**What did you check?**",
                  "Statement meaning / One proof step / Whole declaration / Other (describe).", "",
                  "**What does the statement say in your own words?**",
                  "Separate the assumptions from the conclusion. Say which definitions or earlier context you "
                  "needed. Mark any part you could not interpret.", "",
                  "**Does the claimed conclusion follow from the stated assumptions and the proof or preceding "
                  "step you examined?**",
                  "Supported within the scope I checked / I found a gap or mismatch / I could not determine.",
                  "Explain your reasoning. Identify the exact source lines, definitions or proof transition you "
                  "examined. A dependency line in a map alone does not establish this.", "",
                  "**What evidence supports your report?**",
                  "List the files and pinned revisions you opened. If you ran a checker, give its name and version, "
                  "the exact command, exit result and relevant output or a link to it. If you only read the "
                  "source, say so. Do not paste secrets or private paths.", "",
                  "**What did you leave unchecked or remain unsure about?**", "",
                  "**Operating system (if you ran anything):**", "",
                  "**Did AI help? Which tool, and how? What did you check yourself?**", "",
                  "**Credit me as:**", "A name, a handle, or no credit.", ""]
        query = [("template", TEMPLATE), ("title", "Check a step: %s" % public(name).split(".")[-1]),
                 ("body", "\n".join(lines))]
        return SHELF_WEB + "/issues/new?" + urlencode(query, quote_via=quote)

    whole = make(True)
    if len(whole) <= LINK_LIMIT:
        return whole, bool(statement)
    return make(False), False


def build_chain(index_dir, roots_file, sources_dir, modules_file, mathlib_file, export=None, log=None):
    say = log or (lambda _: None)
    roots = read_roots(roots_file)
    top = roots[0]["name"]
    atlas = json.loads(text_of(os.path.join(REPO, INPUTS[0])))
    labels = {d["declaration"]: d for d in json.loads(text_of(os.path.join(REPO, INPUTS[1])))["declarations"]}
    earlier = dot_rows(text_of(os.path.join(REPO, INPUTS[2])).decode("utf-8"))
    verdicts = json.loads(text_of(os.path.join(REPO, INPUTS[3])))
    limits = json.loads(text_of(os.path.join(REPO, INPUTS[4])))
    cited = json.loads(text_of(os.path.join(REPO, CITED)))
    if [r["name"] for r in atlas["rows"]] != [public(r["name"]).split(".")[-1] for r in roots]:
        raise B.Refused("the roots are not the atlas's nodes, in order")

    ix = IR.Index(index_dir)                       # checks every file against the manifest
    say("index verified")
    walk = PF.Paths(ix, top)
    say("walked from %s: %d declarations" % (top, len(walk.depth)))
    found = ix.find_names([r["name"] for r in roots])
    missing = [r["name"] for r in roots if r["name"] not in found]
    if missing:
        raise B.Refused("the index lacks %s" % ", ".join(missing))
    unreached = [r["name"] for r in roots if walk.decl_of.get(found[r["name"]]) not in walk.depth]
    if unreached:
        raise B.Refused("%s does not reach %s" % (top, ", ".join(unreached)))
    source = B.Source(ix)

    # path_find_readable's routes and folding, over path_find's walk (the two walk identically)
    routes = PR.Paths.__new__(PR.Paths)
    routes.__dict__.update(walk.__dict__)
    constants = dict(found)
    routes.constant = constants.__getitem__

    def route_of(name):
        raw = routes.route_ids(name)
        hops = []
        for c in raw:
            if not hops or hops[-1] != source.decl_of[c]:
                hops.append(source.decl_of[c])
        return raw, hops

    # the roots, everything on their routes, and everything on the routes of those
    root_row = {r["name"]: source.decl_of[found[r["name"]]] for r in roots}
    rows, todo, route_rows = set(), sorted(root_row.values()), {}
    while todo:
        d = todo.pop()
        if d in rows:
            continue
        rows.add(d)
        name = source.name(d)
        constants.setdefault(name, ix.decl_consts(d)[0][0])
        route_rows[d] = route_of(name)
        todo += route_rows[d][1]
    rows = sorted(rows)
    say("%d roots, %d declarations in all" % (len(roots), len(rows)))

    node_ids = {d: "d:%d" % d for d in rows}
    eid = lambda u, v: "e:%d:%d" % (u, v)  # noqa: E731
    uses = {d: sorted(v for v in source.graph.uses(d) if v in node_ids) for d in rows}
    receipts = {}

    def keep(receipt):
        receipts[receipt["line"]] = receipt
        return receipt["id"]

    edges = []
    for u in rows:
        for v in uses[u]:
            via, text, e = B.edge(source, u, v)
            edges.append({"id": eid(u, v), "from": node_ids[u], "to": node_ids[v], "kind": "uses", "via": via,
                          "witness": text, "receipts": sorted({keep(source.expr_receipt(e)),
                                                               keep(source.decl_receipt(u))})})
    edge_ids = {x["id"] for x in edges}
    say("%d direct uses among them" % len(edges))

    meta = json.loads(ix.source["meta"])["meta"]
    lean_commit = meta["lean"]["githash"]
    names = {d: source.name(d) for d in rows}
    module, modules_sha = modules_of(modules_file, set(names.values()))
    lacking = sorted(set(names.values()) - set(module))
    if lacking:
        raise B.Refused("the module list lacks %s" % ", ".join(lacking[:5]))
    sources = Sources(sources_dir)
    mathlib_text = text_of(mathlib_file)
    root_of = {root_row[r["name"]]: r for r in roots}
    atlas_of = {r["name"]: atlas["rows"][r["atlas"] - 1] for r in roots}

    nodes = []
    for d in rows:
        name, root = names[d], root_of.get(d)
        home = module[name]
        own = home.split(".")[0] in OWN
        statement = lines = None
        scoped, note, url = False, None, file_url(home, lean_commit)
        if root:
            row = atlas_of[name]["sernau"]
            declared = row["declarations"][0]
            statement, lines = declared["statement"], declared["lines"]
            scoped = bool(declared["scope_lines"])
            data = sources.file(home).encode("utf-8") if own else mathlib_text
            if B.sha(data) != row["sha256"]:
                raise B.Refused("the file holding %s is not the one the atlas sheet read" % name)
            url = row["url"]
        elif own:
            got, _ = AS.declared(sources.file(home), home.replace(".", "/") + ".lean", public(name).split(".")[-1])
            got = [g for g in got if g["printed"] == name]      # a private one prints with its marking
            if len(got) == 1:
                statement, lines, scoped = got[0]["statement"], got[0]["lines"], bool(got[0]["scope_lines"])
            else:
                note = ("No statement was copied: no one declaration of this name was read in its file (Lean may "
                        "have generated it).")
        else:
            note = "No statement was copied: this declaration is from a library, not from the proof's own files."
        link = url if lines is None else "%s#L%d-L%d" % (url, lines[0], lines[1])
        check_url, with_statement = check_link(name, link, statement, note)

        marks = [{"source": x["source"], "label": x["label"], "url": x["url"], "found_at_pin": x["verdict"] == "match",
                  **copy_of(cited, x["label"], x["url"])}
                 for x in labels.get(name, {}).get("labels", [])]
        said = []
        short = public(name).split(".")[-1]
        if root and atlas_of[name]["restatement"]:
            r = atlas_of[name]["restatement"]
            said.append({"heading": DOT_HEADING, "text": r["text"],
                         "from": "Atlas, section %d, row \"%s\"" % (r["section"], r["title"]),
                         "from_url": SHELF_PINNED + "results/atlas-statements.md",
                         **codex_of(verdicts, "C37", short), **limit_of(limits, name, link)})
        if name in earlier:
            number, report_lines, body = earlier[name]
            said.append({"heading": DOT_HEADING, "text": body,
                         "from": "Earlier report, row %d (some symbols arrived damaged)" % number,
                         "from_url": SHELF_PINNED + "results/heavy-branch-statements.md",
                         **codex_of(verdicts, "C30", short)})

        nodes.append({
            "id": node_ids[d], "name": name, "kind": IR.DECL_KINDS[ix.decl(d)[0]],
            "origin": None if own else "library",
            "source_line": lines[0] if lines else None, "statement": statement, "notation": None, "status": None,
            "receipts": [keep(source.decl_receipt(d))], "expression": None,
            "captions": {
                "title": public(name), "role": root["role"] if root else "between",
                "atlas": root["atlas"] if root else None, "region": root["region"] if root else None,
                "module": home, "source_url": link, "lines": lines, "scope_note": scoped,
                "statement_note": note, "labels": marks, "restatements": said,
                "check_url": check_url, "check_has_statement": with_statement,
            },
        })

    out_routes = {}
    for d in rows:
        raw, hops = route_rows[d]
        hop_edges = [eid(hops[k + 1], hops[k]) for k in range(len(hops) - 1)]
        if any(x not in edge_ids for x in hop_edges) or hops[-1] != walk.top:
            raise B.Refused("a route is not made of edges: %s" % names[d])
        folded, _ = routes.fold_route(raw, [None] * (len(raw) - 1))
        out_routes[node_ids[d]] = {"nodes": [node_ids[x] for x in hops], "edges": hop_edges,
                                   "folded": [ix.name_full(c) for c in folded]}

    target = node_ids[walk.top]
    trunk = [node_ids[root_row[r["name"]]] for r in roots if r["role"] == "trunk"]
    sides = {}
    for r in roots:
        if r["role"] == "side":
            sides.setdefault(node_ids[root_row[r["dominator"]]], []).append(node_ids[root_row[r["name"]]])
    tool_lines = ["%s %s" % (name, sha_text(path)) for name, path in
                  [(n, os.path.join(HERE, n)) for n in ("build_data.py", "chain_data.py", "codex_verdicts.py")]
                  + [(n, os.path.join(TOOLS, n)) for n in TOOL_FILES]]
    inputs = {rel: sha_text(os.path.join(REPO, rel)) for rel in INPUTS}
    inputs["samples/proof-microscope/rh-roots.tsv"] = sha_text(roots_file)
    inputs["module list"] = modules_sha
    inputs["Mathlib EnoughInjectives.lean"] = B.sha(mathlib_text)
    reached = len(walk.depth) - 1

    data = {
        "format": "pcs-microscope/0.1",
        "source": {
            "export_fingerprint": ix.source["sha256"], "index_fingerprint": ix.fingerprint,
            "tool_fingerprint": B.sha("\n".join(sorted(tool_lines)).encode()),
            "ladder_sha256": None, "lean_version": meta["lean"]["version"], "theorems": None, "moves": None,
            "exporter": "%s %s, export format %s" % (meta["exporter"]["name"], meta["exporter"]["version"],
                                                     meta["format"]["version"]),
        },
        "target": target,
        "nodes": nodes, "edges": edges, "groups": [],
        "receipts": [receipts[k] for k in sorted(receipts)],
        "views": [{"id": target, "hops": {node_ids[d]: walk.depth[d] for d in rows},
                   "reached_excluding_target": reached, "required_ladder_theorems": None,
                   "unreached_ladder_theorems": None, "groups": [], "reading": {}, "routes": out_routes}],
        "translations": [],
        "page": {
            "walk": trunk, "sides": sides, "pin": SERNAU, "inputs": inputs,
            "links": [{"text": "The Lean source, at the pinned commit",
                       "url": "https://github.com/lsernau/grh-lean/tree/%s/grh" % SERNAU},
                      {"text": "The machine check of this edition (1 and 2 December 2026)",
                       "url": SHELF_PINNED + "results/sernau-check.md"},
                      {"text": "The spine: how the trunk was found", "url": SHELF_PINNED + "results/sernau-spine.md"},
                      {"text": "How a stone is laid and counted", "url": SHELF_FILE + "STONES.md"}],
            "record": [{"text": text, "url": (SHELF_WEB + "/blob/%s/results/%s" % (pin, name)) if pin else
                        SHELF_FILE + "results/" + name} for text, name, pin in RECORD],
        },
    }
    B.validate(data, ix)
    say("validated")
    if export:
        B.check_receipts(data, export)
        say("every receipt matches the export")
    ix.close()
    return data
