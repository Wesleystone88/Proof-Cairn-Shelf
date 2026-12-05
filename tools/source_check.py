#!/usr/bin/env python3
"""Do the files of a .tar.gz equal the files of a Git tree? Compared by path, Git blob id and executable bit.

    git ls-tree -r -z COMMIT > LISTING
    python -I tools/source_check.py LISTING ARCHIVE.tar.gz OUT.json [--strip lean/]

Written 4 December 2026 by Claude Code, JOB 120 of prompts/CC-12-tonight.md, without reading the code of
the check it repeats.

The archive is read as a stream; nothing is extracted and nothing in it is run. For every regular file the
Git blob id is computed (sha1 of "blob <size>\\0" and the bytes), with its path after the --strip prefix and
whether its owner may execute it (what Git records: mode 100755 or 100644). The listing is the output of
`git ls-tree -r -z`; Git itself is not run here, and no file contents are needed from the repository.

EVERY FILE MATCHES only if nothing is missing from the archive, extra in it or different; the listing holds
only regular files; and the archive holds no links or special entries, nothing outside the prefix and no
path twice. Directory entries are counted and otherwise ignored (a Git tree listing has none). The whole
decompressed stream is read, past the tar's end-of-archive blocks.

Exit 0 if every file matches, 1 if not, 2 if the comparison could not be made. Standard library only.
"""
import argparse
import gzip
import hashlib
import json
import os
import sys
import tarfile

REGULAR = ("100644", "100755")


def refuse(message):
    sys.stderr.write("refused: %s\n" % message)
    sys.exit(2)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_listing(path):
    """({path: (mode, blob id)} of the regular files, the other entries, sha256 of the listing's bytes)"""
    with open(path, "rb") as f:
        data = f.read()
    if not data.endswith(b"\0"):
        refuse("the listing does not end with a NUL: is it `git ls-tree -r -z`?")
    files, others, seen = {}, [], set()
    for record in data[:-1].split(b"\0"):
        head, tab, name = record.partition(b"\t")
        fields = head.split()
        if not tab or len(fields) != 3:
            refuse("a listing record is not `mode type id<TAB>path`: %r" % record[:120])
        mode, kind, oid = (x.decode("ascii") for x in fields)
        name = name.decode("utf-8", "surrogateescape")
        if name in seen:
            refuse("the listing names %r twice" % name)
        seen.add(name)
        if kind == "blob" and mode in REGULAR:
            files[name] = (mode, oid)
        else:
            others.append({"path": name, "mode": mode, "type": kind})
    return files, others, hashlib.sha256(data).hexdigest()


def read_archive(path, prefix):
    files, odd = {}, {"archive_not_regular": [], "outside_prefix": [], "repeated_in_archive": []}
    directories = exec_other = total = 0
    with gzip.open(path, "rb") as raw, \
            tarfile.open(fileobj=raw, mode="r|", ignore_zeros=True, encoding="utf-8",
                         errors="surrogateescape") as tar:
        for member in tar:
            if member.isdir():
                directories += 1
                continue
            if not member.isreg():
                odd["archive_not_regular"].append(member.name)
                continue
            digest, left = hashlib.sha1(b"blob %d\0" % member.size), member.size
            stream = tar.extractfile(member)
            while left:
                block = stream.read(min(left, 1 << 20))
                if not block:
                    refuse("the archive ends inside %r" % member.name)
                digest.update(block)
                left -= len(block)
            total += member.size
            if not member.name.startswith(prefix):
                odd["outside_prefix"].append(member.name)
                continue
            name = member.name[len(prefix):]
            if name in files:
                odd["repeated_in_archive"].append(name)
                continue
            if bool(member.mode & 0o111) != bool(member.mode & 0o100):
                exec_other += 1
            files[name] = ("100755" if member.mode & 0o100 else "100644", digest.hexdigest())
            tar.members = []                 # a stream: keep no list of the entries passed
    return files, odd, {"directory_entries": directories, "executable_only_for_others": exec_other,
                        "file_bytes": total}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("listing")
    ap.add_argument("archive")
    ap.add_argument("out")
    ap.add_argument("--strip", default="lean/")
    a = ap.parse_args(argv)
    if os.path.lexists(a.out):
        refuse("%s is already there" % a.out)
    listed, others, listing_sha = read_listing(a.listing)
    archive_sha = sha256_of(a.archive)
    found, odd, extra_facts = read_archive(a.archive, a.strip)
    other_paths = {x["path"] for x in others}
    different = []
    matched = 0
    for name in sorted(listed.keys() & found.keys()):
        want, got = listed[name], found[name]
        differs = [what for what, i in (("mode", 0), ("blob", 1)) if want[i] != got[i]]
        if differs:
            different.append({"path": name, "differs": differs, "listing": list(want), "archive": list(got)})
        else:
            matched += 1
    missing = sorted(listed.keys() - found.keys())
    extra = sorted(found.keys() - listed.keys() - other_paths)
    odd = {k: sorted(v) for k, v in odd.items()}
    every = not (missing or extra or different or others or any(odd.values()))
    res = {"archive_sha256": archive_sha, "archive_bytes": os.path.getsize(a.archive),
           "listing_sha256": listing_sha, "listing_bytes": os.path.getsize(a.listing),
           "stripped_prefix": a.strip,
           "counts": {"listing_files": len(listed), "listing_other_entries": len(others),
                      "archive_files": len(found), "matched": matched, "missing": len(missing),
                      "extra": len(extra), "different": len(different),
                      "listing_executables": sum(1 for m, _ in listed.values() if m == "100755"),
                      "archive_executables": sum(1 for m, _ in found.values() if m == "100755")},
           "every_file_matches": every, "missing": missing, "extra": extra, "different": different,
           "listing_not_regular": others}
    res.update(odd)
    res.update(extra_facts)
    with open(a.out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
        f.write("\n")
    print("archive sha256 %s" % archive_sha)
    print("listing sha256 %s" % listing_sha)
    print(json.dumps(res["counts"]))
    print("EVERY FILE MATCHES" if every else "NOT A MATCH")
    return 0 if every else 1


if __name__ == "__main__":
    sys.exit(main())
