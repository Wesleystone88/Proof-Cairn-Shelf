"""Stage 4, steps 1 and 2: the index spec (INDEX.md) and the Python reference builder.

Small exports only: the two Lean-core samples and synthetic exports with known
answers. Every test uses fresh temporary folders. LEDGER feeds
tests/run_stage4.py, which writes results/stage4-results.md.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage3"))
sys.path.insert(0, os.path.join(REPO, "fixtures", "stage4"))
import erratum1 as E1                  # noqa: E402
import index_build as IB               # noqa: E402
import index_read as IR                # noqa: E402
import lean_ops as LO                  # noqa: E402
import lean_stream as LS               # noqa: E402
import make_synth                      # noqa: E402
import shelf_stream as SS              # noqa: E402

LEDGER = {}

# INDEX.md as frozen at its first commit. A changed spec needs a new format name.
INDEX_MD_SHA256 = "61bfd39143afe2cf5a0e2f36cabeff7c6ede5bc32149bf25cd50e555a7828885"

EUCLID = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
TWO = os.path.join(REPO, "samples", "translator", "sample0-two-plus-three", "two_plus_three.ndjson")
EXAMPLE_300 = os.path.join(REPO, "fixtures", "lean4export-example", "Nat.add_succ.ndjson")


def note(tid, expected, actual):
    LEDGER[tid] = {"expected": expected, "actual": actual}


def read(p):
    with open(p, "rb") as f:
        return f.read()


class Synth:
    cache = {}

    @classmethod
    def get(cls, seed=7, decls=1500):
        if (seed, decls) not in cls.cache:
            cls.cache[(seed, decls)] = make_synth.build(decls=decls, seed=seed, first_ie=0)
        return cls.cache[(seed, decls)]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="shelf-s4-")
        self.opened = []

    def tearDown(self):
        for ix in self.opened:
            ix.close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name, data):
        p = os.path.join(self.tmp, name)
        with open(p, "wb") as f:
            f.write(data)
        return p

    def build(self, data=None, path=None, name=None):
        if path is None:
            path = self.write((name or "in") + ".ndjson", data)
        out = os.path.join(self.tmp, "ix-" + (name or os.path.basename(path)))
        fp, header, _ = IB.build(out, export=path)
        return fp, header, out

    def open(self, folder, check=True):
        ix = IR.Index(folder, check=check)
        self.opened.append(ix)
        return ix

    def refused(self, data, name):
        p = self.write(name + ".ndjson", data)
        try:
            IB.build(os.path.join(self.tmp, "ix-" + name), export=p)
        except IB.Refused as e:
            return str(e)
        return None


def inputs():
    """(label, bytes) for every build input."""
    out = [("euclid", read(EUCLID)), ("two_plus_three", read(TWO))]
    for seed, n in ((7, 1500), (11, 3000), (23, 400)):
        out.append(("synthetic seed %d" % seed, Synth.get(seed, n)[0]))
    return out


def independent_counts(data):
    """Counts straight from the text, with json, sharing nothing with the builder."""
    c = {"expr": 0, "name": 1, "level": 1, "decl": 0, "lines": 0}
    by = {}
    for line in data.split(b"\n")[:-1]:
        c["lines"] += 1
        o = json.loads(line)
        if "ie" in o:
            c["expr"] += 1
        elif "in" in o:
            c["name"] += 1
        elif "il" in o:
            c["level"] += 1
        elif "meta" not in o:
            c["decl"] += 1
            k = next(iter(o))
            by[k] = by.get(k, 0) + 1
    return c, dict(sorted(by.items()))


def accessors(exp):
    """(struct, field, idx) for every declaration whose value is lam*.proj on the
    structure it is named under: the fields lean_ops.py can be asked about."""
    out = []
    for kind, d, loc in exp.decls:
        if "value" not in d:
            continue
        e = d["value"]
        while True:
            obj, _ = exp.exprs[e]
            k = LO.expr_kind(obj)
            if k == "lam":
                e = obj["lam"]["body"]
                continue
            if k == "proj":
                full, s = exp.full_name(d["name"]), exp.full_name(obj["proj"]["typeName"])
                if full.startswith(s + ".") and "." not in full[len(s) + 1:]:
                    out.append((s, full[len(s) + 1:], obj["proj"]["idx"]))
            break
    return out


class MemPages:
    """lean_stream's page interface over bytes in memory (one page)."""

    def __init__(self, data):
        self.data, self.pages, self.length, self.random_reads = data, ["mem"], len(data), set()

    def obj(self, h):
        return self.data

    def read(self, off, n):
        return self.data[off:off + n]


