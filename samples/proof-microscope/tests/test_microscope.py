#!/usr/bin/env python3
"""Acceptance tests for Proof Microscope v0.1 (SPEC.md section 14 and Addendum 1).

    python -I samples/proof-microscope/tests/test_microscope.py

Needs the ladder index and export (not in the repository; 348 MB). Set
PCS_LADDER_INDEX and PCS_LADDER_EXPORT if they are not in D:\\ladder-export.
Test numbers are the spec's. 5 and 13 are checked too, in a headless browser,
when Node and Chrome are installed; without them those checks are skipped.

Where a test says "independently", it walks the index's expression rows with its
own code here, not with spine.py or the builder. It reads the same index.
"""
import copy
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(APP))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, APP)
import build_data as B            # noqa: E402
import index_read as IR           # noqa: E402
import path_find as PF            # noqa: E402
import path_find_readable as PR   # noqa: E402

INDEX = os.environ.get("PCS_LADDER_INDEX", r"D:\ladder-export\ladder-index")
EXPORT = os.environ.get("PCS_LADDER_EXPORT", r"D:\ladder-export\ladder.ndjson")
CHROME = os.environ.get("PCS_CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
TOP = "Ladder.odd_meets_gauss"
LABEL = "structural: dominator region (not a mathematical argument)"
ROUTES = [["Ladder.add_right_comm", "Ladder.succ_mul", "Ladder.gauss", TOP],
          ["Ladder.add_zero", "Ladder.add_comm", "Ladder.add_left_comm", "Ladder.gauss", TOP]]


def read(p):
    with open(p, "rb") as f:
        return f.read()


class Walker:
    """An independent reading of which constants a declaration's expressions name."""

    def __init__(self, ix):
        self.ix = ix
        self.owner = {}
        for d in range(ix.counts["decl"]):
            for row in ix.decl_consts(d):
                self.owner[row[0]] = d
        self.memo = {}

    def named(self, roots):
        rows, lets = self.ix.f["expr.rows"], self.ix.f["let.rows"]
        seen, found, stack = set(), set(), list(roots)
        while stack:
            e = stack.pop()
            if e in seen:
                continue
            seen.add(e)
            code, a, b, c = struct.unpack_from("<BIII", rows, 13 * e)
            kind = code & 15
            if kind == 2:
                found.add(a)
            elif kind in (3, 4, 5):
                stack += (a, b)
            elif kind == 6:
                stack += (a, b, struct.unpack_from("<II", lets, 8 * c)[0])
            elif kind == 7:
                found.add(a)
                stack.append(c)
            elif kind == 8:
                stack.append(a)
        return found

    def uses(self, d):
        """({row used in the statement}, {row used anywhere})."""
        if d not in self.memo:
            kind, _, ty, value = self.ix.decl(d)[:4]
            if kind == 5:
                types = [c[3] for c in self.ix.decl_consts(d)]
                body = [r[3] for r in self.ix.decl_rules(d)]
            else:
                types, body = [ty], [] if value == IR.NONE else [value]
            t = {self.owner[n] for n in self.named(types)} - {d}
            self.memo[d] = (t, t | ({self.owner[n] for n in self.named(body)} - {d}))
        return self.memo[d]

    def reach(self, top, without=None):
        if top == without:
            return set()
        seen, stack = {top}, [top]
        while stack:
            for v in self.uses(stack.pop())[1]:
                if v != without and v not in seen:
                    seen.add(v)
                    stack.append(v)
        return seen


def row(node_id):
    return int(node_id.split(":")[1])


@unittest.skipUnless(os.path.isdir(INDEX) and os.path.isfile(EXPORT), "the ladder index and export are not here")
class Microscope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest_before = read(os.path.join(INDEX, "MANIFEST.json"))
        cls.data = B.build(INDEX)
        cls.ix = IR.Index(INDEX, check=False)
        cls.walk = Walker(cls.ix)
        cls.nodes = {n["id"]: n for n in cls.data["nodes"]}
        cls.by_name = {n["name"]: n["id"] for n in cls.data["nodes"]}
        cls.edges = {e["id"]: e for e in cls.data["edges"]}
        cls.views = {v["id"]: v for v in cls.data["views"]}
        cls.view = cls.views[cls.data["target"]]
        cls.ladder = json.loads(read(os.path.join(REPO, "samples", "ladder", "ladder-data.json")))
        cls.browser = None
        if shutil.which("node") and os.path.isfile(CHROME):
            out = tempfile.mkdtemp(prefix="pcs-shots-")
            r = subprocess.run(["node", os.path.join(HERE, "browser_check.js"), APP, out, CHROME],
                               capture_output=True, timeout=300)
            if r.stdout.strip():
                cls.browser = json.loads(r.stdout.decode("utf-8"))["checks"]

    @classmethod
    def tearDownClass(cls):
        cls.ix.close()

    def seen_in_browser(self, *names):
        if self.browser is None:
            self.skipTest("no Node or no Chrome")
        for n in names:
            self.assertTrue(self.browser[n], n)

    def test_01_target(self):
        node = self.nodes[self.data["target"]]
        self.assertEqual(node["name"], TOP)
        self.assertEqual(self.ix.name_full(self.ix.decl(row(node["id"]))[1]), TOP)
        item = next(i for i in self.ladder["items"] if i["full_name"] == TOP)
        self.assertEqual(node["statement"], item["statement_src"])
        self.assertEqual(self.view["id"], node["id"])
        theorems = [i for i in self.ladder["items"] if i["kind"] == "theorem"]
        self.assertEqual(self.data["source"]["theorems"], len(theorems))
        self.assertEqual(self.data["source"]["moves"], sum(len(t["moves"]) for t in theorems))
        self.assertEqual(len(self.views), len(theorems))

    def test_02_known_routes(self):
        for want in ROUTES:
            r = self.view["routes"][self.by_name[want[0]]]
            self.assertEqual([self.nodes[i]["name"] for i in r["nodes"]], want)
            for k, e in enumerate(r["edges"]):
                self.assertEqual((self.edges[e]["from"], self.edges[e]["to"]), (r["nodes"][k + 1], r["nodes"][k]))
        key = json.loads(read(os.path.join(REPO, "questions", "pathfinder-ladder.json")))
        for name, hops in key["needed"].items():
            self.assertEqual(len(self.view["routes"][self.by_name[name]]["edges"]), hops, name)
        for name in key["not_needed"]:
            self.assertIsNone(self.view["routes"][self.by_name[name]], name)

    def test_03_every_edge_is_in_the_export(self):
        inside = {row(i) for i in self.nodes}
        want = set()
        for d in inside:
            self.assertLessEqual(self.walk.uses(d)[1], inside, "the data is not closed under use")
            want |= {(d, v) for v in self.walk.uses(d)[1]}
        got = {(row(e["from"]), row(e["to"])) for e in self.edges.values()}
        self.assertEqual(got, want)
        # each witness: the receipt's export line is that expression, naming that dependency
        wanted_lines = {}
        receipts = {r["id"]: r for r in self.data["receipts"]}
        for e in self.edges.values():
            if e["receipts"] is None:
                continue
            expr = int(re.match(r"expression (\d+) ", e["witness"]).group(1))
            decl_line = self.ix.decl(row(e["from"]))[4]
            others = [receipts[r]["line"] for r in e["receipts"] if receipts[r]["line"] != decl_line]
            self.assertEqual(len(others), 1)
            wanted_lines.setdefault(others[0], []).append((expr, row(e["to"])))
        self.assertTrue(wanted_lines)
        with open(EXPORT, "rb") as f:
            for number, line in enumerate(f):
                for expr, dep in wanted_lines.pop(number, []):
                    o = json.loads(line)
                    self.assertEqual(o["ie"], expr)
                    named = o["const"]["name"] if "const" in o else o["proj"]["typeName"]
                    self.assertEqual(self.walk.owner[named], dep)
        self.assertEqual(wanted_lines, {})

    def test_04_reach_agrees_with_the_path_finder(self):
        theorem_rows = {row(self.by_name[i["full_name"]]) for i in self.ladder["items"] if i["kind"] == "theorem"}
        for vid, v in self.views.items():
            depth = PF.Paths(self.ix, self.nodes[vid]["name"]).depth
            self.assertEqual(set(v["hops"]), set(self.nodes))
            self.assertEqual({row(i): h for i, h in v["hops"].items() if h is not None}, depth)
            self.assertEqual(v["reached_excluding_target"], len(depth) - 1)
            self.assertEqual(v["required_ladder_theorems"], len(set(depth) & theorem_rows) - 1)
            self.assertEqual(v["unreached_ladder_theorems"], len(theorem_rows - set(depth)))
        self.assertEqual((self.view["reached_excluding_target"], self.view["required_ladder_theorems"],
                          self.view["unreached_ladder_theorems"]), (39, 15, 11))

    def test_05_collapse_keeps_the_graph(self):
        self.seen_in_browser("collapse: one stone, members hidden, every incident use still listed",
                             "expand restores the same view, data untouched")

    def test_06_shared_declarations_keep_one_identity(self):
        self.assertEqual(len(self.nodes), len(self.data["nodes"]))
        self.assertEqual(len(self.by_name), len(self.nodes))
        reached = {i for i, h in self.view["hops"].items() if h is not None}
        users = {}
        for e in self.edges.values():
            if e["from"] in reached:
                users.setdefault(e["to"], set()).add(e["from"])
        shared = [i for i, u in users.items() if len(u) > 1]
        self.assertTrue(shared)
        self.assertLessEqual(set(users), set(self.nodes))
        if self.browser is not None:
            self.assertTrue(self.browser["each declaration appears once"])

    def test_07_statement_and_proof_stay_distinct(self):
        kinds = set()
        for e in self.edges.values():
            in_statement = row(e["to"]) in self.walk.uses(row(e["from"]))[0]
            self.assertEqual(e["via"], PR.STATEMENT if in_statement else PR.PROOF, e["id"])
            kinds.add(e["via"])
        self.assertEqual(kinds, {PR.STATEMENT, PR.PROOF})
        paths = PR.Paths(self.ix, TOP)
        for nid, r in self.view["routes"].items():
            if r is not None:
                self.assertEqual(r["folded"], paths.route(self.nodes[nid]["name"], fold=True))

    def test_08_missing_evidence_stays_missing(self):
        library = [n for n in self.nodes.values() if n["origin"] == "library"]
        self.assertTrue(library)
        for n in library:
            self.assertEqual((n["status"], n["expression"], n["statement"], n["notation"]),
                             (None, None, None, None))
        reached_any = set()
        for v in self.views.values():
            reached_any |= {i for i, h in v["hops"].items() if h is not None}
        for n in self.nodes.values():
            self.assertEqual(n["receipts"] is None, n["id"] not in reached_any, n["name"])
        self.assertEqual(self.data["translations"], [])
        self.assertIn(b"no checked translation yet", read(os.path.join(APP, "index.html")))
        if self.browser is not None:
            self.seen_in_browser("a library declaration shows what is unavailable",
                                 "without data: says unavailable and disables controls")

    def test_09_source_fingerprints(self):
        s = self.data["source"]
        self.assertEqual(s["index_fingerprint"], hashlib.sha256(self.manifest_before).hexdigest())
        self.assertEqual(s["ladder_sha256"], hashlib.sha256(
            read(os.path.join(REPO, "samples", "ladder", "Ladder.lean"))).hexdigest())
        B.check_receipts(self.data, EXPORT)        # every receipt line, and the whole export
        self.assertEqual(read(os.path.join(INDEX, "MANIFEST.json")), self.manifest_before)

    def test_10_nothing_else_changes_and_the_old_tests_pass(self):
        for name in ("index.html", "microscope.js", "microscope.css"):
            text = read(os.path.join(APP, name)).decode("utf-8")
            code = text.replace("http://www.w3.org/2000/svg", "")     # the SVG namespace, not a request
            for banned in ("fetch(", "XMLHttpRequest", "http://", "https://", "sample-data", "import("):
                self.assertNotIn(banned, code, "%s contains %s" % (name, banned))
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py"],
                           cwd=REPO, capture_output=True, timeout=900)
        tail = r.stderr.decode("utf-8", "replace")[-800:]
        self.assertEqual(r.returncode, 0, tail)
        self.assertRegex(tail, r"Ran \d+ tests")

    def test_11_same_bytes_every_time(self):
        outs = []
        for _ in range(2):
            out = tempfile.mkdtemp(prefix="pcs-data-")
            subprocess.run([sys.executable, "-I", os.path.join(APP, "build_data.py"), "--index", INDEX,
                            "--out", out], check=True, capture_output=True, timeout=600)
            outs.append((read(os.path.join(out, "ladder.json")), read(os.path.join(out, "ladder.js"))))
            shutil.rmtree(out)
        self.assertEqual(outs[0], outs[1])
        committed = (read(os.path.join(APP, "data", "ladder.json")), read(os.path.join(APP, "data", "ladder.js")))
        self.assertEqual(outs[0], committed, "data/ is out of date")
        js = outs[0][1].decode("utf-8")
        self.assertTrue(js.startswith("window.MICROSCOPE_DATA = ") and js.endswith(";\n"))
        self.assertEqual(js[len("window.MICROSCOPE_DATA = "):-2] + "\n", outs[0][0].decode("utf-8"))
        self.assertNotIn(b"Users", outs[0][0])

    def refused(self, change):
        bad = copy.deepcopy(self.data)
        change(bad)
        with self.assertRaises(B.Refused):
            B.validate(bad, self.ix)

    def test_12_invalid_references_are_refused(self):
        B.validate(self.data, self.ix)
        self.refused(lambda d: d["edges"][0].update(to="d:999999"))
        self.refused(lambda d: d["edges"][0].update(receipts=["r:1"]))
        self.refused(lambda d: d["nodes"][0].update(name="Not.This"))
        self.refused(lambda d: d["groups"][0]["members"].append("d:999999"))

        def reverse(d):
            r = next(r for v in d["views"] for r in v["routes"].values() if r and r["edges"])
            e = next(e for e in d["edges"] if e["id"] == r["edges"][0])
            e["from"], e["to"] = e["to"], e["from"]
        self.refused(reverse)

        def unsupported(d):                       # both ends exist, the use does not
            pairs = {(e["from"], e["to"]) for e in d["edges"]}
            a, b = next((a, b) for a in sorted(self.nodes) for b in sorted(self.nodes)
                        if a != b and (a, b) not in pairs)
            d["edges"].append({"id": "e:%d:%d" % (row(a), row(b)), "from": a, "to": b, "kind": "uses",
                               "via": PR.PROOF, "witness": None, "receipts": None})
        self.refused(unsupported)

    def test_region_boundary(self):
        """Addendum 1: O(B) = {d}; and each region is what deleting d would lose."""
        groups = {g["id"]: g for g in self.data["groups"]}
        checked = roots = inner = 0
        for vid, v in self.views.items():
            top = row(vid)
            reached = self.walk.reach(top)
            pairs = {(u, w) for u in reached for w in self.walk.uses(u)[1]}
            for gid in v["groups"]:
                g = groups[gid]
                head, members = row(g["head"]), {row(i) for i in g["members"]}
                self.assertEqual(members, reached - self.walk.reach(top, without=head), gid)
                exits = {w for u, w in pairs if u not in members and w in members} | ({top} & members)
                self.assertEqual(exits, {head}, gid)
                self.assertEqual({row(i) for i in g["outputs"]}, {head})
                self.assertEqual({row(i) for i in g["inputs"]},
                                 {w for u, w in pairs if u in members and w not in members})
                self.assertEqual(set(g["incident_edges"]),
                                 {"e:%d:%d" % (u, w) for u, w in pairs if u in members or w in members})
                checked += 1
                roots += head == top
                inner += head != top
        self.assertEqual(checked, len(groups))
        self.assertTrue(roots and inner)

        def leak(d):                              # a member someone outside uses: a second exit
            by_id = {g["id"]: g for g in d["groups"]}
            v = next(v for v in d["views"] if v["id"] == d["target"])
            for gid in v["groups"]:
                g = by_id[gid]
                for e in d["edges"]:
                    if (v["hops"][e["from"]] is not None and e["from"] not in g["members"]
                            and e["to"] not in g["members"] and e["to"] != d["target"]):
                        g["members"].append(e["to"])
                        return
        self.refused(leak)

    def test_14_structure_is_not_called_verified(self):
        js = read(os.path.join(APP, "microscope.js")).decode("utf-8")
        self.assertIn('const groupLabel = "%s";' % LABEL, js)
        for g in self.data["groups"]:
            self.assertNotIn("status", g)
        if self.browser is not None:
            self.seen_in_browser("collapse: the stone carries the structural label",
                                 "translation panel says there is none")

    def test_page_in_a_browser(self):
        """Not one of the numbered tests: layout, keyboard and no network (test 13's checks)."""
        if self.browser is None:
            self.skipTest("no Node or no Chrome")
        self.assertEqual([k for k, ok in self.browser.items() if not ok], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
