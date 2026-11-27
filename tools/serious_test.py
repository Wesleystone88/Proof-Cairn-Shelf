#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 3: run the serious test on the real export, end to end.

Pass 1 (the test itself):
    python -I tools/serious_test.py --store D:/rh-shelf --source D:/rh-data/solution.ndjson.zst \
        --spec questions/stage3-rh.json --contributor timmy --machine timmy-pc-windows \
        --out results/stage3-rh [--awk-result results/stage3-rh-awk.json]

  1. preflight (disk space, Python, how the .zst will be read)
  2. ingest the export into fingerprinted pages (skipped if this store already
     holds it), and STOP unless its SHA-256 equals the published one
  3. ask every question in the spec, answer them all in ONE pass
  4. compare each answer with the expectation written in the spec before the run
  5. point-check every breadcrumb receipt, and show that forged receipts on
     real data are rejected
  6. write OUT.json (everything, machine-readable) and OUT.md (summary), and a
     blind-round spec built from the struct_fields answers

Pass 2 (our side of a blind round; see OUTSIDER.md):
    python -I tools/serious_test.py --store D:/rh-shelf --blind-spec results/stage3-rh-blind-round.json \
        --contributor timmy --machine timmy-pc-windows --out results/blind-round-1 \
        --salts PRIVATE_SALTS.json
  publishes only SALTED COMMITMENTS to each answer's value hash. The values stay
  in the local store; the salts go to a private file outside the repository.

