"""Stage 3 tests: the shelf at full size (STAGE3.md, F1-F12).

Synthetic exports with known answers stand in for the 61 GB RH export, which
is not available here. Every test uses fresh temporary shelves. LEDGER feeds
tests/run_stage3.py, which writes results/stage3-results.md.
"""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "tools", "adapters"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
import shelf as S                      # noqa: E402
import shelf_stream as SS              # noqa: E402
import path_check as PC                # noqa: E402
import make_synth                      # noqa: E402

LEDGER = {}
AWK = shutil.which("awk") or shutil.which("gawk") or shutil.which("mawk")
EXPORT_AUDIT = os.environ.get("EXPORT_AUDIT") or os.path.join(
    REPO, "..", "My-RH-proof", "tools", "export-audit", "export_audit.py")


def note(tid, expected, actual):
    LEDGER[tid] = {"expected": expected, "actual": actual}


class Synth:
    """One synthetic export per process, generated once."""
    data = truth = None

    @classmethod
    def get(cls):
        if cls.data is None:
            cls.data, cls.truth = make_synth.build(decls=1500, seed=7)
        return cls.data, cls.truth


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="shelf-s3-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name, data):
        p = os.path.join(self.tmp, name)
        S.write_bytes(p, data)
        return p

    def write_zst(self, name, data):
        """A .zst copy of data, made with the zstandard module if installed,
        else the zstd command; None if neither is available."""
        try:
            import zstandard
            return self.write(name, zstandard.ZstdCompressor(level=3).compress(data))
        except ImportError:
            pass
        if not shutil.which("zstd"):
            return None
        plain = self.write(name + ".plain", data)
        out = os.path.join(self.tmp, name)
        subprocess.run(["zstd", "-q", "-3", "-f", "-o", out, plain], check=True)
        return out

    def shelf(self, name="store", packed=True):
        root = os.path.join(self.tmp, name)
        return SS.PackedStore(root) if packed else S.Store(root)

    def ingest(self, st, data, page_size=65536):
        return SS.ingest(st, self.write("in-%d.ndjson" % id(st), data), page_size)

    def ask(self, st, pages, spec):
        tool = st.put(S.read_bytes(SS.LEAN_STREAM))
        return SS.make_questions(st, tool, pages, spec, "synthetic (tests)")

    def answers(self, st, runs):
        out = []
        for rh in runs:
            r = st.get_record(rh)
            self.assertEqual(r["status"], "completed", r["note"])
            out.append((r, st.get_record(S.output_of(r))))
        return out


def fq(t, owns=None, op="field_openings", kind="receipt", controls=()):
    p = {"struct": t["struct"], "field": t["field"], "idx": t["idx"]}
    if owns is not None:
        p["own_structs"] = owns
    return {"op": op, "params": p, "answer_kind": kind, "expected_rule": "see STAGE3.md",
            "controls": list(controls)}


