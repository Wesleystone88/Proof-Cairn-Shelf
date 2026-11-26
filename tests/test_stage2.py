"""Stage 2 tests: path receipts on Lean export fixtures (STAGE2.md, E1-E7).

Each test records expected vs actual in LEDGER; tests/run_stage2.py writes
results/stage2-results.md. Every test uses its own fresh temporary shelf.
"""
import copy
import os
import shutil
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import shelf as S          # noqa: E402
import lean_checks as LC   # noqa: E402

LEAN_OPS = os.path.join(REPO, "tools", "lean_ops.py")
FIX = os.path.join(REPO, "fixtures", "stage2")
PAGE = 256
LEDGER = {}
CONTEXT = {"source_revision": "fixtures/stage2 (from export-audit 8065b8a)",
           "tool_version": "lean_ops stage2",
           "lean_version": "not_applicable (lean4export 3.1.0 fixture; Lean not run)"}
FORGED_LINE = b'{"app":{"arg":20,"fn":31},"ie":36}\n'   # redefines expression 36 (E6)

# export-audit v2 (sha256 d6a3d21b...11e8) on fixture.ndjson, run before stage 2 was
# written: python -I export_audit.py --struct T.S --input fixture.ndjson
EXPORT_AUDIT_LABELS = {
    "a": {"opened_in_proof": ["T.projA", "T.useA"], "statement_only": []},
    "b": {"opened_in_proof": [], "statement_only": ["T.mentionB"]},
    "c": {"opened_in_proof": [], "statement_only": []},
    "d": {"opened_in_proof": ["T.wrapD"], "statement_only": []},
}


def note(tid, expected, actual):
    LEDGER[tid] = {"expected": expected, "actual": actual}


def fixture(name):
    b = S.read_bytes(os.path.join(FIX, name))
    frozen = dict(reversed(l.split()) for l in
                  S.read_bytes(os.path.join(FIX, "FIXTURES.sha256")).decode().splitlines())
    if S.sha256(b) != frozen[name]:
        raise S.ShelfError("fixture %s does not match FIXTURES.sha256" % name)
    return b


