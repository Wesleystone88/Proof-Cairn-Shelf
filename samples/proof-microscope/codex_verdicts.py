#!/usr/bin/env python3
"""Copy Codex's verdict words, and one sentence of its reason for each, from the two reviews of Dot's restatements.

    python -I samples/proof-microscope/codex_verdicts.py results/codex-reviews/C30.md \
        results/codex-reviews/C37-atlas-review.md samples/proof-microscope/codex-verdicts.json

C30 judged the eleven rows of results/heavy-branch-statements.md, C37 the eighteen rows of
results/atlas-statements.md. The reasons are Codex's own sentences, copied unchanged (only the ** that marks bold
is dropped). They are chosen by one rule: for "matches with a difference", the first sentence that says what the
statement leaves out or changes; for "matches", the first sentence that says what the header states. PICKS holds the
sentence number for each row; a test checks that every reason is a sentence of the review. The words are Codex's;
the choice of sentence is ours. Standard library only.
"""
import hashlib
import json
import re
import sys

WORDS = ("matches", "matches with a difference", "does not match")

# sentence number (counting from 1, after the "Sheet ..." locators are dropped) chosen for each row
PICKS = {
    "C30": {"integral_forms_long": 4, "exists_hasSmallRatios_heightLe_liftDeterminant_div": 6,
            "exists_isRegularFamily": 3, "exists_mFoldTwist_hasDenominatorsLe": 4, "sphericalCompat_of_odd": 1,
            "sphericalCompat_of_split": 2, "exists_rep_of_free_weight": 3, "exists_rep_of_cuspidal_type": 2,
            "exists_padicRep_of_cuspidal_type_at_embedding": 1, "exists_padicRep_of_pel": 2, "exists_galois_rep": 2},
    "C37": {"riemannHypothesis": 2, "grh": 2, "eventually_primeRemainder_le_rpow": 1,
            "eventually_primeRemainder_natCast_le": 2, "primeRemainder_le": 1, "star_inequality": 1,
            "integral_forms_long": 2, "denominatorLe_clearingBound": 2, "heightLe_liftDeterminant_ratio": 3,
            "exchange_identity": 4, "enoughInjectives": 1, "nonempty_universalFamily": 2,
            "exists_length_shaOdd_le": 3, "exists_place_above_ne": 4, "exists_isCoefficientSystem": 3,
            "exists_weak_baseChange": 1, "exists_galRep_charpoly_eq_of_forall_embedding": 2, "exists_mem_jumps": 2},
}


def sentences(body):
    """The sentences of one row's text, without the "Sheet ..." locators that close it."""
    parts = re.split(r"(?<=[.”])\s+(?=[A-Z“`*(])", body.strip().lstrip(".,").strip())
    return [p for p in parts if not p.startswith("Sheet ") and not p.startswith("read with its reference")]


def c30(text):
    """[(declaration's last name, verdict, body, line)] for the numbered rows under "Eleven declarations"."""
    start = text.index("## Eleven declarations")
    part = text[start:].split("\n## ", 1)[0]
    out = []
    for m in re.finditer(r"^\d+\. \*\*([^*]+)\*\* — (?:private )?`([^`]+)`(.*)$", part, re.M):
        out.append((m.group(2).split(".")[-1], m.group(1).lower(), m.group(3),
                    text.count("\n", 0, start + m.start()) + 1))
    return out


def c37(text):
    """The same for the rows of the section tables."""
    out = []
    for m in re.finditer(r"^\| \d+\. `([^`]+)` — \*\*([^*]+)\*\* \|(.*)\|\s*$", text, re.M):
        out.append((m.group(1).split(".")[-1], m.group(2).lower(), m.group(3), text.count("\n", 0, m.start()) + 1))
    return out


def read(key, text, rows, count):
    got, reasons = {}, {}
    for name, word, body, line in rows(text):
        got[name] = word
        said = sentences(body)
        pick = PICKS[key].get(name)
        if pick is None or not 1 <= pick <= len(said):
            raise SystemExit("%s: no sentence picked for %s" % (key, name))
        reasons[name] = {"text": said[pick - 1].replace("**", ""), "sentence": pick, "line": line}
    if len(got) != count or not set(got.values()) <= set(WORDS) or set(PICKS[key]) != set(got):
        raise SystemExit("%s: expected %d verdicts, read %r" % (key, count, got))
    return got, reasons


def main(argv):
    first, second, out = argv
    reviews = {}
    for key, path, rows, count in (("C30", first, c30, 11), ("C37", second, c37, 18)):
        with open(path, "rb") as f:
            raw = f.read().replace(b"\r\n", b"\n")
        got, reasons = read(key, raw.decode("utf-8"), rows, count)
        reviews[key] = {"sha256": hashlib.sha256(raw).hexdigest(), "verdicts": got, "reasons": reasons}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(reviews, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    for key, review in sorted(reviews.items()):
        words = list(review["verdicts"].values())
        print(key, ", ".join("%d %s" % (words.count(w), w) for w in WORDS))


if __name__ == "__main__":
    main(sys.argv[1:])