class Stage3(Base):

    # ------------------------------------------------------------------ F1
    def test_F1_synthetic_matches_truth(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        owns = sorted({t["struct"] for t in truth["targets"]})
        spec = [{"op": "survey", "params": {}, "answer_kind": "derived", "expected_rule": "counts"},
                {"op": "duplicate_ids", "params": {}, "answer_kind": "absence", "expected_rule": "none"}]
        spec += [fq(t, owns) for t in truth["targets"]]
        res = SS.run_batch(st, self.ask(st, ing["page_table"], spec), "claude", "test")
        ans = self.answers(st, res["runs"])
        survey, dups = ans[0][1]["result"], ans[1][1]["result"]
        matches, accepted, pages = 0, 0, []
        for t, (r, a) in zip(truth["targets"], ans[2:]):
            if a["result"] == {"opened_in_proof": t["opened_in_proof"],
                               "statement_only": t["statement_only"]}:
                matches += 1
            c = st.get_record(PC.check_answer(st, S.output_of(r), "checker"))
            accepted += c["outcome"] == "accept"
            pages.append("%d/%d" % (c["reads"]["pages_read"], c["reads"]["pages_total"]))
        n = len(truth["targets"])
        note("F1", "every target field equals the generator's truth; every receipt passes; counts "
                   "and duplicate check correct",
             "%d/%d fields match, %d/%d receipt checks accept (pages read per field: %s); lines %s/%s, "
             "by kind equal %s; duplicates %s; ingest sha256 equals the file's: %s" % (
                 matches, n, accepted, n, ", ".join(pages), survey["lines"], truth["lines"],
                 survey["by_kind"] == truth["by_kind"], dups["duplicate_count"],
                 ing["sha256"] == truth["sha256"]))
        self.assertEqual((matches, accepted), (n, n))
        self.assertEqual(survey["lines"], truth["lines"])
        self.assertEqual(survey["by_kind"], truth["by_kind"])
        self.assertEqual(dups["duplicate_count"], 0)
        self.assertEqual(ing["sha256"], truth["sha256"])

    # ------------------------------------------------------------------ F2
    def test_F2_own_rule(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        t = next(x for x in truth["targets"] if x["struct"] == "Syn.S2" and x["field"] == "geo")
        owns = sorted({x["struct"] for x in truth["targets"]})
        res = SS.run_batch(st, self.ask(st, ing["page_table"], [fq(t), fq(t, owns)]), "claude", "test")
        (_, a1), (_, a2) = self.answers(st, res["runs"])
        note("F2", "Syn.S1.helper (inside another target's namespace) is reported under the default "
                   "own rule and not when all three structures are own",
             "default rule: helper reported %s; all-three rule: helper reported %s" % (
                 "Syn.S1.helper" in a1["result"]["opened_in_proof"],
                 "Syn.S1.helper" in a2["result"]["opened_in_proof"]))
        self.assertIn("Syn.S1.helper", a1["result"]["opened_in_proof"])
        self.assertNotIn("Syn.S1.helper", a2["result"]["opened_in_proof"])

    # ------------------------------------------------------------------ F3
    def test_F3_agrees_with_stage2_tool(self):
        import lean_checks  # noqa: F401  (stage-2 checker stays importable)
        fx = os.path.join(REPO, "fixtures", "stage2")
        stage2 = {
            ("fixture.ndjson", "a", 0): {"opened_in_proof": ["T.projA", "T.useA"], "statement_only": []},
            ("fixture.ndjson", "b", 1): {"opened_in_proof": [], "statement_only": ["T.mentionB"]},
            ("fixture.ndjson", "c", 2): {"opened_in_proof": [], "statement_only": []},
            ("fixture.ndjson", "d", 3): {"opened_in_proof": ["T.wrapD"], "statement_only": []},
            ("fixture_use_c.ndjson", "c", 2): {"opened_in_proof": ["T.useC"], "statement_only": []},
        }
        got, checks = {}, []
        for fname in ("fixture.ndjson", "fixture_use_c.ndjson"):
            st = self.shelf(fname)
            ing = SS.ingest(st, os.path.join(fx, fname), 512)
            keys = [k for k in stage2 if k[0] == fname]
            spec = [fq({"struct": "T.S", "field": f, "idx": i}) for _, f, i in keys]
            res = SS.run_batch(st, self.ask(st, ing["page_table"], spec), "claude", "test")
            for k, (r, a) in zip(keys, self.answers(st, res["runs"])):
                got[k] = a["result"]
                checks.append(st.get_record(PC.check_answer(st, S.output_of(r), "c"))["outcome"])
        note("F3", "same answers as stage 2's lean_ops.py (pre-registered E1-E5) on both fixtures; "
                   "every receipt passes",
             "equal: %s; receipt checks %s" % (got == stage2, checks))
        self.assertEqual(got, stage2)
        self.assertTrue(all(c == "accept" for c in checks))

    # ------------------------------------------------------------------ F4
    def test_F4_agrees_with_export_audit(self):
        if not os.path.exists(EXPORT_AUDIT):
            note("F4", "same openings as export-audit on the synthetic export",
                 "SKIPPED: export_audit.py not found (set EXPORT_AUDIT)")
            self.skipTest("export_audit.py not available")
        import export_audit_result as A
        data, truth = Synth.get()
        src = self.write("synth.ndjson", data)
        out = os.path.join(self.tmp, "ea.json")
        argv = [sys.executable, "-I", EXPORT_AUDIT, "--input", src, "--out", out]
        for s in sorted({t["struct"] for t in truth["targets"]}):
            argv += ["--struct", s]
        subprocess.run(argv, check=True, capture_output=True)
        vals = A.values(json.loads(S.read_bytes(out).decode("utf-8")))

        def hashify(n):
            return ".".join("#" if p.isdigit() else p for p in n.split("."))
        exact, after = 0, 0
        for t in truth["targets"]:
            v = vals[(t["struct"], t["field"], t["idx"])]
            exact += v == {"opened_in_proof": t["opened_in_proof"],
                           "statement_only": t["statement_only"]}
            after += v == {"opened_in_proof": sorted(hashify(x) for x in t["opened_in_proof"]),
                           "statement_only": sorted(hashify(x) for x in t["statement_only"])}
        n = len(truth["targets"])
        note("F4", "same openings as export-audit; the only allowed difference is export-audit "
                   "printing numeric name components as '#'",
             "export-audit (sha256 %s...): %d/%d fields byte-equal; %d/%d equal once numeric name "
             "components are written as '#'" % (
                 hashlib.sha256(S.read_bytes(EXPORT_AUDIT)).hexdigest()[:12], exact, n, after, n))
        self.assertEqual(after, n)

    # ------------------------------------------------------------------ F5
    def test_F5_forgeries_rejected(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        owns = sorted({t["struct"] for t in truth["targets"]})
        t_geo = next(x for x in truth["targets"] if x["struct"] == "Syn.S1" and x["field"] == "geo")
        t_lam = next(x for x in truth["targets"] if x["struct"] == "Syn.S1" and x["field"] == "lam")
        t_hash = next(x for x in truth["targets"] if x["field"] == "#2")
        res = SS.run_batch(st, self.ask(st, ing["page_table"], [fq(t_geo, owns), fq(t_lam, owns),
                                                               fq(t_hash, owns)]), "claude", "test")
        (_, ageo), (_, alam), (_, ahash) = self.answers(st, res["runs"])
        ind = next(r for r in ageo["receipts"] if r["kind"] == "inductive")
        thm = next(r for r in ageo["receipts"] if r["kind"] == "thm" and
                   sum(1 for l in r["lines"] if l["role"] == "expr") >= 3)

        def forge(a, receipt, value=None):
            b = copy.deepcopy(a)
            b["receipts"] = [receipt]
            b["result"] = value or {"opened_in_proof": [receipt["decl"]] if receipt["where"] == "value"
                                    else [], "statement_only": [receipt["decl"]]
                                    if receipt["where"] == "type" else []}
            return st.put_record(b)
        cases = {}
        r = copy.deepcopy(thm); r["decl"] = "Syn.Mod0.not_it"
        cases["renamed declaration"] = forge(ageo, r)
        r = copy.deepcopy(thm)
        ex = [i for i, l in enumerate(r["lines"]) if l["role"] == "expr"]
        del r["lines"][ex[1]]
        cases["dropped crumb"] = forge(ageo, r)
        r = copy.deepcopy(thm)
        r["lines"][ex[1]]["offset"] = ind["offset"]
        r["lines"][ex[1]]["length"] = ind["length"]
        cases["crumb points elsewhere"] = forge(ageo, r)
        r = copy.deepcopy(ind)
        r["root"] = ["inductive", "types", 0, "type"]
        cases["wrong root inside an inductive"] = forge(ageo, r)
        r = copy.deepcopy(thm)
        r["where"] = "type" if r["where"] == "value" else "value"
        cases["statement/proof swapped"] = forge(ageo, r)
        r = copy.deepcopy(thm)
        r["field"], r["idx"] = "lam", 1
        cases["receipt moved to another field"] = forge(alam, r)
        if ahash["receipts"]:
            r = copy.deepcopy(ahash["receipts"][0])
            r["field"] = "geo"
            cases["unnamed field relabelled"] = forge(ageo, r)
        out = {}
        for k, h in cases.items():
            c = st.get_record(PC.check_answer(st, h, "checker"))
            why = [d.get("why") for d in c["details"] if not d["ok"]]
            out[k] = (c["outcome"], why[0] if why else None)
        note("F5", "every forged receipt is rejected, with a reason",
             "; ".join("%s: %s (%s)" % (k, o, w) for k, (o, w) in out.items()))
        self.assertTrue(all(o == "reject" for o, _ in out.values()), out)
        self.assertGreaterEqual(len(out), 6)

    # ------------------------------------------------------------------ F6
    def test_F6_ingest_reproducible(self):
        data, truth = Synth.get()
        a = self.ingest(self.shelf("a"), data, 65536)
        b = self.ingest(self.shelf("b", packed=False), data, 65536)
        c = self.ingest(self.shelf("c"), data, 32768)
        zst = None
        p = self.write_zst("synth.ndjson.zst", data)
        if p:
            zst = SS.ingest(self.shelf("d"), p, 65536)
        note("F6", "same bytes and page size give the same page table, packed or plain, from a "
                   "plain or .zst file; another page size gives another table",
             "packed %s... plain %s... equal %s; .zst %s; page size 32 KiB differs %s" % (
                 a["page_table"][:12], b["page_table"][:12], a["page_table"] == b["page_table"],
                 ("equal (read with the %s)" % zst["reader"] if zst["page_table"] == a["page_table"]
                  else "DIFFERENT") if zst
                 else "skipped (no zstandard module or zstd command)", c["page_table"] != a["page_table"]))
        self.assertEqual(a["page_table"], b["page_table"])
        self.assertNotEqual(a["page_table"], c["page_table"])
        if zst:
            self.assertEqual(zst["page_table"], a["page_table"])

    # ------------------------------------------------------------------ F7
    def test_F7_corrupt_page(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        table = st.get_record(ing["page_table"])
        victim = table["pages"][3]
        p = st._path(victim)
        b = bytearray(S.read_bytes(p))
        b[len(b) // 2] ^= 0xFF
        S.write_bytes(p, bytes(b))
        fresh = SS.PackedStore(st.root)
        status = fresh.status(victim)
        res = SS.run_batch(fresh, self.ask(fresh, ing["page_table"],
                                           [{"op": "survey", "params": {}, "answer_kind": "derived",
                                             "expected_rule": "counts"}]), "claude", "test")
        run = fresh.get_record(res["runs"][0])
        note("F7", "a damaged page is caught on read; the run is recorded as interrupted, with no "
                   "answer",
             "page status %s; run status %s; outputs %d" % (status, run["status"], len(run["outputs"])))
        self.assertEqual(status, "CORRUPT")
        self.assertEqual(run["status"], "interrupted")
        self.assertEqual(run["outputs"], [])

    # ------------------------------------------------------------------ F8
    def test_F8_duplicate_ids_two_tools(self):
        clean, _ = Synth.get()
        forged, _ = make_synth.build(decls=300, seed=3, forge_dup=True)
        got = {}
        for name, data in (("clean", clean), ("forged", forged)):
            st = self.shelf(name)
            ing = self.ingest(st, data)
            res = SS.run_batch(st, self.ask(st, ing["page_table"],
                                            [{"op": "duplicate_ids", "params": {},
                                              "answer_kind": "absence", "expected_rule": "none"}]),
                               "claude", "test")
            (r, a), = self.answers(st, res["runs"])
            vbytes = st.get(S.output_of(r, "value"))
            awk = None
            if AWK:
                awk = subprocess.run([AWK, "-f", os.path.join(REPO, "tools", "alt", "idcheck.awk"),
                                      self.write(name + ".ndjson", data)],
                                     capture_output=True).stdout
            got[name] = (a["result"], awk, vbytes)
        same_clean = got["clean"][1] == got["clean"][2] if AWK else None
        note("F8", "clean: no duplicates, and the awk tool prints byte-identical canonical bytes; "
                   "forged: one duplicate (expression 5) found, awk reports ids not increasing",
             "clean %s; awk identical bytes: %s; forged %s; awk on forged: %s" % (
                 got["clean"][0], same_clean, got["forged"][0],
                 got["forged"][1].decode() if AWK else "awk not found"))
        self.assertEqual(got["clean"][0]["duplicate_count"], 0)
        self.assertEqual(got["forged"][0]["duplicate_count"], 1)
        self.assertEqual(got["forged"][0]["duplicates"], [["ie", 5]])
        if AWK:
            self.assertTrue(same_clean)
            self.assertIn(b'"ie":false', got["forged"][1])

    # ------------------------------------------------------------------ F9
    def test_F9_commitments(self):
        v_unopened = S.sha256(S.canon("UNOPENED"))
        v_opened = S.sha256(S.canon("OPENED"))
        c, salt = SS.commit(v_unopened)
        ok = SS.verify_commit(c, salt, v_unopened)
        wrong_salt = SS.verify_commit(c, "00" * 16, v_unopened)
        wrong_value = SS.verify_commit(c, salt, v_opened)
        guess = c in (v_unopened, v_opened, SS.commit(v_unopened, "")[0], SS.commit(v_opened, "")[0])
        note("F9", "a salted commitment verifies only with its own salt and value; hashing both "
                   "possible answers does not reveal it",
             "verifies %s; wrong salt %s; wrong value %s; guessed by hashing candidates %s" % (
                 ok, wrong_salt, wrong_value, guess))
        self.assertTrue(ok)
        self.assertFalse(wrong_salt or wrong_value or guess)

    # ----------------------------------------------------------------- F10
    def test_F10_batch_runs_and_status(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        owns = sorted({t["struct"] for t in truth["targets"]})
        tg = next(x for x in truth["targets"] if x["struct"] == "Syn.S1" and x["field"] == "geo")
        tl = next(x for x in truth["targets"] if x["struct"] == "Syn.S1" and x["field"] == "lam")
        ctl = [{"name": "positive: Syn.S1.lam is opened somewhere", "type": "invoke",
                "params": {"struct": "Syn.S1", "field": "lam", "idx": 1, "own_structs": owns},
                "expect": {"value": "OPENED"}},
               {"name": "negative: the planted helper is not reported", "type": "excludes",
                "params": None, "expect": "Syn.S1.helper"}]
        spec = [fq(tg, owns), fq(tl, owns, "field_unopened", "absence", ctl[:1]),
                fq(next(x for x in truth["targets"] if x["field"] == "geo" and x["struct"] == "Syn.S2"),
                   owns, controls=[{"name": ctl[1]["name"], "type": "excludes", "params": None,
                                    "expect": "Syn.S1.helper"}])]
        res = SS.run_batch(st, self.ask(st, ing["page_table"], spec), "alice", "m1")
        ans = self.answers(st, res["runs"])
        notes = {r["note"].split(":")[0] for r, _ in ans}
        occ = {r["occurrence"] for r, _ in ans}
        ctl_ok = all(c["passed"] for r, _ in ans for c in r["controls"])
        PC.check_answer(st, S.output_of(ans[0][0]), "bob")
        status = {row["answer"]: row["claim"] for row in S.derive_status(st)["answers"]}
        note("F10", "one pass answers every question in the batch: one run record each, shared "
                    "batch id, controls evaluated; the status view works on a packed shelf",
             "%d questions, %d run records, batch ids %d, occurrences %d, controls pass %s; claim "
             "after the receipt check: %s" % (len(spec), len(ans), len(notes), len(occ), ctl_ok,
                                              status.get(S.output_of(ans[0][0]))))
        self.assertEqual(len(notes), 1)
        self.assertEqual(len(occ), len(spec))
        self.assertTrue(ctl_ok)
        self.assertEqual(status.get(S.output_of(ans[0][0])), "POINT-CHECKED")

    # ----------------------------------------------------------------- F11
    def test_F11_struct_fields(self):
        data, truth = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        spec = [{"op": "struct_fields", "params": {"struct": s}, "answer_kind": "derived",
                 "expected_rule": "fields named by accessors"} for s in ("Syn.S1", "Syn.Deep.S3")]
        res = SS.run_batch(st, self.ask(st, ing["page_table"], spec), "claude", "test")
        (_, a1), (_, a3) = self.answers(st, res["runs"])
        note("F11", "S1: geo 0, lam 1, what₂ 3 of 4 fields; S3: cols 0, full 2 of 3 fields "
                    "(fields without accessors are absent)",
             "S1 %s; S3 %s" % (a1["result"], a3["result"]))
        self.assertEqual(a1["result"], {"fields": {"geo": 0, "lam": 1, "what₂": 3}, "numFields": 4})
        self.assertEqual(a3["result"], {"fields": {"cols": 0, "full": 2}, "numFields": 3})

    # ----------------------------------------------------------------- F12
    def test_F12_untrusted_tool_refused(self):
        data, _ = Synth.get()
        st = self.shelf()
        ing = self.ingest(st, data)
        fake = st.put(b"import sys\nprint('imported code')\n")
        q = S.make_question(st, fake, "survey", [("export", ing["page_table"])], {}, "derived", "x",
                            [], context=SS.stage3_context("t"))
        try:
            SS.run_batch(st, [q], "claude", "test")
            refused = False
        except S.ShelfError:
            refused = True
        note("F12", "a tool that is not trusted here is never executed", "refused: %s" % refused)
        self.assertTrue(refused)

    # ----------------------------------------------------------------- F13
    def test_F13_serious_test_rehearsal(self):
        """tools/serious_test.py end to end on a synthetic stand-in for the RH export."""
        data, truth = Synth.get()
        src = self.write_zst("rehearsal.ndjson.zst", data) or self.write("rehearsal.ndjson", data)
        owns = sorted({t["struct"] for t in truth["targets"]})
        qs = [{"op": "survey", "params": {}, "answer_kind": "derived", "expected_rule": "c", "controls": []},
              {"op": "duplicate_ids", "params": {}, "answer_kind": "absence", "expected_rule": "n",
               "controls": []}]
        exp = [{"kind": "exact", "value": {"bytes": None, "lines": truth["lines"],
                                           "declarations": truth["declarations"],
                                           "by_kind": truth["by_kind"]}},
               {"kind": "exact", "value": {"duplicate_count": 0, "duplicates": [],
                                           "monotonic": {"ie": True, "il": True, "in": True}}}]
        for t in truth["targets"]:
            qs.append(fq(t, owns))
            exp.append({"kind": "exact", "value": {"opened_in_proof": t["opened_in_proof"],
                                                   "statement_only": t["statement_only"]}})
        qs.append({"op": "struct_fields", "params": {"struct": "Syn.S1"}, "answer_kind": "derived",
                   "expected_rule": "f", "controls": []})
        exp.append({"kind": "record_only", "note": "blind"})
        spec = self.write("spec.json", json.dumps({
            "title": "rehearsal", "source_revision": "synthetic", "questions": qs, "expected": exp,
            "export": {"uncompressed_sha256": truth["sha256"]}}).encode("utf-8"))
        out = os.path.join(self.tmp, "res", "rehearsal")
        store = os.path.join(self.tmp, "rh-shelf")
        tool = os.path.join(REPO, "tools", "serious_test.py")
        cp = subprocess.run([sys.executable, "-I", tool, "--store", store, "--source", src,
                             "--spec", spec, "--contributor", "test", "--machine", "test",
                             "--out", out, "--page-size", "65536", "--need-gb", "0"],
                            capture_output=True)
        report = json.loads(S.read_bytes(out + ".json").decode("utf-8"))
        verdicts = [r["verdict"] for r in report["questions"]]
        forg = report["forgeries_on_real_receipts"]["results"]
        # blind pass
        salts = os.path.join(self.tmp, "private-salts.json")
        cp2 = subprocess.run([sys.executable, "-I", tool, "--store", store, "--blind-spec",
                              out + "-blind-round.json", "--contributor", "test", "--machine", "test",
                              "--out", out + "-blind", "--salts", salts], capture_output=True)
        pub = json.loads(S.read_bytes(out + "-blind.json").decode("utf-8"))
        priv = json.loads(S.read_bytes(salts).decode("utf-8"))
        verified = all(SS.verify_commit(p["commitment"], q["salt"], q["value_sha256"])
                       for p, q in zip(pub["commitments"], priv["entries"]))
        leaked = any("value_sha256" in c or "salt" in c for c in pub["commitments"])
        note("F13", "serious_test.py: exit 0, every expectation MATCH, the struct_fields answer "
                    "RECORDED, forged receipts rejected; the blind pass publishes only commitments, "
                    "which verify with the private salts",
             "exit %d; verdicts %s; forgeries %s; blind pass exit %d, %d commitments, verify %s, "
             "values or salts in public file %s; input %s" % (
                 cp.returncode, sorted(set(verdicts)), {k: v["outcome"] for k, v in forg.items()},
                 cp2.returncode, len(pub["commitments"]), verified, leaked,
                 ".zst" if src.endswith(".zst") else "plain"))
        self.assertEqual(cp.returncode, 0, cp.stderr[-500:])
        self.assertEqual(set(verdicts), {"MATCH", "RECORDED"})
        self.assertTrue(all(v["outcome"] == "reject" for v in forg.values()))
        self.assertEqual(cp2.returncode, 0)
        self.assertTrue(verified)
        self.assertFalse(leaked)


if __name__ == "__main__":
    unittest.main()
