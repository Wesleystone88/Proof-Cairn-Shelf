# Translator sample 0: 2 + 3 = 5, from nothing

| | |
|---|---|
| Date | 2026-11-27 |
| Asked for by | Timothy: *"give me a very simple lean like dead simple an show me how they make lean verify even says 1+1=2. Or 2+3=5"* |
| Built by | Claude (Anthropic; Claude Opus 5.5), Lean 4.33.1, no libraries |

## The file (`lean/Tiny/Count.lean`)

```lean
inductive N where              -- counting numbers: a start, and "one more"
  | zero : N
  | succ : N → N

def add : N → N → N            -- a + 0 = a ;  a + (b, plus 1) = (a + b), plus 1
  | a, zero   => a
  | a, succ b => succ (add a b)

def two   : N := succ (succ zero)
def three : N := succ (succ (succ zero))
def five  : N := succ (succ (succ (succ (succ zero))))

theorem two_plus_three : add two three = five := rfl
theorem real_two_plus_three : 2 + 3 = 5 := rfl     -- Lean's own numbers
```

## How Lean checks it: beads

`rfl` means "both sides are the same thing once you work them out." The checker works out
the left side by moving one bead at a time from the right pile to the outside:

```
add two three
= add (●●) (●●●)
= ● add (●●) (●●)      rule 2
= ●● add (●●) (●)      rule 2
= ●●● add (●●) ()      rule 2
= ●●● ●●               rule 1: a + 0 = a
= five ✓
```

## What was checked (27 November)

- `lake build` succeeds.
- `#print axioms`: **both theorems use no axioms at all**. Euclid (sample 1) uses the standard
  three, because its proof argues by contradiction.
- **A wrong claim is rejected.** `theorem wrong : add two three = two := rfl` fails with
  *"Not a definitional equality: the left-hand side add two three is not definitionally
  equal to the right-hand side two"*.
- **Lean's own numbers** check `2 + 3 = 5` with the same one word, `rfl`. The checker has
  built-in arithmetic for its real numbers, so it doesn't move beads one at a time.

## The bricks (`two_plus_three.ndjson`, lean4export 3.1.0)

The export of `two_plus_three` is **419 lines and 16 declarations**. The statement is **11
bricks** and the proof is **9** (`bricks-two_plus_three.txt`).

**Half of the 16 are machinery Lean generates** (`PUnit`, `PProd`, `N.below`, `N.brecOn`,
`N.brecOn.go`, `N.casesOn`, `add.match_1`, `add._f`). It's how "one step at a time"
definitions are guaranteed to stop. That's the reason real proofs reach millions of lines:
every bead and every safety rail is written out.

## The pin: a statement fingerprint

`python -I ../fingerprint.py two_plus_three.ndjson two_plus_three` prints:

```
36d83f731ba1be864a54f1b62fcf84c5dbce9ec9707a05c8db0e2d0dddb2f83b two_plus_three
```

It's computed from the statement's tree with constant names written out, not from line
numbers or export ids. A translation in the checked sidecar (FRAMEWORK.md, Addendum 3) is
pinned to this value, and it goes **stale** by itself if the statement ever changes.
Checked on 27 November:
- **Change the statement, the fingerprint moves.** In a copy, the right-hand side `five` was
  replaced by `two`. The fingerprint changed to `0ba78446…`.
- **Same statement, same fingerprint, whatever the export.** `Sample.exists_prime_above`
  gives `913a923c…` both from `euclid-cone.ndjson` (14,961 lines) and from a different export
  with different numbering (22,734 lines). `Sample.IsPrime` gives `92d5b2cf…` from both.

## A sidecar entry, by hand (what the translator would produce)

| Field | Value |
|---|---|
| declaration | `two_plus_three` |
| statement fingerprint | `36d83f73…c4d1`, full value above |
| maths | 2 + 3 = 5 |
| words | "two plus three is five" |
| conventions | numbers are built from a start and "one more"; `add` counts on from the right |
| load-bearing | `add`'s two rules; `two`, `three` and `five` as defined |
| examples | the bead calculation above (kernel-checked: it *is* the proof) |
| round trip | not needed: the statement is already a single equation |
| label | **DRAFT**, translation by Claude |

| file | sha256 |
|---|---|
| `lean/Tiny/Count.lean` | `e44009e9cffb08492b0b671c0d386225227599d124a201ab3987bb0276b6c4d1` |
| `two_plus_three.ndjson` | `8e54b0fd76c56a4caa267242d9928c59c090a474c4372c5c3b0f20ba6187f431` |
