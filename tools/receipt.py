#!/usr/bin/env python3
"""Run a command and write a compute receipt beside its output.

    python tools/receipt.py --out RESULT.receipt.json [--result FILE]... [--measured-kwh X]
                            [--watts 10] -- COMMAND ARG...

The receipt (JSON, schema pcs-receipt/2) holds the fields of section 2 of specs/L8-compute-receipts.md:
the command, start and finish (local and UTC), wall seconds, the CPU seconds OBSERVED over the process
tree, the SAMPLED peak memory and thread count of the tree, the machine, a measured energy (only if you
pass --measured-kwh from a meter, else null), an ESTIMATED energy with its assumption written next to it
(default 10 W per busy thread, plus the 5 W and 15 W bounds), and the sha256 of each --result file.

How it measures (needs psutil; the user-site copy is found even under `python -I`):
- It samples the command's process tree, nominally every 0.25 s plus the time a scan takes (the spec asks
  for at least once a second). It stops when the command itself exits.
- observed_cpu_seconds adds up, for every process a sample saw, the largest CPU time (user plus system)
  seen for it. It is NOT a lifetime total of the tree and no bound on the shortfall is claimed: a process
  that starts and ends between two samples is missed altogether; the work of a process after its last
  sample is missed (several threads can do much more than one interval of CPU in one interval); a
  descendant that outlives the command is no longer followed; a scan that fails is skipped.
- sampled_peak_memory_bytes is the largest sum of resident set sizes (Windows: working set) found by one
  scan. A short allocation between scans is missed; shared pages are counted once per process; the reads
  within a scan are not simultaneous.
- sampled_threads_max is the largest total thread count found by one scan, with the same limits.
- descendants_seen_still_running counts processes a sample saw that were still running when the command
  had ended. A descendant no sample saw is not counted.
Receipts written before 3 December 2026 (schema pcs-receipt/1) name these cpu_seconds, peak_memory_bytes
and threads_max; their CPU figure is observed CPU in the same sense.
Exit code: the command's own (127 if it could not be started; 130 if interrupted). A receipt is
written in every case. The command's output is passed straight through.
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import time

try:
    import psutil
except ImportError:
    # `python -I` skips the user site; psutil was installed there with Timmy's approval.
    import site
    sys.path.append(site.getusersitepackages())
    try:
        import psutil
    except ImportError:
        psutil = None

SCHEMA = "pcs-receipt/2"
INTERVAL = 0.25
DEFAULT_WATTS = 10.0
BOUNDS = (5.0, 15.0)


def cpu_model():
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
                return winreg.QueryValueEx(k, "ProcessorNameString")[0].strip()
        except OSError:
            pass
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def machine():
    return {
        "cpu_model": cpu_model(),
        "cores": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(logical=True),
        "ram_bytes": psutil.virtual_memory().total,
        "os": platform.platform(),
        "python": platform.python_version(),
        "psutil": psutil.__version__,
    }


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


class Tree:
    """Samples a process and its descendants."""

    def __init__(self, root_pid):
        self.root = psutil.Process(root_pid)
        self.cpu = {}      # (pid, create_time) -> largest cpu seconds seen
        self.peak_rss = 0
        self.peak_threads = 0
        self.seen = set()
        self.samples = 0

    def sample(self):
        try:
            procs = [self.root] + self.root.children(recursive=True)
        except psutil.Error:
            return
        rss = 0
        threads = 0
        for p in procs:
            try:
                key = (p.pid, p.create_time())
                with p.oneshot():
                    t = p.cpu_times()
                    rss += p.memory_info().rss
                    threads += p.num_threads()
            except psutil.Error:
                continue
            self.seen.add(key)
            secs = t.user + t.system
            if secs > self.cpu.get(key, 0.0):
                self.cpu[key] = secs
        self.samples += 1
        self.peak_rss = max(self.peak_rss, rss)
        self.peak_threads = max(self.peak_threads, threads)

    def still_running(self):
        """How many processes seen below the root are running now."""
        n = 0
        for pid, created in self.seen:
            if pid == self.root.pid:
                continue
            try:
                p = psutil.Process(pid)
                if p.create_time() == created and p.status() != psutil.STATUS_ZOMBIE:
                    n += 1
            except psutil.Error:
                pass
        return n

    def kill(self):
        try:
            procs = self.root.children(recursive=True) + [self.root]
        except psutil.Error:
            return
        for p in procs:
            try:
                p.kill()
            except psutil.Error:
                pass


def stamp(dt):
    return {"local": dt.astimezone().isoformat(timespec="seconds"),
            "utc": dt.astimezone(datetime.timezone.utc).isoformat(timespec="seconds")}


def run(command):
    """Returns (exit_code, wall, tree, started, finished, note)."""
    started = datetime.datetime.now(datetime.timezone.utc)
    t0 = time.monotonic()
    try:
        proc = subprocess.Popen(command)
    except OSError as e:
        return 127, time.monotonic() - t0, None, started, datetime.datetime.now(datetime.timezone.utc), \
            "could not start: %s" % e
    tree = Tree(proc.pid)
    note = None
    try:
        while True:
            tree.sample()
            try:
                code = proc.wait(timeout=INTERVAL)
                break
            except subprocess.TimeoutExpired:
                pass
    except KeyboardInterrupt:
        tree.kill()
        proc.wait()
        code = 130
        note = "interrupted"
    tree.sample()
    return code, time.monotonic() - t0, tree, started, datetime.datetime.now(datetime.timezone.utc), note


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="where to write the receipt (JSON)")
    ap.add_argument("--result", action="append", default=[], help="a file the command produced (repeatable)")
    ap.add_argument("--measured-kwh", type=float, default=None, help="a wall-meter reading, if you have one")
    ap.add_argument("--watts", type=float, default=DEFAULT_WATTS, help="assumed watts per busy thread (10)")
    ap.add_argument("command", nargs=argparse.REMAINDER, help="after --")
    a = ap.parse_args(argv)
    command = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not command:
        ap.error("no command given (put it after --)")
    if psutil is None:
        print("receipt.py needs psutil (pip install --user psutil)", file=sys.stderr)
        return 2
    if os.path.lexists(a.out):
        print("refused: %s is already there" % a.out, file=sys.stderr)
        return 2

    code, wall, tree, started, finished, note = run(command)
    cpu = sum(tree.cpu.values()) if tree else 0.0
    alive = tree.still_running() if tree else 0
    accounting = ("observed by sampling, not a lifetime total: work between samples, after a process's last "
                  "sample, or by processes no sample saw is not in it")
    if alive:
        accounting += "; PARTIAL: %d descendant(s) seen were still running when the command ended" % alive

    def kwh(w):
        return round(cpu * w / 3600.0 / 1000.0, 6)

    results = {}
    for r in a.result:
        results[r] = sha256_of(r) if os.path.isfile(r) else None
    receipt = {
        "schema": SCHEMA,
        "command": command,
        "cwd": os.getcwd(),
        "started": stamp(started),
        "finished": stamp(finished),
        "wall_seconds": round(wall, 3),
        "exit_code": code,
        "observed_cpu_seconds": round(cpu, 3),
        "cpu_accounting": accounting,
        "sample_interval_seconds": INTERVAL,
        "sampled_peak_memory_bytes": tree.peak_rss if tree else None,
        "sampled_threads_max": tree.peak_threads if tree else None,
        "descendants_seen_still_running": alive,
        "processes_seen": len(tree.seen) if tree else 0,
        "samples": tree.samples if tree else 0,
        "machine": machine(),
        "energy_kwh_measured": a.measured_kwh,
        "energy_kwh_estimated": kwh(a.watts),
        "energy_kwh_estimated_bounds": {"%gW" % BOUNDS[0]: kwh(BOUNDS[0]), "%gW" % BOUNDS[1]: kwh(BOUNDS[1])},
        "assumption": ("ESTIMATE, not a measurement: observed_cpu_seconds x %g W per busy thread (5 W and 15 W bounds "
                       "given), meant to cover the CPU share, memory, power supply and cooling. One wall-meter "
                       "reading would replace it. One fully busy thread that is sampled "
                       "counts as one second per second; CPU the samples missed is missing from the estimate too." % a.watts),
        "result_sha256": results or None,
        "limits": ("Sampled every %g s (nominal): observed_cpu_seconds is only what the samples saw, with no "
                   "bound on what they missed; sampled_peak_memory_bytes and sampled_threads_max can miss short "
                   "spikes; summed resident sizes count shared pages once per process." % INTERVAL),
    }
    if note:
        receipt["note"] = note
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(receipt, f, indent=1)
        f.write("\n")
    print("receipt %s: exit %s, wall %.1f s, observed cpu %.1f s, sampled peak %.0f MB%s"
          % (a.out, code, wall, cpu, (receipt["sampled_peak_memory_bytes"] or 0) / 1e6,
             ", %d descendant(s) still running" % alive if alive else ""), file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