def stage3_answers(data, fields):
    """Stage 3's field_openings values, from lean_stream.py itself."""
    batch = [{"op": "field_openings", "params": {"struct": s, "field": f, "idx": i}}
             for s, f, i in fields]
    pages = MemPages(data)
    scan = LS.Scan(batch)
    scan.run(pages)
    return [r["value"] for r in scan.answers(pages)]


class Stage4(Base):
    def test_H1_spec_frozen(self):
        got = hashlib.sha256(read(os.path.join(REPO, "INDEX.md"))).hexdigest()
        note("H1", "INDEX.md is the frozen spec", "sha256 %s" % got)
        self.assertEqual(got, INDEX_MD_SHA256, "INDEX.md changed; a new layout needs pcs-index/2")

    def test_H2_lossless(self):
        rows = []
        for label, data in inputs():
            fp, header, out = self.build(data, name=label.replace(" ", "_"))
            ix = self.open(out)
            buf = []
            sha, n = ix.regen(buf.append)
            same = b"".join(buf) == data
            c, _ = independent_counts(data)
            counts_ok = (header["counts"]["expr"] == c["expr"] and header["counts"]["name"] == c["name"]
                         and header["counts"]["level"] == c["level"]
                         and header["counts"]["decl"] == c["decl"]
                         and header["source"]["lines"] == c["lines"]
                         and header["source"]["sha256"] == hashlib.sha256(data).hexdigest())
            sizes_ok = (os.path.getsize(os.path.join(out, "expr.rows")) == 13 * c["expr"]
                        and os.path.getsize(os.path.join(out, "name.rows")) == 13 * c["name"]
                        and os.path.getsize(os.path.join(out, "decl.rows")) == 25 * c["decl"])
            rows.append((label, same and sha == hashlib.sha256(data).hexdigest(), counts_ok, sizes_ok,
                         header["counts"]["exc"]))
            self.assertTrue(same, label)
            self.assertTrue(counts_ok, label)
            self.assertTrue(sizes_ok, label)
            self.assertEqual(header["counts"]["exc"], 0, label)
        note("H2", "each export rebuilt from its index is byte-identical; counts and file sizes "
                   "equal an independent count; 0 exception lines",
             "; ".join("%s: rebuilt identical %s, counts %s, sizes %s, exceptions %d" % r for r in rows))

    def test_H3_same_bytes_every_way(self):
        data = read(EUCLID)
        fp1, _, _ = self.build(path=EUCLID, name="a")
        fp2, _, _ = self.build(path=EUCLID, name="b")
        fps = []
        for ps in (512, 4096, 65536):
            st = SS.PackedStore(os.path.join(self.tmp, "shelf%d" % ps))
            ing = SS.ingest(st, EUCLID, ps)
            out = os.path.join(self.tmp, "ix-store%d" % ps)
            fp, _, _ = IB.build(out, store=st.root, pages=ing["page_table"])
            fps.append(fp)
        synth = Synth.get()[0]
        s1, _, _ = self.build(synth, name="s1")
        s2, _, _ = self.build(synth, name="s2")
        ok = fp1 == fp2 == fps[0] == fps[1] == fps[2] and s1 == s2
        note("H3", "the same export always gives the same fingerprint: twice from the file, and "
                   "from shelf pages of 512, 4096 and 65536 bytes (lines split across pages)",
             "Euclid: file %s, again %s, pages %s; synthetic twice: %s" % (
                 fp1[:16], "same" if fp2 == fp1 else "DIFFERENT",
                 ", ".join("same" if f == fp1 else "DIFFERENT" for f in fps),
                 "same" if s1 == s2 else "DIFFERENT"))
        self.assertTrue(ok)
        self.assertEqual(len(data), self.open(os.path.join(self.tmp, "ix-a")).source["bytes"])

    def test_H4_field_answers(self):
        # synthetic: the generator's own truth
        data, truth = Synth.get()
        _, _, out = self.build(data, name="synth")
        ix = self.open(out)
        owns = sorted({t["struct"] for t in truth["targets"]})
        qs = [{"struct": t["struct"], "field": t["field"], "idx": t["idx"], "own_structs": owns}
              for t in truth["targets"]]
        got = ix.field_openings(qs)
        truth_ok = sum(g == {"opened_in_proof": t["opened_in_proof"],
                             "statement_only": t["statement_only"]}
                       for g, t in zip(got, truth["targets"]))
        # Euclid and synthetic: lean_stream.py, the stage 3 tool whose answers the real-export
        # regression must match, for every field that has an accessor
        ls_ok, ls_n = 0, 0
        for label, blob in (("euclid", read(EUCLID)), ("synthetic", data)):
            fields = accessors(LO.Export(blob))
            _, _, out2 = self.build(blob, name="ls-" + label)
            got2 = self.open(out2).field_openings(
                [{"struct": s, "field": f, "idx": i} for s, f, i in fields])
            want2 = stage3_answers(blob, fields)
            ls_n += len(fields)
            ls_ok += sum(g == w for g, w in zip(got2, want2))
        note("H4", "field answers from the index equal the synthetic generator's truth (12 fields, "
                   "with structures, recursor rules, deep chains, no-accessor fields) and stage 3's "
                   "lean_stream.py for every field that has an accessor in Euclid and the synthetic "
                   "export", "truth %d/%d; lean_stream %d/%d" % (truth_ok, len(qs), ls_ok, ls_n))
        self.assertEqual(truth_ok, len(qs))
        self.assertEqual(ls_ok, ls_n)
        self.assertGreater(ls_n, 15)

    def test_H5_survey(self):
        rows = []
        for label, data in inputs():
            _, _, out = self.build(data, name="sv-" + label.replace(" ", "_"))
            sv = self.open(out).survey()
            c, by = independent_counts(data)
            ok = sv == {"by_kind": by, "bytes": len(data), "declarations": c["decl"],
                        "lines": c["lines"]}
            rows.append("%s %s" % (label, "equal" if ok else "DIFFERENT"))
            self.assertTrue(ok, label)
        note("H5", "the survey answer from the index (stage 3's survey shape) equals an independent "
                   "count", "; ".join(rows))

    def test_H6_line_positions(self):
        data = read(EUCLID)
        _, _, out = self.build(path=EUCLID, name="lp")
        ix = self.open(out)
        starts, off = [], 0
        for line in data.split(b"\n")[:-1]:
            starts.append((off, line))
            off += len(line) + 1
        L = len(starts)
        picks = sorted(set([0, 1, 4095, 4096, 4097, 8191, 8192, L - 2, L - 1] + list(range(0, L, 97))))
        bad = [k for k in picks if ix.line_at(k) != starts[k]]
        note("H6", "the byte offset and exact bytes of a line come from the index alone "
                   "(linepos plus rebuilt lines), including lines either side of the 4096 steps",
             "%d lines checked, %d wrong" % (len(picks), len(bad)))
        self.assertEqual(bad, [])

    def test_H7_refusals(self):
        data = Synth.get(23, 400)[0]
        lines = data.split(b"\n")[:-1]

        def j(ls):
            return b"\n".join(ls) + b"\n"

        e = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"app"'))
        ie = json.loads(lines[e])["ie"]
        cases = [
            ("R1: lean4export 3.0.0 example", read(EXAMPLE_300), "R1"),
            ("R1: a second meta line", j(lines + [lines[0]]), "R1"),
            ("R2: no final newline", data[:-1], "R2"),
            ("R2: an empty line", j(lines[:5] + [b""] + lines[5:]), "R2"),
            ("R3: unknown expression kind", j(lines[:e] + [b'{"fvar":1,"ie":%d}' % ie] + lines[e + 1:]),
             "R3"),
            ("R3: an extra key", j(lines[:e] + [lines[e].replace(b'"fn"', b'"x":1,"fn"')] + lines[e + 1:]),
             "R3"),
            ("R3: true where a number belongs",
             j(lines[:e] + [b'{"bvar":true,"ie":%d}' % ie] + lines[e + 1:]), "R3"),
            ("R3: a declaration with a missing key",
             j([ln.replace(b'"levelParams":[],', b"", 1) if ln.startswith(b'{"thm"') else ln
                for ln in lines]), "R3"),
            ("R4: expressions numbered from 1", make_synth.build(decls=50, seed=3, first_ie=1)[0], "R4"),
            ("R4: an id defined twice", make_synth.build(decls=50, seed=3, first_ie=0, forge_dup=True)[0],
             "R4"),
            ("R5: a number too big for 4 bytes",
             j(lines[:e] + [b'{"bvar":4294967296,"ie":%d}' % ie] + lines[e + 1:]), "R5"),
        ]
        rows, ok = [], 0
        for k, (label, d, rule) in enumerate(cases):
            why = self.refused(d, "r%d" % k)
            good = why is not None and rule in why
            ok += good
            rows.append("%s: %s" % (label, ("refused (%s)" % why) if why else "ACCEPTED"))
        # an index folder that is not empty is refused too
        p = self.write("x.ndjson", data)
        busy = os.path.join(self.tmp, "busy")
        os.makedirs(busy)
        self.write("busy/keep.txt", b"x")
        try:
            IB.build(busy, export=p)
            busy_ok = False
        except IB.Refused:
            busy_ok = True
        note("H7", "every broken input is refused with the rule it breaks, naming the line; a "
                   "non-empty output folder is refused",
             "%d/%d refused correctly; non-empty folder refused: %s. %s" % (
                 ok, len(cases), busy_ok, " | ".join(rows)))
        self.assertEqual(ok, len(cases))
        self.assertTrue(busy_ok)

    def test_H8_exceptions_keep_it_exact(self):
        data = read(EUCLID)
        lines = data.split(b"\n")[:-1]
        e = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"app"'))
        n = next(k for k, ln in enumerate(lines) if ln.startswith(b'{"in"') and b'"str":"Nat"' in ln)
        o = json.loads(lines[e])
        lines2 = list(lines)
        lines2[e] = b'{"ie":%d,"app":{"fn":%d,"arg":%d}}' % (o["ie"], o["app"]["fn"], o["app"]["arg"])
        lines2[n] = lines[n].replace(b'"Nat"', b'"\\u004eat"')
        odd = b"\n".join(lines2) + b"\n"
        _, header, out = self.build(odd, name="odd")
        ix = self.open(out)
        buf = []
        ix.regen(buf.append)
        same = b"".join(buf) == odd
        _, _, out_plain = self.build(path=EUCLID, name="plain")
        plain = self.open(out_plain)
        fields = accessors(LO.Export(data))
        qs = [{"struct": s, "field": f, "idx": i} for s, f, i in fields]
        answers_same = ix.field_openings(qs) == plain.field_openings(qs)
        note("H8", "two lines written in a non-canonical way (keys reordered; an escaped letter) "
                   "become 2 exception lines, the rebuild is still byte-identical, and every field "
                   "answer is unchanged",
             "exceptions %d; rebuilt identical %s; answers unchanged %s" % (
                 header["counts"]["exc"], same, answers_same))
        self.assertEqual(header["counts"]["exc"], 2)
        self.assertTrue(same)
        self.assertTrue(answers_same)

    def test_H9_tampering_caught(self):
        _, _, out = self.build(path=TWO, name="t")
        p = os.path.join(out, "expr.rows")
        b = bytearray(read(p))
        b[20] ^= 1
        with open(p, "wb") as f:
            f.write(b)
        try:
            IR.Index(out)
            caught = None
        except IR.BadIndex as e:
            caught = str(e)
        _, _, out2 = self.build(path=TWO, name="t2")
        os.rename(os.path.join(out2, "MANIFEST.json"), os.path.join(out2, "MANIFEST.old"))
        try:
            IR.Index(out2)
            caught2 = None
        except IR.BadIndex as e:
            caught2 = str(e)
        note("H9", "a changed byte in any index file is caught against MANIFEST.json; an index "
                   "with no MANIFEST.json is treated as incomplete",
             "flipped bit: %s; no manifest: %s" % (caught, caught2))
        self.assertIsNotNone(caught)
        self.assertIn("expr.rows", caught)
        self.assertIsNotNone(caught2)

    def test_H10_erratum_1(self):
        """INDEX-ERRATA.md: the six probes, other places the rules apply, near misses."""
        def rule_of(why):
            m = re.search(r"\bR[1-5]\b", why or "")
            return m.group(0) if m else None

        rows, wrong = [], []
        for k, (label, data, rule) in enumerate(E1.SIX + E1.MORE):
            why = self.refused(data, "e%d" % k)
            if rule_of(why) != rule:
                wrong.append((label, why))
            if k < len(E1.SIX):
                rows.append("%s: %s" % (label, why or "ACCEPTED"))
        built = 0
        for k, (label, data) in enumerate(E1.STILL_BUILDS):
            why = self.refused(data, "ok%d" % k)
            built += why is None
            if why is not None:
                wrong.append((label, why))
        refusals = E1.SIX + E1.MORE
        right = len(refusals) - sum(label in dict(wrong) for label, _, _ in refusals)
        note("H10", "erratum 1: each of the six probes, and every other listed place, is refused "
                    "under its rule; near misses still build",
             "%d of %d refusal cases and %d of %d near misses as expected. %s" % (
                 right, len(refusals), built, len(E1.STILL_BUILDS), " | ".join(rows)))
        self.assertEqual(wrong, [])


if __name__ == "__main__":
    unittest.main()
