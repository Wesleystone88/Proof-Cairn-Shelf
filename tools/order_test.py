#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 3b: are the real export's ids in order, and is
everything defined before it is used? Pre-registered in STAGE3B.md.

    python -I tools/order_test.py --store D:/rh-shelf --spec questions/stage3b-order.json \
        --contributor timmy --machine timmy-pc-windows --out results/stage3b-order

Reuses the pages stage 3 already put on the shelf (D:/rh-shelf/ingest.json), and
stops unless they are the published export. Then, side by side:
  * tools/order_check.py answers id_order and defined_before_use in one pass
    (as a shelf run, with run records);
  * if awk is on PATH, tools/alt/ordercheck.awk (a second tool, a different
    method) reads the same checked pages through a pipe and answers both.
Each answer is compared with the expectation written in the spec before the
run, and the two tools' answers are compared byte for byte.

Exit code: 0 if every expectation held (and awk agreed, if it ran); 1 if not;
2 if it stopped before answering.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shelf as S            # noqa: E402
import shelf_stream as SS    # noqa: E402

ORDER_CHECK = os.path.join(HERE, "order_check.py")
ORDER_AWK = os.path.join(HERE, "alt", "ordercheck.awk")


def dump(path, obj):
    S.write_bytes(path, (json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))


def fill(want, got):
    """The expectation with every None replaced by the actual value (recorded, not predicted)."""
    if want is None:
        return got
    if isinstance(want, dict) and isinstance(got, dict):
        return {k: fill(v, got.get(k)) for k, v in want.items()}
    return want


def find_awk(choice):
    if choice == "none":
        return None
    if choice:
        return choice
    for name in ("awk", "gawk", "mawk"):
        p = shutil.which(name)
        if p:
            return p
    return None


