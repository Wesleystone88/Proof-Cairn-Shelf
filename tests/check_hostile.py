#!/usr/bin/env python3
"""Each file under tests/hostile/ must do what its MANIFEST.md line says.

    python -I tests/check_hostile.py

The files were drafted by Codex (OpenAI); this runner is Claude Code's.

Exports are given to BOTH index builders. "Refuse: `message`" means the Python
builder's message contains it, and the compiled builder's message contains it
too, or the text after "(C builder: `...`)" where its wording differs. "Accept"
means both build, write identical index files, and the index rebuilds the export
byte for byte.

Catalogue files are loaded with tools/catalog.py. A "Refuse" line loads the
case's files that have accept lines, which must load, and then the same with the
named file added, which must be refused with a message containing the quoted
text. An accept line loads only the case's shelf records and, for an item, that
one item.

Every file must have exactly one line and every line a file. After the files, two
controls run the checks on changed copies of them. Needs a C compiler (see
tools/index_build_c/build.py). Standard library only.
"""
import contextlib
import copy
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOSTILE = os.path.join(REPO, "tests", "hostile")
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "tests"))
import catalog as CAT        # noqa: E402
import compare_builders as C  # noqa: E402

ROW = re.compile(r"^\| \[([^\]]+)\]\([^)]+\) \| (.*) \|$")
REFUSE = re.compile(r"Refuse: `([^`]+)`")
C_SAYS = re.compile(r"\(C builder: `([^`]+)`\)")


def manifest():
    """{path: (refusal text or None, the compiled builder's text or None)}, and a
    complaint for every path that has two lines."""
    out, at, twice = {}, {}, []
    with open(os.path.join(HOSTILE, "MANIFEST.md"), encoding="utf-8") as f:
        for number, line in enumerate(f.read().splitlines(), 1):
            m = ROW.match(line)
            if not m:
                continue
            if m.group(1) in at:
                twice.append("two lines for %s (lines %d and %d)" % (m.group(1), at[m.group(1)], number))
            at[m.group(1)] = number
            want, other = REFUSE.search(m.group(2)), C_SAYS.search(m.group(2))
            out[m.group(1)] = (want.group(1) if want else None, other.group(1) if other else None)
    return out, twice


def export_case(exe, rel, want, c_want, tmp):
    path = os.path.join(HOSTILE, rel)
    py_dir, c_dir = os.path.join(tmp, "py"), os.path.join(tmp, "c")
    py = C.run_python(py_dir, path=path)
    comp = C.run_compiled(exe, c_dir, path=path)
    if want is not None:
        good = (py[0] == "refused" and comp[0] == "refused" and want in py[1] and (c_want or want) in comp[1])
        return good, "python: %s %s | C: %s %s" % (py[0], py[1], comp[0], comp[1])
    if not (py[0] == comp[0] == "built"):
        return False, "python: %s %s | C: %s %s" % (py + comp)
    regen = os.path.join(tmp, "regen")
    r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_read.py"), "regen", py_dir, regen],
                       capture_output=True)
    with open(path, "rb") as a:
        original = a.read()
    rebuilt = None
    if r.returncode == 0:
        with open(regen, "rb") as b:
            rebuilt = b.read()
    good = py[1] == comp[1] and not C.differences(py_dir, c_dir) and rebuilt == original
    return good, "built; same index %s, rebuilds the export %s" % (py[1] == comp[1], rebuilt == original)


def load_only(case, rels, root):
    """Load a catalogue holding only these files of a case: None, or the refusal."""
    for rel in rels:
        src = os.path.join(HOSTILE, rel)
        dst = os.path.join(root, os.path.relpath(src, case))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
    try:
        CAT.load(root)
    except CAT.CatalogError as e:
        return str(e)
    return None


def catalog_case(rel, want, accepted, tmp):
    """`accepted`: the files of this case that have accept lines."""
    parts = rel.split("/")                      # catalog/<case>/shelves/<slug>/...
    case = os.path.join(HOSTILE, parts[0], parts[1])
    if want is None:
        keep = [r for r in accepted if r.endswith("/shelf.json")]
        if rel not in keep:
            keep.append(rel)
        got = load_only(case, keep, os.path.join(tmp, "root"))
        return got is None, "refused: %s" % got
    if accepted:                                # what the refused record needs must load by itself
        got = load_only(case, accepted, os.path.join(tmp, "base"))
        if got is not None:
            return False, "refused without this record: %s" % got
    got = load_only(case, accepted + [rel], os.path.join(tmp, "root"))
    return got is not None and want in got, "refused: %s" % got if got else "accepted"