class Stage2(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="shelf-s2-")
        self.st = S.Store(os.path.join(self.tmp, "a"))
        self.tool = self.st.put(S.read_bytes(LEAN_OPS))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def export(self, data):
        return S.put_paged(self.st, data, PAGE)

    def q_openings(self, ex, field, controls):
        return S.make_question(self.st, self.tool, "field_openings", [("export", ex)],
                               {"struct": "T.S", "field": field}, "receipt",
                               "declarations outside T.S that open the field, with trails",
                               controls, context=CONTEXT)

    def q_unopened(self, ex, field, controls):
        return S.make_question(self.st, self.tool, "field_unopened", [("export", ex)],
                               {"struct": "T.S", "field": field}, "absence",
                               "UNOPENED if no declaration opens the field in its proof",
                               controls, context=CONTEXT)

    def run_q(self, q, who="claude", machine="cloud"):
        return S.run_question(self.st, q, who, machine, trusted_tools=[self.tool])

    def answer(self, rh):
        return S.output_of(self.st.get_record(rh))

    def check(self, ah):
        return self.st.get_record(LC.check_path_receipts(self.st, ah, "checker"))

    def openings(self, ex, field):
        q = self.q_openings(ex, field, [])
        rh = self.run_q(q)
        return q, rh, self.st.get_record(self.answer(rh))

    def forged_answer(self, a, receipts, value=None):
        b = copy.deepcopy(a)
        b["receipts"] = receipts
        if value is not None:
            b["result"] = value
        return self.st.put_record(b)

    # ------------------------------------------------------------------ E1
    def test_E1_receipts_for_field_a(self):
        ex = self.export(fixture("fixture.ndjson"))
        controls = [
            {"name": "positive: field d is opened by T.wrapD at byte 5928", "type": "invoke",
             "params": {"struct": "T.S", "field": "d"},
             "expect": {"value": {"opened_in_proof": ["T.wrapD"], "statement_only": []},
                        "offsets": [5928]}},
            {"name": "negative: field c is opened nowhere", "type": "invoke",
             "params": {"struct": "T.S", "field": "c"},
             "expect": {"value": {"opened_in_proof": [], "statement_only": []}, "offsets": []}}]
        rh = self.run_q(self.q_openings(ex, "a", controls))
        run = self.st.get_record(rh)
        a = self.st.get_record(self.answer(rh))
        chk = self.check(self.answer(rh))
        claim = next(x for x in S.derive_status(self.st)["answers"]
                     if x["answer"] == self.answer(rh))["claim"]
        rd = chk["reads"]
        note("E1", "opened in proof by T.projA and T.useA; controls pass; every trail "
                   "checks; checker reads less than the whole file",
             "answer %s; controls %s; check %s; trails of %s lines; read %d of %d pages; "
             "claim %s" % (a["result"], [c["passed"] for c in run["controls"]],
                           chk["outcome"], [d["lines"] for d in chk["details"]],
                           rd["pages_read"], rd["pages_total"], claim))
        self.assertEqual(a["result"], EXPORT_AUDIT_LABELS["a"])
        self.assertTrue(all(c["passed"] for c in run["controls"]))
        self.assertEqual(chk["outcome"], "accept")
        self.assertLess(rd["pages_read"], rd["pages_total"])
        self.assertEqual(claim, "POINT-CHECKED")

    # ------------------------------------------------------------------ E2
    def test_E2_forgeries_rejected(self):
        ex = self.export(fixture("fixture.ndjson"))
        _, _, a = self.openings(ex, "a")
        _, _, ab = self.openings(ex, "b")
        q_b = ab["question"]
        rs = {r["decl"]: r for r in a["receipts"]}
        out = {}

        r = copy.deepcopy(rs["T.useA"]); r["decl"] = "T.mentionB"
        v = {"opened_in_proof": ["T.mentionB", "T.projA"], "statement_only": []}
        out["i renamed decl"] = self.forged_answer(a, [r, rs["T.projA"]], v)

        r = copy.deepcopy(rs["T.useA"])
        exprs = [i for i, l in enumerate(r["lines"]) if l["role"] == "expr"]
        del r["lines"][exprs[1]]
        out["ii dropped crumb"] = self.forged_answer(a, [r, rs["T.projA"]])

        r = copy.deepcopy(rs["T.useA"])
        k = exprs[1]
        r["lines"][k]["offset"] = rs["T.projA"]["offset"]
        r["lines"][k]["length"] = rs["T.projA"]["length"]
        out["iii crumb points elsewhere"] = self.forged_answer(a, [r, rs["T.projA"]])

        rb = copy.deepcopy(ab["receipts"][0]); rb["where"] = "value"
        out["iv statement trail claimed as proof"] = self.forged_answer(
            ab, [rb], {"opened_in_proof": ["T.mentionB"], "statement_only": []})

        rp = copy.deepcopy(rs["T.projA"])
        acc_b = [l for l in ab["receipts"][0]["lines"] if l["role"] in ("accessor-decl", "accessor-expr")]
        names_b = [l for l in ab["receipts"][0]["lines"] if l["role"] == "name"]
        rp["lines"] = [l for l in rp["lines"] if l["role"] in ("decl", "expr")] + acc_b + \
            [l for l in rp["lines"] if l["role"] == "name"] + names_b
        rp["field"] = "b"
        out["v wrong field index"] = self.forged_answer(
            ab, [rp], {"opened_in_proof": ["T.projA"], "statement_only": []})

        results = {}
        for k, h in out.items():
            c = self.check(h)
            why = [d.get("why") for d in c["details"] if not d["ok"]]
            results[k] = (c["outcome"], why[0] if why else None)
        note("E2", "all five forgeries rejected",
             "; ".join("%s: %s (%s)" % (k, o, w) for k, (o, w) in results.items()))
        self.assertTrue(all(o == "reject" for o, _ in results.values()), results)
        self.assertEqual(q_b, ab["question"])

    # ------------------------------------------------------------------ E3
    def test_E3_absence_field_c(self):
        ex = self.export(fixture("fixture.ndjson"))
        controls = [
            {"name": "positive: field a is OPENED", "type": "invoke",
             "params": {"struct": "T.S", "field": "a"}, "expect": {"value": "OPENED"}},
            {"name": "negative: field b (statement only) is UNOPENED in proofs", "type": "invoke",
             "params": {"struct": "T.S", "field": "b"}, "expect": {"value": "UNOPENED"}}]
        q = self.q_unopened(ex, "c", controls)
        r1, r2 = self.run_q(q), self.run_q(q)
        cmp_ = S.compare(self.st, r1, r2)
        val = self.st.get_record(self.answer(r1))["result"]
        ctl = [c["passed"] for c in self.st.get_record(r1)["controls"]]
        note("E3", "UNOPENED; controls pass; two runs MATCH (not REPLICATED)",
             "answer %s; controls %s; compare %s, replicated=%s" % (
                 val, ctl, cmp_["verdict"], cmp_["replicated"]))
        self.assertEqual(val, "UNOPENED")
        self.assertTrue(all(ctl))
        self.assertEqual(cmp_["verdict"], "MATCH")
        self.assertFalse(cmp_["replicated"])

    # ------------------------------------------------------------------ E4
    def test_E4_other_export_field_c(self):
        ex = self.export(fixture("fixture_use_c.ndjson"))
        controls = [
            {"name": "positive: field a is opened by T.projA and T.useA", "type": "invoke",
             "params": {"struct": "T.S", "field": "a"},
             "expect": {"value": {"opened_in_proof": ["T.projA", "T.useA"], "statement_only": []},
                        "offsets": [5053, 4839]}},
            {"name": "negative: field b is not opened in any proof", "type": "invoke",
             "params": {"struct": "T.S", "field": "b"},
             "expect": {"value": {"opened_in_proof": [], "statement_only": ["T.mentionB"]},
                        "offsets": [5530]}}]
        rh = self.run_q(self.q_openings(ex, "c", controls))
        a = self.st.get_record(self.answer(rh))
        ctl = [c["passed"] for c in self.st.get_record(rh)["controls"]]
        chk = self.check(self.answer(rh))
        note("E4", "field c on fixture_use_c: OPENED by T.useC; receipt checks",
             "answer %s; controls %s; check %s" % (a["result"], ctl, chk["outcome"]))
        self.assertEqual(a["result"], {"opened_in_proof": ["T.useC"], "statement_only": []})
        self.assertTrue(all(ctl))
        self.assertEqual(chk["outcome"], "accept")

    # ------------------------------------------------------------------ E5
    def test_E5_agrees_with_export_audit(self):
        ex = self.export(fixture("fixture.ndjson"))
        mine = {f: self.openings(ex, f)[2]["result"] for f in "abcd"}
        note("E5", "same labels as export-audit for a, b, c, d",
             "new tool %s; export-audit %s; equal: %s" % (
                 mine, EXPORT_AUDIT_LABELS, mine == EXPORT_AUDIT_LABELS))
        self.assertEqual(mine, EXPORT_AUDIT_LABELS)

    # ------------------------------------------------------------------ E6
    def test_E6_duplicate_id_forgery(self):
        forged = fixture("fixture.ndjson") + FORGED_LINE
        ex = self.export(forged)
        _, rh, a = self.openings(ex, "d")
        chk = self.check(self.answer(rh))
        note("E6", "a trail through a duplicated id is ACCEPTED by the path checker "
                   "(expected limitation; E7 catches it)",
             "forged export: field d 'opened' by %s; path check %s" % (
                 a["result"]["opened_in_proof"], chk["outcome"]))
        self.assertIn("T.projA", a["result"]["opened_in_proof"])
        self.assertEqual(chk["outcome"], "accept")

    # ------------------------------------------------------------------ E7
    def test_E7_duplicate_ids_check(self):
        got = {}
        for name, data in (("fixture.ndjson", fixture("fixture.ndjson")),
                           ("fixture_use_c.ndjson", fixture("fixture_use_c.ndjson")),
                           ("forged", fixture("fixture.ndjson") + FORGED_LINE)):
            ex = self.export(data)
            q = S.make_question(self.st, self.tool, "duplicate_ids", [("export", ex)], {},
                                "absence", "ids defined on more than one line", [],
                                context=CONTEXT)
            got[name] = self.st.get_record(self.answer(self.run_q(q)))["result"]
        note("E7", "[] on both clean fixtures; [['ie', 36]] on the forgery",
             "%s" % got)
        self.assertEqual(got, {"fixture.ndjson": [], "fixture_use_c.ndjson": [],
                               "forged": [["ie", 36]]})


if __name__ == "__main__":
    unittest.main()
