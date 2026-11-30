#!/usr/bin/env python3
"""Check the repository's documents: links that go nowhere, anchors that don't exist,
and fingerprints written two different ways.

    python -I tools/check_docs.py [--root REPO] [--files-from LIST]

Reads every tracked .md and .html file (from `git ls-files` when git is there,
else by walking the folder). Reports:

  LINK    a relative link or src whose file doesn't exist
  ANCHOR  a link to a Markdown heading (#something) that the target file lacks
  REPO    a link to this repository on github.com whose path doesn't exist here
  HEX     two different hex strings that share their first 8 characters, which
          usually means a fingerprint was copied wrongly somewhere

External links are not fetched. Exit code 1 if anything is reported.

DRAFT, written 2026-11-30. Standard library only.
"""
import argparse
import html
import os
import re
import subprocess
import sys
from collections import defaultdict
from urllib.parse import unquote

MD_LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
MD_IMG = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)>?")
HTML_REF = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.I)
FENCE = re.compile(r"^(```|~~~)")
HEX = re.compile(r"(?<![0-9a-fA-F])([0-9a-f]{12,64})(?![0-9a-fA-F])")
OWN_REPO = re.compile(r"https://github\.com/Wesleystone88/Proof-Cairn-Shelf/(?:blob|tree)/main/([^)#?\s\"'>]+)", re.I)


def tracked(root):
    try:
        out = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, check=True)
        return [p for p in out.stdout.decode("utf-8").splitlines() if p]
    except (OSError, subprocess.CalledProcessError):
        files = []
        for base, dirs, names in os.walk(root):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            files += [os.path.relpath(os.path.join(base, n), root).replace(os.sep, "/") for n in names]
        return files


def slug(heading):
    """GitHub's anchor for a Markdown heading."""
    text = re.sub(r"<[^>]+>", "", heading).strip().lower()
    text = re.sub(r"[`*_~\[\]()]", "", text)
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_of(path):
    found, counts = set(), defaultdict(int)
    in_fence = False
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if FENCE.match(line.strip()):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                s = slug(m.group(1))
                found.add(s if counts[s] == 0 else "%s-%d" % (s, counts[s]))
                counts[s] += 1
            for a in re.findall(r"""<a\s+(?:name|id)\s*=\s*["']([^"']+)["']""", line):
                found.add(a)
    return found


def prose(path):
    """The file's text with fenced code blocks blanked, so code isn't read as links."""
    out, in_fence = [], False
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if path.endswith(".md") and FENCE.match(line.strip()):
                in_fence = not in_fence
                out.append("\n")
                continue
            out.append("\n" if in_fence else line)
    return "".join(out)


def check(root, files):
    problems = []
    anchor_cache = {}
    have = set(files)
    hexes = defaultdict(set)
    docs = [p for p in files if p.endswith((".md", ".html"))]
    for rel in docs:
        path = os.path.join(root, rel)
        text = prose(path)
        for m in HEX.finditer(text):
            hexes[m.group(1)[:8]].add(m.group(1))
        refs = MD_LINK.findall(text) + MD_IMG.findall(text) if rel.endswith(".md") else []
        refs += HTML_REF.findall(text)
        for m in OWN_REPO.finditer(text):
            target = unquote(m.group(1)).rstrip("/.,")
            if target not in have and not any(p.startswith(target + "/") for p in have):
                problems.append(("REPO", rel, m.group(0)))
        for ref in refs:
            ref = html.unescape(ref.strip())
            if re.match(r"^[a-z][a-z0-9+.-]*:", ref, re.I) or ref.startswith("//"):
                continue
            target, _, frag = ref.partition("#")
            target = unquote(target.split("?")[0])
            if target:
                full = os.path.normpath(os.path.join(os.path.dirname(path), target))
                if not os.path.exists(full):
                    problems.append(("LINK", rel, ref))
                    continue
            else:
                full = path
            if frag and full.endswith(".md") and os.path.isfile(full):
                if full not in anchor_cache:
                    anchor_cache[full] = anchors_of(full)
                if frag.lower() not in anchor_cache[full] and not re.match(r"^L\d+", frag):
                    problems.append(("ANCHOR", rel, ref))
    for prefix, values in sorted(hexes.items()):
        longest = sorted(values, key=len, reverse=True)
        clash = [v for v in longest if not any(w.startswith(v) for w in longest if w != v)]
        if len(clash) > 1:
            problems.append(("HEX", prefix, " vs ".join(sorted(clash))))
    return problems, len(docs)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    problems, n = check(a.root, tracked(a.root))
    for kind, where, what in problems:
        print("%-6s %s: %s" % (kind, where, what))
    print("%d documents read, %d problems" % (n, len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