def run_awk(awk, store, table, result):
    """Feed the checked pages to the awk tool; result gets {"lines": [...]} or {"error": ...}."""
    t0 = time.time()
    try:
        env = dict(os.environ, LC_ALL="C")
        p = subprocess.Popen([awk, "-f", ORDER_AWK], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, env=env)
        err = {}

        def feed():
            try:
                for h in table["pages"]:
                    p.stdin.write(store.get(h))
                p.stdin.close()
            except Exception as e:       # noqa: BLE001 - reported, not hidden
                err["feed"] = repr(e)
                try:
                    p.stdin.close()
                except OSError:
                    pass

        th = threading.Thread(target=feed, daemon=True)
        th.start()
        out = p.stdout.read()
        stderr = p.stderr.read()
        th.join()
        code = p.wait()
        if code != 0 or err:
            result["error"] = "awk exit %d %s %s" % (code, err.get("feed", ""),
                                                    stderr.decode("utf-8", "replace")[-300:])
        else:
            result["lines"] = out.decode("utf-8").splitlines()
    except OSError as e:
        result["error"] = repr(e)
    result["seconds"] = round(time.time() - t0, 1)
    result["awk"] = awk


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--source", help="only needed if the store holds no ingested export yet")
    ap.add_argument("--contributor", required=True)
    ap.add_argument("--machine", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--awk", help='path to awk, or "none" to skip the second tool (default: find it)')
    ap.add_argument("--page-size", type=int, default=4 << 20)
    a = ap.parse_args()
    t_start = time.time()
    spec = json.loads(S.read_bytes(a.spec).decode("utf-8"))
    report = {"title": spec.get("title"), "started_utc": S.today_utc(), "contributor": a.contributor,
              "machine": a.machine, "spec": {"path": a.spec, "sha256": S.sha256(S.read_bytes(a.spec))},
              "python": platform.python_version(), "os": "%s %s" % (platform.system(), platform.release())}
    code = run(a, spec, report)
    report["seconds_total"] = round(time.time() - t_start, 1)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    dump(a.out + ".json", report)
    write_md(a.out + ".md", report)
    print(json.dumps({"result": {0: "all expectations held", 1: "some expectations failed",
                                 2: "stopped"}[code], "report": a.out + ".md"}, indent=1))
    return code


def run(a, spec, report):
    st = SS.PackedStore(a.store)
    state = os.path.join(a.store, "ingest.json")
    if os.path.exists(state):
        ing = json.loads(S.read_bytes(state).decode("utf-8"))
        ing["reused"] = True
    elif a.source:
        ing = SS.ingest(st, a.source, a.page_size, a.contributor, progress=True)
        dump(state, ing)
    else:
        report["stopped"] = "this store holds no ingested export; run tools/serious_test.py first"
        return 2
    report["ingest"] = {k: ing.get(k) for k in ("sha256", "bytes", "lines", "pages", "page_table", "reused")}
    if ing["sha256"] != spec["export"]["uncompressed_sha256"]:
        report["stopped"] = "the stored export is not the published one (SHA-256 differs); nothing was run"
        return 2
    table = json.loads(st.get(ing["page_table"]).decode("utf-8"))

    awk = find_awk(a.awk)
    awk_result = {}
    th = None
    if awk:
        th = threading.Thread(target=run_awk, args=(awk, st, table, awk_result), daemon=True)
        th.start()

    tool = st.put(S.read_bytes(ORDER_CHECK))
    context = {"source_revision": spec["source_revision"], "tool_version": "order_check stage3b",
               "lean_version": "lean4export 3.1.0 export (Lean not run by the shelf)"}
    qs = [S.make_question(st, tool, q["op"], [("export", ing["page_table"])], q.get("params", {}),
                          q["answer_kind"], q["expected_rule"], q.get("controls", []), context=context)
          for q in spec["questions"]]
    sys.stderr.write("running %d questions in one pass%s...\n" % (
        len(qs), " (awk side by side: %s)" % awk if awk else ""))
    batch = SS.run_batch(st, qs, a.contributor, a.machine, trusted_tools=[tool])
    report["batch"] = {k: batch[k] for k in ("batch", "seconds", "stats")}
    if th:
        th.join()
        report["awk"] = {k: awk_result.get(k) for k in ("awk", "seconds", "error")}
    else:
        report["awk"] = {"skipped": "no awk on PATH" if a.awk != "none" else "--awk none"}

    rows, ok = [], True
    values = {}
    for i, (q, exp, qh, rh) in enumerate(zip(spec["questions"], spec["expected"], qs, batch["runs"])):
        run_rec = st.get_record(rh)
        row = {"n": i, "op": q["op"], "question": qh, "run": rh, "status": run_rec["status"]}
        if run_rec["status"] != "completed":
            row["verdict"] = "NO ANSWER (%s)" % run_rec["note"][-300:]
            ok = False
            rows.append(row)
            continue
        vh = S.output_of(run_rec, "value")
        value = S.parse_canon(st.get(vh))
        values[q["op"]] = value
        want = fill(exp["value"], value)
        row.update({"value": value, "value_sha256": vh, "expected_source": exp.get("source"),
                    "verdict": "MATCH" if S.canon(want) == S.canon(value) else "MISMATCH"})
        if row["verdict"] == "MISMATCH":
            ok = False
            row["expected"] = want
        if "lines" in awk_result and i < len(awk_result["lines"]):
            same = awk_result["lines"][i].encode("utf-8") == st.get(vh)
            row["awk"] = "BYTE-IDENTICAL" if same else "DIFFERENT: %s" % awk_result["lines"][i][:300]
            if not same:
                ok = False
        rows.append(row)
    report["questions"] = rows
    if "error" in awk_result:
        ok = False

    # derived checks written in the spec before the run
    checks = []
    io = values.get("id_order")
    if io:
        total = sum(io[k]["count"] for k in ("ie", "il", "in"))
        want_total = spec["derived"]["definition_lines"]
        checks.append({"check": "lines defining an id = all lines - 1 meta line - declarations",
                       "expected": want_total, "actual": total, "ok": total == want_total})
        for k in ("ie", "il", "in"):
            d = io[k]
            if d["dense"] and d["count"]:
                good = d["last"] == d["first"] + d["count"] - 1
                checks.append({"check": "%s: dense, so last = first + count - 1" % k,
                               "expected": d["first"] + d["count"] - 1, "actual": d["last"], "ok": good})
    report["derived_checks"] = checks
    if not all(c["ok"] for c in checks):
        ok = False
    report["all_expectations_held"] = ok
    return 0 if ok else 1


def write_md(path, r):
    L = ["# %s" % (r.get("title") or "Stage 3b"), ""]
    if "stopped" in r:
        L += ["**STOPPED:** %s" % r["stopped"], ""]
    ing = r.get("ingest", {})
    L += ["| | |", "|---|---|",
          "| Run by | %s on `%s` (%s, Python %s) |" % (r["contributor"], r["machine"], r["os"], r["python"]),
          "| Spec | `%s` sha256 `%s` |" % (r["spec"]["path"], r["spec"]["sha256"])]
    if ing:
        L += ["| Export | `%s`, %s bytes, %s lines, page table `%s`%s |" % (
            ing.get("sha256"), ing.get("bytes"), ing.get("lines"), ing.get("page_table"),
            " (pages reused from stage 3)" if ing.get("reused") else "")]
    b = r.get("batch")
    if b:
        L += ["| One pass | %s s (order_check.py) |" % b["seconds"]]
    aw = r.get("awk", {})
    if aw:
        L += ["| Second tool | %s |" % (
            "awk (%s), %s s%s" % (aw.get("awk"), aw.get("seconds"), "; ERROR: " + aw["error"] if aw.get("error")
                                  else "") if aw.get("awk") else "skipped: " + aw.get("skipped", ""))]
    if "all_expectations_held" in r:
        L += ["| **Result** | **%s** |" % ("every expectation held" if r["all_expectations_held"]
                                          else "SOME EXPECTATIONS FAILED: see below")]
    L += [""]
    for q in r.get("questions", []):
        L += ["## %d. %s: %s%s" % (q["n"], q["op"], q["verdict"], "; awk " + q["awk"] if q.get("awk") else ""),
              "", "```", json.dumps(q.get("value"), ensure_ascii=False, sort_keys=True), "```", ""]
        if q.get("expected") is not None:
            L += ["Expected:", "", "```", json.dumps(q["expected"], ensure_ascii=False, sort_keys=True),
                  "```", ""]
    if r.get("derived_checks"):
        L += ["## Derived checks", "", "| Check | Expected | Actual | |", "|---|---|---|---|"]
        for c in r["derived_checks"]:
            L.append("| %s | %s | %s | %s |" % (c["check"], c["expected"], c["actual"],
                                                "ok" if c["ok"] else "**FAILED**"))
        L += [""]
    L += ["Full details: `%s`." % (os.path.basename(path)[:-3] + ".json")]
    S.write_bytes(path, ("\n".join(L) + "\n").encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
