# Translator sample 1: Euclid, from kernel bricks to plain words

*Start with sample 0, `sample0-two-plus-three/` (2 + 3 = 5 from nothing, and how the checker
works it out). `fingerprint.py` computes the statement fingerprint that a checked-sidecar
translation is pinned to (FRAMEWORK.md, Addendum 3).*

| | |
|---|---|
| Date | 2026-11-27 |
| Asked for by | Timothy: *"lets create a small sample with something real an difficult but known an exact"* |
| Built by | Claude (Anthropic; Claude Opus 5.5) |
| What it is | A **hand-made example of what the translator (FRAMEWORK.md, Addendum 3) should produce**, made to argue about. The translator itself doesn't exist yet. |

## Picture first

A Lean proof, once it's down at the kernel, is like a huge Lego model with its instructions
written one brick per line: "brick 12181 is `And` attached to brick 3562". No single line
means anything to a person. The meaning lives in what the bricks build: a definition or a
statement. So the translator has to work at the level of **built pieces** (declarations), and
use the bricks only as **receipts**, to point at exactly where something is.

This sample takes one real theorem and goes through every layer: bricks, Lean, maths, words.

## The theorem

**Euclid (around 300 BC): above every number there is a prime.** Equivalently, there is no
largest prime, so there are infinitely many. Every step of the result is known and exact,
and it has a genuine proof, not arithmetic.

It's written in plain Lean 4.33.1 with no Mathlib (`lean/Sample/Euclid.lean`), so every brick
is either in this file or in Lean's own core.
- **Kernel check.** `lake build` succeeds, and Lean's separate checker (`leanchecker
  Sample.Euclid`) accepts it.
- **Axioms.** `#print axioms` gives `[propext, Classical.choice, Quot.sound]`, the same
  three as the RH proof.
- **The export.** It was made with **lean4export 3.1.0 on Lean 4.33.1**, the same format and
  version as the RH export (lean4export commit `15f6055`, built here).

Mathlib proves the same theorem as `Nat.exists_infinite_primes`, with the same idea.

## Step 1: the cut (the reductor in miniature)

| | lines | declarations |
|---|---|---|
| everything Lean's core plus this file contains (`lean4export Sample.Euclid`) | 6,491,486 | 57,994 |
| only what `exists_prime_above` needs (`lean4export Sample.Euclid -- Sample.exists_prime_above`), saved as `euclid-cone.ndjson` | **14,961** | **354** |

So **99.8% of the lines can be cut**. lean4export does this cut itself when it's told which
theorem it's exporting. The shelf's reductor would do the same for an export that wasn't cut.

Of the 354 declarations that are left, **346 are Lean's own library**, including `Nat`, `Exists`,
`And` and `<`. Only **8 are ours**, and 2 of those 8 were made by the compiler, not by a person.
In the order they appear in the export, which is the order a translator should work in
(everything comes after what it uses):

