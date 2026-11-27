# Be the outsider: answer a question blind

Proof-Cairn-Shelf only calls an answer **REPLICATED** when a **different person** using a
**different tool** gets byte-identical answers **without seeing ours first**. This page is
for that person. You need a computer with about 70 GB free disk (or 8 GB if you stream
the file), Python or a language of your choice, and an afternoon.

## 1. Get the file and check it

Download `solution.ndjson.zst` from <https://math.mit.edu/~drew/grh/> (Andrew
Sutherland's lean4export export of the Lean RH proof).

| | |
|---|---|
| compressed size | 7,699,933,588 bytes |
| compressed SHA-256 | `61a8938ad5f5e57397c1c0e3b954916af546d9004ade01c3555744a681b05381` |
| uncompressed SHA-256 | `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` |

Unpack it with `zstd -dc --long=31`. If your hashes differ, stop: you have a different
file.

## 2. Pick up the questions, not our answers

The questions for a round live in this repository, under `results/` (for example
`results/stage3-rh-blind-round.json`). Each one names:
- a structure;
- a field and its index;
- what counts as an opening (below).

The round's public file (for example `results/blind-round-1.json`) has only our
**commitments**, which are useless without the salts. Please don't look at any other
answer to the same questions before you commit.

## 3. Use your own tool

Anything that wasn't written as part of `lean_stream.py` counts, for example:
- export-audit (`My-RH-proof/tools/export-audit`). Watch out: its plain name printer
  writes numeric name parts as `#`, so print full names properly, as
  `results/export-names/scan_export.py` does;
- a script you write yourself from the lean4export format;
- a Lean metaprogram run against a build, if you have one.

**What counts as an opening** (the same definitions for everyone):
- An expression **opens** field *i* of structure *S* if it is a `proj` on *S* at index
  *i*, or a `const` naming *S*'s accessor for that field.
- A declaration's **proof** roots are its `value` (theorems, definitions, opaques). For an
  `inductive` block they are the recursor rules' right-hand sides.
- Its **statement** roots are its `type`, or, for an `inductive` block, every type,
  constructor and recursor type. The block is named after its first type.
- A declaration lands in **opened_in_proof** if any proof root reaches an opening. It
  lands in **statement_only** if only statement roots do.
- Declarations named *S*, or inside *S*'s namespace (*S.something*), are *S*'s own and are
  left out. (Some questions list more structures under `own_structs`; leave those out
  too.)

## 4. Write your answer in the canonical form

```json
{"opened_in_proof":["A.b","A.c"],"statement_only":["D.e"]}
```

- Use full declaration names.
- Remove duplicates, and sort by plain Unicode code-point order (Python's `sorted`).
- Encode as UTF-8 with keys sorted, no spaces (`separators=(",", ":")`), non-ASCII
  characters written as themselves (not `\u` escapes), and no trailing newline.

Your **value hash** is the SHA-256 of exactly those bytes.

In Python: `hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()`.

## 5. Commit before you see ours

Pick a random salt of 32 hex characters and keep it private. Your commitment is:

```
sha256( "proof-cairn-shelf commitment v1\n" + salt + "\n" + value_hash + "\n" )
```

`python -I tools/shelf_stream.py commit VALUE_HASH` does this for you.

The salt matters. Without it, anyone could guess a small answer (like "nothing opens this
field") just by hashing the few possible answers.

Publish your commitments: open an issue on this repository with, for each question, the
structure, field, index and your commitment. Say which tool you used, and whether AI
helped.

## 6. Reveal

Once both sides have committed, both publish their salts, value hashes and answers.
- Anyone can check each commitment.
- Where the value hashes match, the answer is **REPLICATED**: a different tool and a
  different person, committed blind, with matching bytes.
- Where they don't, it is **DISPUTED**. Both answers stay, and the breadcrumb receipts
  show exactly which declarations differ.

You get named credit for every answer you replicate or dispute.
