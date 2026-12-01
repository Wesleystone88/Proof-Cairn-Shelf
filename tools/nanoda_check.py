#!/usr/bin/env python3
"""Run nanoda on one export file and record what happened.

    python -I tools/nanoda_check.py EXPORT --config CONFIG.json [--strict]
                                    [--nanoda PATH] [--out RESULT.json]

Writes CONFIG.json (nanoda takes only a config file) with propext,
Classical.choice and Quot.sound permitted (plus any given with --also), the Nat and String extensions on and
four threads. With --strict, any other axiom in the file is a hard error, used or
not; without it such an axiom is left out and matters only if something uses it.
Exit code 0 means nanoda exited 0. The default nanoda is the one inside the Lean
4.36.0 toolchain. Standard library only.
"""
import argparse
import ctypes
import json
import os
import subprocess
import sys
import time

DEFAULT = os.path.join(os.path.expanduser("~"), ".elan", "toolchains",
                       "leanprover--lean4---v4.36.0", "bin", "nanoda_bin.exe" if os.name == "nt" else "nanoda_bin")


def peak_memory(proc):
    """Peak working set of a finished child, in bytes (Windows only)."""
    if os.name != "nt":
        return None
    from ctypes import wintypes

    class Counters(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
            (n, ctypes.c_size_t) for n in (
                "PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage", "QuotaPagedPoolUsage",
                "QuotaPeakNonPagedPoolUsage", "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]

    c = Counters()
    c.cb = ctypes.sizeof(c)
    ok = ctypes.windll.psapi.GetProcessMemoryInfo(wintypes.HANDLE(int(proc._handle)), ctypes.byref(c), c.cb)
    return c.PeakWorkingSetSize if ok else None


def check(export, config, strict, nanoda=DEFAULT, also=()):
    cfg = {"export_file_path": os.path.abspath(export), "use_stdin": False,
           "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"] + list(also),
           "unpermitted_axiom_hard_error": bool(strict), "nat_extension": True, "string_extension": True,
           "num_threads": 4, "print_success_message": True}
    with open(config, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cfg, f, indent=1)
    t0 = time.time()
    proc = subprocess.Popen([nanoda, os.path.abspath(config)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = proc.communicate()[0].decode("utf-8", "replace").strip()
    return {"export": export, "export_bytes": os.path.getsize(export), "strict": bool(strict), "also_permitted": list(also),
            "exit_code": proc.returncode, "seconds": round(time.time() - t0, 1),
            "peak_working_set": peak_memory(proc), "output": out[-1500:]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("export")
    ap.add_argument("--config", required=True)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--nanoda", default=DEFAULT)
    ap.add_argument("--out")
    ap.add_argument("--also", action="append", default=[], metavar="AXIOM",
                    help="permit one more axiom (for diagnosis; say so wherever the result is quoted)")
    a = ap.parse_args(argv)
    r = check(a.export, a.config, a.strict, a.nanoda, a.also)
    text = json.dumps(r, indent=1)
    print(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    return 0 if r["exit_code"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
