# Mathlib's easy pieces: twenty modules that pull in little

Made by `tools/mathlib_closure.py` from the source at `8c740df8d725e8bfa3274974892f27f0d4e6b6cf`, without building anything. It is a list, not a check: nothing here is exported, fingerprinted or checked by the shelf. Mathlib's maintainers reviewed these files into Mathlib (others' check, reported; not a shelf stone). (Added later on 14 December 2026: one theorem from each of five of these modules was then exported and checked: [what the run found](mathlib-easy-pieces-run.md).)

- **Closure** is the number of modules the file imports, directly or through them, in Mathlib and in the packages Mathlib depends on. Lean's own library is not counted.
- **Written** counts the public `theorem` and `lemma` commands in the file. **Listed** counts what the documentation site calls theorems in that module, which includes generated ones.
- The areas searched: `Mathlib.Logic.*`, `Mathlib.Order.*`, `Mathlib.Data.Nat.*`, `Mathlib.Data.List.*`. A module needs three written theorems.

Mathlib is under the Apache License 2.0. Each module's authors, as its header names them, are below; the statements quoted are theirs.

| # | Module | Closure (of which Mathlib) | Written | Listed |
|---:|---|---:|---:|---:|
| 1 | [`Mathlib.Data.List.Induction`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Induction.lean) | 103 (42) | 12 | 12 |
| 2 | [`Mathlib.Data.List.TFAE`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/TFAE.lean) | 103 (42) | 14 | 15 |
| 3 | [`Mathlib.Data.Nat.BinaryRec`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/BinaryRec.lean) | 103 (42) | 26 | 26 |
| 4 | [`Mathlib.Logic.Function.Coequalizer`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Coequalizer.lean) | 103 (42) | 3 | 3 |
| 5 | [`Mathlib.Logic.Function.CompTypeclasses`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/CompTypeclasses.lean) | 103 (42) | 3 | 5 |
| 6 | [`Mathlib.Logic.Function.ULift`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/ULift.lean) | 103 (42) | 4 | 4 |
| 7 | [`Mathlib.Data.List.Fold`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Fold.lean) | 104 (43) | 8 | 8 |
| 8 | [`Mathlib.Data.List.Lookmap`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Lookmap.lean) | 104 (42) | 12 | 12 |
| 9 | [`Mathlib.Data.List.Palindrome`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Palindrome.lean) | 104 (43) | 5 | 5 |
| 10 | [`Mathlib.Data.Nat.MaxPowDiv`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/MaxPowDiv.lean) | 104 (43) | 9 | 9 |
| 11 | [`Mathlib.Logic.Function.Defs`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Defs.lean) | 104 (43) | 42 | 42 |
| 12 | [`Mathlib.Data.Nat.Cast.Pi`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Pi.lean) | 105 (44) | 3 | 3 |
| 13 | [`Mathlib.Logic.Relator`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Relator.lean) | 105 (44) | 22 | 22 |
| 14 | [`Mathlib.Data.Nat.Init`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Init.lean) | 107 (44) | 42 | 47 |
| 15 | [`Mathlib.Data.List.Triplewise`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Triplewise.lean) | 110 (45) | 11 | 12 |
| 16 | [`Mathlib.Order.Defs.PartialOrder`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/PartialOrder.lean) | 118 (55) | 31 | 59 |
| 17 | [`Mathlib.Data.List.Flatten`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Flatten.lean) | 119 (50) | 9 | 9 |
| 18 | [`Mathlib.Order.Defs.LinearOrder`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/LinearOrder.lean) | 131 (64) | 45 | 70 |
| 19 | [`Mathlib.Data.Nat.Cast.Defs`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Defs.lean) | 138 (71) | 17 | 20 |
| 20 | [`Mathlib.Data.Nat.Cast.NeZero`](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/NeZero.lean) | 139 (72) | 4 | 4 |

## Three statements from each

The three shortest, copied from the keyword to `:=`. Variables declared earlier in a file are not copied, so a statement may use names that are introduced above it.

