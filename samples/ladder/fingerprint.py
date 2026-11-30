"""Print the Odd Ladder's fingerprint, for stone 1 of Proof-Cairn-Shelf.

Run watch.py first, then, in this folder:

    python fingerprint.py

The fingerprint is the SHA-256 of ladder-data.json written in one fixed way
(keys sorted, no spaces, UTF-8), leaving out the "lean_version" line, because
that line names your operating system. Runs with the same Lean version should
give the same fingerprint on any computer. If yours differs, post it anyway:
a careful mismatch is a stone too.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LADDER_LEAN_SHA256 = "201b2f562d9fd32f57a6e801ac3e7f088b64f877d3eba0a2a54d3f338066b2e8"


def main():
    data_path = os.path.join(HERE, "ladder-data.json")
    if not os.path.exists(data_path):
        sys.exit("No ladder-data.json here yet. Run: python watch.py")
    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("captured_by_lean"):
        sys.exit("ladder-data.json was not filled in by Lean. Run: python watch.py")
    with open(os.path.join(HERE, "Ladder.lean"), "rb") as f:
        lean_sha = hashlib.sha256(f.read()).hexdigest()

    version = data.pop("lean_version", "unknown")
    blob = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    fingerprint = hashlib.sha256(blob.encode("utf-8")).hexdigest()

    thms = [i for i in data["items"] if i["kind"] == "theorem"]
    moves = sum(len(t["moves"]) for t in thms)
    # A list Lean never gave us is not the same as an empty one.
    missing = any(t.get("axioms") is None for t in thms)
    with_axioms = sum(1 for t in thms if t.get("axioms"))

    if lean_sha == LADDER_LEAN_SHA256:
        print("Ladder.lean      ", "unchanged")
    else:
        print("Ladder.lean      ", "CHANGED, sha256", lean_sha)
    print("Lean             ", version)
    print("Theorems         ", len(thms))
    print("Moves            ", moves)
    if missing:
        print("Using any axiom    not captured")
    else:
        print("Using any axiom  ", with_axioms)
    print("Fingerprint      ", fingerprint)


if __name__ == "__main__":
    main()
