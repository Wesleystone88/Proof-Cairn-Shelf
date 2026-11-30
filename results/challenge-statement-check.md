# The statement check against the challenge export

2026-11-30, as pre-registered in [challenge-statement-check-prereg.md](challenge-statement-check-prereg.md). Tool: `tools/statement_check.py`.

**Comparator already checked that the solution proves these exact statements; this repeats the statement half of that check with a different method, and lists every definition by name so anyone can read them.**

## Result

| Expectation | |
|---|---|
| (a) Both builders index the challenge export with the same fingerprint | **HELD** (`56efa7804ee4…`) |
| (b) `riemannHypothesis`'s reading list is the same set of names in both exports | **HELD** (2,448) |
| (c) Every one has the same portable hash, and so does the theorem's statement | **HELD** |
| (d) The same for the other four theorems | **NOT HELD**: one definition differs for three of them; `riemannZeta_eq_zero_re` matches |

**The three differences are one auto-generated binder name each, which contains the name of the module it was made in.** Nothing else differs. Details below.

| Theorem | Listed (challenge / solution) | Names only one side | Definitions that differ | Statement hash |
|---|---|---|---|---|
| `riemannHypothesis` | 2,448 / 2,448 | 0 | none | same |
| `riemannZeta_eq_zero_re` | 2,448 / 2,448 | 0 | none | same |
| `LFunction_ne_zero_of_half_lt_re` | 2,527 / 2,527 | 0 | `DirichletLNonvanishingRightOfHalf` | same |
| `LFunction_eq_zero_re` | 2,524 / 2,524 | 0 | `DirichletLZerosOnLine` | same |
| `LFunction_eq_zero_re_of_isPrimitive` | 2,565 / 2,565 | 0 | `PrimitiveDirichletLZerosOnLine` | same |

Theorems met and not entered match too (1,893, 1,893, 2,031, 2,028 and 2,098).

## What was compared

| | Challenge | Solution |
|---|---|---|
| Export sha256 | `bd484ac9886a96f26b1d9a7a59ebd45b7a70d102c015d4f31f9302bbdd6ab2b9` | `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` |
| Index fingerprint | `56efa7804ee47963…` | `5a4ed377f5628622…` |
| Declaration lines | 51,692 | 1,468,418 |

