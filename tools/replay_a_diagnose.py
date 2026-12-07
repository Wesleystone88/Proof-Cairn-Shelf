"""Diagnosis only (see results/dot-replays-prereg.md): every file hash and every anchor of replay A, on the files
the replay downloaded. Nothing is fetched. Usage: python -I diagnose_a.py FOLDER_OF_REPLAY_A"""
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1])
src = root / "sources"
with (root / "source-manifest.tsv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
bad = {}
for r in rows:
    p = src / r["filename"]
    if not p.is_file():
        bad[r["filename"]] = "missing"
        continue
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    if got != r["sha256"]:
        bad[r["filename"]] = "expected %s got %s (%d bytes) %s" % (r["sha256"], got, p.stat().st_size, r["url"])
print("files: %d listed, %d with the expected bytes" % (len(rows), len(rows) - len(bad)))
for k, v in bad.items():
    print("  HASH FAIL", k, v)

with (root / "anchors.tsv").open(encoding="utf-8") as f:
    anchors = list(csv.DictReader(f, delimiter="\t"))
pdfs, failed, on_changed = {}, [], []
for r in anchors:
    p = src / r["file"]
    if p.suffix == ".pdf":
        if p not in pdfs:
            out = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(p), "-"], capture_output=True)
            pdfs[p] = out.stdout.decode("utf-8", "replace").split("\f")
        units = pdfs[p]
    else:
        units = p.read_text(encoding="utf-8").splitlines()
    a, b = int(r["start"]), int(r["end"])
    text = " ".join(" ".join(units[a - 1:b]).split())
    want = " ".join(r["literal"].split())
    if r["file"] in bad:
        on_changed.append((r["file"], a, b, want, want in text))
    if not (1 <= a <= b <= len(units)) or want not in text:
        where = [i + 1 for i, u in enumerate(units) if want in " ".join(u.split())]
        failed.append((r["file"], a, b, want, where[:8]))
print("anchors: %d listed, %d found at their lines or pages" % (len(anchors), len(anchors) - len(failed)))
for f_, a, b, want, where in failed:
    print("  ANCHOR FAIL %s %d-%d %r; found at %s" % (f_, a, b, want, where))
print("anchors in files whose bytes differ: %d" % len(on_changed))
for row in on_changed:
    print("  %s %d-%d %r: %s" % (row[:4] + ("found" if row[4] else "NOT found",)))