Exit code: 0 if every exact expectation held and every receipt check accepted.
"""
import argparse
import copy
import json
import os
import platform
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shelf as S            # noqa: E402
import shelf_stream as SS    # noqa: E402
import path_check as PC      # noqa: E402


def dump(path, obj):
    S.write_bytes(path, (json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))


def preflight(store_root, need_gb):
    os.makedirs(store_root, exist_ok=True)
    free = shutil.disk_usage(store_root).free / 1e9
    try:
        import zstandard  # noqa: F401
        reader = "zstandard module"
    except ImportError:
        reader = "zstd command" if shutil.which("zstd") else "NONE"
    return {"free_gb": round(free, 1), "need_gb": need_gb, "python": platform.python_version(),
            "os": "%s %s" % (platform.system(), platform.release()), "zst_reader": reader}


def compare(exp, value):
    k = exp["kind"]
    if k == "record_only":
        return "RECORDED", None
    if k == "exact":
        want = exp["value"]
        if isinstance(want, dict) and isinstance(value, dict):
            want = {kk: (value.get(kk) if vv is None else vv) for kk, vv in want.items()}
        return ("MATCH" if S.canon(want) == S.canon(value) else "MISMATCH"), want
    if k == "union":
        got = sorted(set(value["opened_in_proof"]) | set(value["statement_only"]))
        ok_union = got == exp["union"]
        ok_split = value == exp.get("split_expected", value)
        return ("MATCH" if ok_union else "MISMATCH") + ("" if ok_split else " (union matches; "
                                                         "proof/statement split differs)"), exp["union"]
    return "UNKNOWN", None


def forgeries(st, answer_hash):
    """Two forged versions of a real receipt; both must be rejected."""
    a = st.get_record(answer_hash)
    if not a["receipts"]:
        return {}
    longest = [r for r in a["receipts"] if sum(1 for l in r["lines"] if l["role"] == "expr") >= 3]
    r0 = longest[0] if longest else a["receipts"][0]
    out = {}
    r = copy.deepcopy(r0)
    r["decl"] = r["decl"] + "_forged"
    b = copy.deepcopy(a)
    b["receipts"] = [r]
    b["result"] = {"opened_in_proof": [r["decl"]] if r["where"] == "value" else [],
                   "statement_only": [r["decl"]] if r["where"] == "type" else []}
    out["renamed declaration"] = st.put_record(b)
    ex = [i for i, l in enumerate(r0["lines"]) if l["role"] == "expr"]
    if len(ex) >= 3:
        r = copy.deepcopy(r0)
        del r["lines"][ex[1]]
        b = copy.deepcopy(a)
        b["receipts"] = [r]
        b["result"] = {"opened_in_proof": [r["decl"]] if r["where"] == "value" else [],
                       "statement_only": [r["decl"]] if r["where"] == "type" else []}
        out["dropped crumb"] = st.put_record(b)
    res = {}
    for k, h in out.items():
        c = st.get_record(PC.check_answer(st, h, "forgery-check"))
        why = [d.get("why") for d in c["details"] if not d["ok"]]
        res[k] = {"outcome": c["outcome"], "why": why[0] if why else None}
    return res


def pass1(a):
    t_start = time.time()
    report = {"started_utc": S.today_utc(), "contributor": a.contributor, "machine": a.machine}
    spec = json.loads(S.read_bytes(a.spec).decode("utf-8"))
    report["title"] = spec.get("title", "Proof-Cairn-Shelf stage 3")
    report["spec"] = {"path": a.spec, "sha256": S.sha256(S.read_bytes(a.spec))}
    report["preflight"] = preflight(a.store, a.need_gb)
    pf = report["preflight"]
    if pf["free_gb"] < a.need_gb and not os.path.exists(os.path.join(a.store, "ingest.json")):
        report["stopped"] = "not enough free disk: %.1f GB free, %d GB needed" % (pf["free_gb"], a.need_gb)
        return report, 2
    st = SS.PackedStore(a.store)
    state = os.path.join(a.store, "ingest.json")
    if os.path.exists(state):
        ing = json.loads(S.read_bytes(state).decode("utf-8"))
        ing["reused"] = True
    else:
        if pf["zst_reader"] == "NONE" and a.source.endswith(".zst"):
            report["stopped"] = "no way to read .zst: pip install zstandard, or put zstd on PATH"
            return report, 2
        ing = SS.ingest(st, a.source, a.page_size, a.contributor,
                        note="published uncompressed sha256 %s" % spec["export"]["uncompressed_sha256"],
                        progress=True)
        dump(state, ing)
    report["ingest"] = ing
    if ing["sha256"] != spec["export"]["uncompressed_sha256"]:
        report["stopped"] = "the ingested bytes do not match the published SHA-256; nothing else was run"
        return report, 2
    tool = st.put(S.read_bytes(SS.LEAN_STREAM))
    qs = SS.make_questions(st, tool, ing["page_table"], spec["questions"], spec["source_revision"])
    sys.stderr.write("ingest ok; running %d questions in one pass...\n" % len(qs))
    batch = SS.run_batch(st, qs, a.contributor, a.machine)
    report["batch"] = {k: batch[k] for k in ("batch", "seconds", "stats")}
    rows, all_ok = [], True
    awk_bytes = S.read_bytes(a.awk_result) if a.awk_result and os.path.exists(a.awk_result) else None
    for i, (q, exp, qh, rh) in enumerate(zip(spec["questions"], spec["expected"], qs, batch["runs"])):
        run = st.get_record(rh)
        row = {"n": i, "op": q["op"], "params": q["params"], "question": qh, "run": rh,
               "status": run["status"], "controls": [(c["name"], c["passed"]) for c in run["controls"]]}
        if run["status"] != "completed":
            row["verdict"] = "NO ANSWER (%s)" % run["note"]
            all_ok = False
            rows.append(row)
            continue
        ah = S.output_of(run)
        ans = st.get_record(ah)
        row.update({"answer": ah, "value_sha256": S.output_of(run, "value"), "value": ans["result"]})
        verdict, want = compare(exp, ans["result"])
        row["verdict"] = verdict
        row["expected_source"] = exp.get("source") or exp.get("note")
        if verdict.startswith("MISMATCH"):
            all_ok = False
            row["expected"] = want
        if not all(c["passed"] for c in run["controls"]):
            all_ok = False
            row["verdict"] += "; A CONTROL FAILED"
        if q["op"] == "duplicate_ids" and awk_bytes is not None:
            vb = st.get(row["value_sha256"])
            row["awk"] = "BYTE-IDENTICAL" if awk_bytes.strip() == vb else "DIFFERENT: %s" % awk_bytes[:200]
        if q["op"] == "field_openings":
            c = st.get_record(PC.check_answer(st, ah, a.contributor))
            row["receipt_check"] = {"outcome": c["outcome"], **{k: c["reads"][k] for k in (
                "receipts", "lines_in_receipts", "pages_read", "pages_total")}}
            if c["outcome"] != "accept":
                all_ok = False
                row["receipt_check"]["problems"] = [d for d in c["details"] if not d["ok"]][:5]
        rows.append(row)
    report["questions"] = rows
    # forged receipts on real data: use the field answer with the most receipts
    fields = [r for r in rows if r["op"] == "field_openings" and r.get("answer")]
    if fields:
        best = max(fields, key=lambda r: r.get("receipt_check", {}).get("receipts", 0))
        report["forgeries_on_real_receipts"] = {"field": best["params"], "results": forgeries(st, best["answer"])}
        if any(v["outcome"] != "reject" for v in report["forgeries_on_real_receipts"]["results"].values()):
            all_ok = False
    # blind-round spec from struct_fields answers
    blind = []
    for r in rows:
        if r["op"] == "struct_fields" and r.get("value"):
            for fname, idx in sorted(r["value"]["fields"].items(), key=lambda kv: kv[1]):
                blind.append({"op": "field_openings",
                              "params": {"struct": r["params"]["struct"], "field": fname, "idx": idx},
                              "answer_kind": "receipt",
                              "expected_rule": "declarations outside the structure whose proof or "
                                               "statement opens the field (blind round 1)",
                              "controls": []})
    report["blind_round_questions"] = len(blind)
    report["seconds_total"] = round(time.time() - t_start, 1)
    report["all_expectations_held"] = all_ok
    return report, (0 if all_ok else 1), blind, spec


def write_md(path, report):
    L = ["# %s" % report.get("title", "Proof-Cairn-Shelf stage 3"), ""]
    if "stopped" in report:
        L += ["**STOPPED:** %s" % report["stopped"], ""]
    pf = report.get("preflight", {})
    ing = report.get("ingest", {})
    L += ["| | |", "|---|---|",
          "| Run by | %s on `%s` (%s, Python %s) |" % (report.get("contributor"), report.get("machine"),
                                                     pf.get("os"), pf.get("python")),
          "| Spec | `%s` sha256 `%s` |" % (report["spec"]["path"], report["spec"]["sha256"])]
    if ing:
        L += ["| Ingest | %s bytes, %s lines, %s pages of %s bytes, %s s (%s)%s |" % (
            ing.get("bytes"), ing.get("lines"), ing.get("pages"), ing.get("page_size"),
            ing.get("seconds"), ing.get("reader"), "; reused" if ing.get("reused") else ""),
              "| Payload SHA-256 | `%s` (published value: %s) |" % (
                  ing.get("sha256"), "matches" if "stopped" not in report else "see above"),
              "| Page table | `%s` |" % ing.get("page_table")]
    b = report.get("batch")
    if b:
        L += ["| One pass | %s s for all questions; scan %s s, %s marked expressions, %s fallback lines%s |" % (
            b["seconds"], b["stats"].get("seconds"), b["stats"].get("marked_expressions"),
            b["stats"].get("fallback_lines"),
            ", peak %s MB" % b["stats"]["max_rss_mb"] if "max_rss_mb" in b["stats"] else "")]
    if "all_expectations_held" in report:
        L += ["| **Result** | **%s** |" % ("every expectation held" if report["all_expectations_held"]
                                          else "SOME EXPECTATIONS FAILED: see below")]
    L += [""]
    if report.get("questions"):
        L += ["| # | Question | Verdict | Receipts checked | Value sha256 |", "|---|---|---|---|---|"]
        for r in report["questions"]:
            p = r["params"]
            what = r["op"] + (" " + p["struct"].rsplit(".", 1)[-1] + "." + p["field"] if "field" in p
                              else (" " + p["struct"] if "struct" in p else ""))
            rc = r.get("receipt_check")
            rcs = "%s: %d receipts, %d lines, %d/%d pages" % (
                rc["outcome"], rc["receipts"], rc["lines_in_receipts"], rc["pages_read"],
                rc["pages_total"]) if rc else ""
            v = r["verdict"] + ("; awk " + r["awk"] if r.get("awk") else "")
            L.append("| %d | %s | %s | %s | `%s` |" % (r["n"], what, v, rcs,
                                                      (r.get("value_sha256") or "")[:16]))
    fr = report.get("forgeries_on_real_receipts")
    if fr:
        L += ["", "Forged receipts on real data (%s.%s): %s" % (
            fr["field"]["struct"], fr["field"]["field"],
            "; ".join("%s: %s (%s)" % (k, v["outcome"], v["why"]) for k, v in fr["results"].items()))]
    L += ["", "Full details, including every answer's value: `%s`." % (
        os.path.basename(path)[:-3] + ".json")]
    S.write_bytes(path, ("\n".join(L) + "\n").encode("utf-8"))


def blind_pass(a):
    spec = json.loads(S.read_bytes(a.blind_spec).decode("utf-8"))
    st = SS.PackedStore(a.store)
    ing = json.loads(S.read_bytes(os.path.join(a.store, "ingest.json")).decode("utf-8"))
    tool = st.put(S.read_bytes(SS.LEAN_STREAM))
    qs = SS.make_questions(st, tool, ing["page_table"], spec["questions"], spec["source_revision"])
    batch = SS.run_batch(st, qs, a.contributor, a.machine)
    public, private = [], []
    for q, qh, rh in zip(spec["questions"], qs, batch["runs"]):
        run = st.get_record(rh)
        if run["status"] != "completed":
            public.append({"question": qh, "params": q["params"], "status": run["status"]})
            continue
        vh = S.output_of(run, "value")
        c, salt = SS.commit(vh)
        public.append({"question": qh, "params": q["params"], "commitment": c})
        private.append({"question": qh, "value_sha256": vh, "salt": salt, "run": rh})
    dump(a.out + ".json", {"round": spec.get("title"), "page_table": ing["page_table"],
                           "payload_sha256": ing["sha256"], "commitments": public,
                           "how_to_verify": "see OUTSIDER.md; salts are revealed after outsiders commit"})
    dump(a.salts, {"KEEP PRIVATE UNTIL THE REVEAL": True, "entries": private})
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=True)
    ap.add_argument("--source")
    ap.add_argument("--spec")
    ap.add_argument("--blind-spec")
    ap.add_argument("--salts")
    ap.add_argument("--contributor", required=True)
    ap.add_argument("--machine", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--awk-result")
    ap.add_argument("--page-size", type=int, default=4 << 20)
    ap.add_argument("--need-gb", type=int, default=20)
    a = ap.parse_args()
    if a.blind_spec:
        if not a.salts:
            ap.error("--blind-spec needs --salts PRIVATE_FILE (outside the repository)")
        return blind_pass(a)
    if not (a.spec and a.source):
        ap.error("pass 1 needs --spec and --source")
    res = pass1(a)
    report, code = res[0], res[1]
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    dump(a.out + ".json", report)
    write_md(a.out + ".md", report)
    if len(res) > 2 and res[2]:
        spec = res[3]
        dump(a.out + "-blind-round.json", {
            "title": "Blind round 1 (built from stage-3 struct_fields answers)",
            "source_revision": spec["source_revision"], "export": spec["export"],
            "questions": res[2]})
    print(json.dumps({"result": "all expectations held" if code == 0 else
                      ("stopped" if code == 2 else "some expectations failed"),
                      "report": a.out + ".md"}, indent=1))
    return code


if __name__ == "__main__":
    sys.exit(main())