- The challenge export came from `https://math.mit.edu/~drew/grh/challenge.ndjson.zst` (46,881,299 bytes, sha256 `c24ef99d…`, matching that site's `SHA256SUMS`), unpacked to 350,862,311 bytes.
- Its sha256 is **identical to the one the mirror's CI publishes** (`bd484ac9…ab2b9`).
- The site's page gives 350,862,970 bytes, 659 more. The hash matches the site's own list, so the size figure on the page is what is wrong.
- 51,692 is the number of challenge declarations Sutherland reports that other tools accepted.

## The differences, and what causes them

The three definitions are the ones the submission and the challenge each write out in their own file: `src/Statements.lean` (the submission) and `src/Challenge.lean` (the challenge). **Their source text is identical in the two files** (checked in our copy of the mirror).

Each has an unnamed instance argument, `[NeZero N]`. Lean makes up a name for it that includes the module:

| Definition | In the challenge | In the solution |
|---|---|---|
| `DirichletLNonvanishingRightOfHalf` | `inst._@.Challenge.2658817955._hygCtx._hyg.8` | `inst._@.Statements.2658817955._hygCtx._hyg.8` |
| `DirichletLZerosOnLine` | `inst._@.Challenge.2306055118._hygCtx._hyg.8` | `inst._@.Statements.2306055118._hygCtx._hyg.8` |
| `PrimitiveDirichletLZerosOnLine` | `inst._@.Challenge.1090354679._hygCtx._hyg.8` | `inst._@.Statements.1090354679._hygCtx._hyg.8` |

**Investigated:** for each of the three, the kinds and every other field are identical, the types are identical, and the two value trees differ in exactly that one line. Rewriting the module part `Challenge` to `Statements` in that auto-generated name, and changing nothing else, makes all three portable hashes equal the solution's.

**What it means.** A bound variable's name is not part of what a statement says: Lean's kernel treats terms that differ only in such names as the same. Our portable hash does include binder names, on purpose, so it reports this. The expectation was still wrong as written, and it stays marked NOT HELD.

### The source of the three

```lean
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

```lean
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

```lean
def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

### Both forms in full

<details><summary><code>DirichletLNonvanishingRightOfHalf</code>, challenge export (portable hash b209357962fb…)</summary>

```text
def {"all": ["DirichletLNonvanishingRightOfHalf"], "hints": {"regular": 54}, "levelParams": [], "name": "DirichletLNonvanishingRightOfHalf", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Challenge.2658817955._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall s binder=default
          const Complex
          forall a._@._internal._hyg.0 binder=default
            app
              app
                app
                  app
                    const LT.lt ["zero"]
                    const Real
                  const Real.instLT
                app
                  app
                    app
                      app
                        app
                          app
                            const HDiv.hDiv ["zero", "zero", "zero"]
                            const Real
                          const Real
                        const Real
                      app
                        app
                          const instHDiv ["zero"]
                          const Real
                        app
                          app
                            const DivInvMonoid.toDiv ["zero"]
                            const Real
                          const Real.instDivInvMonoid
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Real
                        literal 1
                      app
                        app
                          const One.toOfNat1 ["zero"]
                          const Real
                        const Real.instOne
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 2
                    app
                      app
                        app
                          app
                            const instOfNatAtLeastTwo ["zero"]
                            const Real
                          literal 2
                        const Real.instNatCast
                      const RiemannZetaZerosOnLine._proof_1
              app
                const Complex.re
                bvar 0
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  const Or
                  app
                    app
                      app
                        const Ne [["succ", "zero"]]
                        app
                          app
                            app
                              const DirichletCharacter ["zero"]
                              const Complex
                            app
                              app
                                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                const Complex
                              app
                                app
                                  const Semifield.toCommGroupWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Field.toSemifield ["zero"]
                                    const Complex
                                  const Complex.instField
                          bvar 4
                      bvar 2
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          app
                            app
                              app
                                const DirichletCharacter ["zero"]
                                const Complex
                              app
                                app
                                  const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Semifield.toCommGroupWithZero ["zero"]
                                    const Complex
                                  app
                                    app
                                      const Field.toSemifield ["zero"]
                                      const Complex
                                    const Complex.instField
                            bvar 4
                        literal 1
                      app
                        app
                          const One.toOfNat1 ["zero"]
                          app
                            app
                              app
                                const DirichletCharacter ["zero"]
                                const Complex
                              app
                                app
                                  const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Semifield.toCommGroupWithZero ["zero"]
                                    const Complex
                                  app
                                    app
                                      const Field.toSemifield ["zero"]
                                      const Complex
                                    const Complex.instField
                            bvar 4
                        app
                          app
                            app
                              app
                                const MulChar.hasOne ["zero", "zero"]
                                app
                                  const ZMod
                                  bvar 4
                              app
                                app
                                  const CommRing.toCommMonoid ["zero"]
                                  app
                                    const ZMod
                                    bvar 4
                                app
                                  const ZMod.commRing
                                  bvar 4
                            const Complex
                          app
                            app
                              const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                              const Complex
                            app
                              app
                                const Semifield.toCommGroupWithZero ["zero"]
                                const Complex
                              app
                                app
                                  const Field.toSemifield ["zero"]
                                  const Complex
                                const Complex.instField
                app
                  app
                    app
                      const Ne [["succ", "zero"]]
                      const Complex
                    bvar 1
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Complex
                      literal 1
                    app
                      app
                        const One.toOfNat1 ["zero"]
                        const Complex
                      const Complex.instOne
              app
                app
                  app
                    const Ne [["succ", "zero"]]
                    const Complex
                  app
                    app
                      app
                        app
                          const DirichletCharacter.LFunction
                          bvar 5
                        bvar 4
                      bvar 3
                    bvar 2
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Complex
                    literal 0
                  app
                    app
                      const Zero.toOfNat0 ["zero"]
                      const Complex
                    const Complex.instZero
```

</details>

<details><summary><code>DirichletLNonvanishingRightOfHalf</code>, solution export (portable hash a9f819ebb3c8…)</summary>

```text
def {"all": ["DirichletLNonvanishingRightOfHalf"], "hints": {"regular": 54}, "levelParams": [], "name": "DirichletLNonvanishingRightOfHalf", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Statements.2658817955._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall s binder=default
          const Complex
          forall a._@._internal._hyg.0 binder=default
            app
              app
                app
                  app
                    const LT.lt ["zero"]
                    const Real
                  const Real.instLT
                app
                  app
                    app
                      app
                        app
                          app
                            const HDiv.hDiv ["zero", "zero", "zero"]
                            const Real
                          const Real
                        const Real
                      app
                        app
                          const instHDiv ["zero"]
                          const Real
                        app
                          app
                            const DivInvMonoid.toDiv ["zero"]
                            const Real
                          const Real.instDivInvMonoid
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Real
                        literal 1
                      app
                        app
                          const One.toOfNat1 ["zero"]
                          const Real
                        const Real.instOne
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 2
                    app
                      app
                        app
                          app
                            const instOfNatAtLeastTwo ["zero"]
                            const Real
                          literal 2
                        const Real.instNatCast
                      const RiemannZetaZerosOnLine._proof_1
              app
                const Complex.re
                bvar 0
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  const Or
                  app
                    app
                      app
                        const Ne [["succ", "zero"]]
                        app
                          app
                            app
                              const DirichletCharacter ["zero"]
                              const Complex
                            app
                              app
                                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                const Complex
                              app
                                app
                                  const Semifield.toCommGroupWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Field.toSemifield ["zero"]
                                    const Complex
                                  const Complex.instField
                          bvar 4
                      bvar 2
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          app
                            app
                              app
                                const DirichletCharacter ["zero"]
                                const Complex
                              app
                                app
                                  const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Semifield.toCommGroupWithZero ["zero"]
                                    const Complex
                                  app
                                    app
                                      const Field.toSemifield ["zero"]
                                      const Complex
                                    const Complex.instField
                            bvar 4
                        literal 1
                      app
                        app
                          const One.toOfNat1 ["zero"]
                          app
                            app
                              app
                                const DirichletCharacter ["zero"]
                                const Complex
                              app
                                app
                                  const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                                  const Complex
                                app
                                  app
                                    const Semifield.toCommGroupWithZero ["zero"]
                                    const Complex
                                  app
                                    app
                                      const Field.toSemifield ["zero"]
                                      const Complex
                                    const Complex.instField
                            bvar 4
                        app
                          app
                            app
                              app
                                const MulChar.hasOne ["zero", "zero"]
                                app
                                  const ZMod
                                  bvar 4
                              app
                                app
                                  const CommRing.toCommMonoid ["zero"]
                                  app
                                    const ZMod
                                    bvar 4
                                app
                                  const ZMod.commRing
                                  bvar 4
                            const Complex
                          app
                            app
                              const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                              const Complex
                            app
                              app
                                const Semifield.toCommGroupWithZero ["zero"]
                                const Complex
                              app
                                app
                                  const Field.toSemifield ["zero"]
                                  const Complex
                                const Complex.instField
                app
                  app
                    app
                      const Ne [["succ", "zero"]]
                      const Complex
                    bvar 1
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Complex
                      literal 1
                    app
                      app
                        const One.toOfNat1 ["zero"]
                        const Complex
                      const Complex.instOne
              app
                app
                  app
                    const Ne [["succ", "zero"]]
                    const Complex
                  app
                    app
                      app
                        app
                          const DirichletCharacter.LFunction
                          bvar 5
                        bvar 4
                      bvar 3
                    bvar 2
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Complex
                    literal 0
                  app
                    app
                      const Zero.toOfNat0 ["zero"]
                      const Complex
                    const Complex.instZero
```

</details>

<details><summary><code>DirichletLZerosOnLine</code>, challenge export (portable hash 09a37f75b610…)</summary>

```text
def {"all": ["DirichletLZerosOnLine"], "hints": {"regular": 54}, "levelParams": [], "name": "DirichletLZerosOnLine", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Challenge.2306055118._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall s binder=default
          const Complex
          forall a._@._internal._hyg.0 binder=default
            app
              app
                app
                  app
                    const LT.lt ["zero"]
                    const Real
                  const Real.instLT
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Real
                    literal 0
                  app
                    app
                      const Zero.toOfNat0 ["zero"]
                      const Real
                    const Real.instZero
              app
                const Complex.re
                bvar 0
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  app
                    app
                      const LT.lt ["zero"]
                      const Real
                    const Real.instLT
                  app
                    const Complex.re
                    bvar 1
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Real
                    literal 1
                  app
                    app
                      const One.toOfNat1 ["zero"]
                      const Real
                    const Real.instOne
              forall a._@._internal._hyg.0 binder=default
                app
                  app
                    app
                      const Eq [["succ", "zero"]]
                      const Complex
                    app
                      app
                        app
                          app
                            const DirichletCharacter.LFunction
                            bvar 5
                          bvar 4
                        bvar 3
                      bvar 2
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Complex
                      literal 0
                    app
                      app
                        const Zero.toOfNat0 ["zero"]
                        const Complex
                      const Complex.instZero
                app
                  app
                    app
                      const Eq [["succ", "zero"]]
                      const Real
                    app
                      const Complex.re
                      bvar 3
                  app
                    app
                      app
                        app
                          app
                            app
                              const HDiv.hDiv ["zero", "zero", "zero"]
                              const Real
                            const Real
                          const Real
                        app
                          app
                            const instHDiv ["zero"]
                            const Real
                          app
                            app
                              const DivInvMonoid.toDiv ["zero"]
                              const Real
                            const Real.instDivInvMonoid
                      app
                        app
                          app
                            const OfNat.ofNat ["zero"]
                            const Real
                          literal 1
                        app
                          app
                            const One.toOfNat1 ["zero"]
                            const Real
                          const Real.instOne
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Real
                        literal 2
                      app
                        app
                          app
                            app
                              const instOfNatAtLeastTwo ["zero"]
                              const Real
                            literal 2
                          const Real.instNatCast
                        const RiemannZetaZerosOnLine._proof_1
```

</details>

<details><summary><code>DirichletLZerosOnLine</code>, solution export (portable hash 0a7f3a4802c9…)</summary>

```text
def {"all": ["DirichletLZerosOnLine"], "hints": {"regular": 54}, "levelParams": [], "name": "DirichletLZerosOnLine", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Statements.2306055118._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall s binder=default
          const Complex
          forall a._@._internal._hyg.0 binder=default
            app
              app
                app
                  app
                    const LT.lt ["zero"]
                    const Real
                  const Real.instLT
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Real
                    literal 0
                  app
                    app
                      const Zero.toOfNat0 ["zero"]
                      const Real
                    const Real.instZero
              app
                const Complex.re
                bvar 0
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  app
                    app
                      const LT.lt ["zero"]
                      const Real
                    const Real.instLT
                  app
                    const Complex.re
                    bvar 1
                app
                  app
                    app
                      const OfNat.ofNat ["zero"]
                      const Real
                    literal 1
                  app
                    app
                      const One.toOfNat1 ["zero"]
                      const Real
                    const Real.instOne
              forall a._@._internal._hyg.0 binder=default
                app
                  app
                    app
                      const Eq [["succ", "zero"]]
                      const Complex
                    app
                      app
                        app
                          app
                            const DirichletCharacter.LFunction
                            bvar 5
                          bvar 4
                        bvar 3
                      bvar 2
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Complex
                      literal 0
                    app
                      app
                        const Zero.toOfNat0 ["zero"]
                        const Complex
                      const Complex.instZero
                app
                  app
                    app
                      const Eq [["succ", "zero"]]
                      const Real
                    app
                      const Complex.re
                      bvar 3
                  app
                    app
                      app
                        app
                          app
                            app
                              const HDiv.hDiv ["zero", "zero", "zero"]
                              const Real
                            const Real
                          const Real
                        app
                          app
                            const instHDiv ["zero"]
                            const Real
                          app
                            app
                              const DivInvMonoid.toDiv ["zero"]
                              const Real
                            const Real.instDivInvMonoid
                      app
                        app
                          app
                            const OfNat.ofNat ["zero"]
                            const Real
                          literal 1
                        app
                          app
                            const One.toOfNat1 ["zero"]
                            const Real
                          const Real.instOne
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Real
                        literal 2
                      app
                        app
                          app
                            app
                              const instOfNatAtLeastTwo ["zero"]
                              const Real
                            literal 2
                          const Real.instNatCast
                        const RiemannZetaZerosOnLine._proof_1
```

</details>

<details><summary><code>PrimitiveDirichletLZerosOnLine</code>, challenge export (portable hash 34571a3ebecb…)</summary>

```text
def {"all": ["PrimitiveDirichletLZerosOnLine"], "hints": {"regular": 54}, "levelParams": [], "name": "PrimitiveDirichletLZerosOnLine", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Challenge.1090354679._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall a._@._internal._hyg.0 binder=default
          app
            app
              app
                app
                  const DirichletCharacter.IsPrimitive ["zero"]
                  const Complex
                app
                  app
                    const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                    const Complex
                  app
                    app
                      const Semifield.toCommGroupWithZero ["zero"]
                      const Complex
                    app
                      app
                        const Field.toSemifield ["zero"]
                        const Complex
                      const Complex.instField
              bvar 2
            bvar 0
          forall s binder=default
            const Complex
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  app
                    app
                      const LT.lt ["zero"]
                      const Real
                    const Real.instLT
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 0
                    app
                      app
                        const Zero.toOfNat0 ["zero"]
                        const Real
                      const Real.instZero
                app
                  const Complex.re
                  bvar 0
              forall a._@._internal._hyg.0 binder=default
                app
                  app
                    app
                      app
                        const LT.lt ["zero"]
                        const Real
                      const Real.instLT
                    app
                      const Complex.re
                      bvar 1
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 1
                    app
                      app
                        const One.toOfNat1 ["zero"]
                        const Real
                      const Real.instOne
                forall a._@._internal._hyg.0 binder=default
                  app
                    app
                      app
                        const Eq [["succ", "zero"]]
                        const Complex
                      app
                        app
                          app
                            app
                              const DirichletCharacter.LFunction
                              bvar 6
                            bvar 5
                          bvar 4
                        bvar 2
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Complex
                        literal 0
                      app
                        app
                          const Zero.toOfNat0 ["zero"]
                          const Complex
                        const Complex.instZero
                  app
                    app
                      app
                        const Eq [["succ", "zero"]]
                        const Real
                      app
                        const Complex.re
                        bvar 3
                    app
                      app
                        app
                          app
                            app
                              app
                                const HDiv.hDiv ["zero", "zero", "zero"]
                                const Real
                              const Real
                            const Real
                          app
                            app
                              const instHDiv ["zero"]
                              const Real
                            app
                              app
                                const DivInvMonoid.toDiv ["zero"]
                                const Real
                              const Real.instDivInvMonoid
                        app
                          app
                            app
                              const OfNat.ofNat ["zero"]
                              const Real
                            literal 1
                          app
                            app
                              const One.toOfNat1 ["zero"]
                              const Real
                            const Real.instOne
                      app
                        app
                          app
                            const OfNat.ofNat ["zero"]
                            const Real
                          literal 2
                        app
                          app
                            app
                              app
                                const instOfNatAtLeastTwo ["zero"]
                                const Real
                              literal 2
                            const Real.instNatCast
                          const RiemannZetaZerosOnLine._proof_1
```

</details>

<details><summary><code>PrimitiveDirichletLZerosOnLine</code>, solution export (portable hash c633858cac01…)</summary>

```text
def {"all": ["PrimitiveDirichletLZerosOnLine"], "hints": {"regular": 54}, "levelParams": [], "name": "PrimitiveDirichletLZerosOnLine", "safety": "safe"}
type:
  sort "zero"
value:
  forall N binder=default
    const Nat
    forall inst._@.Statements.1090354679._hygCtx._hyg.8 binder=instImplicit
      app
        app
          app
            const NeZero ["zero"]
            const Nat
          app
            app
              const MulZeroClass.toZero ["zero"]
              const Nat
            const Nat.instMulZeroClass
        bvar 0
      forall χ binder=default
        app
          app
            app
              const DirichletCharacter ["zero"]
              const Complex
            app
              app
                const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                const Complex
              app
                app
                  const Semifield.toCommGroupWithZero ["zero"]
                  const Complex
                app
                  app
                    const Field.toSemifield ["zero"]
                    const Complex
                  const Complex.instField
          bvar 1
        forall a._@._internal._hyg.0 binder=default
          app
            app
              app
                app
                  const DirichletCharacter.IsPrimitive ["zero"]
                  const Complex
                app
                  app
                    const CommGroupWithZero.toCommMonoidWithZero ["zero"]
                    const Complex
                  app
                    app
                      const Semifield.toCommGroupWithZero ["zero"]
                      const Complex
                    app
                      app
                        const Field.toSemifield ["zero"]
                        const Complex
                      const Complex.instField
              bvar 2
            bvar 0
          forall s binder=default
            const Complex
            forall a._@._internal._hyg.0 binder=default
              app
                app
                  app
                    app
                      const LT.lt ["zero"]
                      const Real
                    const Real.instLT
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 0
                    app
                      app
                        const Zero.toOfNat0 ["zero"]
                        const Real
                      const Real.instZero
                app
                  const Complex.re
                  bvar 0
              forall a._@._internal._hyg.0 binder=default
                app
                  app
                    app
                      app
                        const LT.lt ["zero"]
                        const Real
                      const Real.instLT
                    app
                      const Complex.re
                      bvar 1
                  app
                    app
                      app
                        const OfNat.ofNat ["zero"]
                        const Real
                      literal 1
                    app
                      app
                        const One.toOfNat1 ["zero"]
                        const Real
                      const Real.instOne
                forall a._@._internal._hyg.0 binder=default
                  app
                    app
                      app
                        const Eq [["succ", "zero"]]
                        const Complex
                      app
                        app
                          app
                            app
                              const DirichletCharacter.LFunction
                              bvar 6
                            bvar 5
                          bvar 4
                        bvar 2
                    app
                      app
                        app
                          const OfNat.ofNat ["zero"]
                          const Complex
                        literal 0
                      app
                        app
                          const Zero.toOfNat0 ["zero"]
                          const Complex
                        const Complex.instZero
                  app
                    app
                      app
                        const Eq [["succ", "zero"]]
                        const Real
                      app
                        const Complex.re
                        bvar 3
                    app
                      app
                        app
                          app
                            app
                              app
                                const HDiv.hDiv ["zero", "zero", "zero"]
                                const Real
                              const Real
                            const Real
                          app
                            app
                              const instHDiv ["zero"]
                              const Real
                            app
                              app
                                const DivInvMonoid.toDiv ["zero"]
                                const Real
                              const Real.instDivInvMonoid
                        app
                          app
                            app
                              const OfNat.ofNat ["zero"]
                              const Real
                            literal 1
                          app
                            app
                              const One.toOfNat1 ["zero"]
                              const Real
                            const Real.instOne
                      app
                        app
                          app
                            const OfNat.ofNat ["zero"]
                            const Real
                          literal 2
                        app
                          app
                            app
                              app
                                const instOfNatAtLeastTwo ["zero"]
                                const Real
                              literal 2
                            const Real.instNatCast
                          const RiemannZetaZerosOnLine._proof_1
```

</details>

## The 2,448 definitions behind `riemannHypothesis`

**None comes from the project's own proof code.** All 2,448 are in the challenge export, with the same hashes as in the solution, and the challenge export is made from `Challenge.lean`, which imports only Mathlib. `Challenge.lean`'s own four definitions are not on this list: the statement of `riemannHypothesis` is Mathlib's `RiemannHypothesis`. So they come from Mathlib and what it builds on. This rests on the published challenge export being what it says: we did not build it ourselves.

| Kind | Count |
|---|---|
| axiom | 2 |
| def | 2,064 |
| inductive | 357 |
| opaque | 22 |
| quot | 3 |

An inductive block counts once, under its first type.

### By top namespace

331 namespaces, and 501 names with no namespace. A namespace is the first part of a name; it does not say which file or library a declaration is in.

| Namespace | Count |
|---|---|
| `MeasureTheory` | 129 |
| `Real` | 86 |
| `Nat` | 81 |
| `List` | 58 |
| `Set` | 57 |
| `Filter` | 55 |
| `Complex` | 52 |
| `ENNReal` | 48 |
| `Rat` | 48 |
| `Function` | 43 |
| `Int` | 42 |
| `Pi` | 37 |
| `CauSeq` | 31 |
| `NNReal` | 31 |
| `WithTop` | 30 |
| `Equiv` | 29 |
| `Finsupp` | 25 |
| `TopologicalSpace` | 21 |
| `Cardinal` | 20 |
| `Multiset` | 17 |
| `OrderDual` | 17 |
| `_private` | 17 |
| `Quotient` | 16 |
| `Finset` | 15 |
| `Module` | 15 |
| `LinearMap` | 14 |
| `AddSubgroup` | 13 |
| `DivisionRing` | 13 |
| `AddOpposite` | 11 |
| `Lean` | 11 |
| `LinearOrder` | 11 |
| `PseudoMetricSpace` | 11 |
| `UniformSpace` | 11 |
| `BooleanAlgebra` | 10 |
| `Classical` | 10 |
| `Field` | 10 |
| `Quot` | 10 |
| `DivInvMonoid` | 9 |
| `Fin` | 9 |
| `Option` | 9 |
| `PiLp` | 9 |
| `SubNegMonoid` | 9 |
| `WithLp` | 9 |
| `AddGroupWithOne` | 8 |
| `ByteArray` | 8 |
| `DivisionSemiring` | 8 |
| `LinearEquiv` | 8 |
| `QuotientAddGroup` | 8 |
| `RingHom` | 8 |
| `Subtype` | 8 |
| `WeakFEPair` | 8 |
| `AddMonoid` | 7 |
| `Bool` | 7 |
| `CompleteLattice` | 7 |
| `CompleteLinearOrder` | 7 |
| `ConditionallyCompleteLinearOrder` | 7 |
| `ContinuousLinearMap` | 7 |
| `GaloisCoinsertion` | 7 |
| `MeasurableSpace` | 7 |
| `Monoid` | 7 |
| `Ring` | 7 |
| `Semifield` | 7 |
| `Semiring` | 7 |
| `AddSubmonoid` | 6 |
| `Asymptotics` | 6 |
| `Bornology` | 6 |
| `CompleteBooleanAlgebra` | 6 |
| `GroupWithZero` | 6 |
| `Nonneg` | 6 |
| `RCLike` | 6 |
| `SeminormedAddGroup` | 6 |
| `String` | 6 |
| `Submodule` | 6 |
| `Trunc` | 6 |
| `WellFounded` | 6 |
| `AddMonoidWithOne` | 5 |
| `Array` | 5 |
| `Fintype` | 5 |
| `FloorRing` | 5 |
| `GeneralizedBooleanAlgebra` | 5 |
| `HurwitzZeta` | 5 |
| `Lattice` | 5 |
| `LinearIsometryEquiv` | 5 |
| `NNRat` | 5 |
| `NonAssocSemiring` | 5 |
| `NormedAddCommGroup` | 5 |
| `NormedField` | 5 |
| `Order` | 5 |
| `Prod` | 5 |
| `PseudoEMetricSpace` | 5 |
| `RelIso` | 5 |
| `SeminormedAddCommGroup` | 5 |
| `definition` | 5 |
| `wrapped` | 5 |
| `AddAction` | 4 |
| `AddCon` | 4 |
| `AddMonoidHom` | 4 |
| `AddSubgroupClass` | 4 |
| `Algebra` | 4 |
| `ConditionallyCompleteLattice` | 4 |
| `Eq` | 4 |
| `InnerProductSpace` | 4 |
| `MonoidWithZeroHom` | 4 |
| `NonUnitalNonAssocSemiring` | 4 |
| `NonUnitalSeminormedRing` | 4 |
| `NormedAddGroup` | 4 |
| `NormedRing` | 4 |
| `OrderIso` | 4 |
| `OrthonormalBasis` | 4 |
| `Preorder` | 4 |
| `Prop` | 4 |
| `RingEquiv` | 4 |
| `SemilatticeInf` | 4 |
| `SemilatticeSup` | 4 |
| `SeminormedRing` | 4 |
| `SetRel` | 4 |
| `SummationFilter` | 4 |
| `WithBot` | 4 |
| `AddCommGroup` | 3 |
| `AddCommMonoid` | 3 |
| `AddGroupNorm` | 3 |
| `AddGroupSeminorm` | 3 |
| `BitVec` | 3 |
| `CommGroupWithZero` | 3 |
| `CommRing` | 3 |
| `CommSemiring` | 3 |
| `ConditionallyCompletePartialOrder` | 3 |
| `DistribMulAction` | 3 |
| `ENat` | 3 |
| `GeneralizedHeytingAlgebra` | 3 |
| `MonoidHom` | 3 |
| `MonoidWithZero` | 3 |
| `MulActionWithZero` | 3 |
| `MulHom` | 3 |
| `MulZeroOneClass` | 3 |
| `NSMul` | 3 |
| `NonUnitalNonAssocRing` | 3 |
| `NonUnitalRingHom` | 3 |
| `NormedAlgebra` | 3 |
| `NormedSpace` | 3 |
| `One` | 3 |
| `PSigma` | 3 |
| `PartialOrder` | 3 |
| `Sum` | 3 |
| `UInt32` | 3 |
| `ZSMul` | 3 |
| `Zero` | 3 |
| `instAddMonoidWithOneENat` | 3 |
| `Add` | 2 |
| `AddCommMonoidWithOne` | 2 |
| `AddCommSemigroup` | 2 |
| `AddEquiv` | 2 |
| `AddGroup` | 2 |
| `AddMemClass` | 2 |
| `AddSubmonoidClass` | 2 |
| `AddZero` | 2 |
| `BoundedOrder` | 2 |
| `ChainCompletePartialOrder` | 2 |
| `CommMonoidWithZero` | 2 |
| `CommSemigroup` | 2 |
| `CompleteSemilatticeInf` | 2 |
| `CompleteSemilatticeSup` | 2 |
| `ConditionallyCompleteLinearOrderBot` | 2 |
| `ConditionallyCompletePartialOrderSup` | 2 |
| `Decidable` | 2 |
| `Distrib` | 2 |
| `DistribSMul` | 2 |
| `DivInvOneMonoid` | 2 |
| `DivisionMonoid` | 2 |
| `EquivLike` | 2 |
| `Exists` | 2 |
| `HeytingAlgebra` | 2 |
| `Inner` | 2 |
| `LE` | 2 |
| `MetricSpace` | 2 |
| `MulAction` | 2 |
| `MulActionHom` | 2 |
| `MulEquiv` | 2 |
| `MulOne` | 2 |
| `MulZeroClass` | 2 |
| `NNNorm` | 2 |
| `NPow` | 2 |
| `NegZeroClass` | 2 |
| `NonUnitalCommRing` | 2 |
| `NonUnitalCommSemiring` | 2 |
| `NormedCommRing` | 2 |
| `OrderRingHom` | 2 |
| `RelEmbedding` | 2 |
| `SMul` | 2 |
| `SMulWithZero` | 2 |
| `SMulZeroClass` | 2 |
| `SeminormedCommRing` | 2 |
| `SetLike` | 2 |
| `StarRing` | 2 |
| `StrictMono` | 2 |
| `SubNegZeroMonoid` | 2 |
| `SubtractionMonoid` | 2 |
| `ZPow` | 2 |
| `ZeroHom` | 2 |
| `instCommSemiringENat` | 2 |
| `instDecidableEqRat` | 2 |
| `npowRec` | 2 |
| `AddCancelCommMonoid` | 1 |
| `AddCommMagma` | 1 |
| `AddHom` | 1 |
| `AddSemigroup` | 1 |
| `AddSemigroupAction` | 1 |
| `AddSubsemigroup` | 1 |
| `AddZeroClass` | 1 |
| `And` | 1 |
| `Archimedean` | 1 |
| `BEq` | 1 |
| `BiheytingAlgebra` | 1 |
| `Bot` | 1 |
| `Char` | 1 |
| `CommMagma` | 1 |
| `CommMonoid` | 1 |
| `Compl` | 1 |
| `CompleteAtomicBooleanAlgebra` | 1 |
| `CompleteDistribLattice` | 1 |
| `ConditionallyCompletePartialOrderInf` | 1 |
| `ContinuousENorm` | 1 |
| `DFinsupp` | 1 |
| `DFunLike` | 1 |
| `DenselyNormedField` | 1 |
| `Dist` | 1 |
| `DistribLattice` | 1 |
| `DistribMulActionHom` | 1 |
| `Div` | 1 |
| `Dvd` | 1 |
| `EDist` | 1 |
| `ENorm` | 1 |
| `EmptyCollection` | 1 |
| `EuclideanSpace` | 1 |
| `False` | 1 |
| `FloorSemiring` | 1 |
| `GE` | 1 |
| `GT` | 1 |
| `GaloisConnection` | 1 |
| `HAdd` | 1 |
| `HDiv` | 1 |
| `HImp` | 1 |
| `HMod` | 1 |
| `HMul` | 1 |
| `HNot` | 1 |
| `HPow` | 1 |
| `HSMul` | 1 |
| `HSub` | 1 |
| `HVAdd` | 1 |
| `HasEquiv` | 1 |
| `HasQuotient` | 1 |
| `InfSet` | 1 |
| `Inhabited` | 1 |
| `Insert` | 1 |
| `IntCast` | 1 |
| `Inter` | 1 |
| `Inv` | 1 |
| `InvOneClass` | 1 |
| `InvolutiveStar` | 1 |
| `IsDenseInducing` | 1 |
| `LT` | 1 |
| `Max` | 1 |
| `Membership` | 1 |
| `Metric` | 1 |
| `Min` | 1 |
| `Mod` | 1 |
| `MonoidHomClass` | 1 |
| `Mul` | 1 |
| `MulHomClass` | 1 |
| `MulOneClass` | 1 |
| `NNRatCast` | 1 |
| `NatCast` | 1 |
| `NatPow` | 1 |
| `Neg` | 1 |
| `NegMemClass` | 1 |
| `NonUnitalNonAssocCommRing` | 1 |
| `NonUnitalRing` | 1 |
| `NonUnitalSeminormedCommRing` | 1 |
| `NonUnitalSemiring` | 1 |
| `Nonempty` | 1 |
| `NonemptyChain` | 1 |
| `Norm` | 1 |
| `OfNat` | 1 |
| `OneHom` | 1 |
| `OneHomClass` | 1 |
| `Ord` | 1 |
| `OrderBot` | 1 |
| `OrderTop` | 1 |
| `PLift` | 1 |
| `Pow` | 1 |
| `PreOpposite` | 1 |
| `Pure` | 1 |
| `RatCast` | 1 |
| `Relator` | 1 |
| `SDiff` | 1 |
| `SProd` | 1 |
| `Semigroup` | 1 |
| `SemigroupAction` | 1 |
| `Setoid` | 1 |
| `Singleton` | 1 |
| `Star` | 1 |
| `StarAddMonoid` | 1 |
| `StarMul` | 1 |
| `Std` | 1 |
| `StrictMonoOn` | 1 |
| `Sub` | 1 |
| `Substring` | 1 |
| `SubtractionCommMonoid` | 1 |
| `SupSet` | 1 |
| `Top` | 1 |
| `Topology` | 1 |
| `UInt8` | 1 |
| `ULift` | 1 |
| `Union` | 1 |
| `Unit` | 1 |
| `VAdd` | 1 |
| `WeakPseudoEMetricSpace` | 1 |
| `WellFoundedLT` | 1 |
| `ZeroHomClass` | 1 |
| `ZeroMemClass` | 1 |
| `cond` | 1 |
| `decidableEqOfDecidableLE` | 1 |
| `instAddENat` | 1 |
| `instDecidableAnd` | 1 |
| `instDecidableEqList` | 1 |
| `instDecidableEqProd` | 1 |
| `instLEENat` | 1 |
| `instLTENat` | 1 |
| `instTopENat` | 1 |
| `nsmulRec` | 1 |
| `zpowRec` | 1 |
| (no namespace) | 501 |

#### `MeasureTheory` (129)

`MeasureTheory.AEEqFun`, `MeasureTheory.AEEqFun.cast`, `MeasureTheory.AEEqFun.comp`, `MeasureTheory.AEEqFun.comp₂`, `MeasureTheory.AEEqFun.const`, `MeasureTheory.AEEqFun.instAdd`, `MeasureTheory.AEEqFun.instAddCommGroup`, `MeasureTheory.AEEqFun.instAddCommMonoid`, `MeasureTheory.AEEqFun.instAddGroup`, `MeasureTheory.AEEqFun.instAddMonoid`, `MeasureTheory.AEEqFun.instModule`, `MeasureTheory.AEEqFun.instNeg`, `MeasureTheory.AEEqFun.instSMul`, `MeasureTheory.AEEqFun.instSub`, `MeasureTheory.AEEqFun.instZero`, `MeasureTheory.AEEqFun.mk`, `MeasureTheory.AEEqFun.pair`, `MeasureTheory.AEEqFun.toGerm`, `MeasureTheory.AEEqFun.toGermAddMonoidHom`, `MeasureTheory.AEStronglyMeasurable`, `MeasureTheory.AEStronglyMeasurable._auto_1`, `MeasureTheory.AEStronglyMeasurable.mk`, `MeasureTheory.Content`, `MeasureTheory.Content.innerContent`, `MeasureTheory.Content.instFunLikeCompactsENNReal`, `MeasureTheory.Content.measure`, `MeasureTheory.Content.outerMeasure`, `MeasureTheory.Content.toFun`, `MeasureTheory.HasFiniteIntegral`, `MeasureTheory.HasFiniteIntegral._auto_1`, `MeasureTheory.Integrable`, `MeasureTheory.Integrable._auto_1`, `MeasureTheory.Integrable.toL1`, `MeasureTheory.IntegrableAtFilter`, `MeasureTheory.IntegrableAtFilter._auto_1`, `MeasureTheory.IntegrableOn`, `MeasureTheory.IntegrableOn._auto_1`, `MeasureTheory.L1.SimpleFunc.integral`, `MeasureTheory.L1.SimpleFunc.integralCLM'`, `MeasureTheory.L1.definition._@.Mathlib.MeasureTheory.Integral.Bochner.L1.1479606858._hygCtx._hyg.2`, `MeasureTheory.L1.integral`, `MeasureTheory.L1.integralCLM`, `MeasureTheory.L1.integralCLM'`, `MeasureTheory.L1.wrapped._@.Mathlib.MeasureTheory.Integral.Bochner.L1.1479606858._hygCtx._hyg.2`, `MeasureTheory.LocallyIntegrableOn`, `MeasureTheory.LocallyIntegrableOn._auto_1`, `MeasureTheory.Lp`, `MeasureTheory.Lp.LpSubmodule`, `MeasureTheory.Lp._auto_1`, `MeasureTheory.Lp.instAddCommGroup`, `MeasureTheory.Lp.instDist`, `MeasureTheory.Lp.instModule`, `MeasureTheory.Lp.instNorm`, `MeasureTheory.Lp.instNormedAddCommGroup`, `MeasureTheory.Lp.simpleFunc`, `MeasureTheory.Lp.simpleFunc.coeToLp`, `MeasureTheory.Lp.simpleFunc.module`, `MeasureTheory.Lp.simpleFunc.smul`, `MeasureTheory.Lp.simpleFunc.toSimpleFunc`, `MeasureTheory.Measure`, `MeasureTheory.Measure.addHaarMeasure`, `MeasureTheory.Measure.aeEqSetoid`, `MeasureTheory.Measure.haar.addCHaar`, `MeasureTheory.Measure.haar.addHaarContent`, `MeasureTheory.Measure.haar.addHaarProduct`, `MeasureTheory.Measure.haar.addIndex`, `MeasureTheory.Measure.haar.addPrehaar`, `MeasureTheory.Measure.haar.clAddPrehaar`, `MeasureTheory.Measure.instAdd`, `MeasureTheory.Measure.instAddCommMonoid`, `MeasureTheory.Measure.instFunLike`, `MeasureTheory.Measure.instModule`, `MeasureTheory.Measure.instSMul`, `MeasureTheory.Measure.instZero`, `MeasureTheory.Measure.liftLinear`, `MeasureTheory.Measure.ofMeasurable`, `MeasureTheory.Measure.real`, `MeasureTheory.Measure.restrict`, `MeasureTheory.Measure.restrictₗ`, `MeasureTheory.Measure.toOuterMeasure`, `MeasureTheory.MeasureSpace`, `MeasureTheory.MeasureSpace.toMeasurableSpace`, `MeasureTheory.MeasureSpace.volume`, `MeasureTheory.MemLp`, `MeasureTheory.MemLp._auto_1`, `MeasureTheory.MemLp.toLp`, `MeasureTheory.OuterMeasure`, `MeasureTheory.OuterMeasure.IsCaratheodory`, `MeasureTheory.OuterMeasure.addCommMonoid`, `MeasureTheory.OuterMeasure.caratheodory`, `MeasureTheory.OuterMeasure.caratheodoryDynkin`, `MeasureTheory.OuterMeasure.comap`, `MeasureTheory.OuterMeasure.instAdd`, `MeasureTheory.OuterMeasure.instDistribMulAction`, `MeasureTheory.OuterMeasure.instFunLikeSetENNReal`, `MeasureTheory.OuterMeasure.instModule`, `MeasureTheory.OuterMeasure.instMulAction`, `MeasureTheory.OuterMeasure.instPartialOrder`, `MeasureTheory.OuterMeasure.instSMul`, `MeasureTheory.OuterMeasure.instZero`, `MeasureTheory.OuterMeasure.map`, `MeasureTheory.OuterMeasure.measureOf`, `MeasureTheory.OuterMeasure.ofFunction`, `MeasureTheory.OuterMeasure.restrict`, `MeasureTheory.OuterMeasure.toMeasure`, `MeasureTheory.OuterMeasure.trim`, `MeasureTheory.OuterMeasureClass`, `MeasureTheory.SimpleFunc`, `MeasureTheory.SimpleFunc.instFunLike`, `MeasureTheory.SimpleFunc.integral`, `MeasureTheory.SimpleFunc.lintegral`, `MeasureTheory.SimpleFunc.range`, `MeasureTheory.SimpleFunc.setToSimpleFunc`, `MeasureTheory.SimpleFunc.toFun`, `MeasureTheory.StronglyMeasurable`, `MeasureTheory.ae`, `MeasureTheory.definition._@.Mathlib.MeasureTheory.Integral.Bochner.Basic.266965040._hygCtx._hyg.8`, `MeasureTheory.definition._@.Mathlib.MeasureTheory.Integral.Lebesgue.Basic.3365958504._hygCtx._hyg.2`, `MeasureTheory.eLpNorm`, `MeasureTheory.eLpNorm'`, `MeasureTheory.eLpNorm._auto_1`, `MeasureTheory.eLpNormEssSup`, `MeasureTheory.extend`, `MeasureTheory.inducedOuterMeasure`, `MeasureTheory.integral`, `MeasureTheory.lintegral`, `MeasureTheory.weightedSMul`, `MeasureTheory.wrapped._@.Mathlib.MeasureTheory.Integral.Bochner.Basic.266965040._hygCtx._hyg.8`, `MeasureTheory.wrapped._@.Mathlib.MeasureTheory.Integral.Lebesgue.Basic.3365958504._hygCtx._hyg.2`

#### `Real` (86)

`Real.arcsin`, `Real.casesOn`, `Real.commRing`, `Real.cos`, `Real.decidableEq`, `Real.decidableLE`, `Real.decidableLT`, `Real.definition._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1175651576._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1279875089._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1850581184._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1934218611._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.3793047190._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.4214226450._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.4277896327._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.702802587._hygCtx._hyg.8`, `Real.definition.match_1._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.definition.match_1._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.denselyNormedField`, `Real.exp`, `Real.expOrderIso`, `Real.instAdd`, `Real.instAddCommGroup`, `Real.instAddCommMonoid`, `Real.instAddGroup`, `Real.instAddMonoid`, `Real.instCommSemiring`, `Real.instConditionallyCompleteLinearOrder`, `Real.instDistribLattice`, `Real.instDivInvMonoid`, `Real.instDivisionRing`, `Real.instField`, `Real.instFloorRing`, `Real.instInfSet`, `Real.instIntCast`, `Real.instInv`, `Real.instLE`, `Real.instLT`, `Real.instMax`, `Real.instMin`, `Real.instMonoid`, `Real.instMul`, `Real.instNNRatCast`, `Real.instNatCast`, `Real.instNeg`, `Real.instOne`, `Real.instPow`, `Real.instPreorder`, `Real.instRCLike`, `Real.instRatCast`, `Real.instRing`, `Real.instSemilatticeInf`, `Real.instSemilatticeSup`, `Real.instSub`, `Real.instSupSet`, `Real.instZero`, `Real.lattice`, `Real.linearOrder`, `Real.log`, `Real.measurableSpace`, `Real.measureSpace`, `Real.metricSpace`, `Real.norm`, `Real.normedAddCommGroup`, `Real.normedCommRing`, `Real.normedField`, `Real.partialOrder`, `Real.pi`, `Real.pseudoMetricSpace`, `Real.rpow`, `Real.semiring`, `Real.sin`, `Real.sinOrderIso`, `Real.sqrt`, `Real.toNNReal`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1175651576._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1279875089._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1850581184._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1934218611._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.3793047190._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.4214226450._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.4277896327._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.702802587._hygCtx._hyg.8`

#### `Nat` (81)

`Nat.AtLeastTwo`, `Nat.Coprime`, `Nat.add`, `Nat.add._f`, `Nat.add.match_1`, `Nat.below`, `Nat.beq`, `Nat.beq._f`, `Nat.beq.match_1`, `Nat.ble`, `Nat.ble._f`, `Nat.ble.match_1`, `Nat.brecOn`, `Nat.brecOn.go`, `Nat.casesOn`, `Nat.cast`, `Nat.ctorIdx`, `Nat.decEq`, `Nat.decEq.match_1`, `Nat.decLe`, `Nat.decLt`, `Nat.div`, `Nat.div.go`, `Nat.div.go._f`, `Nat.div.go.match_1`, `Nat.divExact`, `Nat.factorial`, `Nat.factorial._f`, `Nat.factorial.match_1`, `Nat.find`, `Nat.findX`, `Nat.floor`, `Nat.gcd`, `Nat.gcd._unary`, `Nat.instAddCancelCommMonoid`, `Nat.instAddCommMonoid`, `Nat.instAddCommMonoidWithOne`, `Nat.instAddMonoid`, `Nat.instAddMonoidWithOne`, `Nat.instCommMonoid`, `Nat.instCommSemiring`, `Nat.instDecidableCoprime`, `Nat.instDistrib`, `Nat.instDiv`, `Nat.instDvd`, `Nat.instInfSet`, `Nat.instLinearOrder`, `Nat.instMax`, `Nat.instMod`, `Nat.instMonoid`, `Nat.instMonoidWithZero`, `Nat.instMulOneClass`, `Nat.instMulZeroClass`, `Nat.instMulZeroOneClass`, `Nat.instNonAssocSemiring`, `Nat.instNonUnitalNonAssocSemiring`, `Nat.instNonUnitalSemiring`, `Nat.instOne`, `Nat.instPreorder`, `Nat.instSemigroup`, `Nat.instSemigroupWithZero`, `Nat.instSemiring`, `Nat.isValidChar`, `Nat.le`, `Nat.le.casesOn`, `Nat.lt`, `Nat.mod`, `Nat.mod.match_1`, `Nat.modCore`, `Nat.modCore.go`, `Nat.modCore.go._f`, `Nat.mul`, `Nat.mul._f`, `Nat.mul.match_1`, `Nat.pow`, `Nat.pow._f`, `Nat.pow.match_1`, `Nat.pred`, `Nat.recOn`, `Nat.sub`, `Nat.sub._f`

#### `List` (58)

`List.Mem`, `List.Nodup`, `List.Nodup.getEquivOfForallMemList`, `List.Pairwise`, `List.Perm`, `List.append`, `List.append._f`, `List.append.match_1`, `List.below`, `List.brecOn`, `List.brecOn.go`, `List.casesOn`, `List.concat`, `List.concat._f`, `List.concat.match_1`, `List.contains`, `List.elem`, `List.elem._f`, `List.filter`, `List.filter._f`, `List.filter.match_1`, `List.finRange`, `List.findIdx`, `List.findIdx.go`, `List.findIdx.go._f`, `List.findIdx.go.match_1`, `List.flatMap`, `List.flatten`, `List.flatten._f`, `List.flatten.match_1`, `List.foldr`, `List.foldr._f`, `List.get`, `List.get._f`, `List.get.match_1`, `List.getLast?.match_1`, `List.idxOf`, `List.insert`, `List.instMembership`, `List.isSetoid`, `List.length`, `List.length._f`, `List.map`, `List.map._f`, `List.ofFn`, `List.pmap`, `List.pmap._f`, `List.pmap.match_1`, `List.range`, `List.range.loop`, `List.range.loop._f`, `List.range.loop.match_1`, `List.toByteArray`, `List.toByteArray.loop`, `List.toByteArray.loop._f`, `List.toByteArray.match_1`, `List.union`, `List.utf8Encode`

#### `Set` (57)

`Set.BijOn`, `Set.BijOn.equiv`, `Set.Countable`, `Set.Elem`, `Set.Finite`, `Set.Finite.fintype`, `Set.Finite.toFinset`, `Set.Icc`, `Set.IccExtend`, `Set.Ici`, `Set.Iio`, `Set.InjOn`, `Set.Ioi`, `Set.Ioo`, `Set.MapsTo`, `Set.MapsTo.restrict`, `Set.Mem`, `Set.Nonempty`, `Set.Pairwise`, `Set.Subset`, `Set.SurjOn`, `Set.codRestrict`, `Set.diff`, `Set.iInter`, `Set.iUnion`, `Set.image`, `Set.indicator`, `Set.insert`, `Set.instBooleanAlgebra`, `Set.instBoundedOrder`, `Set.instCompl`, `Set.instCompleteAtomicBooleanAlgebra`, `Set.instDistribLattice`, `Set.instEmptyCollection`, `Set.instHImp`, `Set.instInfSet`, `Set.instInsert`, `Set.instInter`, `Set.instLE`, `Set.instMembership`, `Set.instSDiff`, `Set.instSingletonSet`, `Set.instSupSet`, `Set.instUnion`, `Set.inter`, `Set.neg`, `Set.ofPred`, `Set.pi`, `Set.preimage`, `Set.projIcc`, `Set.range`, `Set.sInter`, `Set.sUnion`, `Set.singleton`, `Set.toFinset`, `Set.union`, `Set.univ`

#### `Filter` (55)

`Filter.Eventually`, `Filter.EventuallyEq`, `Filter.Germ`, `Filter.Germ.const`, `Filter.Germ.instAdd`, `Filter.Germ.instAddCommMonoid`, `Filter.Germ.instAddGroup`, `Filter.Germ.instAddMonoid`, `Filter.Germ.instAddSemigroup`, `Filter.Germ.instAddZeroClass`, `Filter.Germ.instDistribMulAction`, `Filter.Germ.instModule`, `Filter.Germ.instMulAction`, `Filter.Germ.instNeg`, `Filter.Germ.instSMul`, `Filter.Germ.instSub`, `Filter.Germ.instZero`, `Filter.Germ.map`, `Filter.Germ.map'`, `Filter.Germ.map₂`, `Filter.Germ.ofFun`, `Filter.Germ.subNegMonoid`, `Filter.NeBot`, `Filter.Tendsto`, `Filter.atTop`, `Filter.cofinite`, `Filter.comap`, `Filter.comk`, `Filter.coprodᵢ`, `Filter.copy`, `Filter.germSetoid`, `Filter.instBot`, `Filter.instCompleteLatticeFilter`, `Filter.instInf`, `Filter.instInfSet`, `Filter.instMembership`, `Filter.instPartialOrder`, `Filter.instPure`, `Filter.instSProd`, `Filter.instSup`, `Filter.instSupSet`, `Filter.instTop`, `Filter.join`, `Filter.lift`, `Filter.lift'`, `Filter.lim`, `Filter.limUnder`, `Filter.limsSup`, `Filter.limsup`, `Filter.map`, `Filter.ofCountableInter`, `Filter.ofCountableUnion`, `Filter.principal`, `Filter.sInf`, `Filter.sets`

#### `Complex` (52)

`Complex.Gamma`, `Complex.GammaIntegral`, `Complex.Gammaℝ`, `Complex.I`, `Complex.SMul.instSMulRealComplex`, `Complex.addCommGroup`, `Complex.addGroupWithOne`, `Complex.arg`, `Complex.commRing`, `Complex.cos`, `Complex.cpow`, `Complex.definition._@.Mathlib.Analysis.Complex.Exponential.867311647._hygCtx._hyg.2`, `Complex.exp`, `Complex.exp'`, `Complex.im`, `Complex.instAdd`, `Complex.instAddCommMonoid`, `Complex.instAlgebraOfReal`, `Complex.instCommSemiring`, `Complex.instDecidableEq`, `Complex.instDenselyNormedField`, `Complex.instDivInvMonoid`, `Complex.instField`, `Complex.instIntCast`, `Complex.instInv`, `Complex.instMul`, `Complex.instNNRatCast`, `Complex.instNatCast`, `Complex.instNeg`, `Complex.instNonUnitalCommRing`, `Complex.instNorm`, `Complex.instNormedAddCommGroup`, `Complex.instNormedAlgebraOfReal`, `Complex.instNormedField`, `Complex.instOne`, `Complex.instPow`, `Complex.instRCLike`, `Complex.instRatCast`, `Complex.instRing`, `Complex.instSemiring`, `Complex.instStarRing`, `Complex.instSub`, `Complex.instZero`, `Complex.log`, `Complex.mulAux`, `Complex.normSq`, `Complex.ofReal`, `Complex.ofRealHom`, `Complex.partialOrder`, `Complex.re`, `Complex.sin`, `Complex.wrapped._@.Mathlib.Analysis.Complex.Exponential.867311647._hygCtx._hyg.2`

#### `ENNReal` (48)

`ENNReal.instAdd`, `ENNReal.instAdd._aux_1`, `ENNReal.instAddCommMonoid`, `ENNReal.instAddCommMonoidWithOne`, `ENNReal.instAddCommMonoidWithOne._aux_1`, `ENNReal.instAddCommMonoidWithOne._aux_6`, `ENNReal.instBot`, `ENNReal.instBoundedOrder`, `ENNReal.instCommSemiring`, `ENNReal.instCommSemiring._aux_1`, `ENNReal.instCommSemiring._aux_6`, `ENNReal.instCompleteLinearOrder`, `ENNReal.instCompleteLinearOrder._aux_1`, `ENNReal.instCompleteLinearOrder._aux_10`, `ENNReal.instCompleteLinearOrder._aux_13`, `ENNReal.instCompleteLinearOrder._aux_16`, `ENNReal.instCompleteLinearOrder._aux_19`, `ENNReal.instCompleteLinearOrder._aux_22`, `ENNReal.instCompleteLinearOrder._aux_24`, `ENNReal.instCompleteLinearOrder._aux_26`, `ENNReal.instCompleteLinearOrder._aux_4`, `ENNReal.instCompleteLinearOrder._aux_7`, `ENNReal.instDistribLattice`, `ENNReal.instDistribLattice._aux_1`, `ENNReal.instInv`, `ENNReal.instLE`, `ENNReal.instLE._aux_1`, `ENNReal.instLinearOrder`, `ENNReal.instMax`, `ENNReal.instMin`, `ENNReal.instOne`, `ENNReal.instOrderBot`, `ENNReal.instOrderTop`, `ENNReal.instPartialOrder`, `ENNReal.instPartialOrder._aux_1`, `ENNReal.instPowReal`, `ENNReal.instSemilatticeSup`, `ENNReal.instSemilatticeSup._aux_1`, `ENNReal.instTop`, `ENNReal.instTop._aux_1`, `ENNReal.instTopologicalSpace`, `ENNReal.instZero`, `ENNReal.ofNNReal`, `ENNReal.ofReal`, `ENNReal.rpow`, `ENNReal.rpow.match_1`, `ENNReal.toNNReal`, `ENNReal.toReal`

#### `Rat` (48)

`Rat.add`, `Rat.addCommGroup`, `Rat.addGroup`, `Rat.blt`, `Rat.casesOn`, `Rat.cast`, `Rat.commGroupWithZero`, `Rat.commMonoid`, `Rat.commRing`, `Rat.den`, `Rat.den_nz._autoParam`, `Rat.div`, `Rat.instAdd`, `Rat.instDecidableLe`, `Rat.instDecidableLt`, `Rat.instDistribLattice`, `Rat.instDistribSMul`, `Rat.instDiv`, `Rat.instDivisionRing`, `Rat.instField`, `Rat.instIntCast`, `Rat.instInv`, `Rat.instLE`, `Rat.instLT`, `Rat.instLattice`, `Rat.instMax`, `Rat.instMin`, `Rat.instMul`, `Rat.instNNRatCast`, `Rat.instNatCast`, `Rat.instNeg`, `Rat.instOfNat`, `Rat.instPowInt`, `Rat.instPowNat`, `Rat.instSub`, `Rat.inv`, `Rat.linearOrder`, `Rat.maybeNormalize`, `Rat.mul`, `Rat.neg`, `Rat.num`, `Rat.ofInt`, `Rat.pow`, `Rat.reduced._autoParam`, `Rat.smulDivisionRing`, `Rat.sub`, `Rat.zpow`, `Rat.zpow.match_1`

#### `Function` (43)

`Function.Bijective`, `Function.Embedding`, `Function.Embedding.subtype`, `Function.Embedding.toFun`, `Function.HasFiniteSupport`, `Function.Injective`, `Function.Injective.addCommGroup`, `Function.Injective.addCommMagma`, `Function.Injective.addCommMonoid`, `Function.Injective.addCommSemigroup`, `Function.Injective.addGroup`, `Function.Injective.addMonoid`, `Function.Injective.addSemigroup`, `Function.Injective.addZeroClass`, `Function.Injective.distribMulAction`, `Function.Injective.distribSMul`, `Function.Injective.module`, `Function.Injective.mulAction`, `Function.Injective.partialOrder`, `Function.Injective.preorder`, `Function.Injective.smulZeroClass`, `Function.Injective.subNegMonoid`, `Function.Involutive`, `Function.Involutive.toPerm`, `Function.LeftInverse`, `Function.Periodic`, `Function.Periodic.lift`, `Function.RightInverse`, `Function.Surjective`, `Function.Surjective.addMonoid`, `Function.Surjective.addSemigroup`, `Function.Surjective.addZeroClass`, `Function.comp`, `Function.const`, `Function.eval`, `Function.extend`, `Function.instFunLikeEmbedding`, `Function.invFun`, `Function.onFun`, `Function.support`, `Function.surjInv`, `Function.uncurry`, `Function.update`

#### `Int` (42)

`Int.NonNeg`, `Int.add`, `Int.add.match_1`, `Int.casesOn`, `Int.cast`, `Int.ceil`, `Int.decEq`, `Int.decEq.match_1`, `Int.decLe`, `Int.decLt`, `Int.decNonneg`, `Int.divExact`, `Int.ediv`, `Int.ediv.match_1`, `Int.floor`, `Int.instAdd`, `Int.instDecidableEq`, `Int.instDiv`, `Int.instDvd`, `Int.instLEInt`, `Int.instLTInt`, `Int.instLinearOrder`, `Int.instMax`, `Int.instMin`, `Int.instMul`, `Int.instNatPow`, `Int.instNegInt`, `Int.instSub`, `Int.le`, `Int.lt`, `Int.mul`, `Int.natAbs`, `Int.neg`, `Int.neg.match_1`, `Int.negOfNat`, `Int.negOfNat.match_1`, `Int.pow`, `Int.pow.match_1`, `Int.sub`, `Int.subNatNat`, `Int.toNat`, `Int.toNat.match_1`

#### `Pi` (37)

`Pi.Function.module`, `Pi.addCommGroup`, `Pi.addCommMonoid`, `Pi.addGroup`, `Pi.addMonoid`, `Pi.addSemigroup`, `Pi.addZeroClass`, `Pi.distribMulAction`, `Pi.distribSMul`, `Pi.hasLe`, `Pi.instAdd`, `Pi.instBornology`, `Pi.instBotForall`, `Pi.instBoundedOrder`, `Pi.instDistribLattice`, `Pi.instLattice`, `Pi.instMaxForall_mathlib`, `Pi.instMinForall_mathlib`, `Pi.instMul`, `Pi.instNeg`, `Pi.instOne`, `Pi.instOrderBot`, `Pi.instOrderTop`, `Pi.instSMul`, `Pi.instSemilatticeInf`, `Pi.instSemilatticeSup`, `Pi.instSub`, `Pi.instTopForall`, `Pi.instZero`, `Pi.module`, `Pi.mulAction`, `Pi.partialOrder`, `Pi.preorder`, `Pi.single`, `Pi.subNegMonoid`, `Pi.topologicalSpace`, `Pi.uniformSpace`

#### `CauSeq` (31)

`CauSeq.Completion.Cauchy`, `CauSeq.Completion.instAddCauchy`, `CauSeq.Completion.instIntCastCauchy`, `CauSeq.Completion.instInvCauchy`, `CauSeq.Completion.instMulCauchy`, `CauSeq.Completion.instNNRatCast`, `CauSeq.Completion.instNatCastCauchy`, `CauSeq.Completion.instNegCauchy`, `CauSeq.Completion.instOneCauchy`, `CauSeq.Completion.instRatCast`, `CauSeq.Completion.instZeroCauchy`, `CauSeq.Completion.mk`, `CauSeq.Completion.ofRat`, `CauSeq.IsComplete`, `CauSeq.LimZero`, `CauSeq.Pos`, `CauSeq.const`, `CauSeq.equiv`, `CauSeq.instAdd`, `CauSeq.instIntCast`, `CauSeq.instLTAbs`, `CauSeq.instMaxAbs`, `CauSeq.instMinAbs`, `CauSeq.instMul`, `CauSeq.instNatCast`, `CauSeq.instNeg`, `CauSeq.instSub`, `CauSeq.instZero`, `CauSeq.inv`, `CauSeq.lim`, `CauSeq.ofEq`

#### `NNReal` (31)

`NNReal.instBot`, `NNReal.instCommSemiring`, `NNReal.instConditionallyCompleteLinearOrderBot`, `NNReal.instDistribLattice`, `NNReal.instLinearOrder`, `NNReal.instLinearOrder._aux_1`, `NNReal.instLinearOrder._aux_4`, `NNReal.instLinearOrder._aux_6`, `NNReal.instLinearOrder._aux_8`, `NNReal.instOne`, `NNReal.instOrderBot`, `NNReal.instPartialOrder`, `NNReal.instPartialOrder._aux_1`, `NNReal.instPartialOrder._aux_3`, `NNReal.instPowReal`, `NNReal.instSemilatticeInf`, `NNReal.instSemilatticeInf._aux_1`, `NNReal.instSemilatticeSup`, `NNReal.instSemilatticeSup._aux_1`, `NNReal.instSemiring`, `NNReal.instSemiring._aux_1`, `NNReal.instSemiring._aux_11`, `NNReal.instSemiring._aux_16`, `NNReal.instSemiring._aux_24`, `NNReal.instSemiring._aux_6`, `NNReal.instZero`, `NNReal.mk`, `NNReal.powOrderIso`, `NNReal.rpow`, `NNReal.sqrt`, `NNReal.toReal`

#### `WithTop` (30)

`WithTop.addMonoid.match_1`, `WithTop.decidableEq`, `WithTop.decidableEq._aux_1`, `WithTop.decidableLE`, `WithTop.decidableLE.match_1`, `WithTop.decidableLT`, `WithTop.decidableLT.match_1`, `WithTop.instBot`, `WithTop.instBoundedOrder`, `WithTop.instLE`, `WithTop.instLT`, `WithTop.instMonoidWithZero.match_1`, `WithTop.instMulZeroClass.match_1`, `WithTop.instOrderBot`, `WithTop.instOrderTop`, `WithTop.instPartialOrder`, `WithTop.instPreorder`, `WithTop.instRepr.match_1`, `WithTop.lattice`, `WithTop.linearOrder`, `WithTop.map₂`, `WithTop.one`, `WithTop.recTopCoe`, `WithTop.semilatticeInf`, `WithTop.semilatticeInf.match_1`, `WithTop.semilatticeSup`, `WithTop.some`, `WithTop.top`, `WithTop.untopD`, `WithTop.zero`

#### `Equiv` (29)

`Equiv.Neg`, `Equiv.Perm`, `Equiv.Perm.star`, `Equiv.Set.univ`, `Equiv.add`, `Equiv.addCommGroup`, `Equiv.arrowCongr`, `Equiv.instEquivLike`, `Equiv.invFun`, `Equiv.left_inv._autoParam`, `Equiv.ofBijective`, `Equiv.ofInjective`, `Equiv.ofLeftInverse`, `Equiv.piCongrLeft'`, `Equiv.prodCongr`, `Equiv.refl`, `Equiv.right_inv._autoParam`, `Equiv.setCongr`, `Equiv.smul`, `Equiv.sub`, `Equiv.subtypeEquiv`, `Equiv.subtypeEquivProp`, `Equiv.sumCongr`, `Equiv.symm`, `Equiv.toEmbedding`, `Equiv.toFun`, `Equiv.trans`, `Equiv.ulift`, `Equiv.zero`

#### `Finsupp` (25)

`Finsupp.distribMulAction`, `Finsupp.distribSMul`, `Finsupp.equivFunOnFinite`, `Finsupp.instAdd`, `Finsupp.instAddCommMonoid`, `Finsupp.instAddMonoid`, `Finsupp.instAddZeroClass`, `Finsupp.instFunLike`, `Finsupp.instNatSMul`, `Finsupp.instZero`, `Finsupp.linearCombination`, `Finsupp.linearEquivFunOnFinite`, `Finsupp.lsingle`, `Finsupp.lsum`, `Finsupp.mapRange`, `Finsupp.module`, `Finsupp.onFinset`, `Finsupp.onFinsetSupport`, `Finsupp.single`, `Finsupp.singleAddHom`, `Finsupp.smulZeroClass`, `Finsupp.sum`, `Finsupp.support`, `Finsupp.toFun`, `Finsupp.zipWith`

#### `TopologicalSpace` (21)

`TopologicalSpace.Compacts`, `TopologicalSpace.Compacts.carrier`, `TopologicalSpace.Compacts.instMax`, `TopologicalSpace.Compacts.instSetLike`, `TopologicalSpace.GenerateOpen`, `TopologicalSpace.IsOpen`, `TopologicalSpace.OpenNhdsOf`, `TopologicalSpace.OpenNhdsOf.toOpens`, `TopologicalSpace.Opens`, `TopologicalSpace.Opens.carrier`, `TopologicalSpace.Opens.instSetLike`, `TopologicalSpace.PositiveCompacts`, `TopologicalSpace.PositiveCompacts.instSetLike`, `TopologicalSpace.PositiveCompacts.toCompacts`, `TopologicalSpace.gciGenerateFrom`, `TopologicalSpace.generateFrom`, `TopologicalSpace.induced`, `TopologicalSpace.instCompleteLattice`, `TopologicalSpace.instPartialOrder`, `TopologicalSpace.mkOfClosure`, `TopologicalSpace.mkOfNhds`

#### `Cardinal` (20)

`Cardinal.commSemiring`, `Cardinal.instAdd`, `Cardinal.instConditionallyCompleteLinearOrderBot`, `Cardinal.instLE`, `Cardinal.instMul`, `Cardinal.instNatCast`, `Cardinal.instOne`, `Cardinal.instPowCardinal`, `Cardinal.instZero`, `Cardinal.isEquivalent`, `Cardinal.lift`, `Cardinal.linearOrder`, `Cardinal.map`, `Cardinal.map₂`, `Cardinal.mk`, `Cardinal.orderBot`, `Cardinal.partialOrder`, `Cardinal.toENat`, `Cardinal.toENatAux`, `Cardinal.toNat`

#### `Multiset` (17)

`Multiset.Mem`, `Multiset.Nodup`, `Multiset.attach`, `Multiset.card`, `Multiset.cons`, `Multiset.filter`, `Multiset.foldr`, `Multiset.instMembership`, `Multiset.instSingleton`, `Multiset.instZero`, `Multiset.map`, `Multiset.ndunion`, `Multiset.ofList`, `Multiset.pmap`, `Multiset.range`, `Multiset.sum`, `Multiset.zero`

#### `OrderDual` (17)

`OrderDual.infSet`, `OrderDual.instBotOfTop`, `OrderDual.instBoundedOrder`, `OrderDual.instCompleteLattice`, `OrderDual.instLE`, `OrderDual.instLT`, `OrderDual.instLattice`, `OrderDual.instOrderBotOfOrderTop`, `OrderDual.instOrderTopOfOrderBot`, `OrderDual.instPartialOrder`, `OrderDual.instPreorder`, `OrderDual.instSemilatticeInf`, `OrderDual.instSemilatticeSup`, `OrderDual.instTopOfBot`, `OrderDual.ofDual`, `OrderDual.supSet`, `OrderDual.toDual`

#### `_private` (17)

`_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux`, `_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux._f`, `_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux.match_1`, `_private.Mathlib.Data.Nat.Find.0.Nat.lbp`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp.match_1`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp.match_3`, `_private.Mathlib.Data.Real.Basic.0.Real.add`, `_private.Mathlib.Data.Real.Basic.0.Real.inf`, `_private.Mathlib.Data.Real.Basic.0.Real.inv'`, `_private.Mathlib.Data.Real.Basic.0.Real.le`, `_private.Mathlib.Data.Real.Basic.0.Real.lt`, `_private.Mathlib.Data.Real.Basic.0.Real.mul`, `_private.Mathlib.Data.Real.Basic.0.Real.neg`, `_private.Mathlib.Data.Real.Basic.0.Real.one`, `_private.Mathlib.Data.Real.Basic.0.Real.sup`, `_private.Mathlib.Data.Real.Basic.0.Real.zero`

#### `Quotient` (16)

`Quotient.decidableEq`, `Quotient.decidableEq.match_1`, `Quotient.lift`, `Quotient.liftOn`, `Quotient.liftOn'`, `Quotient.liftOn₂`, `Quotient.liftOn₂'`, `Quotient.lift₂`, `Quotient.map`, `Quotient.map'`, `Quotient.map₂`, `Quotient.mk`, `Quotient.mk'`, `Quotient.mk''`, `Quotient.out`, `Quotient.recOnSubsingleton₂`

#### `Finset` (15)

`Finset.Subtype.fintype`, `Finset.attach`, `Finset.card`, `Finset.empty`, `Finset.filter`, `Finset.instEmptyCollection`, `Finset.instPartialOrder`, `Finset.instSetLike`, `Finset.instSingleton`, `Finset.instUnion`, `Finset.map`, `Finset.range`, `Finset.sum`, `Finset.univ`, `Finset.val`

#### `Module` (15)

`Module.Basis`, `Module.Basis.addHaar`, `Module.Basis.definition._@.Mathlib.MeasureTheory.Measure.Haar.OfBasis.29914027._hygCtx._hyg.2`, `Module.Basis.instFunLike`, `Module.Basis.ofEquivFun`, `Module.Basis.parallelepiped`, `Module.Basis.repr`, `Module.Basis.wrapped._@.Mathlib.MeasureTheory.Measure.Haar.OfBasis.29914027._hygCtx._hyg.2`, `Module.Finite`, `Module.compHom`, `Module.finrank`, `Module.rank`, `Module.restrictScalars`, `Module.toDistribMulAction`, `Module.toMulActionWithZero`

#### `LinearMap` (14)

`LinearMap.addCommMonoid`, `LinearMap.addMonoid`, `LinearMap.comp`, `LinearMap.id`, `LinearMap.instAdd`, `LinearMap.instDistribMulAction`, `LinearMap.instFunLike`, `LinearMap.instSMul`, `LinearMap.instZero`, `LinearMap.inverse`, `LinearMap.mkContinuous`, `LinearMap.module`, `LinearMap.smulRight`, `LinearMap.toAddHom`

#### `AddSubgroup` (13)

`AddSubgroup.Normal`, `AddSubgroup.add`, `AddSubgroup.decidableMemZMultiples`, `AddSubgroup.instSetLike`, `AddSubgroup.neg`, `AddSubgroup.op`, `AddSubgroup.seminormedAddCommGroup`, `AddSubgroup.seminormedAddGroup`, `AddSubgroup.subtype`, `AddSubgroup.toAddCommGroup`, `AddSubgroup.toAddGroup`, `AddSubgroup.toAddSubmonoid`, `AddSubgroup.zmultiples`

#### `DivisionRing` (13)

`DivisionRing.nnqsmul`, `DivisionRing.nnqsmul_def._autoParam`, `DivisionRing.nnratCast_def._autoParam`, `DivisionRing.qsmul`, `DivisionRing.qsmul_def._autoParam`, `DivisionRing.ratCast_def._autoParam`, `DivisionRing.toDiv`, `DivisionRing.toDivisionSemiring`, `DivisionRing.toInv`, `DivisionRing.toNNRatCast`, `DivisionRing.toRatCast`, `DivisionRing.toRing`, `DivisionRing.toZPow`

#### `AddOpposite` (11)

`AddOpposite.instAdd`, `AddOpposite.instAddGroup`, `AddOpposite.instAddMonoid`, `AddOpposite.instAddSemigroup`, `AddOpposite.instAddZero`, `AddOpposite.instAddZeroClass`, `AddOpposite.instNeg`, `AddOpposite.instSubNegMonoid`, `AddOpposite.instZero`, `AddOpposite.op`, `AddOpposite.unop`

#### `Lean` (11)

`Lean.Name`, `Lean.Name.mkStr1`, `Lean.Name.mkStr2`, `Lean.Name.mkStr3`, `Lean.Name.mkStr4`, `Lean.Name.mkStr5`, `Lean.SourceInfo`, `Lean.Syntax`, `Lean.Syntax.Preresolved`, `Lean.SyntaxNodeKind`, `Lean.mkAtom`

#### `LinearOrder` (11)

`LinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `LinearOrder.max_def._autoParam`, `LinearOrder.min_def._autoParam`, `LinearOrder.toDecidableEq`, `LinearOrder.toDecidableLE`, `LinearOrder.toDecidableLT`, `LinearOrder.toLattice`, `LinearOrder.toMax`, `LinearOrder.toMin`, `LinearOrder.toOrd`, `LinearOrder.toPartialOrder`

#### `PseudoMetricSpace` (11)

`PseudoMetricSpace.cobounded_sets._autoParam`, `PseudoMetricSpace.edist`, `PseudoMetricSpace.edist_dist._autoParam`, `PseudoMetricSpace.induced`, `PseudoMetricSpace.replaceBornology`, `PseudoMetricSpace.replaceUniformity`, `PseudoMetricSpace.toBornology`, `PseudoMetricSpace.toDist`, `PseudoMetricSpace.toPseudoEMetricSpace`, `PseudoMetricSpace.toUniformSpace`, `PseudoMetricSpace.uniformity_dist._autoParam`

#### `UniformSpace` (11)

`UniformSpace.Core`, `UniformSpace.Core.toTopologicalSpace`, `UniformSpace.Core.uniformity`, `UniformSpace.comap`, `UniformSpace.ofCore`, `UniformSpace.ofCoreEq`, `UniformSpace.ofDist`, `UniformSpace.ofFun`, `UniformSpace.toCore`, `UniformSpace.toTopologicalSpace`, `UniformSpace.uniformity`

#### `BooleanAlgebra` (10)

`BooleanAlgebra.himp_eq._autoParam`, `BooleanAlgebra.sdiff_eq._autoParam`, `BooleanAlgebra.toBiheytingAlgebra`, `BooleanAlgebra.toBot`, `BooleanAlgebra.toCompl`, `BooleanAlgebra.toDistribLattice`, `BooleanAlgebra.toGeneralizedBooleanAlgebra`, `BooleanAlgebra.toHImp`, `BooleanAlgebra.toSDiff`, `BooleanAlgebra.toTop`

#### `Classical` (10)

`Classical.arbitrary`, `Classical.choice`, `Classical.choose`, `Classical.decEq`, `Classical.decPred`, `Classical.decRel`, `Classical.epsilon`, `Classical.indefiniteDescription`, `Classical.propDecidable`, `Classical.strongIndefiniteDescription`

#### `Field` (10)

`Field.nnqsmul`, `Field.qsmul`, `Field.toCommRing`, `Field.toDiv`, `Field.toDivisionRing`, `Field.toInv`, `Field.toNNRatCast`, `Field.toRatCast`, `Field.toSemifield`, `Field.toZPow`

#### `Quot` (10)

`Quot.indep`, `Quot.lift`, `Quot.liftOn`, `Quot.map`, `Quot.mk`, `Quot.out`, `Quot.rec`, `Quot.recOn`, `Quot.recOnSubsingleton`, `Quot.sound`

#### `DivInvMonoid` (9)

`DivInvMonoid.div'`, `DivInvMonoid.div_eq_mul_inv._autoParam`, `DivInvMonoid.toDiv`, `DivInvMonoid.toInv`, `DivInvMonoid.toMonoid`, `DivInvMonoid.toZPow`, `DivInvMonoid.zpow_neg'._autoParam`, `DivInvMonoid.zpow_succ'._autoParam`, `DivInvMonoid.zpow_zero'._autoParam`

#### `Fin` (9)

`Fin.Internal.ofNat`, `Fin.casesOn`, `Fin.cast`, `Fin.fintype`, `Fin.foldr`, `Fin.foldr.loop`, `Fin.foldr.loop._f`, `Fin.foldr.loop.match_1`, `Fin.val`

#### `Option` (9)

`Option.bind`, `Option.bind.match_1`, `Option.casesOn`, `Option.getD.match_1`, `Option.instDecidableEq`, `Option.instDecidableEq.match_1`, `Option.instDecidableEq.match_3`, `Option.map`, `Option.map₂`

#### `PiLp` (9)

`PiLp.bornology`, `PiLp.instDist`, `PiLp.instEDist`, `PiLp.instNorm`, `PiLp.instPseudoMetricSpace`, `PiLp.pseudoEmetricAux`, `PiLp.pseudoMetricAux`, `PiLp.seminormedAddCommGroup`, `PiLp.single`

#### `SubNegMonoid` (9)

`SubNegMonoid.sub'`, `SubNegMonoid.sub_eq_add_neg._autoParam`, `SubNegMonoid.toAddMonoid`, `SubNegMonoid.toNeg`, `SubNegMonoid.toSub`, `SubNegMonoid.toZSMul`, `SubNegMonoid.zsmul_neg'._autoParam`, `SubNegMonoid.zsmul_succ'._autoParam`, `SubNegMonoid.zsmul_zero'._autoParam`

#### `WithLp` (9)

`WithLp.addEquiv`, `WithLp.equiv`, `WithLp.instAddCommGroup`, `WithLp.instDistribMulAction`, `WithLp.instModule`, `WithLp.instMulAction`, `WithLp.instSMul`, `WithLp.linearEquiv`, `WithLp.ofLp`

#### `AddGroupWithOne` (8)

`AddGroupWithOne.intCast_negSucc._autoParam`, `AddGroupWithOne.intCast_ofNat._autoParam`, `AddGroupWithOne.toAddGroup`, `AddGroupWithOne.toAddMonoidWithOne`, `AddGroupWithOne.toIntCast`, `AddGroupWithOne.toNeg`, `AddGroupWithOne.toSub`, `AddGroupWithOne.toZSMul`

#### `ByteArray` (8)

`ByteArray.IsValidUTF8`, `ByteArray.casesOn`, `ByteArray.empty`, `ByteArray.emptyWithCapacity`, `ByteArray.push`, `ByteArray.push.match_1`, `ByteArray.size`, `ByteArray.size.match_1`

#### `DivisionSemiring` (8)

`DivisionSemiring.nnqsmul`, `DivisionSemiring.nnqsmul_def._autoParam`, `DivisionSemiring.nnratCast_def._autoParam`, `DivisionSemiring.toDiv`, `DivisionSemiring.toGroupWithZero`, `DivisionSemiring.toInv`, `DivisionSemiring.toSemiring`, `DivisionSemiring.toZPow`

#### `LinearEquiv` (8)

`LinearEquiv.instEquivLike`, `LinearEquiv.invFun`, `LinearEquiv.piCongrLeft'`, `LinearEquiv.symm`, `LinearEquiv.toAddEquiv`, `LinearEquiv.toEquiv`, `LinearEquiv.toLinearMap`, `LinearEquiv.trans`

#### `QuotientAddGroup` (8)

`QuotientAddGroup.Quotient.addCommGroup`, `QuotientAddGroup.Quotient.addGroup`, `QuotientAddGroup.Quotient.addGroup._aux_4`, `QuotientAddGroup.Quotient.addGroup._aux_8`, `QuotientAddGroup.instDecidableEqQuotientAddSubgroupOfDecidablePredMem`, `QuotientAddGroup.instHasQuotientAddSubgroup`, `QuotientAddGroup.leftRel`, `QuotientAddGroup.leftRelDecidable`

#### `RingHom` (8)

`RingHom.comp`, `RingHom.id`, `RingHom.instFunLike`, `RingHom.toAlgebra`, `RingHom.toAlgebra'`, `RingHom.toMonoidHom`, `RingHom.toMonoidWithZeroHom`, `RingHom.toNonUnitalRingHom`

#### `Subtype` (8)

`Subtype.casesOn`, `Subtype.instDecidableEq.match_1`, `Subtype.instLE`, `Subtype.instLT`, `Subtype.map`, `Subtype.preorder`, `Subtype.pseudoMetricSpace`, `Subtype.val`

#### `WeakFEPair` (8)

`WeakFEPair.f`, `WeakFEPair.f_modif`, `WeakFEPair.f₀`, `WeakFEPair.g₀`, `WeakFEPair.k`, `WeakFEPair.Λ`, `WeakFEPair.Λ₀`, `WeakFEPair.ε`

#### `AddMonoid` (7)

`AddMonoid.nsmul_succ._autoParam`, `AddMonoid.nsmul_zero._autoParam`, `AddMonoid.toAddSemigroup`, `AddMonoid.toAddZeroClass`, `AddMonoid.toNSMul`, `AddMonoid.toOppositeAddAction`, `AddMonoid.toZero`

#### `Bool` (7)

`Bool.and`, `Bool.and.match_1`, `Bool.casesOn`, `Bool.decEq`, `Bool.decEq.match_1`, `Bool.noConfusion`, `Bool.noConfusionType`

#### `CompleteLattice` (7)

`CompleteLattice.toBoundedOrder`, `CompleteLattice.toCompleteSemilatticeInf`, `CompleteLattice.toCompleteSemilatticeSup`, `CompleteLattice.toConditionallyCompleteLattice`, `CompleteLattice.toInfSet`, `CompleteLattice.toLattice`, `CompleteLattice.toSupSet`

#### `CompleteLinearOrder` (7)

`CompleteLinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `CompleteLinearOrder.toCompleteLattice`, `CompleteLinearOrder.toConditionallyCompleteLinearOrderBot`, `CompleteLinearOrder.toDecidableEq`, `CompleteLinearOrder.toDecidableLE`, `CompleteLinearOrder.toDecidableLT`, `CompleteLinearOrder.toOrd`

#### `ConditionallyCompleteLinearOrder` (7)

`ConditionallyCompleteLinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `ConditionallyCompleteLinearOrder.toConditionallyCompleteLattice`, `ConditionallyCompleteLinearOrder.toDecidableEq`, `ConditionallyCompleteLinearOrder.toDecidableLE`, `ConditionallyCompleteLinearOrder.toDecidableLT`, `ConditionallyCompleteLinearOrder.toLinearOrder`, `ConditionallyCompleteLinearOrder.toOrd`

#### `ContinuousLinearMap` (7)

`ContinuousLinearMap.cont._autoParam`, `ContinuousLinearMap.extend`, `ContinuousLinearMap.funLike`, `ContinuousLinearMap.id`, `ContinuousLinearMap.instSMul`, `ContinuousLinearMap.toLinearMap`, `ContinuousLinearMap.zero`

#### `GaloisCoinsertion` (7)

`GaloisCoinsertion.choice`, `GaloisCoinsertion.liftBoundedOrder`, `GaloisCoinsertion.liftCompleteLattice`, `GaloisCoinsertion.liftLattice`, `GaloisCoinsertion.liftOrderBot`, `GaloisCoinsertion.liftSemilatticeInf`, `GaloisCoinsertion.liftSemilatticeSup`

#### `MeasurableSpace` (7)

`MeasurableSpace.DynkinSystem`, `MeasurableSpace.DynkinSystem.Has`, `MeasurableSpace.DynkinSystem.toMeasurableSpace`, `MeasurableSpace.GenerateMeasurable`, `MeasurableSpace.MeasurableSet'`, `MeasurableSpace.generateFrom`, `MeasurableSpace.instLE`

#### `Monoid` (7)

`Monoid.npow_succ._autoParam`, `Monoid.npow_zero._autoParam`, `Monoid.toMulAction`, `Monoid.toMulOneClass`, `Monoid.toNPow`, `Monoid.toOne`, `Monoid.toSemigroup`

#### `Ring` (7)

`Ring.toAddCommGroup`, `Ring.toAddGroupWithOne`, `Ring.toIntCast`, `Ring.toNeg`, `Ring.toSemiring`, `Ring.toSub`, `Ring.toZSMul`

#### `Semifield` (7)

`Semifield.nnqsmul`, `Semifield.toCommSemiring`, `Semifield.toDiv`, `Semifield.toDivisionSemiring`, `Semifield.toInv`, `Semifield.toNNRatCast`, `Semifield.toZPow`

#### `Semiring` (7)

`Semiring.toAddCommMonoid`, `Semiring.toModule`, `Semiring.toMonoid`, `Semiring.toMonoidWithZero`, `Semiring.toNatCast`, `Semiring.toNonAssocSemiring`, `Semiring.toNonUnitalSemiring`

#### `AddSubmonoid` (6)

`AddSubmonoid.add`, `AddSubmonoid.instAddActionSubtypeMem`, `AddSubmonoid.instSetLike`, `AddSubmonoid.instTop`, `AddSubmonoid.instVAddSubtypeMem`, `AddSubmonoid.toAddSubsemigroup`

#### `Asymptotics` (6)

`Asymptotics.IsBigO`, `Asymptotics.IsBigOWith`, `Asymptotics.definition._@.Mathlib.Analysis.Asymptotics.Defs.126441222._hygCtx._hyg.2`, `Asymptotics.definition._@.Mathlib.Analysis.Asymptotics.Defs.2970832229._hygCtx._hyg.2`, `Asymptotics.wrapped._@.Mathlib.Analysis.Asymptotics.Defs.126441222._hygCtx._hyg.2`, `Asymptotics.wrapped._@.Mathlib.Analysis.Asymptotics.Defs.2970832229._hygCtx._hyg.2`

#### `Bornology` (6)

`Bornology.IsBounded`, `Bornology.IsCobounded`, `Bornology.cobounded`, `Bornology.induced`, `Bornology.ofBounded`, `Bornology.ofDist`

#### `CompleteBooleanAlgebra` (6)

`CompleteBooleanAlgebra.toBooleanAlgebra`, `CompleteBooleanAlgebra.toCompl`, `CompleteBooleanAlgebra.toCompleteDistribLattice`, `CompleteBooleanAlgebra.toCompleteLattice`, `CompleteBooleanAlgebra.toHImp`, `CompleteBooleanAlgebra.toSDiff`

#### `GroupWithZero` (6)

`GroupWithZero.toDiv`, `GroupWithZero.toDivInvMonoid`, `GroupWithZero.toDivisionMonoid`, `GroupWithZero.toInv`, `GroupWithZero.toMonoidWithZero`, `GroupWithZero.toZPow`

#### `Nonneg` (6)

`Nonneg.conditionallyCompleteLinearOrder._aux_1`, `Nonneg.conditionallyCompleteLinearOrder._aux_3`, `Nonneg.nsmul`, `Nonneg.pow`, `Nonneg.semilatticeInf._aux_1`, `Nonneg.semilatticeSup._aux_1`

#### `RCLike` (6)

`RCLike.innerProductSpace`, `RCLike.re`, `RCLike.toDenselyNormedField`, `RCLike.toInnerProductSpaceReal`, `RCLike.toNormedAlgebra`, `RCLike.toStarRing`

#### `SeminormedAddGroup` (6)

`SeminormedAddGroup.dist_eq._autoParam`, `SeminormedAddGroup.toAddGroup`, `SeminormedAddGroup.toContinuousENorm`, `SeminormedAddGroup.toNNNorm`, `SeminormedAddGroup.toNorm`, `SeminormedAddGroup.toPseudoMetricSpace`

#### `String` (6)

`String.Pos.Raw`, `String.rawEndPos`, `String.toByteArray`, `String.toRawSubstring`, `String.utf8ByteSize`, `String.utf8EncodeChar`

#### `Submodule` (6)

`Submodule.FG`, `Submodule.instInfSet`, `Submodule.instTop`, `Submodule.setLike`, `Submodule.span`, `Submodule.toAddSubmonoid`

#### `Trunc` (6)

`Trunc.bind`, `Trunc.lift`, `Trunc.liftOn`, `Trunc.map`, `Trunc.mk`, `Trunc.out`

#### `WellFounded` (6)

`WellFounded.Nat.eager`, `WellFounded.Nat.fix`, `WellFounded.Nat.fix.go`, `WellFounded.fix`, `WellFounded.fixF`, `WellFounded.min`

#### `AddMonoidWithOne` (5)

`AddMonoidWithOne.natCast_succ._autoParam`, `AddMonoidWithOne.natCast_zero._autoParam`, `AddMonoidWithOne.toAddMonoid`, `AddMonoidWithOne.toNatCast`, `AddMonoidWithOne.toOne`

#### `Array` (5)

`Array.empty`, `Array.emptyWithCapacity`, `Array.push`, `Array.size`, `Array.toList`

#### `Fintype` (5)

`Fintype.card`, `Fintype.elems`, `Fintype.equivFinOfCardEq`, `Fintype.truncEquivFin`, `Fintype.truncEquivFinOfCardEq`

#### `FloorRing` (5)

`FloorRing.ceil`, `FloorRing.floor`, `FloorRing.ofBounded`, `FloorRing.ofFloor`, `FloorRing.toFloorSemiring`

#### `GeneralizedBooleanAlgebra` (5)

`GeneralizedBooleanAlgebra.toBot`, `GeneralizedBooleanAlgebra.toDistribLattice`, `GeneralizedBooleanAlgebra.toGeneralizedCoheytingAlgebra`, `GeneralizedBooleanAlgebra.toOrderBot`, `GeneralizedBooleanAlgebra.toSDiff`

#### `HurwitzZeta` (5)

`HurwitzZeta.completedHurwitzZetaEven`, `HurwitzZeta.cosKernel`, `HurwitzZeta.evenKernel`, `HurwitzZeta.hurwitzEvenFEPair`, `HurwitzZeta.hurwitzZetaEven`

#### `Lattice` (5)

`Lattice.inf`, `Lattice.ofIsLUBofIsGLB`, `Lattice.toLinearOrder`, `Lattice.toSemilatticeInf`, `Lattice.toSemilatticeSup`

#### `LinearIsometryEquiv` (5)

`LinearIsometryEquiv.instEquivLike`, `LinearIsometryEquiv.piLpCongrLeft`, `LinearIsometryEquiv.symm`, `LinearIsometryEquiv.toLinearEquiv`, `LinearIsometryEquiv.trans`

#### `NNRat` (5)

`NNRat.cast`, `NNRat.den`, `NNRat.instDistribSMul`, `NNRat.num`, `NNRat.smulDivisionSemiring`

#### `NonAssocSemiring` (5)

`NonAssocSemiring.toAddCommMonoidWithOne`, `NonAssocSemiring.toMulZeroOneClass`, `NonAssocSemiring.toNatCast`, `NonAssocSemiring.toNonUnitalNonAssocSemiring`, `NonAssocSemiring.toOne`

#### `NormedAddCommGroup` (5)

`NormedAddCommGroup.dist_eq._autoParam`, `NormedAddCommGroup.toAddCommGroup`, `NormedAddCommGroup.toMetricSpace`, `NormedAddCommGroup.toNorm`, `NormedAddCommGroup.toSeminormedAddCommGroup`

#### `NormedField` (5)

`NormedField.toField`, `NormedField.toMetricSpace`, `NormedField.toNorm`, `NormedField.toNormedCommRing`, `NormedField.toNormedSpace`

#### `Order` (5)

`Order.Frame`, `Order.Frame.toCompl`, `Order.Frame.toCompleteLattice`, `Order.Frame.toHImp`, `Order.Frame.toHeytingAlgebra`

#### `Prod` (5)

`Prod.casesOn`, `Prod.fst`, `Prod.map`, `Prod.snd`, `Prod.swap`

#### `PseudoEMetricSpace` (5)

`PseudoEMetricSpace.toEDist`, `PseudoEMetricSpace.toPseudoMetricSpaceOfDist`, `PseudoEMetricSpace.toUniformSpace`, `PseudoEMetricSpace.toWeakPseudoEMetricSpace`, `PseudoEMetricSpace.uniformity_edist._autoParam`

#### `RelIso` (5)

`RelIso.instFunLike`, `RelIso.symm`, `RelIso.toEquiv`, `RelIso.toRelEmbedding`, `RelIso.trans`

#### `SeminormedAddCommGroup` (5)

`SeminormedAddCommGroup.dist_eq._autoParam`, `SeminormedAddCommGroup.toAddCommGroup`, `SeminormedAddCommGroup.toNorm`, `SeminormedAddCommGroup.toPseudoMetricSpace`, `SeminormedAddCommGroup.toSeminormedAddGroup`

#### `definition` (5)

`definition._@.Mathlib.Algebra.BigOperators.Finprod.2417567597._hygCtx._hyg.8`, `definition._@.Mathlib.Analysis.InnerProductSpace.PiL2.2921777918._hygCtx._hyg.2`, `definition._@.Mathlib.LinearAlgebra.Dimension.Basic.3070247278._hygCtx._hyg.2`, `definition._@.Mathlib.Topology.Algebra.InfiniteSum.Defs.1210274395._hygCtx._hyg.22`, `definition._@.Mathlib.Topology.Defs.Filter.2998874748._hygCtx._hyg.2`

#### `wrapped` (5)

`wrapped._@.Mathlib.Algebra.BigOperators.Finprod.2417567597._hygCtx._hyg.8`, `wrapped._@.Mathlib.Analysis.InnerProductSpace.PiL2.2921777918._hygCtx._hyg.2`, `wrapped._@.Mathlib.LinearAlgebra.Dimension.Basic.3070247278._hygCtx._hyg.2`, `wrapped._@.Mathlib.Topology.Algebra.InfiniteSum.Defs.1210274395._hygCtx._hyg.21`, `wrapped._@.Mathlib.Topology.Defs.Filter.2998874748._hygCtx._hyg.2`

#### `AddAction` (4)

`AddAction.instAddAction`, `AddAction.orbit`, `AddAction.orbitRel`, `AddAction.toAddSemigroupAction`

#### `AddCon` (4)

`AddCon.Quotient`, `AddCon.instNSMulQuotientNat`, `AddCon.instZSMul`, `AddCon.toSetoid`

#### `AddMonoidHom` (4)

`AddMonoidHom.comp`, `AddMonoidHom.id`, `AddMonoidHom.instFunLike`, `AddMonoidHom.toZeroHom`

#### `AddSubgroupClass` (4)

`AddSubgroupClass.instZSMul`, `AddSubgroupClass.sub`, `AddSubgroupClass.toAddCommGroup`, `AddSubgroupClass.toAddGroup`

#### `Algebra` (4)

`Algebra.algebraMap`, `Algebra.id`, `Algebra.toModule`, `Algebra.toSMul`

#### `ConditionallyCompleteLattice` (4)

`ConditionallyCompleteLattice.toConditionallyCompletePartialOrder`, `ConditionallyCompleteLattice.toInfSet`, `ConditionallyCompleteLattice.toLattice`, `ConditionallyCompleteLattice.toSupSet`

#### `Eq` (4)

`Eq.casesOn`, `Eq.mpr`, `Eq.ndrec`, `Eq.ndrecOn`

#### `InnerProductSpace` (4)

`InnerProductSpace.complexToReal`, `InnerProductSpace.rclikeToReal`, `InnerProductSpace.toInner`, `InnerProductSpace.toNormedSpace`

#### `MonoidWithZeroHom` (4)

`MonoidWithZeroHom.comp`, `MonoidWithZeroHom.funLike`, `MonoidWithZeroHom.ofClass`, `MonoidWithZeroHom.toZeroHom`

#### `NonUnitalNonAssocSemiring` (4)

`NonUnitalNonAssocSemiring.toAddCommMonoid`, `NonUnitalNonAssocSemiring.toDistrib`, `NonUnitalNonAssocSemiring.toMul`, `NonUnitalNonAssocSemiring.toMulZeroClass`

#### `NonUnitalSeminormedRing` (4)

`NonUnitalSeminormedRing.toNonUnitalRing`, `NonUnitalSeminormedRing.toNorm`, `NonUnitalSeminormedRing.toPseudoMetricSpace`, `NonUnitalSeminormedRing.toSeminormedAddCommGroup`

#### `NormedAddGroup` (4)

`NormedAddGroup.dist_eq._autoParam`, `NormedAddGroup.toAddGroup`, `NormedAddGroup.toMetricSpace`, `NormedAddGroup.toNorm`

#### `NormedRing` (4)

`NormedRing.toMetricSpace`, `NormedRing.toNorm`, `NormedRing.toRing`, `NormedRing.toSeminormedRing`

#### `OrderIso` (4)

`OrderIso.Set.univ`, `OrderIso.setCongr`, `OrderIso.symm`, `OrderIso.trans`

#### `OrthonormalBasis` (4)

`OrthonormalBasis.instFunLike`, `OrthonormalBasis.reindex`, `OrthonormalBasis.repr`, `OrthonormalBasis.toBasis`

#### `Preorder` (4)

`Preorder.lt_iff_le_not_ge._autoParam`, `Preorder.toLE`, `Preorder.toLT`, `Preorder.topology`

#### `Prop` (4)

`Prop.instBoundedOrder`, `Prop.instDistribLattice`, `Prop.le`, `Prop.partialOrder`

#### `RingEquiv` (4)

`RingEquiv.toAddEquiv`, `RingEquiv.toEquiv`, `RingEquiv.toMulEquiv`, `RingEquiv.toRingHom`

#### `SemilatticeInf` (4)

`SemilatticeInf.inf`, `SemilatticeInf.ofIsGLB`, `SemilatticeInf.toMin`, `SemilatticeInf.toPartialOrder`

#### `SemilatticeSup` (4)

`SemilatticeSup.ofIsLUB`, `SemilatticeSup.sup`, `SemilatticeSup.toMax`, `SemilatticeSup.toPartialOrder`

#### `SeminormedRing` (4)

`SeminormedRing.toNonUnitalSeminormedRing`, `SeminormedRing.toNorm`, `SeminormedRing.toPseudoMetricSpace`, `SeminormedRing.toRing`

#### `SetRel` (4)

`SetRel.comp`, `SetRel.comp.match_1`, `SetRel.id`, `SetRel.id.match_1`

#### `SummationFilter` (4)

`SummationFilter.HasSupport`, `SummationFilter.filter`, `SummationFilter.support`, `SummationFilter.unconditional`

#### `WithBot` (4)

`WithBot.LE`, `WithBot.LT`, `WithBot.bot`, `WithBot.some`

#### `AddCommGroup` (3)

`AddCommGroup.toAddCommMonoid`, `AddCommGroup.toAddGroup`, `AddCommGroup.toDivisionAddCommMonoid`

#### `AddCommMonoid` (3)

`AddCommMonoid.toAddCommSemigroup`, `AddCommMonoid.toAddMonoid`, `AddCommMonoid.toNatModule`

#### `AddGroupNorm` (3)

`AddGroupNorm.toAddGroupSeminorm`, `AddGroupNorm.toNormedAddCommGroup`, `AddGroupNorm.toNormedAddGroup`

#### `AddGroupSeminorm` (3)

`AddGroupSeminorm.funLike`, `AddGroupSeminorm.toFun`, `AddGroupSeminorm.toSeminormedAddGroup`

#### `BitVec` (3)

`BitVec.ofNat`, `BitVec.toFin`, `BitVec.toNat`

#### `CommGroupWithZero` (3)

`CommGroupWithZero.toDiv`, `CommGroupWithZero.toInv`, `CommGroupWithZero.toZPow`

#### `CommRing` (3)

`CommRing.toCommSemiring`, `CommRing.toNonUnitalCommRing`, `CommRing.toRing`

#### `CommSemiring` (3)

`CommSemiring.toCommMonoid`, `CommSemiring.toNonUnitalCommSemiring`, `CommSemiring.toSemiring`

#### `ConditionallyCompletePartialOrder` (3)

`ConditionallyCompletePartialOrder.toConditionallyCompletePartialOrderInf`, `ConditionallyCompletePartialOrder.toConditionallyCompletePartialOrderSup`, `ConditionallyCompletePartialOrder.toInfSet`

#### `DistribMulAction` (3)

`DistribMulAction.compHom`, `DistribMulAction.toDistribSMul`, `DistribMulAction.toMulAction`

#### `ENat` (3)

`ENat.instNatCast`, `ENat.toNat`, `ENat.toNatHom`

#### `GeneralizedHeytingAlgebra` (3)

`GeneralizedHeytingAlgebra.toHImp`, `GeneralizedHeytingAlgebra.toLattice`, `GeneralizedHeytingAlgebra.toOrderTop`

#### `MonoidHom` (3)

`MonoidHom.id`, `MonoidHom.instFunLike`, `MonoidHom.toOneHom`

#### `MonoidWithZero` (3)

`MonoidWithZero.toMonoid`, `MonoidWithZero.toMulZeroOneClass`, `MonoidWithZero.toZero`

#### `MulActionWithZero` (3)

`MulActionWithZero.compHom`, `MulActionWithZero.toMulAction`, `MulActionWithZero.toSMulWithZero`

#### `MulHom` (3)

`MulHom.comp`, `MulHom.funLike`, `MulHom.toFun`

#### `MulZeroOneClass` (3)

`MulZeroOneClass.toMulOneClass`, `MulZeroOneClass.toMulZeroClass`, `MulZeroOneClass.toZero`

#### `NSMul` (3)

`NSMul.nsmul`, `NSMul.ofSMul`, `NSMul.toSMul`

#### `NonUnitalNonAssocRing` (3)

`NonUnitalNonAssocRing.toAddCommGroup`, `NonUnitalNonAssocRing.toMul`, `NonUnitalNonAssocRing.toNonUnitalNonAssocSemiring`

#### `NonUnitalRingHom` (3)

`NonUnitalRingHom.comp`, `NonUnitalRingHom.toAddMonoidHom`, `NonUnitalRingHom.toMulHom`

#### `NormedAlgebra` (3)

`NormedAlgebra.id`, `NormedAlgebra.toAlgebra`, `NormedAlgebra.toNormedSpace`

#### `NormedSpace` (3)

`NormedSpace.complexToReal`, `NormedSpace.restrictScalars`, `NormedSpace.toModule`

#### `One` (3)

`One.ofOfNat1`, `One.one`, `One.toOfNat1`

#### `PSigma` (3)

`PSigma.casesOn`, `PSigma.fst`, `PSigma.snd`

#### `PartialOrder` (3)

`PartialOrder.lift`, `PartialOrder.ofSetLike`, `PartialOrder.toPreorder`

#### `Sum` (3)

`Sum.casesOn`, `Sum.elim`, `Sum.map`

#### `UInt32` (3)

`UInt32.isValidChar`, `UInt32.toBitVec`, `UInt32.toNat`

#### `ZSMul` (3)

`ZSMul.ofSMul`, `ZSMul.toSMul`, `ZSMul.zsmul`

#### `Zero` (3)

`Zero.ofOfNat0`, `Zero.toOfNat0`, `Zero.zero`

#### `instAddMonoidWithOneENat` (3)

`instAddMonoidWithOneENat._aux_10`, `instAddMonoidWithOneENat._aux_2`, `instAddMonoidWithOneENat._aux_6`

#### `Add` (2)

`Add.add`, `Add.toVAddAddOpposite`

#### `AddCommMonoidWithOne` (2)

`AddCommMonoidWithOne.toAddCommMonoid`, `AddCommMonoidWithOne.toAddMonoidWithOne`

#### `AddCommSemigroup` (2)

`AddCommSemigroup.toAddCommMagma`, `AddCommSemigroup.toAddSemigroup`

#### `AddEquiv` (2)

`AddEquiv.toAddMonoidHom`, `AddEquiv.toEquiv`

#### `AddGroup` (2)

`AddGroup.toSubNegMonoid`, `AddGroup.toSubtractionMonoid`

#### `AddMemClass` (2)

`AddMemClass.add`, `AddMemClass.toAddSemigroup`

#### `AddSubmonoidClass` (2)

`AddSubmonoidClass.instNSMul`, `AddSubmonoidClass.toAddMonoid`

#### `AddZero` (2)

`AddZero.toAdd`, `AddZero.toZero`

#### `BoundedOrder` (2)

`BoundedOrder.toOrderBot`, `BoundedOrder.toOrderTop`

#### `ChainCompletePartialOrder` (2)

`ChainCompletePartialOrder.instOfCompleteLattice`, `ChainCompletePartialOrder.toPartialOrder`

#### `CommMonoidWithZero` (2)

`CommMonoidWithZero.toCommMonoid`, `CommMonoidWithZero.toZero`

#### `CommSemigroup` (2)

`CommSemigroup.toCommMagma`, `CommSemigroup.toSemigroup`

#### `CompleteSemilatticeInf` (2)

`CompleteSemilatticeInf.toInfSet`, `CompleteSemilatticeInf.toPartialOrder`

#### `CompleteSemilatticeSup` (2)

`CompleteSemilatticeSup.toPartialOrder`, `CompleteSemilatticeSup.toSupSet`

#### `ConditionallyCompleteLinearOrderBot` (2)

`ConditionallyCompleteLinearOrderBot.toConditionallyCompleteLinearOrder`, `ConditionallyCompleteLinearOrderBot.toOrderBot`

#### `ConditionallyCompletePartialOrderSup` (2)

`ConditionallyCompletePartialOrderSup.toPartialOrder`, `ConditionallyCompletePartialOrderSup.toSupSet`

#### `Decidable` (2)

`Decidable.casesOn`, `Decidable.decide`

#### `Distrib` (2)

`Distrib.toAdd`, `Distrib.toMul`

#### `DistribSMul` (2)

`DistribSMul.compFun`, `DistribSMul.toSMulZeroClass`

#### `DivInvOneMonoid` (2)

`DivInvOneMonoid.toDivInvMonoid`, `DivInvOneMonoid.toInvOneClass`

#### `DivisionMonoid` (2)

`DivisionMonoid.toDivInvMonoid`, `DivisionMonoid.toDivInvOneMonoid`

#### `EquivLike` (2)

`EquivLike.coe`, `EquivLike.toFunLike`

#### `Exists` (2)

`Exists.casesOn`, `Exists.choose`

#### `HeytingAlgebra` (2)

`HeytingAlgebra.toGeneralizedHeytingAlgebra`, `HeytingAlgebra.toOrderBot`

#### `Inner` (2)

`Inner.inner`, `Inner.rclikeToReal`

#### `LE` (2)

`LE.le`, `LE.ofSetLike`

#### `MetricSpace` (2)

`MetricSpace.ofT0PseudoMetricSpace`, `MetricSpace.toPseudoMetricSpace`

#### `MulAction` (2)

`MulAction.compHom`, `MulAction.toSemigroupAction`

#### `MulActionHom` (2)

`MulActionHom.id`, `MulActionHom.toFun`

#### `MulEquiv` (2)

`MulEquiv.toEquiv`, `MulEquiv.toMonoidHom`

#### `MulOne` (2)

`MulOne.toMul`, `MulOne.toOne`

#### `MulZeroClass` (2)

`MulZeroClass.toMul`, `MulZeroClass.toZero`

#### `NNNorm` (2)

`NNNorm.nnnorm`, `NNNorm.toENorm`

#### `NPow` (2)

`NPow.npow`, `NPow.toPow`

#### `NegZeroClass` (2)

`NegZeroClass.toNeg`, `NegZeroClass.toZero`

#### `NonUnitalCommRing` (2)

`NonUnitalCommRing.toNonUnitalNonAssocCommRing`, `NonUnitalCommRing.toNonUnitalRing`

#### `NonUnitalCommSemiring` (2)

`NonUnitalCommSemiring.toCommSemigroup`, `NonUnitalCommSemiring.toNonUnitalSemiring`

#### `NormedCommRing` (2)

`NormedCommRing.toNormedRing`, `NormedCommRing.toSeminormedCommRing`

#### `OrderRingHom` (2)

`OrderRingHom.instFunLike`, `OrderRingHom.toRingHom`

#### `RelEmbedding` (2)

`RelEmbedding.instFunLike`, `RelEmbedding.toEmbedding`

#### `SMul` (2)

`SMul.comp.smul`, `SMul.smul`

#### `SMulWithZero` (2)

`SMulWithZero.compHom`, `SMulWithZero.toSMulZeroClass`

#### `SMulZeroClass` (2)

`SMulZeroClass.compFun`, `SMulZeroClass.toSMul`

#### `SeminormedCommRing` (2)

`SeminormedCommRing.toNonUnitalSeminormedCommRing`, `SeminormedCommRing.toSeminormedRing`

#### `SetLike` (2)

`SetLike.coe`, `SetLike.instMembership`

#### `StarRing` (2)

`StarRing.toStarAddMonoid`, `StarRing.toStarMul`

#### `StrictMono` (2)

`StrictMono.orderIso`, `StrictMono.orderIsoOfSurjective`

#### `SubNegZeroMonoid` (2)

`SubNegZeroMonoid.toNegZeroClass`, `SubNegZeroMonoid.toSubNegMonoid`

#### `SubtractionMonoid` (2)

`SubtractionMonoid.toSubNegMonoid`, `SubtractionMonoid.toSubNegZeroMonoid`

#### `ZPow` (2)

`ZPow.toPow`, `ZPow.zpow`

#### `ZeroHom` (2)

`ZeroHom.funLike`, `ZeroHom.toFun`

#### `instCommSemiringENat` (2)

`instCommSemiringENat._aux_2`, `instCommSemiringENat._aux_7`

#### `instDecidableEqRat` (2)

`instDecidableEqRat.decEq`, `instDecidableEqRat.decEq.match_1`

#### `npowRec` (2)

`npowRec._f`, `npowRec.match_1`

#### `AddCancelCommMonoid` (1)

`AddCancelCommMonoid.toAddCommMonoid`

#### `AddCommMagma` (1)

`AddCommMagma.toAdd`

#### `AddHom` (1)

`AddHom.toFun`

#### `AddSemigroup` (1)

`AddSemigroup.toAdd`

#### `AddSemigroupAction` (1)

`AddSemigroupAction.toVAdd`

#### `AddSubsemigroup` (1)

`AddSubsemigroup.carrier`

#### `AddZeroClass` (1)

`AddZeroClass.toAddZero`

#### `And` (1)

`And.casesOn`

#### `Archimedean` (1)

`Archimedean.floorRing`

#### `BEq` (1)

`BEq.beq`

#### `BiheytingAlgebra` (1)

`BiheytingAlgebra.toHNot`

#### `Bot` (1)

`Bot.bot`

#### `Char` (1)

`Char.val`

#### `CommMagma` (1)

`CommMagma.toMul`

#### `CommMonoid` (1)

`CommMonoid.toMonoid`

#### `Compl` (1)

`Compl.compl`

#### `CompleteAtomicBooleanAlgebra` (1)

`CompleteAtomicBooleanAlgebra.toCompleteBooleanAlgebra`

#### `CompleteDistribLattice` (1)

`CompleteDistribLattice.toFrame`

#### `ConditionallyCompletePartialOrderInf` (1)

`ConditionallyCompletePartialOrderInf.toInfSet`

#### `ContinuousENorm` (1)

`ContinuousENorm.toENorm`

#### `DFinsupp` (1)

`DFinsupp.instEquivLikeLinearEquiv`

#### `DFunLike` (1)

`DFunLike.coe`

#### `DenselyNormedField` (1)

`DenselyNormedField.toNormedField`

#### `Dist` (1)

`Dist.dist`

#### `DistribLattice` (1)

`DistribLattice.toLattice`

#### `DistribMulActionHom` (1)

`DistribMulActionHom.id`

#### `Div` (1)

`Div.div`

#### `Dvd` (1)

`Dvd.dvd`

#### `EDist` (1)

`EDist.edist`

#### `ENorm` (1)

`ENorm.enorm`

#### `EmptyCollection` (1)

`EmptyCollection.emptyCollection`

#### `EuclideanSpace` (1)

`EuclideanSpace.single`

#### `False` (1)

`False.elim`

#### `FloorSemiring` (1)

`FloorSemiring.floor`

#### `GE` (1)

`GE.ge`

#### `GT` (1)

`GT.gt`

#### `GaloisConnection` (1)

`GaloisConnection.liftOrderTop`

#### `HAdd` (1)

`HAdd.hAdd`

#### `HDiv` (1)

`HDiv.hDiv`

#### `HImp` (1)

`HImp.himp`

#### `HMod` (1)

`HMod.hMod`

#### `HMul` (1)

`HMul.hMul`

#### `HNot` (1)

`HNot.hnot`

#### `HPow` (1)

`HPow.hPow`

#### `HSMul` (1)

`HSMul.hSMul`

#### `HSub` (1)

`HSub.hSub`

#### `HVAdd` (1)

`HVAdd.hVAdd`

#### `HasEquiv` (1)

`HasEquiv.Equiv`

#### `HasQuotient` (1)

`HasQuotient.Quotient`

#### `InfSet` (1)

`InfSet.sInf`

#### `Inhabited` (1)

`Inhabited.default`

#### `Insert` (1)

`Insert.insert`

#### `IntCast` (1)

`IntCast.intCast`

#### `Inter` (1)

`Inter.inter`

#### `Inv` (1)

`Inv.inv`

#### `InvOneClass` (1)

`InvOneClass.toInv`

#### `InvolutiveStar` (1)

`InvolutiveStar.toStar`

#### `IsDenseInducing` (1)

`IsDenseInducing.extend`

#### `LT` (1)

`LT.lt`

#### `Max` (1)

`Max.max`

#### `Membership` (1)

`Membership.mem`

#### `Metric` (1)

`Metric.eball`

#### `Min` (1)

`Min.min`

#### `Mod` (1)

`Mod.mod`

#### `MonoidHomClass` (1)

`MonoidHomClass.toMonoidHom`

#### `Mul` (1)

`Mul.mul`

#### `MulHomClass` (1)

`MulHomClass.toMulHom`

#### `MulOneClass` (1)

`MulOneClass.toMulOne`

#### `NNRatCast` (1)

`NNRatCast.nnratCast`

#### `NatCast` (1)

`NatCast.natCast`

#### `NatPow` (1)

`NatPow.pow`

#### `Neg` (1)

`Neg.neg`

#### `NegMemClass` (1)

`NegMemClass.neg`

#### `NonUnitalNonAssocCommRing` (1)

`NonUnitalNonAssocCommRing.toNonUnitalNonAssocRing`

#### `NonUnitalRing` (1)

`NonUnitalRing.toNonUnitalNonAssocRing`

#### `NonUnitalSeminormedCommRing` (1)

`NonUnitalSeminormedCommRing.toNonUnitalSeminormedRing`

#### `NonUnitalSemiring` (1)

`NonUnitalSemiring.toNonUnitalNonAssocSemiring`

#### `Nonempty` (1)

`Nonempty.some`

#### `NonemptyChain` (1)

`NonemptyChain.carrier`

#### `Norm` (1)

`Norm.norm`

#### `OfNat` (1)

`OfNat.ofNat`

#### `OneHom` (1)

`OneHom.toFun`

#### `OneHomClass` (1)

`OneHomClass.toOneHom`

#### `Ord` (1)

`Ord.compare`

#### `OrderBot` (1)

`OrderBot.toBot`

#### `OrderTop` (1)

`OrderTop.toTop`

#### `PLift` (1)

`PLift.down`

#### `Pow` (1)

`Pow.pow`

#### `PreOpposite` (1)

`PreOpposite.unop'`

#### `Pure` (1)

`Pure.pure`

#### `RatCast` (1)

`RatCast.ratCast`

#### `Relator` (1)

`Relator.LiftFun`

#### `SDiff` (1)

`SDiff.sdiff`

#### `SProd` (1)

`SProd.sprod`

#### `Semigroup` (1)

`Semigroup.toMul`

#### `SemigroupAction` (1)

`SemigroupAction.toSMul`

#### `Setoid` (1)

`Setoid.r`

#### `Singleton` (1)

`Singleton.singleton`

#### `Star` (1)

`Star.star`

#### `StarAddMonoid` (1)

`StarAddMonoid.toInvolutiveStar`

#### `StarMul` (1)

`StarMul.toInvolutiveStar`

#### `Std` (1)

`Std.Total`

#### `StrictMonoOn` (1)

`StrictMonoOn.orderIso`

#### `Sub` (1)

`Sub.sub`

#### `Substring` (1)

`Substring.Raw`

#### `SubtractionCommMonoid` (1)

`SubtractionCommMonoid.toSubtractionMonoid`

#### `SupSet` (1)

`SupSet.sSup`

#### `Top` (1)

`Top.top`

#### `Topology` (1)

`Topology.IsInducing`

#### `UInt8` (1)

`UInt8.ofNat`

#### `ULift` (1)

`ULift.down`

#### `Union` (1)

`Union.union`

#### `Unit` (1)

`Unit.unit`

#### `VAdd` (1)

`VAdd.vadd`

#### `WeakPseudoEMetricSpace` (1)

`WeakPseudoEMetricSpace.toEDist`

#### `WellFoundedLT` (1)

`WellFoundedLT.conditionallyCompleteLinearOrderBot`

#### `ZeroHomClass` (1)

`ZeroHomClass.toZeroHom`

#### `ZeroMemClass` (1)

`ZeroMemClass.zero`

#### `cond` (1)

`cond.match_1`

#### `decidableEqOfDecidableLE` (1)

`decidableEqOfDecidableLE.match_1`

#### `instAddENat` (1)

`instAddENat._aux_1`

#### `instDecidableAnd` (1)

`instDecidableAnd.match_1`

#### `instDecidableEqList` (1)

`instDecidableEqList.match_1`

#### `instDecidableEqProd` (1)

`instDecidableEqProd.match_3`

#### `instLEENat` (1)

`instLEENat._aux_1`

#### `instLTENat` (1)

`instLTENat._aux_1`

#### `instTopENat` (1)

`instTopENat._aux_1`

#### `nsmulRec` (1)

`nsmulRec._f`

#### `zpowRec` (1)

`zpowRec.match_1`

#### No namespace (501)

`Acc`, `Add`, `AddAction`, `AddCancelCommMonoid`, `AddCircle`, `AddCommGroup`, `AddCommMagma`, `AddCommMonoid`, `AddCommMonoidWithOne`, `AddCommSemigroup`, `AddCon`, `AddEquiv`, `AddGroup`, `AddGroupNorm`, `AddGroupSeminorm`, `AddGroupWithOne`, `AddHom`, `AddLeftMono`, `AddMemClass`, `AddMonoid`, `AddMonoidHom`, `AddMonoidWithOne`, `AddOpposite`, `AddSemigroup`, `AddSemigroupAction`, `AddSubgroup`, `AddSubgroupClass`, `AddSubmonoid`, `AddSubmonoidClass`, `AddSubsemigroup`, `AddZero`, `AddZeroClass`, `Algebra`, `And`, `Archimedean`, `Array`, `BEq`, `BddAbove`, `BddBelow`, `BiheytingAlgebra`, `BitVec`, `Bool`, `BooleanAlgebra`, `BorelSpace`, `Bornology`, `Bot`, `BoundedOrder`, `ByteArray`, `Cardinal`, `CauSeq`, `Cauchy`, `ChainCompletePartialOrder`, `Char`, `ClusterPt`, `CommGroupWithZero`, `CommMagma`, `CommMonoid`, `CommMonoidWithZero`, `CommRing`, `CommSemigroup`, `CommSemiring`, `Compl`, `CompleteAtomicBooleanAlgebra`, `CompleteBooleanAlgebra`, `CompleteDistribLattice`, `CompleteLattice`, `CompleteLinearOrder`, `CompleteSemilatticeInf`, `CompleteSemilatticeSup`, `CompleteSpace`, `Complex`, `ConditionallyCompleteLattice`, `ConditionallyCompleteLinearOrder`, `ConditionallyCompleteLinearOrderBot`, `ConditionallyCompletePartialOrder`, `ConditionallyCompletePartialOrderInf`, `ConditionallyCompletePartialOrderSup`, `Continuous`, `ContinuousAdd`, `ContinuousConstSMul`, `ContinuousENorm`, `ContinuousLinearMap`, `ContinuousNeg`, `Countable`, `Covariant`, `CovariantClass`, `DFunLike`, `Decidable`, `DecidableEq`, `DecidableLE`, `DecidableLT`, `DecidablePred`, `DecidableRel`, `Dense`, `DenseRange`, `DenselyNormedField`, `DirectedOn`, `Disjoint`, `Dist`, `Distrib`, `DistribLattice`, `DistribMulAction`, `DistribMulActionHom`, `DistribSMul`, `Div`, `DivInvMonoid`, `DivInvOneMonoid`, `DivisionMonoid`, `DivisionRing`, `DivisionSemiring`, `Dvd`, `EDist`, `ENNReal`, `ENat`, `ENorm`, `EmptyCollection`, `Eq`, `Equiv`, `EquivLike`, `Equivalence`, `EuclideanSpace`, `Exists`, `Fact`, `False`, `Field`, `Filter`, `Fin`, `Finite`, `FiniteDimensional`, `Finset`, `Finsupp`, `Fintype`, `FloorRing`, `FloorSemiring`, `FunLike`, `GaloisCoinsertion`, `GaloisConnection`, `GeneralizedBooleanAlgebra`, `GeneralizedCoheytingAlgebra`, `GeneralizedHeytingAlgebra`, `GroupWithZero`, `HAdd`, `HDiv`, `HEq`, `HImp`, `HMod`, `HMul`, `HNot`, `HPow`, `HSMul`, `HSub`, `HVAdd`, `HasEquiv`, `HasQuotient`, `HasSum`, `HeytingAlgebra`, `Iff`, `InfSet`, `Inhabited`, `Inner`, `InnerProductSpace`, `Inseparable`, `Insert`, `Int`, `IntCast`, `Inter`, `Inv`, `InvImage`, `InvOneClass`, `InvolutiveStar`, `IsAbsoluteValue`, `IsAddLeftRegular`, `IsBoundedSMul`, `IsCauSeq`, `IsChain`, `IsClosed`, `IsCompact`, `IsDenseInducing`, `IsGLB`, `IsGreatest`, `IsLUB`, `IsLeast`, `IsLeftCancelAdd`, `IsOpen`, `IsOrderedAddMonoid`, `IsOrderedCancelAddMonoid`, `IsOrderedRing`, `IsScalarTower`, `IsStrictOrderedRing`, `IsTopologicalAddGroup`, `IsUniformAddGroup`, `IsUniformInducing`, `IsWellFounded`, `LE`, `LT`, `Lattice`, `LeftCommutative`, `LinearEquiv`, `LinearIndepOn`, `LinearIndependent`, `LinearIsometryEquiv`, `LinearMap`, `LinearOrder`, `List`, `Max`, `MeasurableSet`, `MeasurableSpace`, `Membership`, `MetricSpace`, `Min`, `Mod`, `Module`, `Monoid`, `MonoidHom`, `MonoidHomClass`, `MonoidWithZero`, `MonoidWithZeroHom`, `MonoidWithZeroHomClass`, `Monotone`, `Mul`, `MulAction`, `MulActionHom`, `MulActionWithZero`, `MulAut`, `MulEquiv`, `MulHom`, `MulHomClass`, `MulOne`, `MulOneClass`, `MulPosMono`, `MulPosStrictMono`, `MulZeroClass`, `MulZeroOneClass`, `Multiset`, `NNNorm`, `NNRat`, `NNRatCast`, `NNReal`, `NPow`, `NSMul`, `Nat`, `NatCast`, `NatPow`, `Ne`, `Neg`, `NegMemClass`, `NegZeroClass`, `NonAssocSemiring`, `NonUnitalCommRing`, `NonUnitalCommSemiring`, `NonUnitalNonAssocCommRing`, `NonUnitalNonAssocRing`, `NonUnitalNonAssocSemiring`, `NonUnitalRing`, `NonUnitalRingHom`, `NonUnitalSeminormedCommRing`, `NonUnitalSeminormedRing`, `NonUnitalSemiring`, `Nonempty`, `NonemptyChain`, `Nontrivial`, `Norm`, `NormedAddCommGroup`, `NormedAddGroup`, `NormedAlgebra`, `NormedCommRing`, `NormedField`, `NormedRing`, `NormedSpace`, `Not`, `OfNat`, `One`, `OneHom`, `OneHomClass`, `Option`, `Or`, `Ord`, `OrderBot`, `OrderDual`, `OrderIso`, `OrderRingHom`, `OrderTop`, `Ordering`, `OrthonormalBasis`, `PLift`, `PProd`, `PSigma`, `PUnit`, `Pairwise`, `PartialOrder`, `PiLp`, `PosMulMono`, `PosMulStrictMono`, `Pow`, `PreOpposite`, `Preorder`, `Prod`, `PseudoEMetricSpace`, `PseudoMetricSpace`, `Pure`, `Quot`, `Quotient`, `R1Space`, `RCLike`, `Rat`, `RatCast`, `Real`, `RelEmbedding`, `RelIso`, `RiemannHypothesis`, `Ring`, `RingAut`, `RingEquiv`, `RingHom`, `RingHomCompTriple`, `RingHomInvPair`, `SDiff`, `SMul`, `SMulCommClass`, `SMulWithZero`, `SMulZeroClass`, `SProd`, `Semifield`, `Semigroup`, `SemigroupAction`, `SemigroupWithZero`, `SemilatticeInf`, `SemilatticeSup`, `SeminormedAddCommGroup`, `SeminormedAddGroup`, `SeminormedCommRing`, `SeminormedRing`, `Semiring`, `Set`, `SetLike`, `SetRel`, `Setoid`, `Singleton`, `Specializes`, `Star`, `StarAddMonoid`, `StarMul`, `StarRing`, `StrictMono`, `StrictMonoOn`, `String`, `Sub`, `SubNegMonoid`, `SubNegZeroMonoid`, `Submodule`, `Subsingleton`, `SubtractionCommMonoid`, `SubtractionMonoid`, `Subtype`, `Sum`, `Summable`, `SummationFilter`, `SupSet`, `T0Space`, `Top`, `TopologicalSpace`, `True`, `Trunc`, `UInt32`, `UInt8`, `ULift`, `UniformContinuous`, `UniformSpace`, `Union`, `Unit`, `UnitAddCircle`, `VAdd`, `WeakFEPair`, `WeakPseudoEMetricSpace`, `WellFounded`, `WellFoundedLT`, `WithBot`, `WithLp`, `WithTop`, `ZPow`, `ZSMul`, `Zero`, `ZeroHom`, `ZeroHomClass`, `ZeroLEOneClass`, `ZeroMemClass`, `abs`, `absurd`, `autoParam`, `borel`, `closure`, `compareOfLessAndEq`, `cond`, `conditionallyCompleteLatticeOfLatticeOfsInf`, `conditionallyCompleteLatticeOfsInf`, `decEq`, `decidableEqOfDecidableLE`, `decidableLTOfDecidableLE`, `decidable_of_decidable_of_iff`, `decidable_of_iff`, `decidable_of_iff'`, `dite`, `essSup`, `finCongr`, `finsum`, `iInf`, `iSup`, `id`, `inferInstance`, `instAddENat`, `instAddMonoidWithOneENat`, `instAddNat`, `instBEqOfDecidableEq`, `instCommSemiringENat`, `instCompleteSemilatticeInfOrderDualOfCompleteSemilatticeSup`, `instCompleteSemilatticeSupOrderDualOfCompleteSemilatticeInf`, `instDecidableAnd`, `instDecidableEqBool`, `instDecidableEqNat`, `instDecidableEqRat`, `instDecidableNot`, `instDecidableOr`, `instDistribLatticeOfLinearOrder`, `instDistribOfSemiring`, `instFunLikeOrderIso`, `instHAdd`, `instHDiv`, `instHMod`, `instHMul`, `instHPow`, `instHSMul`, `instHSub`, `instHVAdd`, `instHasEquivOfSetoid`, `instInfSetUniformSpace`, `instInnerProductSpaceRealComplex`, `instLEENat`, `instLENat`, `instLTENat`, `instLTNat`, `instLatticeInt`, `instMinNat`, `instMinUniformSpace`, `instMulActionNatOfAddMonoid`, `instMulNat`, `instMulZeroClassOfSemiring`, `instMulZeroOneClassOfSemiring`, `instNatCastInt`, `instNatPowNat`, `instOfNat`, `instOfNatAtLeastTwo`, `instOfNatNat`, `instOrdInt`, `instOrdNat`, `instPowNat`, `instPreorderENat`, `instRatCastRat`, `instSMulOfMul`, `instSetLikeNonemptyChain`, `instStarRingReal`, `instSubNat`, `instTopENat`, `instTopologicalSpaceProd`, `instTopologicalSpaceSubtype`, `instUniformSpaceProd`, `instUniformSpaceSubtype`, `instZeroAddMonoidHom`, `interior`, `ite`, `jacobiTheta₂`, `jacobiTheta₂_term`, `lowerBounds`, `maxOfLe`, `measureSpaceOfInnerProductSpace`, `mellin`, `minOfLe`, `namedPattern`, `nhds`, `nhdsWithin`, `npowRec`, `nsmulRec`, `optParam`, `outParam`, `parallelepiped`, `rfl`, `riemannZeta`, `semiOutParam`, `starAddEquiv`, `starMulAut`, `starMulOfComm`, `starRingAut`, `starRingEnd`, `starRingOfComm`, `stdOrthonormalBasis`, `trueSetoid`, `tsum`, `uniformSpaceOfEDist`, `uniformity`, `upperBounds`, `zpowRec`, `zsmulRec`

## Limits

- Equal hashes mean the two exports write these declarations the same way. They do not say the definitions are the right ones for the mathematics; that is what reading them is for.
- The reading list follows the rules in `tools/reading_list.py`: theorems are not entered. It can be longer than strictly needed.
- No kernel ran here. No proof was checked.
- The challenge export was downloaded, not built here. The RH index's manifest fingerprint was checked; its files were not re-hashed in this run.
- One author (Claude) for the reading-list tool, the hashing and this check.
