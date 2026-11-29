#!/usr/bin/env python3
"""Run questions/stage4-compiled-real.json: the compiled builder on the stored
export, then check the index it wrote.

    python -I tools/stage4_compiled_real.py --store D:/rh-shelf \
        --index D:/rh-index-pcs1-compiled --exe tools/index_build_c/bin/pcs-build.exe \
        --machine NAME --out results/stage4-compiled-real

Writes OUT.json and OUT.md. The index folder must not exist yet. Standard
library only.
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = "questions/stage4-compiled-real.json"


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(8 << 20)
            if not b:
                return h.hexdigest()
            h.update(b)


def say(msg):
    print("%s  %s" % (datetime.datetime.now().strftime("%H:%M:%S"), msg), flush=True)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("--store", "--index", "--exe", "--machine", "--out"):
        ap.add_argument(name, required=True)
    a = ap.parse_args(argv)
    a.exe = os.path.abspath(a.exe)
    spec_path = os.path.join(REPO, SPEC)
    with open(spec_path, "rb") as f:
        spec = json.loads(f.read().decode("utf-8"))
    want = spec["expect"]["fingerprint"]
    export = spec["export"]
    steps = []
    report = {"machine": a.machine, "started_utc": now(), "python": platform.python_version(),
              "spec": {"path": SPEC, "sha256": sha_file(spec_path)},
              "exe_sha256": sha_file(a.exe), "index_folder": a.index, "steps": steps}

    def step(name, expected, actual, ok, seconds=None):
        result = "INFO" if ok is None else ("MATCH" if ok else "MISMATCH")
        steps.append({"step": name, "expected": expected, "actual": actual, "result": result,
                      "seconds": None if seconds is None else round(seconds, 1)})
        say("%s: %s  %s" % (name, result, json.dumps(actual)[:300]))
        return ok is not False

    def finish():
        bad = [s["step"] for s in steps if s["result"] == "MISMATCH"]
        report["result"] = "every expectation held" if not bad else "MISMATCH: " + ", ".join(bad)
        report["finished_utc"] = now()
        with open(a.out + ".json", "wb") as f:
            f.write((json.dumps(report, indent=1) + "\n").encode("utf-8"))
        md = ["# Stage 4: the compiled builder on the real RH export", "",
              "| | |", "|---|---|",
              "| Machine | `%s`, %s %s, Python %s |" % (a.machine, platform.system(), platform.release(),
                                                      platform.python_version()),
              "| Started, finished | %s, %s |" % (report["started_utc"], report["finished_utc"]),
              "| Spec | `%s` sha256 `%s` |" % (SPEC, report["spec"]["sha256"]),
              "| Index folder | `%s` |" % a.index,
              "| **Result** | **%s** |" % report["result"], "",
              "Timings are rough: the PC was in use, and the builder ran at below-normal priority.", "",
              "| Step | Expected | Actual | Result | Seconds |", "|---|---|---|---|---|"]
        cell = lambda v: (v if isinstance(v, str) else json.dumps(v)).replace("|", "/")  # noqa: E731
        for s in steps:
            md.append("| %s | %s | %s | **%s** | %s |" % (
                s["step"], cell(s["expected"]), cell(s["actual"]), s["result"],
                "" if s["seconds"] is None else s["seconds"]))
        with open(a.out + ".md", "wb") as f:
            f.write(("\n".join(md) + "\n").encode("utf-8"))
        say("RESULT: " + report["result"])
        return 0 if not bad else 1

    # ---------------------------------------------------------- preflight
    drive = os.path.splitdrive(os.path.abspath(a.index))[0] + "\\"
    free_index = shutil.disk_usage(drive).free / 1e9
    free_c = shutil.disk_usage("C:\\").free / 1e9
    pins = {k: sha_file(os.path.join(REPO, spec[k]["path"])) == spec[k]["sha256"]
            for k in ("spec", "errata", "builder", "feeder")}
    with open(os.path.join(a.store, "ingest.json"), "rb") as f:
        ingest = json.loads(f.read().decode("utf-8"))
    stored = (ingest["sha256"] == export["uncompressed_sha256"] and ingest["bytes"] == export["bytes"]
              and ingest["page_table"] == export["page_table"])
    ok = (all(pins.values()) and stored and free_index >= 20 and free_c >= 25
          and not os.path.exists(a.index))
    if not step("preflight", "pinned files and stored export as pre-registered; 20 GB free for the "
                             "index, 25 GB on C:; the index folder does not exist",
                {"pinned files match": pins, "stored export": stored,
                 "index drive free GB": round(free_index, 1), "C: free GB": round(free_c, 1),
                 "index folder exists": os.path.exists(a.index)}, ok):
        return finish()

    # ---------------------------------------------------------- build
    low = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
    err_path = a.out + ".builder-stderr.tmp"
    t0 = time.time()
    with open(err_path, "wb") as err:
        cat = subprocess.Popen([sys.executable, "-I", os.path.join(REPO, "tools", "shelf_cat.py"),
                                "--store", a.store, "--pages", export["page_table"]],
                               stdout=subprocess.PIPE, creationflags=low)
        exe = subprocess.Popen([a.exe, "--out", a.index, "--expect-sha256",
                                export["uncompressed_sha256"], "-"],
                               stdin=cat.stdout, stdout=subprocess.PIPE, stderr=err, creationflags=low)
        cat.stdout.close()
        last = t0
        while exe.poll() is None:
            time.sleep(5)
            if time.time() - last >= 300:
                last = time.time()
                rows = os.path.join(a.index, "expr.rows")
                done = os.path.getsize(rows) / 13 if os.path.exists(rows) else 0
                free = shutil.disk_usage("C:\\").free / 1e9
                say("  %.0f s, about %.0f%% of expressions written, C: %.1f GB free"
                    % (last - t0, 100 * done / 1065214335, free))
                if free < 25:
                    exe.kill()
                    cat.kill()
                    say("  stopped: C: has under 25 GB free")
        printed = exe.stdout.read().decode("utf-8", "replace").strip()
        cat_rc = cat.wait()
    seconds = time.time() - t0
    with open(err_path, "rb") as f:
        stderr = f.read().decode("utf-8", "replace").strip()
    os.remove(err_path)
    built = (exe.returncode == 0 and cat_rc == 0
             and os.path.exists(os.path.join(a.index, "MANIFEST.json")))
    if not step("build", spec["expect"]["builds"],
                {"builder exit": exe.returncode, "feeder exit": cat_rc, "printed": printed,
                 "stderr": stderr}, built, seconds):
        return finish()

    # ---------------------------------------------------------- verify
    t0 = time.time()
    with open(os.path.join(a.index, "MANIFEST.json"), "rb") as f:
        manifest = f.read()
    files = json.loads(manifest)["files"]
    wrong = [n for n, v in files.items()
             if os.path.getsize(os.path.join(a.index, n)) != v["bytes"]
             or sha_file(os.path.join(a.index, n)) != v["sha256"]]
    extra = sorted(set(os.listdir(a.index)) - set(files) - {"MANIFEST.json", "BUILD.json"})
    step("verify", spec["expect"]["verify"],
         {"files checked": len(files), "wrong": wrong, "unlisted": extra},
         len(files) == 21 and not wrong and not extra, time.time() - t0)

    # ---------------------------------------------------------- compare
    got = hashlib.sha256(manifest).hexdigest()
    report["fingerprint"] = got
    step("fingerprint", want, got, got == want and printed == got)
    with open(os.path.join(a.index, "header.json"), "rb") as f:
        header = json.loads(f.read().decode("utf-8"))
    step("counts and source", "recorded",
         {"counts": header["counts"], "lines": header["source"]["lines"],
          "bytes": header["source"]["bytes"], "sha256": header["source"]["sha256"]}, None)
    return finish()


if __name__ == "__main__":
    sys.exit(main())
