#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 4: the real export through the reference builder.
Pre-registered in questions/stage4-real.json (written before the run).

    python -I tools/stage4_real.py --dry-run
    python -I tools/stage4_real.py --store D:/rh-shelf --index D:/rh-index-pcs1 \
        --machine timmy-pc-windows --out results/stage4-real

--dry-run builds the Euclid sample through a temporary shelf and checks every
step in seconds; run it first. The real run:
  1. checks the spec, the stage-3 answers file and the stored export are the ones
     pre-registered, and that there is room (20 GB on the index drive, 25 GB on C:);
  2. builds the index from the shelf pages stage 3 already stored;
  3. re-reads every index file against MANIFEST.json;
  4. compares counts and file sizes with the expectations;
  5. rebuilds the whole export from the index and compares its SHA-256;
  6. answers the survey and stage 3's 32 field questions from the index and
     compares each value's SHA-256 with stage 3's.
It never computes the 45 blind-round questions. The report is rewritten after
every step, so a run that dies part-way still leaves a record.

Exit code: 0 if every expectation held, 1 if any did not, 2 if it stopped.
"""
import argparse
import hashlib
import json
import os
import platform
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import index_build as IB  # noqa: E402
import index_read as IR   # noqa: E402

SPEC = os.path.join(REPO, "questions", "stage4-real.json")
GB = 10 ** 9


def canon(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(8 << 20)
            if not b:
                return h.hexdigest()
            h.update(b)


def log(msg):
    sys.stderr.write("[%s] %s\n" % (time.strftime("%H:%M:%S"), msg))
    sys.stderr.flush()


class Report:
    def __init__(self, out, header):
        self.out, self.r = out, dict(header, steps=[], result="running")

    def step(self, name, expected, actual, ok=None, seconds=None):
        verdict = "INFO" if ok is None else ("MATCH" if ok else "MISMATCH")
        self.r["steps"].append({"step": name, "expected": expected, "actual": actual,
                                "result": verdict, "seconds": seconds})
        log("%s: %s" % (name, verdict if ok is not None else actual))
        self.save()
        return ok

    def save(self):
        if not self.out:
            return
        os.makedirs(os.path.dirname(os.path.abspath(self.out)), exist_ok=True)
        with open(self.out + ".json", "wb") as f:
            f.write(json.dumps(self.r, indent=1, ensure_ascii=False).encode("utf-8") + b"\n")
        L = ["# Stage 4: the real export through the Python reference builder", "",
             "| | |", "|---|---|"]
        for k in ("run_by", "machine", "started_utc", "spec", "index_folder", "fingerprint",
                  "seconds_total", "result"):
            if k in self.r:
                v = self.r[k]
                L.append("| %s | %s |" % (k.replace("_", " ").capitalize(),
                                          "**%s**" % v if k in ("result", "fingerprint") else
                                          (json.dumps(v) if isinstance(v, (dict, list)) else v)))
        L += ["", "| Step | Expected | Actual | Result | Seconds |", "|---|---|---|---|---|"]
        for s in self.r["steps"]:
            e = s["expected"] if isinstance(s["expected"], str) else json.dumps(s["expected"])
            a = s["actual"] if isinstance(s["actual"], str) else json.dumps(s["actual"])
            L.append("| %s | %s | %s | **%s** | %s |" % (
                s["step"], e.replace("|", "/"), a.replace("|", "/"), s["result"],
                "" if s["seconds"] is None else s["seconds"]))
        if self.r.get("stopped"):
            L += ["", "**Stopped:** %s" % self.r["stopped"]]
        L += ["", "Full details: `%s.json`." % os.path.basename(self.out)]
        with open(self.out + ".md", "wb") as f:
            f.write(("\n".join(L) + "\n").encode("utf-8"))


def check_index(rep, ix, spec, t0):
    """Steps 3-6 on an open index. Returns the number of mismatches."""
    bad = 0
    exp = spec["expect"]
    c = ix.counts
    got = {k: c[k] for k in exp["counts"]}
    bad += not rep.step("counts", exp["counts"], got, got == exp["counts"])
    sizes = {k: ix.manifest["files"][k]["bytes"] for k in exp["file_bytes"]}
    bad += not rep.step("fixed file sizes", exp["file_bytes"], sizes, sizes == exp["file_bytes"])
    rep.step("other file sizes", "measured, not predicted",
             {k: v["bytes"] for k, v in sorted(ix.manifest["files"].items())
              if k not in exp["file_bytes"]})
    bad += not rep.step("exception lines", exp["exceptions"], c["exc"], c["exc"] == exp["exceptions"])
    t = time.time()
    sha, n = ix.regen(lambda b: None, progress=log)
    bad += not rep.step("rebuilt export", {"sha256": exp["rebuilt_sha256"],
                                           "bytes": exp["rebuilt_bytes"]},
                        {"sha256": sha, "bytes": n},
                        sha == exp["rebuilt_sha256"] and n == exp["rebuilt_bytes"],
                        round(time.time() - t, 1))
    return bad


def regression(rep, ix, stage3):
    bad = 0
    survey = [q for q in stage3["questions"] if q["op"] == "survey"][0]
    t = time.time()
    v = ix.survey()
    vs = hashlib.sha256(canon(v)).hexdigest()
    bad += not rep.step("survey from the index", survey["value_sha256"], vs,
                        vs == survey["value_sha256"], round(time.time() - t, 1))
    fq = [q for q in stage3["questions"] if q["op"] == "field_openings"]
    t = time.time()
    answers = ix.field_openings([dict(q["params"]) for q in fq], progress=log)
    secs = round(time.time() - t, 1)
    rows, n_ok = [], 0
    for q, a in zip(fq, answers):
        h = hashlib.sha256(canon(a)).hexdigest()
        ok = h == q["value_sha256"]
        n_ok += ok
        rows.append({"n": q["n"], "struct": q["params"]["struct"], "field": q["params"]["field"],
                     "value_sha256": h, "stage3": q["value_sha256"], "match": ok})
    rep.r["field_answers"] = rows
    bad += not rep.step("%d stage-3 field answers from the index" % len(fq),
                        "every value SHA-256 equals stage 3's",
                        "%d of %d equal (one sweep for all)" % (n_ok, len(fq)),
                        n_ok == len(fq), secs)
    return bad


def dry_run():
    """The whole flow on the Euclid sample, in a temporary folder."""
    import shelf_stream as SS
    import lean_ops as LO
    import lean_stream as LS
    tmp = tempfile.mkdtemp(prefix="shelf-s4-dry-")
    try:
        src = os.path.join(REPO, "samples", "translator", "euclid-cone.ndjson")
        with open(src, "rb") as f:
            data = f.read()
        st = SS.PackedStore(os.path.join(tmp, "shelf"))
        ing = SS.ingest(st, src, 65536)
        rep = Report(None, {})
        IB.build(os.path.join(tmp, "ix"), store=st.root, pages=ing["page_table"])
        ix = IR.Index(os.path.join(tmp, "ix"))
        lines = data.split(b"\n")[:-1]
        n_expr = sum(1 for x in lines if "ie" in json.loads(x))
        fake = {"expect": {"counts": {"expr": n_expr}, "file_bytes": {}, "exceptions": 0,
                           "rebuilt_sha256": hashlib.sha256(data).hexdigest(),
                           "rebuilt_bytes": len(data)}}
        bad = check_index(rep, ix, fake, time.time())

        class Mem:
            pages, length, random_reads = ["m"], len(data), set()

            def obj(self, h):
                return data

            def read(self, off, n):
                return data[off:off + n]

        exp = LO.Export(data)
        qs = []
        for kind, d, loc in exp.decls:
            if "value" in d and len(qs) < 3:
                obj, _ = exp.exprs[d["value"]]
                e = d["value"]
                while LO.expr_kind(exp.exprs[e][0]) == "lam":
                    e = exp.exprs[e][0]["lam"]["body"]
                o = exp.exprs[e][0]
                if LO.expr_kind(o) == "proj":
                    full, s = exp.full_name(d["name"]), exp.full_name(o["proj"]["typeName"])
                    if full.startswith(s + "."):
                        qs.append({"op": "field_openings", "value_sha256": None, "n": len(qs),
                                   "params": {"struct": s, "field": full[len(s) + 1:],
                                              "idx": o["proj"]["idx"]}})
        scan = LS.Scan([{"op": "field_openings", "params": q["params"]} for q in qs])
        m = Mem()
        scan.run(m)
        for q, r in zip(qs, scan.answers(m)):
            q["value_sha256"] = hashlib.sha256(canon(r["value"])).hexdigest()
        survey = {"op": "survey", "value_sha256": hashlib.sha256(canon(
            {"by_kind": ix.survey()["by_kind"], "bytes": len(data), "declarations": ix.counts["decl"],
             "lines": len(lines)})).hexdigest()}
        bad += regression(rep, ix, {"questions": [survey] + qs})
        ix.close()
        print("DRY RUN %s: %d steps, %d mismatches (%d field questions checked against "
              "lean_stream.py)" % ("PASSED" if not bad else "FAILED", len(rep.r["steps"]), bad,
                                    len(qs)))
        return 0 if not bad and len(qs) == 3 else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--store")
    ap.add_argument("--index")
    ap.add_argument("--machine", default=platform.node())
    ap.add_argument("--run-by", default="timmy")
    ap.add_argument("--out", default=os.path.join(REPO, "results", "stage4-real"))
    ap.add_argument("--stage3", default=os.path.join(REPO, "results", "stage3-rh.json"))
    ap.add_argument("--spec", default=SPEC, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.dry_run:
        return dry_run()
    if not (a.store and a.index):
        ap.error("give --store and --index (or --dry-run)")
    t0 = time.time()
    with open(a.spec, "rb") as f:
        spec = json.loads(f.read().decode("utf-8"))
    rep = Report(a.out, {"run_by": a.run_by, "machine": a.machine,
                         "python": platform.python_version(),
                         "started_utc": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
                         "spec": {"path": os.path.relpath(a.spec, REPO).replace(os.sep, "/"),
                                  "sha256": sha_file(a.spec)},
                         "index_folder": a.index})

    def stop(why):
        rep.r["stopped"], rep.r["result"] = why, "stopped"
        rep.r["seconds_total"] = round(time.time() - t0, 1)
        rep.save()
        log("STOPPED: " + why)
        return 2

    # 1. the pre-registered inputs, and room
    if sha_file(os.path.join(REPO, "INDEX.md")) != spec["spec"]["sha256"]:
        return stop("INDEX.md is not the pre-registered spec")
    if not os.path.exists(a.stage3) or sha_file(a.stage3) != spec["regression"]["from"]["sha256"]:
        return stop("results/stage3-rh.json is missing or not the pre-registered file")
    with open(a.stage3, "rb") as f:
        stage3 = json.loads(f.read().decode("utf-8"))
    ing_path = os.path.join(a.store, "ingest.json")
    if not os.path.exists(ing_path):
        return stop("no ingest.json in %s: this store holds no ingested export" % a.store)
    with open(ing_path, "rb") as f:
        ing = json.loads(f.read().decode("utf-8"))
    ex = spec["export"]
    if ing.get("sha256") != ex["uncompressed_sha256"] or ing.get("page_table") != ex["page_table"]:
        return stop("the stored export is not the published one; nothing was run")
    if os.path.exists(a.index) and os.listdir(a.index):
        return stop("%s already holds files; give a new folder" % a.index)
    probe = os.path.dirname(os.path.abspath(a.index)) or "."
    free = shutil.disk_usage(probe).free
    need = {"index drive free": [free, 20 * GB]}
    if os.name == "nt":
        sysdrive = os.environ.get("SystemDrive", "C:") + "\\"
        need["C: free"] = [shutil.disk_usage(sysdrive).free, 25 * GB]
    rep.step("preflight", "spec, stage-3 answers and stored export are the pre-registered ones; "
             "at least 20 GB free for the index and 25 GB on C:",
             {k: "%.1f GB free (need %d)" % (v[0] / GB, v[1] // GB) for k, v in need.items()},
             all(v[0] >= v[1] for v in need.values()))
    if not all(v[0] >= v[1] for v in need.values()):
        return stop("not enough free disk space")

    # 2. build
    log("building the index from %d pages into %s ..." % (ing.get("pages", 0), a.index))
    t = time.time()
    try:
        fp, header, secs = IB.build(a.index, store=a.store, pages=ex["page_table"], progress=True)
    except IB.Refused as e:
        rep.step("build", spec["expect"]["builds"], "REFUSED: %s" % e, False,
                 round(time.time() - t, 1))
        return stop("the builder refused the export: %s" % e)
    rep.r["fingerprint"] = fp
    rep.step("build", spec["expect"]["builds"], "index %s" % fp, True, round(secs, 1))

    # 3. verify from disk
    t = time.time()
    try:
        ix = IR.Index(a.index, check=True)
    except IR.BadIndex as e:
        rep.step("verify", spec["expect"]["verify"], "BAD: %s" % e, False, round(time.time() - t, 1))
        return stop("the index does not verify")
    rep.step("verify", spec["expect"]["verify"], "all %d files match" % len(IR.FILES), True,
             round(time.time() - t, 1))

    # 4-6
    bad = check_index(rep, ix, spec, t0)
    bad += regression(rep, ix, stage3)
    ix.close()
    with open(os.path.join(a.index, "BUILD.json"), "rb") as f:
        rep.r["build_record"] = json.loads(f.read().decode("utf-8"))
    rep.r["seconds_total"] = round(time.time() - t0, 1)
    rep.r["result"] = "every expectation held" if not bad else "%d expectation(s) did not hold" % bad
    rep.save()
    log(rep.r["result"])
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
