#!/usr/bin/env python3
"""Tests of the Microscope's chain data (data/rh-main-chain.*) and rh.html.

    python -I samples/proof-microscope/tests/test_chain.py

P1 to P5 are the expectations of results/microscope-rh-prereg.md. Needs the readable edition's index and export,
its sources, the module list and one Mathlib file (none in the repository). Set PCS_SERNAU_INDEX,
PCS_SERNAU_EXPORT, PCS_SERNAU_SOURCES, PCS_SERNAU_MODULES and PCS_SERNAU_MATHLIB if they are not on D:. It
builds the data twice, so it takes a while. The page is driven in a headless browser when Node and Chrome are
installed; without them those checks are skipped.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(APP))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, APP)
sys.path.insert(0, HERE)
import build_data as B            # noqa: E402
import chain_data as C            # noqa: E402
import recorded                     # noqa: E402
import index_read as IR           # noqa: E402
from test_microscope import Walker, row, read   # noqa: E402

# what every check link's body must hold, and the template too; none of it may be cut to fit a length limit
QUESTIONS = (
    "This is a report of a check, not an award of a stone.", "**Source repository and commit:**",
    "**Source lines:**", "**Proof edition repository and commit (if different):**", "**Statement fragment:**",
    "**Before writing this report, had you seen any summary, label, verdict or verdict reason for this step, "
    "here or elsewhere?**", "**What did you check?**", "**What does the statement say in your own words?**",
    "**Does the claimed conclusion follow from the stated assumptions and the proof or preceding step you "
    "examined?**", "**What evidence supports your report?**",
    "**What did you leave unchecked or remain unsure about?**", "**Operating system (if you ran anything):**",
    "**Did AI help? Which tool, and how? What did you check yourself?**", "**Credit me as:**")

INDEX = os.environ.get("PCS_SERNAU_INDEX", r"D:\sernau-export\index")
EXPORT = os.environ.get("PCS_SERNAU_EXPORT", r"D:\sernau-export\grh.ndjson")
SOURCES = os.environ.get("PCS_SERNAU_SOURCES", r"D:\grh-lean-check")
MODULES = os.environ.get("PCS_SERNAU_MODULES", r"D:\sernau-spine\sernau-modules.tsv")
MATHLIB = os.environ.get("PCS_SERNAU_MATHLIB", r"D:\atlas-pins\EnoughInjectives.lean")
CHROME = os.environ.get("PCS_CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
ROOTS = os.path.join(APP, "rh-roots.tsv")
DATA = os.path.join(APP, "data", "rh-main-chain.json")
HERE_ALL = all(os.path.exists(p) for p in (INDEX, EXPORT, SOURCES, MODULES, MATHLIB))


def committed():
    return json.loads(read(DATA).decode("utf-8"))


class Page(unittest.TestCase):
    """Needs only the repository."""

    @classmethod
    def setUpClass(cls):
        cls.data = committed()
        cls.nodes = {n["id"]: n for n in cls.data["nodes"]}
        cls.by_name = {n["name"]: n for n in cls.data["nodes"]}
        cls.roots = C.read_roots(ROOTS)
        cls.verdicts = json.loads(read(os.path.join(APP, "codex-verdicts.json")))

    def test_roots_are_in_the_data_with_their_roles(self):
        for r in self.roots:
            c = self.by_name[r["name"]]["captions"]
            self.assertEqual((c["role"], c["atlas"], c["region"]), (r["role"], r["atlas"], r["region"]), r["name"])
        self.assertEqual(sum(n["captions"]["role"] != "between" for n in self.nodes.values()), len(self.roots))
        self.assertEqual([self.nodes[i]["name"] for i in self.data["page"]["walk"]],
                         [r["name"] for r in self.roots if r["role"] == "trunk"])

    def test_P2_each_route_passes_through_the_listed_dominator(self):
        view = self.data["views"][0]
        misses = []
        for r in self.roots:
            if r["dominator"]:
                path = view["routes"][self.by_name[r["name"]]["id"]]["nodes"]
                if self.by_name[r["dominator"]]["id"] not in path:
                    misses.append((r["name"], r["dominator"]))
        self.assertEqual(misses, [])

    def test_every_node_is_there_for_a_reason(self):
        view = self.data["views"][0]
        on_routes = {i for r in view["routes"].values() for i in r["nodes"]}
        wanted = {i for r in self.roots for i in view["routes"][self.by_name[r["name"]]["id"]]["nodes"]}
        self.assertEqual(wanted, set(self.nodes))
        self.assertEqual(on_routes, set(self.nodes))
        for i, r in view["routes"].items():
            self.assertEqual(view["hops"][i], len(r["nodes"]) - 1)

    def test_captions_are_quotations_with_their_standing(self):
        atlas = json.loads(read(os.path.join(REPO, "results", "atlas-statements.json")))["rows"]
        sheet = read(os.path.join(REPO, "results", "heavy-branch-statements.md")).decode("utf-8")
        # take off the quotation marks: `> ` before text, a bare `>` on a blank line
        flat = "\n".join(x[2:] if x.startswith("> ") else "" if x == ">" else x
                         for x in sheet.replace("\r\n", "\n").split("\n"))
        labels = {d["declaration"]: d["labels"] for d in json.loads(
            read(os.path.join(REPO, "results", "heavy-branch-labels.json")))["declarations"]}
        count = {"C30": 0, "C37": 0}
        for n in self.nodes.values():
            c = n["captions"]
            self.assertIsNone(n["status"], n["name"])
            self.assertEqual([(x["source"], x["label"], x["url"]) for x in c["labels"]],
                             [(x["source"], x["label"], x["url"]) for x in labels.get(n["name"], [])])
            short = c["title"].split(".")[-1]
            for r in c["restatements"]:
                self.assertEqual(r["heading"], "Dot's restatement, reported by Dot, not yet rerun")
                self.assertEqual(r["codex"], self.verdicts[r["codex_review"]]["verdicts"][short])
                if r["codex_review"] == "C37":
                    self.assertEqual(r["text"], atlas[c["atlas"] - 1]["restatement"]["text"])
                else:
                    self.assertIn(r["text"], flat)
                count[r["codex_review"]] += 1
        self.assertEqual(count, {"C30": 11, "C37": 18})

    def test_check_links(self):
        said = [r["text"] for n in self.nodes.values() for r in n["captions"]["restatements"]]
        for n in self.nodes.values():
            c = n["captions"]
            url = urlsplit(c["check_url"])
            self.assertEqual((url.scheme, url.netloc, url.path),
                             ("https", "github.com", "/Wesleystone88/Proof-Cairn-Shelf/issues/new"))
            q = parse_qs(url.query)
            self.assertEqual(q["template"], ["step-check.md"])
            body = q["body"][0]
            self.assertIn("**Step (full declaration name):**\n`%s`\n" % n["name"], body)
            self.assertIn(C.SERNAU, body)
            for heading in QUESTIONS:                            # the questions and the pin are never cut
                self.assertIn(heading, body, n["name"])
            if c["source_url"]:
                self.assertIn(c["source_url"], body)
                repo, commit = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/([0-9a-f]{40})/",
                                        c["source_url"]).groups()
                self.assertIn("**Source repository and commit:**\n%s at `%s`\n" % (repo, commit), body)
                edition = body.split("**Proof edition repository and commit (if different):**\n")[1].split("\n")[0]
                if repo == "lsernau/grh-lean":
                    self.assertEqual(edition, "same")
                else:                                            # a library statement: the edition is its own line
                    self.assertIn("lsernau/grh-lean at `%s`" % C.SERNAU, edition)
                    self.assertNotEqual(commit, C.SERNAU)
            self.assertLessEqual(len(c["check_url"]), 7500)
            self.assertLess(len(c["check_url"]), 8000)
            self.assertEqual(q["title"], ["Check a step: %s" % c["title"].split(".")[-1]])
            self.assertEqual(set(q), {"template", "title", "body"})
            ours = body.replace(n["statement"] or "", "").replace(c["source_url"] or "", "").replace(n["name"], "")
            for m in c["labels"]:
                self.assertNotIn(m["label"], ours)             # answer-blind: no label of ours or anyone's
            for r in c["restatements"]:
                self.assertNotIn(r["codex_reason"] or "no reason", body)
            self.assertEqual(c["check_has_statement"], bool(n["statement"]) and n["statement"] in body)
            for text in said:
                self.assertNotIn(text, body)
            self.assertNotIn("matches", body)
        template = read(os.path.join(REPO, ".github", "ISSUE_TEMPLATE", "step-check.md")).decode("utf-8")
        self.assertTrue(os.path.isfile(os.path.join(REPO, ".github", "ISSUE_TEMPLATE", "stone-1.md")))
        for heading in QUESTIONS:
            self.assertIn(heading, template)
        self.assertTrue(template.startswith("---\nname:"))
        self.assertIn('labels: ""', template)                    # opening a report awards no label
        for banned in ("Codex", "matches", "first stone", "stone-1"):
            self.assertNotIn(banned, template)

    def test_the_one_limitation_codex_asked_for(self):
        limits = json.loads(read(os.path.join(APP, "codex-limits.json")))
        raw = read(os.path.join(REPO, limits["review"]))
        self.assertEqual(B.sha(raw), limits["sha256"])
        review = raw.decode("utf-8-sig")
        self.assertEqual(list(limits["limits"]), ["New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding"])
        shown = 0
        for n in self.nodes.values():
            for r in n["captions"]["restatements"]:
                one = limits["limits"].get(n["name"])
                if one is None:
                    self.assertNotIn("limit", r)
                    continue
                shown += 1
                self.assertIn("Proposed visible limitation: “" + one["text"] + "”", review)
                self.assertEqual(r["limit"]["text"], one["text"])
                self.assertEqual(r["limit"]["review_url"], C.SHELF_PINNED + limits["review"] + "#L%d" % one["review_line"])
                self.assertTrue(review.split("\n")[one["review_line"] - 1].startswith("1. **exists_galRep"))
                self.assertTrue(r["limit"]["source_url"].endswith("/SeedRepresentation.lean#L324-L328"))
                self.assertIn("hF", r["limit"]["text"])
        self.assertEqual(shown, 1)

    def test_codex_reasons_are_sentences_of_the_reviews(self):
        for key, rel in C.REVIEW_FILES.items():
            raw = read(os.path.join(REPO, rel))                  # the copy kept in this repository
            self.assertEqual(B.sha(raw), self.verdicts[key]["sha256"], key)
            lines = raw.decode("utf-8").split("\n")
            plain = raw.decode("utf-8").replace("**", "")
            for short, why in self.verdicts[key]["reasons"].items():
                self.assertIn(why["text"], plain, (key, short))
                self.assertRegex(lines[why["line"] - 1], r"`([\w.]+\.)?%s`" % short, (key, short))   # the row it was read from
        seen = 0
        for n in self.nodes.values():
            short = n["captions"]["title"].split(".")[-1]
            for r in n["captions"]["restatements"]:
                why = self.verdicts[r["codex_review"]]["reasons"][short]
                self.assertEqual(r["codex_reason"], why["text"])
                self.assertEqual(r["codex_url"], C.SHELF_PINNED + C.REVIEW_FILES[r["codex_review"]] + "#L%d" % why["line"])
                seen += 1
        self.assertEqual(seen, 29)
        one = [r for n in self.nodes.values() for r in n["captions"]["restatements"]
               if n["name"].endswith("exists_galRep_charpoly_eq_of_forall_embedding")]
        self.assertEqual([r["codex"] for r in one], ["matches with a difference"])
        self.assertIn("Missing from the input are", one[0]["codex_reason"])

    def test_shelf_links_are_at_a_commit_that_holds_the_file(self):
        def git(*args):
            return subprocess.run(["git", "-c", "safe.directory=" + REPO.replace("\\", "/"), "-C", REPO]
                                  + list(args), capture_output=True)

        found = set(re.findall(re.escape(C.SHELF_WEB) + r"/blob/([^/\s\"]+)/([^\s\"#]+)", read(DATA).decode("utf-8")))
        self.assertEqual({path for commit, path in found if commit == "main"},
                         {"STONES.md", "results/microscope-rh-plain.md"})
        self.assertTrue(os.path.isfile(os.path.join(REPO, "results", "microscope-rh-plain.md")))
        pinned = sorted((commit, path) for commit, path in found if commit != "main")
        self.assertGreaterEqual(len(pinned), 14)
        if git("rev-parse", "--git-dir").returncode:
            self.skipTest("not a git checkout")
        for commit, path in pinned:
            self.assertRegex(commit, r"^[0-9a-f]{40}$")
            self.assertEqual(git("cat-file", "-e", "%s:%s" % (commit, path)).returncode, 0, (commit, path))
        sheets = {r["from_url"] for n in self.nodes.values() for r in n["captions"]["restatements"]}
        self.assertEqual(len(sheets), 2)
        for url in sheets:
            path = url.split("/blob/%s/" % C.SHELF_PIN)[1]
            then = git("show", "%s:%s" % (C.SHELF_PIN, path)).stdout.replace(b"\r\n", b"\n")
            self.assertEqual(then, C.text_of(os.path.join(REPO, path)), path)

    def test_a_file_with_no_fixed_version_is_named_by_its_digest(self):
        cited = json.loads(read(os.path.join(REPO, C.CITED)))
        self.assertEqual(len(cited["files"]), 1)
        one = cited["files"][0]
        marked = []
        for n in self.nodes.values():
            for m in n["captions"]["labels"]:
                base, _, page = m["url"].partition("#page=")
                if base != one["url"]:
                    self.assertNotIn("copy", m)
                    continue
                copy = m["copy"]
                self.assertEqual((copy["read"], copy["again"]), (one["read"], one["fetched_again"]))
                self.assertEqual((copy["page"], copy["page_again"]),
                                 (int(page), one["words_now_on_page"][m["label"]]))
                for when in ("read", "again"):
                    self.assertRegex(copy[when]["sha256"], r"^[0-9a-f]{64}$")
                    self.assertRegex(copy[when]["date"], r"^\d{4}-\d\d-\d\d$")
                marked.append(m["label"])
        self.assertEqual(sorted(marked), sorted(one["words_now_on_page"]))

    def test_the_page_says_what_it_shows(self):
        page = read(os.path.join(APP, "rh.html")).decode("utf-8")
        walk, sides = self.data["page"]["walk"], self.data["page"]["sides"]
        self.assertIn("The trunk has %d steps" % len(walk), page)
        self.assertEqual((len(walk), sum(map(len, sides.values()))), (16, 12))
        for words in ("Twelve more declarations head side branches", "only this head is shown",
                      "checked and agrees with", "This page needs JavaScript"):
            self.assertIn(words, page)
        self.assertNotIn("In plain words", page)
        self.assertEqual(len(self.data["page"]["record"]), len(C.RECORD))

    def test_the_page_itself_asks_for_nothing_outside(self):
        for name in ("rh.html", "microscope.js", "microscope.css"):
            code = read(os.path.join(APP, name)).decode("utf-8").replace("http://www.w3.org/2000/svg", "")
            for banned in ("fetch(", "XMLHttpRequest", "http://", "https://", "import("):
                self.assertNotIn(banned, code, "%s contains %s" % (name, banned))
        js = read(os.path.join(APP, "data", "rh-main-chain.js")).decode("utf-8")
        self.assertTrue(js.startswith("window.MICROSCOPE_DATA = ") and js.endswith(";\n"))
        self.assertEqual(js[len("window.MICROSCOPE_DATA = "):-2] + "\n", read(DATA).decode("utf-8"))
        self.assertNotIn(b"Users", read(DATA))

    def test_page_in_a_browser(self):
        if not (shutil.which("node") and os.path.isfile(CHROME)):
            self.skipTest("no Node or no Chrome")
        out = os.environ.get("PCS_SHOTS") or tempfile.mkdtemp(prefix="pcs-shots-")
        r = subprocess.run(["node", os.path.join(HERE, "chain_browser_check.js"), APP, out, CHROME],
                           capture_output=True, timeout=600)
        self.assertTrue(r.stdout.strip(), r.stderr.decode("utf-8", "replace")[-800:])
        got = json.loads(r.stdout.decode("utf-8"))
        self.assertEqual([k for k, ok in got["checks"].items() if not ok], [], got["notes"])


@unittest.skipUnless(HERE_ALL, "the readable edition's index, export, sources or module list are not here")
class Source(unittest.TestCase):
    """Against the index, the export and the sources."""

    @classmethod
    def setUpClass(cls):
        cls.data = committed()
        cls.nodes = {n["id"]: n for n in cls.data["nodes"]}
        cls.ix = IR.Index(INDEX, check=False)
        cls.walk = Walker(cls.ix)

    @classmethod
    def tearDownClass(cls):
        cls.ix.close()

    def test_P1_roots_resolve(self):
        roots = C.read_roots(ROOTS)
        by_name = {n["name"]: n["id"] for n in self.nodes.values()}
        for r in roots:
            self.assertEqual(self.ix.name_full(self.ix.decl(row(by_name[r["name"]]))[1]), r["name"])

    def test_the_lines_are_exactly_the_uses_among_the_nodes(self):
        inside = {row(i) for i in self.nodes}
        want = {(d, v) for d in inside for v in self.walk.uses(d)[1] if v in inside}
        got = {(row(e["from"]), row(e["to"])) for e in self.data["edges"]}
        self.assertEqual(got, want)
        for e in self.data["edges"]:
            in_statement = row(e["to"]) in self.walk.uses(row(e["from"]))[0]
            self.assertEqual(e["via"], "via statement" if in_statement else "via proof", e["id"])
        B.validate(self.data, self.ix)

    def test_P4_statements_are_the_text_at_the_linked_lines(self):
        files = {}

        def lines_of(node):
            url = node["captions"]["source_url"].split("#")[0]
            if url not in files:
                if url.startswith(C.SERNAU_WEB):
                    files[url] = subprocess.run(
                        ["git", "-c", "safe.directory=" + SOURCES.replace("\\", "/"), "-C", SOURCES, "show",
                         "%s:grh/src/%s" % (C.SERNAU, url[len(C.SERNAU_WEB):])],
                        capture_output=True, check=True).stdout.decode("utf-8").split("\n")
                else:
                    self.assertTrue(url.startswith(C.MATHLIB_WEB), url)
                    files[url] = read(MATHLIB).decode("utf-8").replace("\r\n", "\n").split("\n")
            return files[url]

        shown = roots = 0
        for n in self.nodes.values():
            c = n["captions"]
            if n["statement"] is None:
                self.assertTrue(c["statement_note"], n["name"])
                self.assertEqual(c["role"], "between", n["name"])
                continue
            a, b = c["lines"]
            self.assertTrue(c["source_url"].endswith("#L%d-L%d" % (a, b)))
            self.assertTrue("\n".join(lines_of(n)[a - 1:b]).startswith(n["statement"]), n["name"])
            self.assertEqual(n["statement"].count("\n"), b - a, n["name"])
            self.assertIn(c["title"].split(".")[-1], n["statement"])
            shown += 1
            roots += c["role"] != "between"
        self.assertEqual(roots, len(C.read_roots(ROOTS)))

    def test_P5_receipts_are_lines_of_the_export(self):
        B.check_receipts(self.data, EXPORT)

    def test_P3_same_bytes_every_time(self):
        outs = []
        for _ in range(2):
            out = tempfile.mkdtemp(prefix="pcs-data-")
            recorded.build("rh-chain-test", ["--index", INDEX, "--roots", ROOTS, "--sources", SOURCES,
                                             "--modules", MODULES, "--mathlib", MATHLIB, "--out", out], 3600)
            outs.append(tuple(hashlib.sha256(read(os.path.join(out, "rh-main-chain." + x))).hexdigest()
                              for x in ("json", "js")))
            shutil.rmtree(out)
        self.assertEqual(outs[0], outs[1])
        kept = tuple(hashlib.sha256(read(os.path.join(APP, "data", "rh-main-chain." + x))).hexdigest()
                     for x in ("json", "js"))
        self.assertEqual(outs[0], kept, "data/ is out of date")


if __name__ == "__main__":
    unittest.main(verbosity=2)