### 1. `Mathlib.Data.List.Induction`

Authors: Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro.

[`List.reverseRec_nil`, lines 33 to 35](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Induction.lean#L33-L35):

```lean
theorem reverseRec_nil {motive : List α → Sort*} (nil : motive [])
    (append_singleton : ∀ (l : List α) (a : α), motive l → motive (l ++ [a])) :
    [].reverseRec nil append_singleton = nil :=
```

[`List.reverseRecOn_nil`, lines 50 to 52](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Induction.lean#L50-L52):

```lean
theorem reverseRecOn_nil {motive : List α → Sort*} (nil : motive [])
    (append_singleton : ∀ (l : List α) (a : α), motive l → motive (l ++ [a])) :
    reverseRecOn [] nil append_singleton = nil :=
```

[`List.bidirectionalRec_nil`, lines 76 to 79](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Induction.lean#L76-L79):

```lean
theorem bidirectionalRec_nil {motive : List α → Sort*}
    (nil : motive []) (singleton : ∀ a : α, motive [a])
    (cons_append : ∀ (a : α) (l : List α) (b : α), motive l → motive (a :: (l ++ [b]))) :
    bidirectionalRec nil singleton cons_append [] = nil :=
```

### 2. `Mathlib.Data.List.TFAE`

Authors: Johan Commelin, Simon Hudon.

[`List.tfae_nil`, lines 31 to 31](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/TFAE.lean#L31-L31):

```lean
theorem tfae_nil : TFAE [] :=
```

[`List.tfae_singleton`, lines 35 to 35](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/TFAE.lean#L35-L35):

```lean
theorem tfae_singleton (p) : TFAE [p] :=
```

[`List.tfae_reverse`, lines 56 to 56](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/TFAE.lean#L56-L56):

```lean
theorem tfae_reverse : TFAE l.reverse ↔ TFAE l :=
```

### 3. `Mathlib.Data.Nat.BinaryRec`

Authors: Mario Carneiro, Praneeth Kolichala, Yuyang Zhao.

[`Nat.bit_false`, lines 48 to 48](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/BinaryRec.lean#L48-L48):

```lean
theorem bit_false : bit false = (2 * ·) :=
```

[`Nat.bit_true`, lines 52 to 52](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/BinaryRec.lean#L52-L52):

```lean
theorem bit_true : bit true = (2 * · + 1) :=
```

[`Nat.bit_div_two`, lines 136 to 136](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/BinaryRec.lean#L136-L136):

```lean
theorem bit_div_two (b n) : bit b n / 2 = n :=
```

### 4. `Mathlib.Logic.Function.Coequalizer`

Authors: Christian Merten.

[`Function.Coequalizer.mk_surjective`, lines 50 to 50](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Coequalizer.lean#L50-L50):

```lean
lemma mk_surjective : Function.Surjective (mk f g) :=
```

[`Function.Coequalizer.condition`, lines 47 to 47](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Coequalizer.lean#L47-L47):

```lean
lemma condition (x : α) : mk f g (f x) = mk f g (g x) :=
```

[`Function.Coequalizer.desc_mk`, lines 57 to 58](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Coequalizer.lean#L57-L58):

```lean
@[simp] lemma desc_mk {γ : Type*} (u : β → γ) (hu : u ∘ f = u ∘ g) (x : β) :
    desc f g u hu (mk f g x) = u x :=
```

### 5. `Mathlib.Logic.Function.CompTypeclasses`

Authors: Antoine Chambert-Loir.

[`CompTriple.comp`, lines 57 to 59](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/CompTypeclasses.lean#L57-L59):

```lean
theorem comp {M N P : Type*}
    {φ : M → N} {ψ : N → P} :
    CompTriple φ ψ (ψ.comp φ) where
```

[`CompTriple.comp_apply`, lines 67 to 69](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/CompTypeclasses.lean#L67-L69):

```lean
lemma comp_apply {M N P : Type*}
    {φ : M → N} {ψ : N → P} {χ : M → P} (h : CompTriple φ ψ χ) (x : M) :
    ψ (φ x) = χ x :=
```

[`CompTriple.comp_inv`, lines 62 to 64](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/CompTypeclasses.lean#L62-L64):

```lean
lemma comp_inv {M N : Type*} {φ : M → N} {ψ : N → M}
    (h : Function.RightInverse φ ψ) {χ : M → M} [IsId χ] :
    CompTriple φ ψ χ where
```

### 6. `Mathlib.Logic.Function.ULift`

Authors: Johannes Hölzl, Mario Carneiro.

[`PLift.down_injective`, lines 27 to 27](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/ULift.lean#L27-L27):

```lean
theorem PLift.down_injective : Function.Injective (@PLift.down α)
```

[`PLift.down_inj`, lines 30 to 30](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/ULift.lean#L30-L30):

```lean
@[simp] theorem PLift.down_inj {a b : PLift α} : a.down = b.down ↔ a = b :=
```

[`ULift.down_injective`, lines 19 to 19](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/ULift.lean#L19-L19):

```lean
theorem ULift.down_injective {α : Type*} : Function.Injective (@ULift.down α)
```

### 7. `Mathlib.Data.List.Fold`

Authors: Jeremy Tan.

[`List.foldl_cons_nil`, lines 44 to 44](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Fold.lean#L44-L44):

```lean
lemma foldl_cons_nil : l.foldl (flip cons) [] = l.reverse :=
```

[`List.foldl_flip_eq_foldr`, lines 72 to 72](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Fold.lean#L72-L72):

```lean
theorem foldl_flip_eq_foldr [LeftCommutative f] : l.foldl (flip f) b = l.foldr f b :=
```

[`List.foldr_flip_eq_foldl`, lines 76 to 76](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Fold.lean#L76-L76):

```lean
theorem foldr_flip_eq_foldl [RightCommutative v] : l.foldr (flip v) b = l.foldl v b :=
```

### 8. `Mathlib.Data.List.Lookmap`

Authors: Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro.

[`List.lookmap_nil`, lines 38 to 38](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Lookmap.lean#L38-L38):

```lean
theorem lookmap_nil : [].lookmap f = [] :=
```

[`List.lookmap_some`, lines 60 to 60](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Lookmap.lean#L60-L60):

```lean
theorem lookmap_some : ∀ l : List α, l.lookmap some = l
```

[`List.lookmap_none`, lines 64 to 64](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Lookmap.lean#L64-L64):

```lean
theorem lookmap_none : ∀ l : List α, (l.lookmap fun _ => none) = l
```

### 9. `Mathlib.Data.List.Palindrome`

Authors: Chris Wong.

[`List.Palindrome.of_reverse_eq`, lines 58 to 58](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Palindrome.lean#L58-L58):

```lean
theorem of_reverse_eq {l : List α} : reverse l = l → Palindrome l :=
```

[`List.Palindrome.append_reverse`, lines 69 to 69](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Palindrome.lean#L69-L69):

```lean
theorem append_reverse (l : List α) : Palindrome (l ++ reverse l) :=
```

[`List.Palindrome.reverse_eq`, lines 54 to 54](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Palindrome.lean#L54-L54):

```lean
theorem reverse_eq {l : List α} (p : Palindrome l) : reverse l = l :=
```

### 10. `Mathlib.Data.Nat.MaxPowDiv`

Authors: Matthew Robert Ballard, Yury Kudryashov.

[`Nat.divMaxPow_one_right`, lines 87 to 87](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/MaxPowDiv.lean#L87-L87):

```lean
theorem divMaxPow_one_right (n : ℕ) : divMaxPow n 1 = n :=
```

[`Nat.divMaxPow_zero_left`, lines 93 to 93](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/MaxPowDiv.lean#L93-L93):

```lean
theorem divMaxPow_zero_left (p : ℕ) : divMaxPow 0 p = 0 :=
```

[`Nat.divMaxPow_zero_right`, lines 80 to 80](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/MaxPowDiv.lean#L80-L80):

```lean
theorem divMaxPow_zero_right (n : ℕ) : divMaxPow n 0 = n :=
```

### 11. `Mathlib.Logic.Function.Defs`

Authors: Leonardo de Moura, Jeremy Avigad, Haitao Zhang.

[`Function.bijective_id`, lines 172 to 172](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Defs.lean#L172-L172):

```lean
theorem bijective_id : Bijective (@id α) :=
```

[`Function.dcomp_apply`, lines 51 to 51](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Defs.lean#L51-L51):

```lean
theorem dcomp_apply : dcomp @f g i = f (g i) :=
```

[`Function.isFixedPt_id`, lines 231 to 231](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Function/Defs.lean#L231-L231):

```lean
theorem isFixedPt_id (x : α) : IsFixedPt id x :=
```

### 12. `Mathlib.Data.Nat.Cast.Pi`

Authors: Mario Carneiro, Moritz Doll.

[`Pi.natCast_def`, lines 39 to 39](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Pi.lean#L39-L39):

```lean
theorem natCast_def (n : ℕ) : (n : ∀ i, π i) = fun _ => ↑n :=
```

[`Pi.natCast_apply`, lines 35 to 35](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Pi.lean#L35-L35):

```lean
protected theorem natCast_apply (n : ℕ) (i : ι) : (n : ∀ i, π i) i = n :=
```

[`Sum.elim_natCast_natCast`, lines 45 to 46](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Pi.lean#L45-L46):

```lean
theorem Sum.elim_natCast_natCast {α β γ : Type*} [NatCast γ] (n : ℕ) :
    Sum.elim (n : α → γ) (n : β → γ) = n :=
```

### 13. `Mathlib.Logic.Relator`

Authors: Johannes Hölzl.

[`Relator.rel_not`, lines 99 to 99](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Relator.lean#L99-L99):

```lean
lemma rel_not : (Iff ⇒ Iff) Not Not :=
```

[`Relator.rel_imp`, lines 96 to 96](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Relator.lean#L96-L96):

```lean
lemma rel_imp : (Iff ⇒ (Iff ⇒ Iff)) (· → ·) (· → ·) :=
```

[`Relator.bi_total_eq`, lines 102 to 102](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Logic/Relator.lean#L102-L102):

```lean
lemma bi_total_eq {α : Type u₁} : Relator.BiTotal (@Eq α) :=
```

### 14. `Mathlib.Data.Nat.Init`

Authors: Floris van Doorn, Leonardo de Moura, Jeremy Avigad, Mario Carneiro.

[`Nat.AtLeastTwo.one_lt`, lines 464 to 464](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Init.lean#L464-L464):

```lean
lemma one_lt : 1 < n :=
```

[`Nat.AtLeastTwo.ne_one`, lines 465 to 465](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Init.lean#L465-L465):

```lean
lemma ne_one : n ≠ 1 :=
```

[`Nat.succ_pos'`, lines 64 to 64](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Init.lean#L64-L64):

```lean
lemma succ_pos' : 0 < succ n :=
```

### 15. `Mathlib.Data.List.Triplewise`

Authors: Joseph Myers, Yaël Dillies.

[`List.triplewise_pair`, lines 47 to 47](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Triplewise.lean#L47-L47):

```lean
@[simp] lemma triplewise_pair : [a, b].Triplewise p :=
```

[`List.triplewise_singleton`, lines 44 to 44](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Triplewise.lean#L44-L44):

```lean
@[simp] lemma triplewise_singleton : [a].Triplewise p :=
```

[`List.triplewise_triple`, lines 52 to 52](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Triplewise.lean#L52-L52):

```lean
@[simp] lemma triplewise_triple : [a, b, c].Triplewise p ↔ p a b c :=
```

### 16. `Mathlib.Order.Defs.PartialOrder`

Authors: Leonardo de Moura.

[`le_rfl`, lines 69 to 69](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/PartialOrder.lean#L69-L69):

```lean
lemma le_rfl : a ≤ a :=
```

[`lt_irrefl`, lines 89 to 89](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/PartialOrder.lean#L89-L89):

```lean
lemma lt_irrefl (a : α) : ¬a < a :=
```

[`ne_of_lt`, lines 103 to 103](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/PartialOrder.lean#L103-L103):

```lean
lemma ne_of_lt (h : a < b) : a ≠ b :=
```

### 17. `Mathlib.Data.List.Flatten`

Authors: Sébastien Gouëzel, Floris van Doorn, Mario Carneiro, Martin Dvorak.

[`List.Sublist.flatten`, lines 30 to 31](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Flatten.lean#L30-L31):

```lean
protected theorem Sublist.flatten {l₁ l₂ : List (List α)} (h : l₁ <+ l₂) :
    l₁.flatten <+ l₂.flatten :=
```

[`List.Sublist.flatMap`, lines 35 to 36](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Flatten.lean#L35-L36):

```lean
protected theorem Sublist.flatMap {l₁ l₂ : List α} (h : l₁ <+ l₂) (f : α → List β) :
    l₁.flatMap f <+ l₂.flatMap f :=
```

[`List.drop_take_succ_eq_cons_getElem`, lines 45 to 46](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/List/Flatten.lean#L45-L46):

```lean
theorem drop_take_succ_eq_cons_getElem (L : List α) (i : Nat) (h : i < L.length) :
    (L.take (i + 1)).drop i = [L[i]] :=
```

### 18. `Mathlib.Order.Defs.LinearOrder`

Authors: Leonardo de Moura.

[`le_of_not_gt`, lines 110 to 110](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/LinearOrder.lean#L110-L110):

```lean
lemma le_of_not_gt (h : ¬b < a) : a ≤ b :=
```

[`min_le_left`, lines 166 to 166](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/LinearOrder.lean#L166-L166):

```lean
lemma min_le_left (a b : α) : min a b ≤ a :=
```

[`min_le_right`, lines 169 to 169](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Order/Defs/LinearOrder.lean#L169-L169):

```lean
lemma min_le_right (a b : α) : min a b ≤ b :=
```

### 19. `Mathlib.Data.Nat.Cast.Defs`

Authors: Mario Carneiro, Gabriel Ebner.

[`Nat.cast_one`, lines 99 to 99](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Defs.lean#L99-L99):

```lean
theorem cast_one : ((1 : ℕ) : R) = 1 :=
```

[`Nat.cast_zero`, lines 83 to 83](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Defs.lean#L83-L83):

```lean
theorem cast_zero : ((0 : ℕ) : R) = 0 :=
```

[`Nat.cast_succ`, lines 90 to 90](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/Defs.lean#L90-L90):

```lean
theorem cast_succ (n : ℕ) : ((succ n : ℕ) : R) = n + 1 :=
```

### 20. `Mathlib.Data.Nat.Cast.NeZero`

Authors: Mario Carneiro, Gabriel Ebner.

[`NeZero.one_le`, lines 23 to 23](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/NeZero.lean#L23-L23):

```lean
theorem one_le {n : ℕ} [NeZero n] : 1 ≤ n :=
```

[`NeZero.natCast_ne`, lines 25 to 25](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/NeZero.lean#L25-L25):

```lean
lemma natCast_ne (n : ℕ) (R) [AddMonoidWithOne R] [h : NeZero (n : R)] : (n : R) ≠ 0 :=
```

[`NeZero.pos_of_neZero_natCast`, lines 30 to 30](https://github.com/leanprover-community/mathlib4/blob/8c740df8d725e8bfa3274974892f27f0d4e6b6cf/Mathlib/Data/Nat/Cast/NeZero.lean#L30-L30):

```lean
lemma pos_of_neZero_natCast (R) [AddMonoidWithOne R] {n : ℕ} [NeZero (n : R)] : 0 < n :=
```
