"""Stage 3b tests: id order and defined-before-use (STAGE3B.md, G1-G7).

Every test uses fresh temporary shelves. LEDGER feeds tests/run_stage3b.py,
which writes results/stage3b-results.md.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
import shelf as S                      # noqa: E402
import shelf_stream as SS              # noqa: E402
import make_synth                      # noqa: E402

LEDGER = {}
AWK = shutil.which("awk") or shutil.which("gawk") or shutil.which("mawk")
ORDER_CHECK = os.path.join(REPO, "tools", "order_check.py")
ORDER_AWK = os.path.join(REPO, "tools", "alt", "ordercheck.awk")
ID_AWK = os.path.join(REPO, "tools", "alt", "idcheck.awk")
L4E_EXAMPLE = os.path.join(REPO, "fixtures", "lean4export-example", "Nat.add_succ.ndjson")
OPS = [{"op": "id_order", "params": {}, "answer_kind": "derived", "expected_rule": "x", "controls": []},
       {"op": "defined_before_use", "params": {}, "answer_kind": "absence", "expected_rule": "x",
        "controls": []}]
REF = {k: "in" for k in ("pre", "name", "levelParams", "all", "ctors", "induct", "ctor", "typeName", "param")}
REF.update({k: "il" for k in ("succ", "max", "imax", "sort", "us")})
REF.update({k: "ie" for k in ("type", "value", "body", "fn", "arg", "struct", "expr", "rhs")})


def note(tid, expected, actual):
    LEDGER[tid] = {"expected": expected, "actual": actual}


def dumps(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def third_count(data):
    """References per kind, counted a third way: parse every line as JSON and
    walk it (skipping an mdata line's free-form "data")."""
    n = {"ie": 0, "il": 0, "in": 0}

    def walk(o, parent_key=None):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "data" and parent_key == "mdata":
                    continue
                if k in REF and isinstance(v, int) and not isinstance(v, bool):
                    n[REF[k]] += 1
                elif k in REF and isinstance(v, list) and v and all(isinstance(x, int) for x in v):
                    n[REF[k]] += len(v)
                else:
                    walk(v, k)
        elif isinstance(o, list):
            for x in o:
                walk(x, parent_key)
    for line in data.split(b"\n"):
        if line:
            walk(json.loads(line))
    return n


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="shelf-s3b-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name, data):
        p = os.path.join(self.tmp, name)
        S.write_bytes(p, data)
        return p

    def order_tool(self, data, name="x"):
        """Both questions through the shelf (one pass of order_check.py); values as bytes."""
        st = SS.PackedStore(os.path.join(self.tmp, "st-" + name))
        ing = SS.ingest(st, self.write(name + ".ndjson", data), 65536)
        tool = st.put(S.read_bytes(ORDER_CHECK))
        qs = [S.make_question(st, tool, q["op"], [("export", ing["page_table"])], {}, q["answer_kind"],
                              q["expected_rule"], [], context={"source_revision": "synthetic (tests)", "tool_version": "order_check stage3b", "lean_version": "none"}) for q in OPS]
        res = SS.run_batch(st, qs, "test", "test", trusted_tools=[tool])
        out = []
        for rh in res["runs"]:
            r = st.get_record(rh)
            self.assertEqual(r["status"], "completed", r["note"][-500:])
            out.append(st.get(S.output_of(r, "value")))
        return out

    def awk(self, script, data, name="x"):
        if not AWK:
            return None
        p = self.write(name + "-awk.ndjson", data)
        cp = subprocess.run([AWK, "-f", script, p], capture_output=True, env=dict(os.environ, LC_ALL="C"))
        self.assertEqual(cp.returncode, 0, cp.stderr)
        return cp.stdout.splitlines()


class Stage3b(Base):
    # ------------------------------------------------------------------ G1
    def test_G1_numbering_from_zero(self):
        data, truth = make_synth.build(decls=600, seed=11, first_ie=0)
        first_ie = next(json.loads(l)["ie"] for l in data.split(b"\n") if l.startswith(b'{"ie"') or b'"ie":' in l)
        st = SS.PackedStore(os.path.join(self.tmp, "g1"))
        ing = SS.ingest(st, self.write("g1.ndjson", data), 65536)
        tool = st.put(S.read_bytes(SS.LEAN_STREAM))
        owns = sorted({t["struct"] for t in truth["targets"]})
        spec = [{"op": "duplicate_ids", "params": {}, "answer_kind": "absence", "expected_rule": "x"}]
        spec += [{"op": "field_openings", "params": {"struct": t["struct"], "field": t["field"], "idx": t["idx"],
                                                     "own_structs": owns},
                  "answer_kind": "receipt", "expected_rule": "x"} for t in truth["targets"]]
        res = SS.run_batch(st, SS.make_questions(st, tool, ing["page_table"], spec, "test"), "test", "test")
        vals = []
        for rh in res["runs"]:
            r = st.get_record(rh)
            self.assertEqual(r["status"], "completed", r["note"][-400:])
            vals.append(st.get(S.output_of(r, "value")))
        dup = json.loads(vals[0])
        fields_ok = sum(json.loads(v) == {"opened_in_proof": t["opened_in_proof"],
                                          "statement_only": t["statement_only"]}
                        for v, t in zip(vals[1:], truth["targets"]))
        awk = self.awk(ID_AWK, data, "g1")
        note("G1", "an export numbered like lean4export (expressions from 0): lean_stream.py (fixed) "
                   "reports ids in order and no duplicates; the fixed idcheck.awk prints the same bytes; "
                   "all 12 field answers still equal the truth",
             "first expression id %d; %s; awk identical: %s; fields equal to truth: %d of %d" % (
                 first_ie, dup, (awk[0] == vals[0]) if awk is not None else "awk not found",
                 fields_ok, len(truth["targets"])))
        self.assertEqual(first_ie, 0)
        self.assertEqual(dup, {"duplicate_count": 0, "duplicates": [],
                               "monotonic": {"ie": True, "il": True, "in": True}})
        self.assertEqual(fields_ok, len(truth["targets"]))
        if awk is not None:
            self.assertEqual(awk[0], vals[0])

    # ------------------------------------------------------------------ G2
    def test_G2_clean_export_two_tools(self):
        data, truth = make_synth.build(decls=600, seed=12, first_ie=0)
        io, dbu = self.order_tool(data, "g2")
        a, b = json.loads(io), json.loads(dbu)
        third = third_count(data)
        awk = self.awk(ORDER_AWK, data, "g2")
        note("G2", "clean export numbered from 0: expression ids 0.., name and level ids 1.., all dense "
                   "and in order; no forward reference; no unknown key; references checked equal a "
                   "third count (every line parsed as JSON); ordercheck.awk byte-identical on both answers",
             "ie %s; in %s; il %s; checked %s, third count %s; forward %s; unknown %s; awk identical: %s" % (
                 a["ie"], a["in"], a["il"], b["checked"], third, b["forward"], b["unknown_keys"],
                 ([awk[0], awk[1]] == [io, dbu]) if awk is not None else "awk not found"))
        for k, first in (("ie", 0), ("in", 1), ("il", 1)):
            self.assertEqual((a[k]["first"], a[k]["dense"], a[k]["out_of_order"]), (first, True, 0))
        self.assertEqual(sum(a[k]["count"] for k in ("ie", "il", "in")),
                         truth["lines"] - 1 - truth["declarations"])
        self.assertEqual(b["forward"], {"ie": 0, "il": 0, "in": 0})
        self.assertEqual(b["unknown_keys"], [])
        self.assertEqual(b["checked"], third)
        if awk is not None:
            self.assertEqual([awk[0], awk[1]], [io, dbu])

    # ------------------------------------------------------------------ G3
    def test_G3_forward_references_found(self):
        data, _ = make_synth.build(decls=300, seed=13, first_ie=0)
        lines = data.decode("utf-8").split("\n")[:-1]
        objs = [json.loads(l) for l in lines]
        last_ie = max(o["ie"] for o in objs if "ie" in o)
        last_in = max(o["in"] for o in objs if "in" in o)
        early = len(lines) // 10
        a = next(i for i in range(early, len(lines)) if "app" in objs[i])
        n = next(i for i in range(early, len(lines)) if "str" in objs[i] and objs[i]["in"] < last_in)
        d = next(i for i in range(early, len(lines)) if "thm" in objs[i])
        objs[a]["app"]["fn"] = last_ie
        objs[n]["str"]["pre"] = last_in
        objs[d]["thm"]["value"] = last_ie
        forged = ("\n".join(dumps(o) for o in objs) + "\n").encode("utf-8")
        io, dbu = self.order_tool(forged, "g3")
        b = json.loads(dbu)
        awk = self.awk(ORDER_AWK, forged, "g3")
        want = sorted([[a + 1, "fn", "ie", last_ie], [n + 1, "pre", "in", last_in], [d + 1, "value", "ie", last_ie]])
        note("G3", "three forged references to ids defined later (an expression's child, a name's prefix, "
                   "a theorem's proof root), ids still in order: both tools report exactly those three, "
                   "with the same line numbers",
             "forward %s; examples %s; awk identical: %s" % (
                 b["forward"], b["examples"],
                 (awk[1] == dbu) if awk is not None else "awk not found"))
        self.assertEqual(b["forward"], {"ie": 2, "il": 0, "in": 1})
        self.assertEqual(sorted(b["examples"]), want)
        if awk is not None:
            self.assertEqual([awk[0], awk[1]], [io, dbu])

    # ------------------------------------------------------------------ G4
    def test_G4_swapped_lines(self):
        data, _ = make_synth.build(decls=300, seed=14, first_ie=0)
        lines = data.decode("utf-8").split("\n")[:-1]
        objs = [json.loads(l) for l in lines]
        j = next(i for i in range(len(lines) // 10, len(lines))
                 if "app" in objs[i] and "ie" in objs[i - 1] and objs[i]["app"]["arg"] == objs[i - 1]["ie"]
                 and objs[i]["app"]["fn"] != objs[i]["app"]["arg"])
        lines[j - 1], lines[j] = lines[j], lines[j - 1]
        forged = ("\n".join(lines) + "\n").encode("utf-8")
        io, dbu = self.order_tool(forged, "g4")
        a, b = json.loads(io), json.loads(dbu)
        awk = self.awk(ORDER_AWK, forged, "g4")
        note("G4", "a parent moved above its child (ids now out of order): order_check.py reports the "
                   "forward reference and the out-of-order id; awk agrees on id order and, as its method "
                   "requires, says it cannot decide defined-before-use (\"unknown\") rather than guess",
             "ie order %s, examples %s; forward %s; awk id_order identical: %s; awk forward: %s" % (
                 a["ie"], a["examples"], b["forward"],
                 (awk[0] == io) if awk is not None else "awk not found",
                 json.loads(awk[1])["forward"] if awk is not None else "-"))
        self.assertEqual(b["forward"]["ie"], 1)
        self.assertEqual(a["ie"]["out_of_order"], 1)
        self.assertFalse(a["ie"]["dense"])
        if awk is not None:
            self.assertEqual(awk[0], io)
            self.assertEqual(json.loads(awk[1])["forward"], "unknown")

    # ------------------------------------------------------------------ G5
    def test_G5_mdata_and_unknown_keys(self):
        meta = dumps({"meta": {"exporter": {"name": "test", "version": "0"}, "format": {"version": "3.1.0"},
                               "lean": {"githash": "", "version": ""}}})
        rows = [meta, dumps({"ie": 0, "sort": 0}),
                dumps({"ie": 1, "mdata": {"data": {"name": 77, "type": 99, "x": [5, 6]}, "expr": 0}}),
                dumps({"ie": 2, "sort": 0, "weird": 5}),
                dumps({"in": 1, "str": {"pre": 0, "str": "type"}})]
        data = ("\n".join(rows) + "\n").encode("utf-8")
        io, dbu = self.order_tool(data, "g5")
        b = json.loads(dbu)
        awk = self.awk(ORDER_AWK, data, "g5")
        note("G5", "an mdata line's free-form data (here with keys named like references) is skipped; an "
                   "integer key neither tool knows is reported, by both",
             "checked %s; unknown keys %s; awk identical: %s" % (
                 b["checked"], b["unknown_keys"],
                 ([awk[0], awk[1]] == [io, dbu]) if awk is not None else "awk not found"))
        self.assertEqual(b["checked"], {"ie": 1, "il": 2, "in": 1})
        self.assertEqual(b["unknown_keys"], ["weird"])
        if awk is not None:
            self.assertEqual([awk[0], awk[1]], [io, dbu])

    # ------------------------------------------------------------------ G6
    def test_G6_real_lean4export_output(self):
        if not os.path.exists(L4E_EXAMPLE):
            self.skipTest("fixtures/lean4export-example/Nat.add_succ.ndjson missing")
        data = S.read_bytes(L4E_EXAMPLE)
        io, dbu = self.order_tool(data, "g6")
        a, b = json.loads(io), json.loads(dbu)
        awk = self.awk(ORDER_AWK, data, "g6")
        first_expr_line = next(l for l in data.split(b"\n") if b'"ie":' in l)
        note("G6", "lean4export's own example export (real lean4export output, format 3.0.0): expressions "
                   "numbered from 0, every id dense and in order, everything defined before use, no "
                   "unknown key; both tools agree byte for byte",
             "ie %s; in %s; il %s; forward %s; checked %s; unknown %s; awk identical: %s; its first "
             "expression line: %s" % (
                 a["ie"], a["in"], a["il"], b["forward"], b["checked"], b["unknown_keys"],
                 ([awk[0], awk[1]] == [io, dbu]) if awk is not None else "awk not found",
                 first_expr_line.decode()))
        self.assertEqual(a["ie"]["first"], 0)
        self.assertTrue(all(a[k]["dense"] and a[k]["out_of_order"] == 0 for k in ("ie", "il", "in")))
        self.assertEqual(b["forward"], {"ie": 0, "il": 0, "in": 0})
        self.assertEqual(b["unknown_keys"], [])
        self.assertEqual(b["checked"], third_count(data))
        if awk is not None:
            self.assertEqual([awk[0], awk[1]], [io, dbu])

    # ------------------------------------------------------------------ G7
    def test_G7_order_test_rehearsal(self):
        data, truth = make_synth.build(decls=400, seed=15, first_ie=0)
        src = self.write("rehearsal.ndjson", data)
        spec = json.loads(S.read_bytes(os.path.join(REPO, "questions", "stage3b-order.json")).decode("utf-8"))
        spec["export"]["uncompressed_sha256"] = S.sha256(data)
        spec["derived"]["definition_lines"] = truth["lines"] - 1 - truth["declarations"]
        sp = self.write("spec.json", json.dumps(spec).encode("utf-8"))
        tool = os.path.join(REPO, "tools", "order_test.py")
        store, out = os.path.join(self.tmp, "store"), os.path.join(self.tmp, "out", "rehearsal")
        cp = subprocess.run([sys.executable, "-I", tool, "--store", store, "--spec", sp, "--source", src,
                             "--contributor", "test", "--machine", "test", "--out", out], capture_output=True)
        rep = json.loads(S.read_bytes(out + ".json").decode("utf-8"))
        verdicts = [(q["verdict"], q.get("awk")) for q in rep.get("questions", [])]
        derived = all(c["ok"] for c in rep.get("derived_checks", [])) and bool(rep.get("derived_checks"))
        spec["export"]["uncompressed_sha256"] = "0" * 64
        sp2 = self.write("spec-wrong.json", json.dumps(spec).encode("utf-8"))
        cp2 = subprocess.run([sys.executable, "-I", tool, "--store", store, "--spec", sp2,
                              "--contributor", "test", "--machine", "test", "--out", out + "-wrong"],
                             capture_output=True)
        rep2 = json.loads(S.read_bytes(out + "-wrong.json").decode("utf-8"))
        note("G7", "order_test.py end to end on a synthetic stand-in: exit 0, both answers MATCH the spec, "
                   "awk byte-identical (if awk is installed), derived checks hold; with the wrong export "
                   "hash it stops (exit 2) before answering anything",
             "exit %d; %s; derived checks ok: %s; wrong hash: exit %d, stopped: %s, questions answered: %d" % (
                 cp.returncode, verdicts, derived, cp2.returncode, "stopped" in rep2,
                 len(rep2.get("questions", []))))
        self.assertEqual(cp.returncode, 0, cp.stderr[-800:])
        self.assertTrue(all(v == "MATCH" for v, _ in verdicts) and len(verdicts) == 2)
        if AWK:
            self.assertTrue(all(w == "BYTE-IDENTICAL" for _, w in verdicts))
        self.assertTrue(derived)
        self.assertEqual(cp2.returncode, 2)
        self.assertEqual(len(rep2.get("questions", [])), 0)


if __name__ == "__main__":
    unittest.main()
