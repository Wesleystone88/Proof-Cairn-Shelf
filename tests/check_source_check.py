#!/usr/bin/env python3
"""tools/source_check.py on made-up archives and hand-made `git ls-tree -r -z` listings.

    python -I tests/check_source_check.py

First case, three files under lean/: one matches, one has a changed byte, one has the wrong mode.
Second case: every file matches (one executable, one empty, one with a non-ASCII name).
Isolated cases (review C26 line 15): one matching file, then only its path, only one byte of its content, and
only its owner-execute bit changed; then only a missing file and only an extra one; each must decide the
verdict by itself.
Third case: a file missing from the archive, a file extra in it, a symbolic link on both sides, an entry
outside lean/, a path that appears twice, and a file hidden behind the tar's end-of-archive blocks.
The blob ids of "hello\\n" and of the empty file are git's well-known ones, written out here.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "source_check.py")
HELLO = "ce013625030ba8dba906f756967f9e9ca394464a"       # git hash-object of "hello\n"
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"       # git hash-object of ""
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def tar_bytes(files):
    """files: (name, data, mode) or (name, None, link target)"""
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w", format=tarfile.PAX_FORMAT) as t:
        for name, data, mode in files:
            m = tarfile.TarInfo(name)
            if data is None:
                m.type, m.linkname = tarfile.SYMTYPE, mode
                t.addfile(m)
            else:
                m.size, m.mode = len(data), mode
                t.addfile(m, io.BytesIO(data))
    return out.getvalue()


def run(tmp, tag, tar, listing):
    import gzip
    a, l, o = (os.path.join(tmp, tag + ext) for ext in (".tar.gz", ".lstree", ".json"))
    with open(a, "wb") as f:
        f.write(gzip.compress(tar, mtime=0))
    with open(l, "wb") as f:
        f.write(b"".join(("%s %s %s\t%s" % (mode, kind, oid, path)).encode("utf-8") + b"\0"
                         for mode, kind, oid, path in listing))
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", TOOL, l, a, o], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    res = json.load(open(o, encoding="utf-8")) if os.path.exists(o) else None
    if res is None:
        print(p.stderr[-500:])
    return p.returncode, res, (a, l, o)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        # 1: one match, one changed byte, one wrong mode
        tar = tar_bytes([("lean/a.txt", b"hello\n", 0o644), ("lean/src/b.txt", b"jello\n", 0o644),
                         ("lean/c.sh", b"hello\n", 0o644)])
        rc, r, paths = run(tmp, "three", tar, [("100644", "blob", HELLO, "a.txt"),
                                               ("100644", "blob", HELLO, "src/b.txt"),
                                               ("100755", "blob", HELLO, "c.sh")])
        check(r is not None, "the tool runs on the three-file tar (exit %d)" % rc)
        if r is None:
            print("%d failure(s)" % len(failures))
            return 1
        c = r["counts"]
        check((c["listing_files"], c["archive_files"], c["matched"], c["missing"], c["extra"], c["different"])
              == (3, 3, 1, 0, 0, 2), "one match, two different: %s" % c)
        d = {x["path"]: x["differs"] for x in r["different"]}
        check(d == {"src/b.txt": ["blob"], "c.sh": ["mode"]}, "a changed byte and a wrong mode: %s" % d)
        check(r["every_file_matches"] is False and rc == 1, "differences give exit 1")
        check(r["listing_sha256"] == hashlib.sha256(open(paths[1], "rb").read()).hexdigest()
              and r["archive_sha256"] == hashlib.sha256(open(paths[0], "rb").read()).hexdigest(),
              "both fingerprints are recorded")
        again = subprocess.run([sys.executable, "-I", TOOL, paths[1], paths[0], paths[2]], capture_output=True)
        check(again.returncode == 2, "an existing result is not overwritten (exit %d)" % again.returncode)

        # 2: all match
        name = "src/café.lean"
        tar = tar_bytes([("lean/run.sh", b"hello\n", 0o755), ("lean/empty", b"", 0o644),
                         ("lean/" + name, b"x\n", 0o664)])
        rc, r, _ = run(tmp, "same", tar, [("100755", "blob", HELLO, "run.sh"), ("100644", "blob", EMPTY, "empty"),
                                          ("100644", "blob", blob(b"x\n"), name)])
        check(rc == 0 and r["every_file_matches"] is True and r["counts"]["matched"] == 3,
              "executable, empty and non-ASCII files all match: %s" % (r and r["counts"]))

        # one dimension at a time: each alone must decide the verdict and the exit code
        listing = [("100644", "blob", HELLO, "a.txt")]
        for tag, entry, missing, extra, differs in (
                ("unchanged", ("lean/a.txt", b"hello\n", 0o644), [], [], []),
                ("pathonly", ("lean/b.txt", b"hello\n", 0o644), ["a.txt"], ["b.txt"], []),
                ("blobonly", ("lean/a.txt", b"jello\n", 0o644), [], [], [("a.txt", ["blob"])]),
                ("modeonly", ("lean/a.txt", b"hello\n", 0o744), [], [], [("a.txt", ["mode"])])):
            rc, r, _ = run(tmp, tag, tar_bytes([entry]), listing)
            same = tag == "unchanged"
            got = r and (r["missing"], r["extra"], [(x["path"], x["differs"]) for x in r["different"]])
            check(r is not None and got == (missing, extra, differs) and r["every_file_matches"] is same
                  and rc == (0 if same else 1) and not any(r[k] for k in (
                      "listing_not_regular", "archive_not_regular", "outside_prefix", "repeated_in_archive")),
                  "%s alone: %s, verdict %s, exit %d" % (tag, got, r and r["every_file_matches"], rc))

        # a changed path is both a missing and an extra file; each of those must also decide on its own
        two = [("100644", "blob", HELLO, "a.txt"), ("100644", "blob", HELLO, "b.txt")]
        a, b = ("lean/a.txt", b"hello\n", 0o644), ("lean/b.txt", b"hello\n", 0o644)
        for tag, files, listed, missing, extra in (("missingonly", [a], two, ["b.txt"], []),
                                                   ("extraonly", [a, b], two[:1], [], ["b.txt"])):
            rc, r, _ = run(tmp, tag, tar_bytes(files), listed)
            got = r and (r["missing"], r["extra"], r["different"])
            check(got == (missing, extra, []) and r["every_file_matches"] is False and rc == 1,
                  "%s alone: %s, verdict %s, exit %d" % (tag, got, r and r["every_file_matches"], rc))

        # 3: everything that is not a match
        tar = tar_bytes([("lean/a.txt", b"hello\n", 0o644), ("lean/a.txt", b"hello\n", 0o644),
                         ("lean/new.txt", b"hello\n", 0o644), ("lean/link", None, "a.txt"),
                         ("outside.txt", b"hello\n", 0o644)])
        tar += tar_bytes([("lean/hidden.txt", b"hello\n", 0o644)])
        rc, r, _ = run(tmp, "bad", tar, [("100644", "blob", HELLO, "a.txt"), ("100644", "blob", HELLO, "gone.txt"),
                                         ("120000", "blob", blob(b"a.txt"), "link")])
        c = r["counts"]
        check(r["missing"] == ["gone.txt"], "missing from the archive: %s" % r["missing"])
        check(r["extra"] == ["hidden.txt", "new.txt"],
              "extra in the archive, the one after the end blocks included: %s" % r["extra"])
        check(r["listing_not_regular"] == [{"path": "link", "mode": "120000", "type": "blob"}],
              "a symbolic link in the listing is reported: %s" % r["listing_not_regular"])
        check(r["archive_not_regular"] == ["lean/link"] and r["outside_prefix"] == ["outside.txt"]
              and r["repeated_in_archive"] == ["a.txt"],
              "a link, an entry outside lean/ and a repeated path in the archive are reported: %s %s %s"
              % (r["archive_not_regular"], r["outside_prefix"], r["repeated_in_archive"]))
        check(rc == 1 and r["every_file_matches"] is False and c["matched"] == 1, "not a match: %s" % c)
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
