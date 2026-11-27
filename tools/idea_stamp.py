#!/usr/bin/env python3
"""Idea ledger: prove you had an idea on a date without showing it yet.

You keep the write-up private (outside this repo). Only its sha256
fingerprint goes in ideas/LEDGER.md, with the date. When you are ready,
you reveal the file and anyone can check that its fingerprint is the one
recorded on that date.

    python tools/idea_stamp.py stamp  PRIVATE_FILE [--label "short public label"]
    python tools/idea_stamp.py check  FILE
    python tools/idea_stamp.py reveal PRIVATE_FILE

stamp   adds a row to ideas/LEDGER.md (it never copies the file).
check   says whether FILE's fingerprint is in the ledger, and its date.
reveal  copies the file into ideas/revealed/ and marks its row.

The fingerprint is plain sha256 of the file's exact bytes, so anyone can
check it without this tool:
    Linux/macOS:  sha256sum FILE
    Windows:      certutil -hashfile FILE SHA256
                  (PowerShell: Get-FileHash FILE)

Nothing here runs git. Commit and push ideas/LEDGER.md yourself.
"""
import argparse
import datetime
import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_NAME = Path("ideas") / "LEDGER.md"
REVEALED_NAME = Path("ideas") / "revealed"
TABLE_HEAD = "| # | Recorded (UTC) | Label | sha256 | Revealed |"
TABLE_RULE = "|---|---|---|---|---|"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_rows(ledger):
    """Return (lines, rows); rows are dicts with the line index."""
    lines = ledger.read_text(encoding="utf-8").splitlines()
    rows = []
    in_table = False
    for i, line in enumerate(lines):
        if line.strip() == TABLE_HEAD:
            in_table = True
            continue
        if not in_table or line.strip() == TABLE_RULE:
            continue
        if not line.startswith("|"):
            in_table = False
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            continue
        rows.append({"index": i, "n": cells[0], "date": cells[1],
                     "label": cells[2], "sha": cells[3].strip("`"),
                     "revealed": cells[4]})
    return lines, rows


def inside(path, folder):
    try:
        path.resolve().relative_to(folder.resolve())
        return True
    except ValueError:
        return False


def cmd_stamp(args, root):
    src = Path(args.file)
    if not src.is_file():
        sys.exit(f"not a file: {src}")
    if inside(src, root):
        sys.exit("refusing: the private file is inside the repo, where it could be "
                 "committed by accident. Keep it outside (for example D:\\rh-private\\ideas).")
    label = (args.label or "").replace("|", "/").strip() or "-"
    ledger = root / LEDGER_NAME
    lines, rows = read_rows(ledger)
    sha = sha256_file(src)
    for r in rows:
        if r["sha"] == sha:
            sys.exit(f"already recorded as #{r['n']} on {r['date']}")
    n = max([int(r["n"]) for r in rows if r["n"].isdigit()] + [0]) + 1
    when = args.now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
    row = f"| {n} | {when} | {label} | `{sha}` | no |"
    insert_at = rows[-1]["index"] + 1 if rows else lines.index(TABLE_RULE) + 1
    lines.insert(insert_at, row)
    ledger.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"recorded #{n}: {sha}")
    print("Keep the private file exactly as it is: any change, even a space, "
          "changes the fingerprint.")
    print("Then commit and push ideas/LEDGER.md. For a second date stamp, "
          "post the fingerprint on X too.")


def cmd_check(args, root):
    src = Path(args.file)
    if not src.is_file():
        sys.exit(f"not a file: {src}")
    sha = sha256_file(src)
    _, rows = read_rows(root / LEDGER_NAME)
    for r in rows:
        if r["sha"] == sha:
            print(f"MATCH: #{r['n']} recorded {r['date']} UTC ({r['label']})")
            return 0
    print(f"NO MATCH: {sha} is not in the ledger")
    return 1


def cmd_reveal(args, root):
    src = Path(args.file)
    if not src.is_file():
        sys.exit(f"not a file: {src}")
    ledger = root / LEDGER_NAME
    lines, rows = read_rows(ledger)
    sha = sha256_file(src)
    match = [r for r in rows if r["sha"] == sha]
    if not match:
        sys.exit("NO MATCH: this file's fingerprint is not in the ledger "
                 "(was it changed after stamping?)")
    r = match[0]
    dest_dir = root / REVEALED_NAME
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{r['n']}-{src.name}"
    if dest.exists():
        sys.exit(f"already revealed: {dest.relative_to(root)}")
    shutil.copyfile(src, dest)
    if sha256_file(dest) != sha:
        sys.exit("copy does not match; nothing marked")
    rel = dest.relative_to(root).as_posix()
    lines[r["index"]] = (f"| {r['n']} | {r['date']} | {r['label']} | `{sha}` | "
                         f"[{dest.name}]({Path(rel).relative_to('ideas').as_posix()}) |")
    ledger.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"revealed #{r['n']} as {rel}; commit it with ideas/LEDGER.md")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stamp")
    s.add_argument("file")
    s.add_argument("--label", help="short public label; don't give the idea away")
    s.add_argument("--now", help=argparse.SUPPRESS)
    c = sub.add_parser("check")
    c.add_argument("file")
    r = sub.add_parser("reveal")
    r.add_argument("file")
    args = p.parse_args(argv)
    root = Path(args.root)
    if args.cmd == "stamp":
        return cmd_stamp(args, root) or 0
    if args.cmd == "check":
        return cmd_check(args, root)
    return cmd_reveal(args, root) or 0


if __name__ == "__main__":
    sys.exit(main())
