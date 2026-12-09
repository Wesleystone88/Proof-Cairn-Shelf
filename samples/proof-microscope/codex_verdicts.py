#!/usr/bin/env python3
"""Copy Codex's verdict words, and nothing else, from the two reviews of Dot's restatements.

    python -I samples/proof-microscope/codex_verdicts.py C30.md C37-atlas-review.md OUT.json

The reviews are not in this repository. C30 judged the eleven rows of results/heavy-branch-statements.md,
C37 the eighteen rows of results/atlas-statements.md. Standard library only.
"""
import hashlib
import json
import re
import sys

WORDS = ("matches", "matches with a difference", "does not match")


def c30(text):
    """{declaration's last name: verdict} for the numbered rows under "Eleven declarations"."""
    part = text.split("## Eleven declarations", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\d+\. \*\*([^*]+)\*\* — (?:private )?`([^`]+)`", part, re.M)
    return {name.split(".")[-1]: word.lower() for word, name in rows}


def c37(text):
    """{declaration's last name: verdict} for the rows of the section tables."""
    rows = re.findall(r"^\| \d+\. `([^`]+)` — \*\*([^*]+)\*\* \|", text, re.M)
    return {name.split(".")[-1]: word.lower() for name, word in rows}


def main(argv):
    first, second, out = argv
    reviews = {}
    for key, path, read, count in (("C30", first, c30, 11), ("C37", second, c37, 18)):
        with open(path, "rb") as f:
            raw = f.read().replace(b"\r\n", b"\n")
        got = read(raw.decode("utf-8"))
        if len(got) != count or not set(got.values()) <= set(WORDS):
            raise SystemExit("%s: expected %d verdicts, read %r" % (key, count, got))
        reviews[key] = {"sha256": hashlib.sha256(raw).hexdigest(), "verdicts": got}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(reviews, f, indent=1, sort_keys=True)
        f.write("\n")
    for key, review in sorted(reviews.items()):
        words = list(review["verdicts"].values())
        print(key, ", ".join("%d %s" % (words.count(w), w) for w in WORDS))


if __name__ == "__main__":
    main(sys.argv[1:])
