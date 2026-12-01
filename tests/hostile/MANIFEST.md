# C3 fixture manifest — untested

The outcomes below are predictions for the frozen Python index builder and the catalogue draft. “Accept” means accepted as an index input or a catalogue record. It makes no claim about a Lean kernel. Index diagnostics use zero-based export lines and the prefix `REFUSED: line …`; match the distinctive message listed here. Every export is an independent small file. For catalogue cases, supply the **case directory** as the root, not an individual JSON file and not the directory holding all cases.

Export citations are to `codex-lane/snapshot-main/tools/index_build.py`, `codex-lane/snapshot-main/INDEX.md` and `codex-lane/snapshot-main/INDEX-ERRATA.md`. Catalogue citations are to `specs/catalog-draft/catalog.py` and `specs/STAGE5.md`.

| Fixture file | Condition, rule and expected outcome |
|---|---|
| [exports/second-meta.ndjson](exports/second-meta.ndjson) | R1, index_build.py:376. Second metadata line. Refuse: `R1: a second meta line`. |
| [exports/empty-line.ndjson](exports/empty-line.ndjson) | R2, :301. Blank interior record. Refuse: `R2: empty line`. |
| [exports/empty-inductive.ndjson](exports/empty-inductive.ndjson) | R3, :535–550. Refuse: `R3: an inductive block with no types`. |
| [exports/duplicate-id.ndjson](exports/duplicate-id.ndjson) | R4, :464–467. Refuse: `R4: expr id 0 where 1 was due`. |
| [exports/reserved-reference.ndjson](exports/reserved-reference.ndjson) | R5, :116–120,469–476. Reserved NONE as a sort reference. Refuse: `R5: a reference equals 0xFFFFFFFF, the NONE marker`. |
| [exports/forward.ndjson](exports/forward.ndjson) | R4, INDEX.md:42–47. Dense ids; both app references point forward. Accept as an index. An ordering audit has a different job. |
| [exports/lone-surrogate.ndjson](exports/lone-surrogate.ndjson) | R3, INDEX-ERRATA.md:12–17; builder :148–158. Unpaired escaped surrogate. Refuse: `R3: a lone surrogate in a string`. |
| [exports/long-nat.ndjson](exports/long-nat.ndjson) | §4.1, :455–457. 300 decimal digits in a JSON string. Accept and preserve the digits. |
| [exports/escaped-string.ndjson](exports/escaped-string.ndjson) | §4.1 and §5, :458–460. Valid escapes and paired surrogate. Accept; rebuild original bytes via the exception record where canonical spelling differs. |
| [exports/nested-metadata.ndjson](exports/nested-metadata.ndjson) | §4.1, :450–454. Nested metadata keys named like ids are data. Accept. |
| [exports/unknown-level-param.ndjson](exports/unknown-level-param.ndjson) | §4.4, :528–531,553–559; INDEX-ERRATA.md:33. No name row for the parameter in levelParams. Accept at the index layer; the field is preserved as supplied. |
| [exports/deep-app.ndjson](exports/deep-app.ndjson) | §4.1 and R4, :305–308,464–476. A long left-associated app spine within the requested line cap. Accept at the index layer; this open term is not a kernel proof. |
| [exports/structured-names.ndjson](exports/structured-names.ndjson) | §4.1–4.4, :331–350,478–486,553–559. Dotted string part, numeric part, Unicode part, empty levelParams and a constant with zero universe arguments. Accept. |
| [exports/missing-constructor.ndjson](exports/missing-constructor.ndjson) | §4.4, :532–551. Rule names an existing name that no constructor row defines. Accept in the index; the rule shape and integer fields are checked, not constructor ownership. |
| [catalog/slug/shelves/alpha@lean-4.33.1/shelf.json](catalog/slug/shelves/alpha@lean-4.33.1/shelf.json) | Folder is alpha, record says beta. Refuse: `does not match its folder` (catalog.py:88–91). |
| [catalog/no-shelf/shelves/alpha@lean-4.33.1/shelf.json](catalog/no-shelf/shelves/alpha@lean-4.33.1/shelf.json) | Supporting shelf record; accept individually. Identity is the digest of canonical record bytes (catalog.py:80–99). |
| [catalog/no-shelf/shelves/alpha@lean-4.33.1/items/orphan.json](catalog/no-shelf/shelves/alpha@lean-4.33.1/items/orphan.json) | Unknown shelf digest. Refuse: `points to no known shelf` (:110–111). |
| [catalog/cross-cut/shelves/alpha@lean-4.33.1/shelf.json](catalog/cross-cut/shelves/alpha@lean-4.33.1/shelf.json) | Supporting shelf record; accept individually. Identity is the digest of canonical record bytes (catalog.py:80–99). |
| [catalog/cross-cut/shelves/beta@lean-4.33.1/shelf.json](catalog/cross-cut/shelves/beta@lean-4.33.1/shelf.json) | Supporting shelf record; accept individually. Identity is the digest of canonical record bytes (catalog.py:80–99). |
| [catalog/cross-cut/shelves/alpha@lean-4.33.1/items/source.json](catalog/cross-cut/shelves/alpha@lean-4.33.1/items/source.json) | Supporting source export item on alpha; accept individually (:101–122). |
| [catalog/cross-cut/shelves/beta@lean-4.33.1/items/cut.json](catalog/cross-cut/shelves/beta@lean-4.33.1/items/cut.json) | The export exists only on alpha. Refuse: `derived_from.piece is not an item on the same shelf` (:123–128; STAGE5.md:193). |
| [catalog/citation/shelves/alpha@lean-4.33.1/shelf.json](catalog/citation/shelves/alpha@lean-4.33.1/shelf.json) | Supporting shelf record; accept individually. Identity is the digest of canonical record bytes (catalog.py:80–99). |
| [catalog/citation/shelves/alpha@lean-4.33.1/items/reported.json](catalog/citation/shelves/alpha@lean-4.33.1/items/reported.json) | Only a reported check supports REPLICATED. Refuse: `level REPLICATED with no agreeing check that was actually run` (:129–133). |
| [catalog/noncanonical/shelves/alpha@lean-4.33.1/shelf.json](catalog/noncanonical/shelves/alpha@lean-4.33.1/shelf.json) | Extra space inside JSON. Refuse: `is not canonical JSON` (:68–73), independently of the final newline convention. |
| [catalog/duplicate/shelves/alpha@lean-4.33.1/shelf.json](catalog/duplicate/shelves/alpha@lean-4.33.1/shelf.json) | Supporting shelf record; accept individually. Identity is the digest of canonical record bytes (catalog.py:80–99). |
| [catalog/duplicate/shelves/alpha@lean-4.33.1/items/a.json](catalog/duplicate/shelves/alpha@lean-4.33.1/items/a.json) | First manifest for this payload. Accept alone (:118–122). |
| [catalog/duplicate/shelves/alpha@lean-4.33.1/items/b.json](catalog/duplicate/shelves/alpha@lean-4.33.1/items/b.json) | Second manifest on the same shelf, same payload, different title. Refuse: `describe the same payload on one shelf` (:118–122). |

**Byte conventions.** Leave the LF delimiters and the interior empty record in the exports. The catalogue draft compares canonical JSON to file bytes after stripping final LF characters and hashes canonical object bytes (`catalog.py:68–74,94–96`). The fixtures use that draft convention. The frozen MVP instead calls for no trailing newline (`codex-lane/snapshot-main/MVP.md:45`). When exercising a stricter catalogue, remove only the terminating LF in temporary JSON copies before checking the case-specific outcomes. Leave the interior extra space in the noncanonical case. Shelf links inside manifests identify the canonical bytes without LF. Payloads are synthetic labels; the refusal checks need only the records.

**Open compatibility question.** A later catalogue that supports multiple provenance manifests per payload may intentionally change the duplicate-payload rule. The expectation above belongs to the cited draft. Likewise a later semantic export checker may flag the missing constructor, undeclared parameter or open term. These inputs distinguish index-format acceptance from that later check.