def main():
    exe, _ = C.CB.build()
    lines, twice = manifest()
    files = sorted(os.path.relpath(p, HOSTILE).replace(os.sep, "/")
                   for p in glob.glob(os.path.join(HOSTILE, "**", "*"), recursive=True)
                   if os.path.isfile(p) and os.path.basename(p) != "MANIFEST.md")
    ok = not twice
    for complaint in twice:
        print("FAIL  %s" % complaint)
    if set(files) != set(lines):
        print("FAIL  files without a line: %s; lines without a file: %s"
              % (sorted(set(files) - set(lines)), sorted(set(lines) - set(files))))
        ok = False
    for rel in sorted(set(files) & set(lines)):
        want, c_want = lines[rel]
        tmp = tempfile.mkdtemp()
        try:
            if rel.startswith("exports/"):
                good, note = export_case(exe, rel, want, c_want, tmp)
            else:
                case = "/".join(rel.split("/")[:2]) + "/"
                accepted = sorted(r for r in set(files) & set(lines)
                                  if r.startswith(case) and lines[r][0] is None and r != rel)
                good, note = catalog_case(rel, want, accepted, tmp)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        print("%s  %s  %s" % ("PASS" if good else "FAIL", rel, "" if good else note))
        ok = ok and good
    print("OK: %d files" % len(files) if ok else "FAILED")
    return 0 if ok else 1


def run_on_copy(change):
    """Run the checks on a changed scratch copy of the fixtures: (exit code, output)."""
    global HOSTILE
    real, tmp = HOSTILE, tempfile.mkdtemp()
    out = io.StringIO()
    try:
        copy = os.path.join(tmp, "hostile")
        shutil.copytree(real, copy)
        change(copy)
        HOSTILE = copy
        with contextlib.redirect_stdout(out):
            code = main()
    finally:
        HOSTILE = real
        shutil.rmtree(tmp, ignore_errors=True)
    return code, out.getvalue()


def duplicate_row(folder):
    """A second, contradictory line for the forward-reference file, before the real one."""
    path = os.path.join(folder, "MANIFEST.md")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    at = next(i for i, line in enumerate(lines) if line.startswith("| [exports/forward.ndjson]"))
    lines.insert(at, "| [exports/forward.ndjson](exports/forward.ndjson) | "
                     "Refuse: `unexpected forward reference` |")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines))


CITED = "catalog/citation/shelves/alpha@lean-4.33.1/items/reported.json"


def wrong_fixture(folder):
    """Repair the cited item, and put its unsupported claim into a different item."""
    path = os.path.join(folder, CITED)
    with open(path, "rb") as f:
        record = json.loads(f.read().decode("utf-8"))
    other = copy.deepcopy(record)
    record["level"] = "CITED"
    other["payload"] = "f" * 64
    other["title"] = "another item"
    for where, value in ((path, record), (os.path.join(os.path.dirname(path), "other.json"), other)):
        with open(where, "wb") as f:
            f.write(CAT.canon(value))
    case = os.path.join(folder, "catalog", "citation")
    only_repaired = tempfile.mkdtemp()
    try:                                  # the repair itself must be a real repair
        shutil.copytree(case, only_repaired, dirs_exist_ok=True)
        os.remove(os.path.join(only_repaired, "shelves", "alpha@lean-4.33.1", "items", "other.json"))
        CAT.load(only_repaired)
    finally:
        shutil.rmtree(only_repaired, ignore_errors=True)


def controls():
    """The runner itself, on changed copies of the fixtures (Codex's third review)."""
    code, out = run_on_copy(duplicate_row)
    dup = code != 0 and "two lines for exports/forward.ndjson" in out
    print("%s  control: a contradictory second manifest line is refused" % ("PASS" if dup else "FAIL"))
    code, out = run_on_copy(wrong_fixture)
    wrong = code != 0 and "FAIL  " + CITED in out
    print("%s  control: a refusal that comes from another record does not count" % ("PASS" if wrong else "FAIL"))
    return 0 if dup and wrong else 1


if __name__ == "__main__":
    sys.exit(main() | controls())
