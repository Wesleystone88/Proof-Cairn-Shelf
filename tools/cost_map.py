#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 4: the cost map. Where does the time go?

    python -I tools/cost_map.py --store D:/rh-shelf --pages 50 --out results/stage4-costmap

Times each station of the reading belt separately on the first N pages of the
export stored on the shelf, then scales to the whole file:

  1. read     raw page files from disk
  2. unpack   decompress (zlib, if the shelf is packed)
  3. check    SHA-256 of each page against its fingerprint
  4. split    cut the text into lines
  5. parse    recognise each line and pull out its numbers (no output)
  6. pack     the reference builder's full per-line work (parse + rows + buffered
              writes into a throwaway index folder); pack = this minus parse

It also counts the kinds of line and how many miss the fast paths and need the
slower general JSON parser. Run it on an otherwise idle machine. It writes
nothing except the report and a temporary folder it deletes.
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
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import index_build as IB  # noqa: E402

FAST = {b"app": (IB.F_APP,), b'ie"': (IB.F_LAM, IB.F_PROJ, IB.F_SORT, IB.F_LET),
        b"for": (IB.F_FORALL,), b"con": (IB.F_CONST,), b"bva": (IB.F_BVAR,),
        b'in"': (IB.F_NSTR, IB.F_NNUM)}
DECL = (b"thm", b"def", b"opa", b"axi", b"quo", b"ind")


def parse_only(lines):
    """Recognise every line and convert its numbers; return (kind counts, fallbacks)."""
    kinds = {"expression": 0, "name": 0, "level": 0, "declaration": 0, "meta": 0}
    fallback = 0
    for k, line in enumerate(lines):
        h = line[2:5]
        if k == 0:
            kinds["meta"] += 1
            json.loads(line)
            continue
        if h in DECL:
            kinds["declaration"] += 1
            json.loads(line)
            continue
        m = None
        for f in FAST.get(h, ()):
            m = f(line)
            if m:
                for g in m.groups():
                    if g is not None and g[:1].isdigit() and b"," not in g:
                        int(g)
                break
        if not m:
            fallback += 1
            json.loads(line)
        if h == b'in"':
            kinds["name"] += 1
        elif h == b'il"':
            kinds["level"] += 1
        else:
            kinds["expression"] += 1
    return kinds, fallback


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=True)
    ap.add_argument("--pages", type=int, default=50)
    ap.add_argument("--table", help="page table hash (default: STORE/ingest.json)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(HERE), "results",
                                                   "stage4-costmap"))
    ap.add_argument("--machine", default=platform.node())
    a = ap.parse_args(argv)
    packed = os.path.exists(os.path.join(a.store, "PACKED"))
    path = lambda h: os.path.join(a.store, "objects", h[:2], h[2:])  # noqa: E731
    table_hash = a.table
    if not table_hash:
        with open(os.path.join(a.store, "ingest.json"), "rb") as f:
            table_hash = json.loads(f.read().decode("utf-8"))["page_table"]
    with open(path(table_hash), "rb") as f:
        tb = f.read()
    t = json.loads((zlib.decompress(tb) if packed else tb).decode("utf-8"))
    hashes = t["pages"][:a.pages]
    total_pages = len(t["pages"])

    T = {}
    t0 = time.perf_counter()
    raw = []
    for h in hashes:
        with open(path(h), "rb") as f:
            raw.append(f.read())
    T["read"] = time.perf_counter() - t0

    t0 = time.perf_counter()
    pages = [zlib.decompress(b) for b in raw] if packed else raw
    T["unpack"] = time.perf_counter() - t0
    del raw

    t0 = time.perf_counter()
    bad = sum(hashlib.sha256(p).hexdigest() != h for p, h in zip(pages, hashes))
    T["check"] = time.perf_counter() - t0
    if bad:
        sys.stderr.write("STOPPED: %d pages do not match their fingerprints\n" % bad)
        return 2

    t0 = time.perf_counter()
    data = b"".join(pages)
    del pages
    lines = data[:data.rfind(b"\n")].split(b"\n")
    T["split"] = time.perf_counter() - t0
    nbytes = sum(len(x) + 1 for x in lines)

    t0 = time.perf_counter()
    kinds, fallback = parse_only(lines)
    T["parse"] = time.perf_counter() - t0

    tmp = tempfile.mkdtemp(prefix="shelf-costmap-")
    try:
        b = IB.Builder(tmp)
        t0 = time.perf_counter()
        off = 0
        for no, line in enumerate(lines):
            b.line(no, off, line)
            off += len(line) + 1
        for o in (b.expr, b.let, b.us, b.name, b.name_line, b.level, b.level_line, b.decl,
                  b.const, b.rule, b.linepos, b.exc_line):
            o.close()
        for c in (b.blob, b.names, b.decls, b.excs):
            c.close()
        T["builder"] = time.perf_counter() - t0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    T["pack"] = max(T["builder"] - T["parse"], 0.0)

    scale = t["length"] / nbytes
    stations = ["read", "unpack", "check", "split", "parse", "pack"]
    belt = sum(T[s] for s in stations)
    rep = {"machine": a.machine, "python": platform.python_version(),
           "system": platform.system() + " " + platform.release(),
           "when_utc": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
           "sample": {"pages": len(hashes), "of_pages": total_pages, "bytes": nbytes,
                      "lines": len(lines), "packed_shelf": packed},
           "line_kinds": kinds, "fast_path_misses": fallback,
           "seconds": {s: round(T[s], 3) for s in stations},
           "share_percent": {s: round(100 * T[s] / belt, 1) for s in stations},
           "per_line_microseconds": {s: round(1e6 * T[s] / len(lines), 3) for s in stations},
           "projected_whole_file_minutes": {s: round(T[s] * scale / 60, 1) for s in stations},
           "projected_belt_total_minutes": round(belt * scale / 60, 1),
           "note": "Projections scale the sample by bytes. The first pages may not be typical "
                   "of the whole file (for example, more names early on)."}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out + ".json", "wb") as f:
        f.write(json.dumps(rep, indent=1).encode("utf-8") + b"\n")
    L = ["# Stage 4 cost map: where the reading time goes", "",
         "Machine `%s` (%s, Python %s), %s. Sample: the first %d of %d pages, %d lines, %.0f MB."
         % (a.machine, rep["system"], rep["python"], rep["when_utc"], len(hashes), total_pages,
            len(lines), nbytes / 1e6), "",
         "| Station | Seconds | Share | Per line (µs) | Whole file (min, projected) |",
         "|---|---|---|---|---|"]
    for s in stations:
        L.append("| %s | %.3f | %.1f%% | %.3f | %.1f |" % (
            s, T[s], rep["share_percent"][s], rep["per_line_microseconds"][s],
            rep["projected_whole_file_minutes"][s]))
    L += ["| **belt total** | %.3f | 100%% | %.3f | **%.1f** |" % (
        belt, 1e6 * belt / len(lines), rep["projected_belt_total_minutes"]), "",
          "Line kinds in the sample: %s. Lines that missed the fast paths and needed the "
          "general JSON parser: %d." % (json.dumps(kinds), fallback), "",
          rep["note"]]
    with open(a.out + ".md", "wb") as f:
        f.write(("\n".join(L) + "\n").encode("utf-8"))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
