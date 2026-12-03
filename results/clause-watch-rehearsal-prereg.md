# Clause watch, rehearsed on the two shelves we have (pre-registration)

Written 2026-11-30, before any hash of this comparison was computed. Not to be edited after it.

Stone 2b (FRAMEWORK.md, Addendum 6) compares a statement's definitions across two shelves, and waits
for a Mathlib shelf. This rehearses its machinery on shelves that already exist.

## Inputs

- RH: the reference index `5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`.
- Odd Ladder: `D:\ladder-export\ladder-index`, fingerprint
  `ad5b05a059cb18b1f34386a995227ea7e9d45d7cb5ca9550512fc52a994d780d`.

Both exports were made with Lean 4.33.1, so both hold parts of Lean's core library, with their ids
numbered differently.

## What is compared

A declaration line goes by the name of its first constant. A name is **shared** when it names a
declaration line on both shelves. A name that two lines print alike on either shelf is set aside and
listed, not guessed at. For each shared name, the portable hash of the whole declaration
(`tools/reading_list_fingerprint.py`; on RH with its names-only option) on the two shelves is
compared. Each comes out **same** or **changed**. Names on one shelf only are counted.

## Expectation

**Every shared name has the same portable hash on both shelves.** No count of shared names is
predicted.

Every changed entry is listed in full with both forms and investigated. A difference is not explained
away.

## Known when this was written

- The portable hashes of the ladder were shown not to change when its ids are renumbered
  (`reading-list-fingerprints.md`).
- Between the RH solution and challenge exports, three definitions differed only in a module name
  inside an auto-generated binder name (`challenge-statement-check.md`). Something of that kind could
  show up here too, for example in helper lemmas that Lean generates in whichever module first needs
  them. If it does, the expectation is not held.
- No comparison between these two shelves has been run.
