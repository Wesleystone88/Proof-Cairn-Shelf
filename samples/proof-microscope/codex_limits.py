#!/usr/bin/env python3
"""Copy the one limitation Codex asked the page to show (BATCH-20, must item M1), unchanged, from its review.

    python -I samples/proof-microscope/codex_limits.py results/codex-reviews/batch-20/template_and_reasons.md \
        samples/proof-microscope/codex-limits.json

Codex's review of the RH page proposed, for the restatement of
New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding, a visible limitation that names the hypothesis the
restatement leaves out (`hF`). The words are Codex's, copied between its quotation marks. The source lines it names
(SeedRepresentation.lean 324 to 328 at Sernau 72fead10) were read by us: line 324 is `hF`, lines 325 to 328 are
`h_one` with the joined filter. Standard library only.
"""
import hashlib
import json
import sys

NODE = "New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding"
OPEN, CLOSE = "Proposed visible limitation: “", "” This preserves"
SOURCE_LINES = [324, 328]


def main(argv):
    path, out = argv
    with open(path, "rb") as f:
        raw = f.read().replace(b"\r\n", b"\n")
    text = raw.decode("utf-8-sig")
    start = text.index(OPEN) + len(OPEN)
    end = text.index(CLOSE, start)
    line = text.count("\n", 0, start) + 1
    data = {"review": "results/codex-reviews/batch-20/template_and_reasons.md",
            "sha256": hashlib.sha256(raw).hexdigest(),
            "limits": {NODE: {"text": text[start:end], "review_line": line, "source_lines": SOURCE_LINES}}}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    print(line, data["limits"][NODE]["text"][:70])


if __name__ == "__main__":
    main(sys.argv[1:])
