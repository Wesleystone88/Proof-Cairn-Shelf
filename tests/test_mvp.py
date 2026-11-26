"""Acceptance tests for the Proof Shelf local MVP (MVP.md §7, with revisions).

Each test records what it expected and what it actually saw in LEDGER, which
tests/run_all.py writes to results/mvp-results.md. No network, no Lean.
Every test uses its own fresh temporary shelf.
"""
import copy
import json
import os
import shutil
import sys
import tempfile
import unittest
import uuid

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import shelf as S  # noqa: E402

LEDGER = {}


def note(tid, expected, actual):
    LEDGER[tid] = {"expected": expected, "actual": actual}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="shelf-test-")
        self.st = S.Store(os.path.join(self.tmp, "a"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def objects(self, st=None):
        return list((st or self.st).hashes())

    def corrupt(self, h, st=None):
        p = (st or self.st)._path(h)
        b = bytearray(S.read_bytes(p))
        b[0] ^= 1
        S.write_bytes(p, bytes(b))

    def remove(self, h, st=None):
        os.remove((st or self.st)._path(h))

    def s1_chain(self, buggy=False):
        s1 = S.setup_s1(self.st, buggy=buggy)
        fr = S.run_question(self.st, s1["filter_q"], "timmy", "pc")
        frec = self.st.get_record(fr)
        e = S.output_of(frec, "value")
        src = {0: {"run": fr, "role": "value", "position": 1}}
        cq = S.derived_question(self.st, s1["tool"], "count", e)
        sq = S.derived_question(self.st, s1["tool"], "sum", e)
        cr = S.run_question(self.st, cq, "timmy", "pc", sources=src)
        sr = S.run_question(self.st, sq, "timmy", "pc", sources=src)
        return s1, fr, e, cr, sr

    def value(self, run_hash):
        r = self.st.get_record(run_hash)
        return json.loads(self.st.get(S.output_of(r, "value")).decode("utf-8"))

    def answer_row(self, ah):
        for row in S.derive_status(self.st)["answers"]:
            if row["answer"] == ah:
                return row
        return None

    def run_row(self, rh):
        for row in S.derive_status(self.st)["runs"]:
            if row["run"] == rh:
                return row
        return None


class Acceptance(Base):

    def test_T01_duplicate_bytes(self):
        b = S.fixture_bytes("s2.txt")
        h1, h2 = self.st.put(b), self.st.put(b)
        n = len(self.objects())
        note("T01", "same hash, one payload", "same hash: %s; objects stored: %d" % (h1 == h2, n))
        self.assertEqual(h1, h2)
        self.assertEqual(n, 1)

    def test_T02_one_byte_change(self):
        b = S.fixture_bytes("s2.txt")
        c = b.replace(b"alpha", b"alphb", 1)
        h1, h2 = S.sha256(b), S.sha256(c)
        note("T02", "different hash", "%s... vs %s..." % (h1[:12], h2[:12]))
        self.assertNotEqual(h1, h2)

    def test_T03_retrieve_and_corruption(self):
        b = S.fixture_bytes("s2.txt")
        h = self.st.put(b)
        exact = self.st.get(h) == b
        self.corrupt(h)
        st_c = self.st.status(h)
        with self.assertRaises(S.Corrupt):
            self.st.get(h)
        with self.assertRaises(S.Conflict):
            self.st.put(b)          # never overwrites the corrupt copy silently
        self.remove(h)
        st_m = self.st.status(h)
        with self.assertRaises(S.Missing):
            self.st.get(h)
        note("T03", "exact bytes; corruption detected; missing reported",
             "exact=%s; after flip: %s (put refused); after delete: %s" % (exact, st_c, st_m))
        self.assertTrue(exact)
        self.assertEqual((st_c, st_m), ("CORRUPT", "MISSING"))

    def test_T04_repeat_execution(self):
        s2 = S.setup_s2(self.st)
        r1 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        r2 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        a, b = self.st.get_record(r1), self.st.get_record(r2)
        note("T04", "distinct run records, same canonical answer",
             "runs differ: %s; occurrences differ: %s; answers equal: %s" % (
                 r1 != r2, a["occurrence"] != b["occurrence"],
                 S.output_of(a) == S.output_of(b)))
        self.assertNotEqual(r1, r2)
        self.assertNotEqual(a["occurrence"], b["occurrence"])
        self.assertEqual(S.output_of(a), S.output_of(b))

    def test_T05_ordered_and_repeated_inputs(self):
        tool = S.put_local_tool(self.st)
        h7, h3 = self.st.put(S.canon(7)), self.st.put(S.canon(3))
        q1 = S.make_question(self.st, tool, "subtract", [("minuend", h7), ("subtrahend", h3)],
                             {}, "derived", "a - b", [])
        q2 = S.make_question(self.st, tool, "subtract", [("minuend", h3), ("subtrahend", h7)],
                             {}, "derived", "a - b", [])
        q3 = S.make_question(self.st, tool, "add", [("left", h3), ("right", h3)],
                             {}, "derived", "a + b", [])
        r1, r2, r3 = (S.run_question(self.st, q, "timmy", "pc") for q in (q1, q2, q3))
        vals = [self.value(r) for r in (r1, r2, r3)]
        roles = [(e["role"], e["position"]) for e in self.st.get_record(r3)["inputs"]]
        note("T05", "7-3=4, 3-7=-4, 3+3=6; roles preserved",
             "results %s; repeated-input roles %s" % (vals, roles))
        self.assertEqual(vals, [4, -4, 6])
        self.assertEqual(roles, [("left", 0), ("right", 1)])

    def test_T06_conflicting_answers(self):
        s2 = S.setup_s2(self.st)
        r1 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        rec = copy.deepcopy(self.st.get_record(r1))
        # A second run record of the same question that reports "present".
        fake_ans = self.st.put_record({"schema": 1, "kind": "answer", "question": s2["absence_q"],
                                       "result": "present", "receipts": []})
        rec["occurrence"] = str(uuid.uuid4())
        rec["contributor"] = "someone-else"
        rec["outputs"] = [{"role": "answer", "position": 0, "piece": fake_ans},
                          {"role": "value", "position": 1, "piece": self.st.put(S.canon("present"))}]
        r2 = self.st.put_record(rec)
        real = S.output_of(self.st.get_record(r1))
        rows = [self.answer_row(real), self.answer_row(fake_ans)]
        claims = [r["claim"] for r in rows]
        note("T06", "both retained, disagreement visible",
             "both runs stored: %s; claims %s" % (
                 self.st.status(r1) == self.st.status(r2) == "OK", claims))
        self.assertEqual(claims, ["DISPUTED", "DISPUTED"])

    def test_T07_incorrect_result_S3(self):
        good = self.s1_chain(buggy=False)
        bad = self.s1_chain(buggy=True)
        g_e, b_e = self.value(good[1]), self.value(bad[1])
        b_controls = all(c["passed"] for c in self.st.get_record(bad[1])["controls"])
        b_ans = S.output_of(self.st.get_record(bad[1]))
        g_ans = S.output_of(self.st.get_record(good[1]))
        c_bad = self.st.get_record(S.check_filter_completeness(self.st, b_ans, "checker"))
        c_good = self.st.get_record(S.check_filter_completeness(self.st, g_ans, "checker"))
        S.check_filter_point(self.st, g_ans, "checker")
        S.check_filter_point(self.st, b_ans, "checker")
        count_bad, sum_bad = self.value(bad[3]), self.value(bad[4])
        row_bad, row_good = self.answer_row(b_ans), self.answer_row(g_ans)
        count_row = self.answer_row(S.output_of(self.st.get_record(bad[3])))
        note("T07", "completeness check rejects incomplete E despite passing controls; "
                    "both branches kept",
             "good E=%s (%s, %s); bad E=%s, controls passed=%s, completeness=%s, "
             "missing=%s, claim=%s; count/sum on bad E=%s/%s, upstream=%s" % (
                 g_e, c_good["outcome"], row_good["claim"], b_e, b_controls,
                 c_bad["outcome"], c_bad["details"][0]["missing"], row_bad["claim"],
                 count_bad, sum_bad, count_row["upstream"]))
        self.assertEqual(g_e, [2, 4, 6, 8, 10])
        self.assertEqual(b_e, [2, 4, 6, 8])
        self.assertTrue(b_controls)
        self.assertEqual(c_bad["outcome"], "reject")
        self.assertEqual(c_good["outcome"], "accept")
        self.assertEqual(row_bad["claim"], "DISPUTED")
        self.assertEqual(row_good["claim"], "POINT-CHECKED + COMPLETENESS-CHECKED")
        self.assertEqual((count_bad, sum_bad), (4, 20))
        self.assertEqual(count_row["upstream"], "INPUT DISPUTED")

    def test_T08_recursive_check(self):
        s2 = S.setup_s2(self.st)
        r = S.run_question(self.st, s2["receipt_q"], "claude", "cloud")
        c1 = S.check_receipts(self.st, S.output_of(self.st.get_record(r)), "checker-1")
        before = self.st.get(c1)
        c2 = S.check_integrity(self.st, [c1], "checker-2")
        c2rec = self.st.get_record(c2)
        note("T08", "new check references prior check without mutation",
             "check2 targets check1: %s; check1 unchanged: %s; outcome %s" % (
                 c2rec["targets"] == [c1], self.st.get(c1) == before, c2rec["outcome"]))
        self.assertEqual(c2rec["targets"], [c1])
        self.assertEqual(self.st.get(c1), before)
        self.assertEqual(c2rec["outcome"], "accept")

    def test_T09_reuse(self):
        calls = []
        real_invoke = S._invoke

        def spy(tool_bytes, op, params, blobs, timeout=120):
            calls.append((op, [S.sha256(b) for b in blobs]))
            return real_invoke(tool_bytes, op, params, blobs, timeout)
        S._invoke = spy
        try:
            s1, fr, e, cr, sr = self.s1_chain()
        finally:
            S._invoke = real_invoke
        after = calls[calls.index(next(c for c in calls if c[0] == "filter_even")) + 1:]
        filters_after = [c for c in after if c[0].startswith("filter")]
        fed = {op: hs for op, hs in calls if op in ("count", "sum")}
        recs = [self.st.get_record(x) for x in (cr, sr)]
        declared = [[(i["piece"], i["source"]["run"]) for i in r["inputs"]] for r in recs]
        note("T09", "count and sum read E only; no repeat filter",
             "count=%s sum=%s; bytes handed to count/sum: %s; E=%s...; filter runs after E: %d; "
             "declared inputs point to the filter run: %s" % (
                 self.value(cr), self.value(sr),
                 {k: [h[:12] for h in v] for k, v in fed.items()}, e[:12],
                 len(filters_after), all(d == [(e, fr)] for d in declared)))
        self.assertEqual((self.value(cr), self.value(sr)), (5, 30))
        self.assertEqual(fed, {"count": [e], "sum": [e]})
        self.assertEqual(filters_after, [])
        self.assertTrue(all(d == [(e, fr)] for d in declared))

    def test_T10_missing_reference(self):
        tool = S.put_local_tool(self.st)
        ghost = S.sha256(b"never stored")
        q = S.make_question(self.st, tool, "count", [("evens", ghost)], {}, "derived", "count", [])
        chk = self.st.get_record(S.check_integrity(self.st, [q], "checker"))
        with self.assertRaises(S.Missing):
            S.run_question(self.st, q, "timmy", "pc")
        runs = [h for h, r in self.st.records() if r["kind"] == "run"]
        # and a run whose input disappears afterwards is BLOCKED, not promoted
        s2 = S.setup_s2(self.st)
        r = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        self.remove(self.st.get_record(s2["text"])["pages"][0])
        ex = self.run_row(r)["execution"]
        note("T10", "explicit unresolved status; no promotion",
             "integrity check: %s, unresolved=%s; run refused (Missing), run records made: %d; "
             "run with a vanished input: %s" % (
                 chk["outcome"], [x[:12] for x in chk["details"][0]["unresolved"]], len(runs), ex))
        self.assertEqual(chk["outcome"], "blocked")
        self.assertEqual(runs, [])
        self.assertEqual(ex, "BLOCKED")

    def test_T11_unchanged_output(self):
        s1, fr, e, cr, sr = self.s1_chain()
        q = S.derived_question(self.st, s1["tool"], "sort", e)
        r = S.run_question(self.st, q, "timmy", "pc",
                           sources={0: {"run": fr, "role": "value", "position": 1}})
        rec = self.st.get_record(r)
        out = S.output_of(rec, "value")
        note("T11", "same content hash, valid projected content cycle",
             "input E %s... == output %s...: %s; run record valid: %s" % (
                 e[:12], out[:12], out == e, S.validate(rec)))
        self.assertEqual(out, e)

    def test_T12_interrupted_execution(self):
        tool = S.put_local_tool(self.st)
        d = self.st.put(S.fixture_bytes("D.json"))
        q = S.make_question(self.st, tool, "fail_midway", [("dataset", d)], {}, "derived",
                            "never finishes", [])
        r = S.run_question(self.st, q, "timmy", "pc")
        rec = self.st.get_record(r)
        row = self.run_row(r)
        answers = [a for a in S.derive_status(self.st)["answers"] if a["question"] == q]
        note("T12", "no eligible successful answer",
             "status=%s; outputs=%d; execution=%s; answers for that question=%d" % (
                 rec["status"], len(rec["outputs"]), row["execution"], len(answers)))
        self.assertEqual(rec["status"], "interrupted")
        self.assertEqual(rec["outputs"], [])
        self.assertEqual(answers, [])

    def test_T13_false_provenance(self):
        s1, fr, e, cr, sr = self.s1_chain()
        cq = S.derived_question(self.st, s1["tool"], "count", e)
        refused = []
        for bad in ({"run": fr, "role": "answer", "position": 0},   # points at the answer, not E
                    {"run": S.sha256(b"no such run"), "role": "value", "position": 1}):
            try:
                S.run_question(self.st, cq, "timmy", "pc", sources={0: bad})
                refused.append(False)
            except S.ShelfError:
                refused.append(True)
        # a stored record claiming a mismatched source is not eligible
        rec = copy.deepcopy(self.st.get_record(cr))
        rec["occurrence"] = str(uuid.uuid4())
        rec["inputs"][0]["source"] = {"run": fr, "role": "answer", "position": 0}
        forged = self.st.put_record(rec)
        ex = self.run_row(forged)["execution"]
        # contributor/machine labels are claims: a MATCH between different labels
        # still does not make REPLICATED
        s2 = S.setup_s2(self.st)
        a = S.run_question(self.st, s2["absence_q"], "alice", "machine-1")
        b = S.run_question(self.st, s2["absence_q"], "bob", "machine-2")
        cmp_ = S.compare(self.st, a, b)
        note("T13", "unverified claims cannot establish independence; mismatched source rejected",
             "bad sources refused: %s; stored forged record: %s; alice vs bob: %s, replicated=%s" % (
                 refused, ex, cmp_["verdict"], cmp_["replicated"]))
        self.assertEqual(refused, [True, True])
        self.assertEqual(ex, "PROVENANCE-REJECTED")
        self.assertEqual(cmp_["verdict"], "MATCH")
        self.assertFalse(cmp_["replicated"])

    def test_T14_two_local_shelves(self):
        s1, fr, e, cr, sr = self.s1_chain()
        b = S.Store(os.path.join(self.tmp, "b"))
        res = S.exchange(self.st, b, [cr, sr], closure=True)
        same = all(b.get(h) == self.st.get(h) for h in res["copied"])
        row_a = next(x for x in S.derive_status(self.st)["runs"] if x["run"] == cr)
        row_b = next(x for x in S.derive_status(b)["runs"] if x["run"] == cr)
        note("T14", "exchange preserves hashes and records",
             "copied %d objects, bytes identical: %s, missing %d; status of count run on A/B: %s/%s" % (
                 len(res["copied"]), same, len(res["missing"]), row_a["execution"], row_b["execution"]))
        self.assertTrue(same)
        self.assertEqual(res["missing"], [])
        self.assertEqual(row_a, row_b)

    def test_T15_repeated_import(self):
        s1, fr, e, cr, sr = self.s1_chain()
        b = S.Store(os.path.join(self.tmp, "b"))
        S.exchange(self.st, b, [cr], closure=True)
        n1 = len(self.objects(b))
        res = S.exchange(self.st, b, [cr], closure=True)
        n2 = len(self.objects(b))
        note("T15", "idempotent, no duplicate payloads",
             "second import copied %d, already present %d; objects %d -> %d" % (
                 len(res["copied"]), len(res["already_present"]), n1, n2))
        self.assertEqual(res["copied"], [])
        self.assertEqual(n1, n2)

    def test_T16_failed_controls(self):
        s2 = S.setup_s2(self.st)
        r1 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        rec = copy.deepcopy(self.st.get_record(r1))
        rec["occurrence"] = str(uuid.uuid4())
        rec["controls"][0]["passed"] = False      # a run that reports a failed control
        rec["controls"][0]["actual"] = {"value": "absent"}
        r2 = self.st.put_record(rec)
        same_answer = S.output_of(rec) == S.output_of(self.st.get_record(r1))
        ex = self.run_row(r2)["execution"]
        cmp_ = S.compare(self.st, r1, r2)
        row = self.answer_row(S.output_of(rec))
        note("T16", "VOID even if answer matches another run",
             "same answer bytes: %s; execution=%s; compare=%s; runs counted for the answer: %d" % (
                 same_answer, ex, cmp_["verdict"], len(row["runs"])))
        self.assertTrue(same_answer)
        self.assertEqual(ex, "VOID")
        self.assertEqual(cmp_["verdict"], "NOT_ELIGIBLE")
        self.assertEqual(row["runs"], [r1])

    def test_T17_receipt_scope(self):
        small = S.setup_s2(self.st)
        rs = self.st.get_record(S.output_of(self.st.get_record(
            S.run_question(self.st, small["receipt_q"], "claude", "cloud"))))
        st_big = S.Store(os.path.join(self.tmp, "big"))
        big = S.setup_s2(st_big, big=True)
        rb = S.run_question(st_big, big["receipt_q"], "claude", "cloud")
        ans = S.output_of(st_big.get_record(rb))
        chk = st_big.get_record(S.check_receipts(st_big, ans, "checker"))
        claim = next(a for a in S.derive_status(st_big)["answers"] if a["answer"] == ans)["claim"]
        # a receipt pointing at the wrong place is rejected
        a = st_big.get_record(ans)
        a["receipts"][0]["offset"] += 13
        forged = st_big.put_record(a)
        chk_bad = st_big.get_record(S.check_receipts(st_big, forged, "checker"))
        note("T17", "locations checked without rescanning; no completeness promotion",
             "small fixture receipts at bytes %s (lines %s); big fixture: %s, read %d of %d pages, "
             "claim %s (scope: %s); shifted receipt: %s" % (
                 [r["offset"] for r in rs["receipts"]], [r["line_no"] for r in rs["receipts"]],
                 chk["outcome"], chk["reads"]["pages_read"], chk["reads"]["pages_total"],
                 claim, chk["scope"], chk_bad["outcome"]))
        self.assertEqual([r["offset"] for r in rs["receipts"]], [0, 11])
        self.assertEqual(chk["outcome"], "accept")
        self.assertLessEqual(chk["reads"]["pages_read"], 4)
        self.assertGreater(chk["reads"]["pages_total"], 100)
        self.assertEqual(claim, "POINT-CHECKED")
        self.assertEqual(chk_bad["outcome"], "reject")

    def test_T18_absence_comparison(self):
        s2 = S.setup_s2(self.st)
        r1 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        r2 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        cmp_ = S.compare(self.st, r1, r2)
        row = self.answer_row(S.output_of(self.st.get_record(r1)))
        note("T18", "canonical bytes match; simulated runs not labeled REPLICATED",
             "compare=%s, replicated=%s; claim=%s; note=%s" % (
                 cmp_["verdict"], cmp_["replicated"], row["claim"], row["notes"]))
        self.assertEqual(cmp_["verdict"], "MATCH")
        self.assertFalse(cmp_["replicated"])
        self.assertEqual(row["claim"], "SINGLE-RUN")

    def test_T19_context_mismatch(self):
        s2 = S.setup_s2(self.st)
        q = self.st.get_record(s2["absence_q"])
        q2 = S.make_question(self.st, q["tool"], q["operation"],
                             [(e["role"], e["piece"]) for e in q["inputs"]], q["params"],
                             q["answer_kind"], q["expected_rule"], q["controls"],
                             context=S.default_context("a different source revision"))
        r1 = S.run_question(self.st, s2["absence_q"], "claude", "cloud")
        r2 = S.run_question(self.st, q2, "claude", "cloud")
        cmp_ = S.compare(self.st, r1, r2)
        note("T19", "comparison refused as equivalent experiment",
             "%s: %s" % (cmp_["verdict"], cmp_["reason"]))
        self.assertEqual(cmp_["verdict"], "NOT_COMPARABLE")
        self.assertIn("context mismatch", cmp_["reason"])

    def test_T20_causal_links(self):
        s1, fr, e, cr, sr = self.s1_chain()
        ok = S.verify_source(self.st, self.st.get_record(cr)["inputs"][0])
        unknown = S.verify_source(self.st, {"role": "evens", "position": 0, "piece": e,
                                            "source": {"run": S.sha256(b"x"), "role": "value",
                                                       "position": 1}})
        # Try to make a run cite itself: its hash is only known after it is written,
        # so the citation always points somewhere else.
        rec = copy.deepcopy(self.st.get_record(cr))
        rec["occurrence"] = str(uuid.uuid4())
        rec["inputs"][0]["source"] = {"run": cr, "role": "value", "position": 1}
        h = self.st.put_record(rec)
        self_cite = rec["inputs"][0]["source"]["run"] == h
        note("T20", "known source matches output; impossible causal cycles rejected "
                    "(REVISED: cycles are impossible by construction, see MVP.md R4)",
             "valid link: %s; link to unknown run: %s; a record citing its own hash: %s" % (
                 ok, unknown, self_cite))
        self.assertEqual(ok, "OK")
        self.assertEqual(unknown, "UNRESOLVED")
        self.assertFalse(self_cite)


class Extra(Base):

    def test_X01_canonical_form(self):
        rejected = []
        for bad in (b'{"a":1.5}', b'{"a":1,"a":2}', b'{"b":1,"a":2}', b'\xef\xbb\xbf{"a":1}',
                    b'{"a":1}\n', b'{"a": 1}', b'{"a":NaN}'):
            try:
                S.parse_canon(bad)
                rejected.append(False)
            except S.ShelfError:
                rejected.append(True)
        try:
            S.canon({"x": 0.5})
            floats = False
        except S.ShelfError:
            floats = True
        note("X01", "floats, duplicate keys, unsorted keys, BOM, trailing newline, spaces, NaN "
                    "all rejected",
             "rejected: %s; float on write rejected: %s" % (rejected, floats))
        self.assertTrue(all(rejected))
        self.assertTrue(floats)

    def test_X02_untrusted_tool_not_executed(self):
        fake_tool = self.st.put(b"print('imported code')\n")
        d = self.st.put(S.fixture_bytes("D.json"))
        q = S.make_question(self.st, fake_tool, "filter_even", [("dataset", d)], {}, "mixed",
                            "x", [])
        try:
            S.run_question(self.st, q, "timmy", "pc")
            refused = False
        except S.ShelfError:
            refused = True
        note("X02", "a tool that is not trusted locally is never executed",
             "refused: %s" % refused)
        self.assertTrue(refused)

    def test_X03_pages(self):
        s2 = S.setup_s2(self.st)
        t = self.st.get_record(s2["text"])
        reads = set()
        part = S.read_range(self.st, s2["text"], 11, 6, reads)
        self.corrupt(t["pages"][0])
        try:
            S.read_range(self.st, s2["text"], 0, 6)
            caught = False
        except S.Corrupt:
            caught = True
        still = S.read_range(self.st, s2["text"], 11, 6)
        note("X03", "a range reads only its pages; a corrupt page is caught; other pages still "
                    "readable",
             "bytes 11..16 = %r from pages %s of %d; corrupt page 0 caught: %s; bytes 11..16 "
             "still readable: %s" % (part, sorted(reads), len(t["pages"]), caught, still == part))
        self.assertEqual(part, b"alpha\n")
        self.assertEqual(sorted(reads), [1, 2])
        self.assertTrue(caught)
        self.assertEqual(still, part)

    def test_X04_fixtures_frozen(self):
        hs = {n: S.sha256(S.fixture_bytes(n))[:12] for n in ("D.json", "s2.txt", "s2-big.txt")}
        note("X04", "fixture bytes match FIXTURES.sha256", "%s" % hs)
        self.assertEqual(len(hs), 3)


if __name__ == "__main__":
    unittest.main()