| line | kind | declaration | who made it |
|---|---|---|---|
| 1038 | def | `Sample.IsPrime` | person |
| 1198 | def | `Sample.fact.match_1` | **compiler** (from `fact`'s pattern matching) |
| 1236 | def | `Sample.fact._f` | **compiler** (from `fact`'s recursion) |
| 1242 | def | `Sample.fact` | person |
| 2962 | thm | `Sample.fact_pos` | person |
| 11966 | thm | `Sample.exists_prime_dvd` | person |
| 12491 | thm | `Sample.dvd_fact` | person |
| 14961 | thm | `Sample.exists_prime_above` | person |

**The list to translate is 6 declarations.** That's the "very finite list of lines" from
Addendum 3, for this theorem.

Bonus check: the stage-3b tools, `order_check.py` and `ordercheck.awk`, were run on both
exports (6.5 million lines and 15 thousand lines). Expressions start at 0, the ids are dense
and in order, nothing is used before it's defined, there are no unknown keys, and the two
tools' answers are byte-identical. These are two more real lean4export outputs that fit what
STAGE3B.md predicts. It is not the pre-registered RH run.

## Step 2: the headline statement, brick by brick

`python -I bricks.py euclid-cone.ndjson Sample.exists_prime_above` (full output in
`bricks-exists_prime_above.txt`). The statement is **19 bricks**, and its proof is **270**.

```text
L14812: for all `n` of type ...  (forallE)
  L7: the constant `Nat`
  L14811: apply ... to ...
    L933: apply ... to ...
      L932: the constant `Exists`
      L7: the constant `Nat`
    L14810: function of `p`  (lam)
      L7: the constant `Nat`
      L14809: apply ... to ...
        L14808: apply ... to ...
          L109: the constant `And`
          L4382: apply ... to ...
            L4381: apply ... to ...
              L2457: apply ... to ...
                L2455: apply ... to ...
                  L2454: the constant `LT.lt`
                  L7: the constant `Nat`
                L2456: the constant `instLTNat`
              L27: bound variable = `n`
            L18: bound variable = `p`
        L11479: apply ... to ...
          L11478: the constant `Sample.IsPrime`
          L18: bound variable = `p`
```

Raw, the top five bricks and the declaration (trimmed) look like this:

```text
{"app":{"arg":3562,"fn":74},"ie":12181}
{"app":{"arg":9225,"fn":12181},"ie":12182}
{"ie":12183,"lam":{"binderInfo":"default","body":12182,"name":14,"type":1}}
{"app":{"arg":12183,"fn":704},"ie":12184}
{"forallE":{"binderInfo":"default","body":12184,"name":4,"type":1},"ie":12185}
{"thm":{"name":2253,"type":12185,...}}
```

**What the bricks say that a careless translation drops:**
- **"there is a p"** is two bricks: `Exists` applied to a *function* of `p` (L932 + L14810).
- **"n < p"** is five bricks: `LT.lt` at type `Nat`, using the instance `instLTNat`. The `Nat`
  matters: **whole numbers 0, 1, 2, …**, no negatives and no fractions.
- **"p is prime"** is just `Sample.IsPrime p`. Everything that "prime" means is in *our*
  definition, which has to be translated first.

## Step 3: the layers, declaration by declaration

Every row's translation is a **draft by Claude**, so each starts as SINGLE-RUN (see Step 5).

| Declaration | Lean statement | Maths | Plain words | Hidden conventions the translation must keep |
|---|---|---|---|---|
| `fact` | `fact 0 = 1`, `fact (n+1) = (n+1) * fact n` | n! | "n factorial: 1 × 2 × … × n" | **0! = 1** |
| `IsPrime p` | `2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p` | p is prime | "p is at least 2, and the only numbers that divide it are 1 and p" | **1 is not prime**; `d ∣ p` means p = d·c for some whole c |
| `fact_pos` | `0 < fact n` | n! > 0 | "a factorial is never zero" | |
| `dvd_fact` | `0 < k → k ≤ n → k ∣ fact n` | 1 ≤ k ≤ n ⇒ k ∣ n! | "every number from 1 to n divides n!" | k = 0 is excluded |
| `exists_prime_dvd` | `2 ≤ m → ∃ p, IsPrime p ∧ p ∣ m` | m ≥ 2 ⇒ some prime divides m | "every number from 2 up has a prime factor" | |
| **`exists_prime_above`** | `∀ n, ∃ p, n < p ∧ IsPrime p` | ∀n ∈ ℕ ∃ prime p > n | **"whatever number you pick, there is a prime bigger than it"** | strictly bigger (`<`, not `≤`) |

**The proof, in words, pinned to the declarations.** Pick any n.
1. Look at n! + 1. It is at least 2 (`fact_pos`).
2. So it has a prime factor p (`exists_prime_dvd`).
3. Suppose p were n or smaller. Then p divides n! (`dvd_fact`).
4. It also divides n! + 1, so it divides their difference, 1, which is impossible for a
   prime. So p is bigger than n.

The kernel's version of this is 270 bricks, mostly the machinery that `have`, `obtain` and
`refine` write. **The translator should translate the person's steps (the source) and keep
the kernel proof as the receipt.**

## Step 4: checking a translation, two ways, both by the kernel

**A. Worked examples.** These are cheap, and they catch wrong readings. All of them are
theorems in `Euclid.lean`:

| n | n! + 1 | kernel-checked facts | what it shows |
|---|---|---|---|
| 3 | 7 | `example_three : fact 3 + 1 = 7`, `seven_is_prime` | the prime above 3 can be n! + 1 itself |
| 4 | 25 = 5 × 5 | `example_four : fact 4 + 1 = 25`, `twenty_five_not_prime`, `five_is_prime` | **n! + 1 is not always prime.** The prime is a *factor* of it, here 5, which is above 4. |

So the tempting translation **"n! + 1 is a prime bigger than n" is wrong**, and the n = 4
example refutes it with a kernel check. The proof never says that.

**B. Round trip.** This is the strong check. Take the English, write it back into Lean, and
have the kernel prove the two say the same thing. For the wording "there is no largest
prime":

```lean
theorem two_wordings_agree :
    (∀ n, ∃ p, n < p ∧ IsPrime p) ↔ ¬ ∃ N, ∀ p, IsPrime p → p ≤ N
```

It's proven in the file, both directions, and checked by the kernel. So the sentence
**"there is no largest prime" is a checked translation of the theorem**, and not just a
paraphrase someone liked.

## Step 5: labels for translations (proposed)

Translations are answers on the shelf like any other, so they get labels. A translation is
never called verified just because the Lean is.

| Label | Meaning | In this sample |
|---|---|---|
| DRAFT | written by a machine or a person, unchecked (the shelf's SINGLE-RUN) | every row in Step 3 |
| EXAMPLES CHECKED | its predictions on concrete numbers match kernel-checked examples | the main statement, for n = 3 and n = 4 |
| ROUND-TRIP CHECKED | written back into Lean and proven equivalent by the kernel | **"there is no largest prime"** |
| REVIEWED | a named person compared it with the Lean statement and signed off | none yet |
| REFUTED | a kernel-checked example or proof contradicts it | **"n! + 1 is a prime bigger than n"** |

## What this sample taught about designing the translator

1. **Bricks carry no meaning alone.** One sentence took 19 bricks. Translate built pieces
   (declarations), and use bricks only to point.
2. **Definitions first, in export order.** A theorem's translation is only as good as the
   translations of the definitions it uses (`IsPrime` here). The export order is already
   the right order, because everything comes after what it uses.
3. **Show the hidden conventions.** Whole numbers only, 0! = 1, 1 isn't prime, strict `<`.
   Each one should be a footnote that points at the brick that shows it. The red team's
   ζ(1) finding was exactly this kind of convention.
4. **Fold compiler-made pieces into their parent.** `fact._f` and `fact.match_1` aren't
   anybody's ideas. meta-codex ran into the same thing with `_proof_` helper names.
5. **Translate the person's proof steps, not the kernel term.** 270 bricks versus 4
   sentences. The kernel term is the receipt.
6. **Two checks.** Worked examples are cheap and catch wrong readings. A round trip is
   strong, and the kernel decides it.
7. **Scale.** Euclid needs 6 human-written declarations. The RH proof's own declarations
   will be thousands even after cutting, so the reductor runs first and the translator
   works down its list.

## Not done yet

- **"The cut proves itself."** `euclid-cone.ndjson` hasn't been re-checked by an export
  checker (`lean4lean --import`, or nanoda) here. The Lean 4.33.1 `leanchecker` checked the
  compiled module, not the export file.
- **Euclid is on the easy end of "difficult".** A good second sample would be a real
  declaration from the RH proof's own list, for example one of the structures from stage 3,
  where the hidden conventions are the hard part.

## Reproduce

```bash
cd samples/translator/lean && lake build            # Lean 4.33.1, no Mathlib, seconds
# lean4export at commit 15f6055 (format 3.1.0), built with Lean 4.33.1:
lean4export Sample.Euclid -- Sample.exists_prime_above > euclid-cone.ndjson
python -I bricks.py euclid-cone.ndjson Sample.exists_prime_above
```

| file | sha256 |
|---|---|
| `lean/Sample/Euclid.lean` | `0de598b0f3f934447da72a06eb31c1cf5714324a9a22e125d7418f399c62af5a` |
| `euclid-cone.ndjson` | `3e5e830c9dcd6782952b50d05c7ebc546d91eff2246d4601611737e775b13052` |
| full environment export (not included: 347 MB) | `bea7ee10e63812b5dc089c5aeb685064d36924ee62986a9a3296e0c58d09f011` |
