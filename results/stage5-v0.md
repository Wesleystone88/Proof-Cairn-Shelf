# Stage 5, version 0: two shelves and one catalogue

2026-11-30, branch `stage5-catalog`. Plan and expectations: [STAGE5.md](../STAGE5.md), committed
and pushed to `main` (`97bd02b`) before anything here was built.

**Credit note, 7 December 2026.** Human stones: 0 · AI stones: 11. All counts and uses of “stone” in the dated runs below use the rule in force at the time.

**Built:** [CATALOG.md](../CATALOG.md) (with `CATALOG.json`), the records under `shelves/`,
[one cairn page](../cairns/Wesleystone88.md), `tools/catalog.py`, `schema/`, and
`tests/check_catalog.py`. 2 shelves, 16 items.

**Four of the six expectations held. Two did not.** Everything was recorded and checked by one
person on one PC.

## The six expectations

| # | Expectation (short) | | What happened |
|---|---|---|---|
| 1 | `catalog.py check` prints no CORRUPT; every item whose file is on the PC prints OK | **HELD** | 16 OK, 0 MISSING, 0 CORRUPT (17:15 to 17:27) |
| 2 | RH fingerprints equal the published ones | **HELD** | export `5ea74b91…`, index `5a4ed377…` |
| 3 | Building twice gives byte-identical `CATALOG.json` and `CATALOG.md` | **HELD** | identical, and identical again built from a copy of the records in a new folder |
| 4 | Every cut's `derived_from.piece` is an export on its shelf | **HELD** | 7 of 7 |
| 5 | The cairn page lists only stones with a check and shows the rest as waiting; "today that is most things" | **NOT HELD** | only checked things are listed as stones, but they are most things: 16 stones, 1 waiting |
| 6 | The full suite passes, and no published file has moved or changed | **NOT HELD** as written | the suite passes and nothing moved; `README.md` gained one line, which STAGE5 §8 step 5 asks for. No other published file changed |

**About expectation 5.** STONES.md rule 1 counts a stone once "a second person, a second tool or
a written test agrees with it". By that rule most results already have one, because the same
person ran a second tool or a written test. **None involves a second person**, and the page says
so at the top. If only another person's check should count, the rule and the tool need to change,
and every stone here would go back to waiting.

The 16 stones are 14 items with a check, and 2 checks on the RH export, which was downloaded and
so is nobody's stone to have laid.

## Levels

Every item is **SINGLE-RUN**. Nothing is REPLICATED: that needs another person with another tool,
blind (FRAMEWORK.md Addendum 2). The cuts that nanoda accepted are also left at SINGLE-RUN, with
the kernel check listed: whether that should read LEAN-CONFIRMED is still an open question
(STAGE5 §9). The tool would allow it.

## The RH shelf's source fields

- `https://math.mit.edu/~drew/grh/lean.tar.gz` answered 404, so, as instructed for a failed
  download, the record gives the size only (239,275,554 bytes).
- His page does publish a SHA-256 for that archive, in its table of the run (not in
  `SHA256SUMS`): `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, for the 14
  parts from alpo.ge joined. **Not recomputed here and not in the record.**
- Mirror commit `e50d09817ad81469f737e8f637561e6ccf86c670`, read from the clone's ref file.

## Ladder checks run for these records

No published file showed these, so they were run on 2026-11-30 and are the evidence the ladder
records point to.

| Check | Result |
|---|---|
| The ladder export's SHA-256 | `4a673ad4225d185260e840997174039f95cc4d04f90d8b8ade7c49e16a368a38` |
| The C builder on that export | fingerprint `ad5b05a059cb18b1f34386a995227ea7e9d45d7cb5ca9550512fc52a994d780d`, every file identical to the Python builder's index |
| `tools/index_read.py regen` on the reference index | the export, byte for byte (same SHA-256) |

## What changed from the drafts

The drafts' own six tests passed unchanged. Codex's review found problems; new tests for them
were run against the draft first, where eight of ten failed.

| Codex finding | What was done |
|---|---|
| MUST: a cut could omit its source, or cite itself or an answer | a cut needs `derived_from` (piece, tool, rule, roots), and the piece must be an export on the same shelf |
| MUST: a bare `{"outcome": "agree"}` could raise a level and credit "?" | a check needs contributor, date, a method from a fixed list, outcome and evidence; each raised level needs its own kind of check |
| MUST: a trailing newline was accepted | records must be exactly canonical; `CATALOG.json` has no trailing newline |
| MUST: a careful mismatch was not a stone | it is the checker's stone; the item must then read DISPUTED |
| MUST: two names could share one cairn file; old pages stayed | collisions are refused; generated pages nobody has any more are removed |
| SHOULD: the maker of shared bytes could be named wrongly | each shelf's own record names the maker |
| SHOULD: mirrors and evidence links missing | both are shown |

Also changed, where STAGE5 and the draft differed or the real records needed it: manifests carry
MVP.md's `context`, `run` and `inputs` fields; unknown fields are refused; files brought in from
elsewhere (`origin: external`) are nobody's stone; `check` reads the paged store that holds the
RH export, and verifies every file of an index, not only its manifest.

The draft's three choices: the slug form `name@lean-<version>` is **kept**; a self-check counts
only when it used something other than the first run, now **including a kernel**; `check` still
**skips URLs**.

## Limits

- Synthetic tests and these records were written by the same author as the tool.
- Locations beginning `D:/` exist on one PC only. Anyone else sees MISSING, which is not an error.
- The cuts' evidence links point at commit `17963c0` on `cut-rehearsal`, which is not merged.
- Cited checks (Addendum 6, stone 3a) were not entered.
- The README's "Where it stands" table still says the catalogue is planned; it is left until this
  branch is merged.

## Changes made on 30 November, after the run above

Everything above is as it was recorded at the run, under the rules then in force. These are
Timothy's decisions, made after reading it.

**The stone rule changed** (STONES.md rule 1). A stone now counts only once **another person**
has checked something and agrees. The maker's own second tool, written test or kernel run is
shown as **checked by its maker**. Rebuilt under the new rule: **0 stones, 14 checked by their
maker, 1 waiting**, and 1 file brought in from elsewhere. Expectation 5 keeps its mark, which was
for the run as it happened. Where "16 stones" and the old rule appear above, they are history.
The mismatch rule (rule 2) is unchanged: a careful disagreement by another person is their stone.

**Lean-confirmed cuts.** A cut may read LEAN-CONFIRMED only when **Lean's own kernel** accepts
it. nanoda alone leaves it SINGLE-RUN, with the check listed. The tool now has a separate check
method, `lean kernel`, and enforces this. All seven cuts read SINGLE-RUN. (Later the same evening Lean's own kernel accepted six of them, which now read LEAN-CONFIRMED: [cuts-leanchecker.md](cuts-leanchecker.md).)

**The source archive was hashed.** The 14 parts named in the announcement
(`https://alpo.ge/lean.tar.gz.part01` to `part14`) were downloaded and joined: 239,275,554 bytes,
SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, **the same as the
figure Sutherland publishes**. Both are now in the RH shelf record. This replaces the "size only"
entry described above. The shelf record changed, so its fingerprint did too
(`39d05eef5a50…` to `80dc49284beb…`), and its 11 items point to the new one. Nothing was unpacked.

`cut-rehearsal` has since been merged into `main`; the cut evidence links still name commit
`17963c0`.
