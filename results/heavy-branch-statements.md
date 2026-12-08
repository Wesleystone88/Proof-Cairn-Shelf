Dot (OpenAI) supplied the restatements. Claude Code (Anthropic) compared the listed file hashes and displayed the Lean text. Codex’s review of the wording was read-only.

The [recorded output digest](heavy-branch-statements.receipt.json) applies to [the generated sheet at dbe7aec](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/dbe7aec/results/heavy-branch-statements.md). This copy includes a later attribution edit.

# Eleven statements on the heavy branch, and three handoffs

5 December 2026, Claude Code (JOB 155). Tool: `tools/statement_sheet.py`. The report is
`dot-L5-statements-2026-12-05.md` (sha256 `89cd0c4bba0250283a21b6d0665eb0e8d8469862c4e5e71124a0a66c7229efc7`), from Dot (GPT), Noesis scout. Lean text:
`lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`, folder `grh/`. Nothing was built or checked by Lean.

**The report as received carries no link targets.** Its tables name a "Pin" column and its handoffs name
sources by title, but no URL, file or line survives in the file. For the eleven declarations the statement is
found by name. For the handoffs there are no cited lines to copy: what is shown there are lines **located by
Claude Code** from the titles, not Dot's citations.

The report also has a section "Dot's derivation, unverified" (its lines 37-38); it is left out here.

## The listed files

17 of 17 listed sha256 values equal ours.

- `grh/src/Lib/GaloisRep/Main/AllRanks.lean`: equal
- `grh/src/Lib/GaloisRep/Main/AttachedRepresentations.lean`: equal
- `grh/src/Lib/GaloisRep/Main/OddRank.lean`: equal
- `grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean`: equal
- `grh/src/Lib/GaloisRep/Main/SplitCase.lean`: equal
- `grh/src/Lib/Shimura/Eigenspace.lean`: equal
- `grh/src/New/Congruences/FitTwistsExist.lean`: equal
- `grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean`: equal
- `grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean`: equal
- `grh/src/New/Determinant/Twist/FitTwists.lean`: equal
- `grh/src/New/Determinant/Twist/LongForms.lean`: equal
- `grh/src/New/OneLift/LiftVolumeHeight.lean`: equal
- `grh/src/New/Reduction/Data/AdmissibleData.lean`: equal
- `grh/src/New/Reduction/Lattices/Heights.lean`: equal
- `grh/src/New/Reduction/MainInequality.lean`: equal
- `grh/src/New/Reduction/PrimeSums.lean`: equal
- `Shelf results/sernau-spine.md`: equal

## The report's notation

Its lines 3-4, as they are:

> What crosses into Theorem C
>
> Use (d_) for the target dimension (not the discriminant parameter), (B=\log b), (L=faB^4), (S=D.\mathrm{directionAmount}) and (M_=mkS). Here (S) is the sum over infinite places of the logarithmic jet size minus the weighted prime sum that measures its guaranteed divisibility. Definitions · main amount and remainder.

## Row 1: `New.Data.integral_forms_long`

**Dot's restatement** (report lines 7-8):

> 1. integral_forms_long
>
> An independent family of (n\ge(1-4/b^2)d_) target forms, with index budget (\delta) and log Gram-determinant upper bound (c) for every conjugate of the untwisted lifted family, obeys (c+2\delta\ge d_(M_*-3L)). The index budget uses placewise integral clearing matrices of determinant valuation at most (\delta_\ell), with (\sum_\ell\delta_\ell\log\ell\le\delta).

**The Lean source**, docstring and statement:

[`grh/src/New/Determinant/Twist/LongForms.lean`, lines 208-217](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L217)

```lean
/-- **Theorem C: integral forms are long.** Let `y_1, …, y_n` be independent target forms with
`n ≥ (1 - 4 / b²) d`. Suppose that `y` has index at most `δ`: there are `δ_l ≥ 0` with
`∑ δ_l log l ≤ δ` such that for each `ι` an `ι`-integral matrix, with determinant of valuation at
most `δ_l`, takes `y` to forms integral at `ι`. Suppose that `y` has covolume at most `c`: the Gram
determinant of every conjugate of the untwisted lift `D.Θ 1 y` is at most `exp c` in absolute value.
Then `c + 2 δ ≥ d (D.mainAmount - 3 f a log⁴ b)`. -/
theorem integral_forms_long {n : ℕ} {y : Fin n → D.targetForms} {δ c : ℝ}
    (hy : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * D.targetDim ≤ n)
    (hδ : D.targetLattice.IndexLe y δ) (hc : D.targetLattice.CovolumeLe y c) :
    D.targetDim * (D.mainAmount - 3 * (D.f * D.a * D.logB ^ 4)) ≤ c + 2 * δ := by
```

## Row 2: `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div`

**Dot's restatement** (report lines 9-10):

> 2. exists_hasSmallRatios_heightLe_liftDeterminant_div
>
> A single family of twists (\theta_\iota), indexed by (\iota=(\ell,\mathbb C\simeq\overline{\mathbb Q}\ell)), has small ratios and for every (1\le j\le m) gives (\mathrm{HeightLe}(d*(L/m-kS),,\iota\mapsto Z_j(1)/Z_j(\theta_\iota^j))), with (Z_j) the single-lift Gram determinant.

His note on the height used here (report line 15):

> The height in row 2 is not an ordinary pointwise bound on the complex ratio. Its definition asks for one nonzero multiplier (H), a bound (\alpha) on (\log|\sigma H|) for all complex conjugates, and nonnegative (h_\ell) such that (|\iota(Hy_\iota)|\ell\le\ell^{h\ell}) and (\alpha+\sum_{\ell\in T}h_\ell\log\ell) is within budget for every finite set of primes (T).

**The Lean source**, docstring and statement:

[`grh/src/New/Determinant/Twist/LongForms.lean`, lines 136-142](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L136-L142)

```lean
/-- **Single lifts at good twists.** There is a family of `m`-fold twists `ξ_ι = θ ι`, one for each
prime `l` and `ι : ℂ ≃ ℚ̄_l`, with small ratios such that for `1 ≤ j ≤ m` the family
`Z_j(1) / Z_j(ξ_ι ^ j)` has height at most `d (f a log⁴ b / m - k D.directionAmount)`. -/
theorem exists_hasSmallRatios_heightLe_liftDeterminant_div :
    ∃ θ : PrimePadicIso → D.MFoldTwist, D.HasSmallRatios θ ∧ ∀ j ∈ Icc 1 D.m,
      HeightLe (D.targetDim * (D.f * D.a * D.logB ^ 4 / D.m - D.k * D.directionAmount))
        fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j := by
```

## Row 3: `New.exists_isRegularFamily`

**Dot's restatement** (report lines 11-12):

> 3. exists_isRegularFamily
>
> Assembles the local choices into that family: prime-to-(\ell) modulus, inverse partial (L)-value ratios of height (\le x_1) for all ramified pairs and signs, and for each (j) a logarithmic denominator budget across every finite set of primes of at most (faB^3/(mk)). Budget and what is cleared · family definitions.

**The Lean source**, docstring and statement:

[`grh/src/New/Congruences/FitTwistsExist.lean`, lines 514-518](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L518)

```lean
/-- **Twists with few congruences.** All data `D` have a regular family of `m`-fold twists `θ κ`,
one for each pair `κ` of a prime `ℓ` and an isomorphism `ℂ ≃ ℚ̄_ℓ`. The modulus of `θ κ` is prime to
`ℓ`. -/
lemma New.exists_isRegularFamily {P : Parameters} (D : Data P) :
    ∃ θ : PrimePadicIso → D.MFoldTwist, D.IsRegularFamily θ := by
```

## Row 4: `New.Selmer.exists_mFoldTwist_hasDenominatorsLe`

**Dot's restatement** (report lines 13-14):

> 4. exists_mFoldTwist_hasDenominatorsLe
>
> At a fixed (\iota) choose one (\tau) whose powers simultaneously satisfy the three tests: ((\ell,NQ)=1), inverse partial (L)-value ratios of (\iota)-norm at most (\ell^{e_\ell}), and denominator budget (\beta_\ell=(\mathrm{clearingBound}(D,\ell)+v_\ell(#\mathrm{StdClasses}))\log\ell). Here (e_\ell=(4f+3)r v_\ell(#\mathrm{chosenGroup})+2^{-\ell}), where (r) is the row rank. The budget controls projection to the space of good lifts and separately an inner product on the main-pair lift line.

**The Lean source**, docstring and statement:

[`grh/src/New/Congruences/FitTwistsExist.lean`, lines 466-481](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L466-L481)

```lean
/-- **A twist with few congruences at one prime.** For a prime `ℓ` and `ι : ℂ ≃ ℚ̄_ℓ` there is an
`m`-fold twist `τ` (`D.MFoldTwist`) with three properties, where `ϑ = τ ^ j` (`τ.powTwist j`) and
`j : D.LiftIndex`, so `1 ≤ j ≤ m`. The product `τ.normQ` of the norms of the places in the set `Q`
of `τ` is prime to `ℓ`. Take each ramified pair `p = (ν, z)` (`p.IsRamified`: the tame part of `ν`
is nontrivial exactly at the places dividing `D.piM`, of norm `p₀ p₁`) and each sign `s`. The
inverse of `p.ratio ϑ s = |L(z, (ν ϑ ^ s)⁻¹)| / |L(z, ν⁻¹)|` (partial `L`-values) has norm at most
`ℓ ^ e` under `ι.ιℓ`, where `e = twistError ℓ D = (4 f + 3) r v_ℓ(D.chosenGroupOrder) + 2 ^ (-ℓ)`.
For each `j`, `D.HasDenominatorsLe ι.ιℓ ϑ j β` holds, with `exp β` equal to `ℓ ^ clearingBound D ℓ`
times the `ℓ`-part of the number of classes `StdClasses` of `U(1)` at level `D.chosenLevel`. -/
lemma New.Selmer.exists_mFoldTwist_hasDenominatorsLe {P : Parameters} (D : Data P) {ℓ : ℕ}
    [ThePrime ℓ] (ι : PadicIso ℓ) :
    ∃ τ : D.MFoldTwist, ℓ.Coprime τ.normQ ∧
      (∀ (j : D.LiftIndex) (p : D.CriticalPair) (s : ℤˣ), p.IsRamified →
        ‖ι.ιℓ (p.ratio (τ.powTwist j) s)⁻¹‖ ≤ exp (twistError ℓ D * log ℓ)) ∧
      ∀ j : D.LiftIndex, D.HasDenominatorsLe ι.ιℓ (τ.powTwist j) j (clearingBound D ℓ * log ℓ +
        padicValNat ℓ (Nat.card (StdClasses (n := Unit) D.chosenLevel)) * log ℓ) := by
```

## Row 5: `New.GaloisRep.sphericalCompat_of_odd`

**Dot's restatement** (report lines 19-20):

> 5. sphericalCompat_of_odd
>
> Over a CM field containing a primitive 5040th root of unity, odd-rank definite unitary eigenforms have attached (\ell)-adic representations. At a spherical place, every attached representation satisfies good local behavior (unramified away from (\ell), crystalline above (\ell)), the weight’s Hodge–Tate jumps, and at split places the Hecke polynomial annihilates geometric Frobenius in the pinned local sense. Exact predicates.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/OddRank.lean`, lines 412-421](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L412-L421)

```lean
/-- Let `a` be odd, `E` a CM field containing a primitive 5040th root of unity, and `w` any finite
place. Then eigenforms of any weight on the standard definite unitary group of rank `a` satisfy
`New.GaloisRep.SphericalCompat` at `w`: each has an attached representation. If the form is
spherical at `w`, every representation attached to its Hecke polynomials satisfies the local
conditions `IsCompatibleAt` at the places of `Ω` over `w`: it is good there, has the jumps of the
weight, and at a split `w` the Hecke polynomial kills geometric Frobenius elements. -/
lemma New.GaloisRep.sphericalCompat_of_odd {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E]
    [EmbeddedNumberField E] [CMType E] [HasPrimitiveRoot5040 E] {a : ℕ} (ha : Odd a)
    (w : FinPlace E) :
    SphericalCompat (ℓ := ℓ) E (Fin a) a w := by
```

## Row 6: `New.GaloisRep.sphericalCompat_of_split`

**Dot's restatement** (report lines 21-22):

> 6. sphericalCompat_of_split
>
> Same compatibility in the split setting: (E) contains the specified imaginary quadratic field, and the selected place and places above (\ell) lie over split primes there in the source’s sense. Uses approximating eigenforms with free weights away from the selected local conditions, then a limit of traces. The odd-rank result uses quadratic steps and descent rather than assuming splitting at the original field.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/SplitCase.lean`, lines 560-572](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L560-L572)

```lean
/-- Let `E` be a CM field containing a primitive 5040th root of unity and `ℚ(√−D)`, with
`D ≡ 3 mod 4`, and let `a` be odd. Suppose `u` and every place above `ℓ` lie over primes of `ℚ(√−D)`
that split (`New.GaloisRep.IsSplitPrimeToDisc`). Then every eigenform of any weight on the standard
definite unitary group of rank `a` has an attached Galois representation. If the form is spherical
at `u`, every representation attached to its Hecke polynomials satisfies the local conditions
`IsCompatibleAt` at every place of `Ω` over `u` (`New.GaloisRep.SphericalCompat`): it is good there,
has the jumps of the weight and, if `u` is split, the Hecke polynomial kills geometric Frobenius. -/
lemma New.GaloisRep.sphericalCompat_of_split {ℓ : ℕ} {E : Type} {a D : ℕ} [ThePrime ℓ] [PadicIso ℓ]
    [Field E] [CMType E] [EmbeddedNumberField E] [HasPrimitiveRoot5040 E] (ha : Odd a)
    [HasQuadSubfield D E] {u : FinPlace E}
    (hsp : ∀ v : FinPlace E,
      ↑ℓ ∈ v.asIdeal ∨ v = u → IsSplitPrimeToDisc (v.below (QuadField D))) :
    SphericalCompat (ℓ := ℓ) E (Fin a) a u := by
```

## Row 7: `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight`

**Dot's restatement** (report lines 23-24):

> 7. exists_rep_of_free_weight
>
> Prescribed local cuspidal type and matching weight at the embeddings inducing (u,\bar u), with the pinned no-small-relations condition at the other embeddings, give a continuous representation with (\det(X-r(\mathrm{Frob}w))=\iota\ell Q_w(X)) along the source filter; exact desired jumps at (u) under its spherical hypotheses.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/SplitCase.lean`, lines 455-482](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L455-L482)

```lean
/-- Let `a` be odd, and let `v` and `x` lie over the split place of `QuadField D` below `z`, apart
from `u` and from each other. Let `u` lie over a split place of `QuadField D` prime to `D`, and let
`u = z` if `u` is above `ℓ`. Let the level `K` with character `χ` have the cuspidal type `ϑ` at `v`,
and let the form `g` of type `χ` and weight `μ` have Hecke polynomials `Q` off `U`. Let `μ` agree
with `κ` at the infinite places that induce `u` or its conjugate and be free at the others (the
integers `-∑_{j < h < a} (μ_h + 1)` satisfy `New.HasNoSmallRelations`). Then a continuous
representation has characteristic polynomials `Q` at most Frobenius elements and, if `u` and its
conjugate are off `U`, satisfies the spherical clause at `u` with the jumps of `κ`. -/
private lemma New.GaloisRep.exists_rep_of_free_weight {ℓ : ℕ} {E : Type} {a D : ℕ} [ThePrime ℓ]
    [PadicIso ℓ] [Field E] [CMType E] [EmbeddedNumberField E] [HasPrimitiveRoot5040 E]
    [HasQuadSubfield D E] (ha : Odd a) {z u v x : FinPlace E} {θ θ' : Ω →+* PadicAlgCl ℓ}
    (hv : IsPlaceApart D z u u v θ') (hx : IsPlaceApart D z v u x θ)
    (u_split : IsSplitPrimeToDisc (u.below (QuadField D))) (huz : ↑ℓ ∈ u.asIdeal → u = z)
    {κ μ : Weight E}
    (μ_eq : ∀ τ : NumberField.InfinitePlace E,
      InducesPlacePair (l := ℓ) u τ → μ.1 τ = κ.1 τ ∧ μ.2 τ = κ.2 τ)
    (μ_free : ∀ τ : NumberField.InfinitePlace E, ¬InducesPlacePair (l := ℓ) u τ →
      HasNoSmallRelations fun j : Fin a ↦ -∑ h ∈ Finset.Ioo ↑j a, (μ.1 τ h + 1))
    {v_split : v.IsSplit} {ϑ : localCongruence (Fin a) v 0 →* ℂ}
    (ϑ_type : Variety.IsCuspidalType (localCongruence (Fin a) v 0) ϑ)
    {H K : Subgroup (Gf E (Fin a))} {χ : K →* ℂ} {U : Finset (FinPlace E)}
    (hK : IsTypeLevel v_split ϑ x H K χ U) {g : (stdSpace E (Fin a)).forms μ}
    (hg : g ∈ levelSpace ((stdSpace E (Fin a)).formTranslation μ) K χ) {Q : FinPlace E → ℂ[X]}
    (hQ : IsSphericalOff U g.val Q) :
    ∃ r : GalRep ℓ E (Fin a),
      Continuous r ∧
      (∀ᶠ p : FrobeniusDatum E in mostFrobenii E, (r p.frob).val.charpoly = (Q p.place).map ιℓ) ∧
      (u ∉ U ∧ star u ∉ U → IsSphericalAbove r Eq (jumps κ a) u ((Q u).map ιℓ)) := by
```

## Row 8: `New.GaloisRep.exists_rep_of_cuspidal_type`

**Dot's restatement** (report lines 25-26):

> 8. exists_rep_of_cuspidal_type
>
> Odd rank (a), a cuspidal type at a split place, matching auxiliary places, and (a) free jumps at a specified embedding give a continuous rank (a) representation with the above characteristic-polynomial equality (using (P_w)); at the eligible requested place it has exactly the weight jumps.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean`, lines 813-845](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L813-L845)

```lean
/-- A weak form of a case of the theorem on Galois representations attached to cohomological
cuspidal forms, in odd rank `a`. Let `f` be a form of weight `κ` on the definite unitary group,
spherical off `S` with Hecke polynomials `P` (`hP`), that transforms at a split place `w₀ ∈ S` by a
cuspidal type `χ` of the matrices `≡ 1` modulo `w₀` (`localCongruence (Fin a) w₀ 0`). Let `v`, the
place of `ε`, lie with its conjugate outside `S` and over the place of `QuadField d` below `w₀`, and
let `κ` have `a` free jumps `e i` at `ε` (`HasNoSmallRelations`). Then some continuous `r` of rank
`a` has characteristic polynomials `ιℓ (P w)` along the filter `mostFrobenii E` and satisfies
`IsSphericalAbove` with exactly the jumps of `κ` at a given place `w'` as in `hw'`, if `w'` and its
conjugate lie outside `S`. -/
lemma New.GaloisRep.exists_rep_of_cuspidal_type {ℓ : ℕ} {E : Type} {a d : ℕ} [ThePrime ℓ]
    [PadicIso ℓ] [Field E] [CMType E] [EmbeddedNumberField E] [HasQuadSubfield d E]
    [HasPrimitiveRoot5040 E]
    (ha : Odd a) {κ : Weight E} {f : Gf E (Fin a) → WeylIndex (Fin a) κ.1 → ℂ}
    (hf : f ∈ (stdSpace E (Fin a)).forms κ) {S : Finset (FinPlace E)}
    {P : FinPlace E → Polynomial ℂ} (hP : IsSphericalOff S f P) {w₀ v : FinPlace E} (hS : w₀ ∈ S)
    (hw₀_split : IsSplitPrimeToDisc (w₀.below (QuadField d)))
    {χ : localCongruence (Fin a) w₀ 0 →* ℂ}
    (hχ_type : IsCuspidalType (localCongruence (Fin a) w₀ 0) χ)
    (hχ : ∀ j : localCongruence (Fin a) w₀ 0,
      rightRegular ℂ (Gf E (Fin a)) (WeylIndex (Fin a) κ.1 → ℂ)
        (ofSplitPlace hw₀_split.isSplit_of_below j.val) f = χ j • f)
    (hv : v ∉ S ∧ star v ∉ S ∧ v.below (QuadField d) = w₀.below (QuadField d))
    {ε : Ω →+* PadicAlgCl ℓ} (hε : placeOfEmb (ε.comp (algebraMap E Ω)) = v) {e : Fin a → ℤ}
    (he_free : HasNoSmallRelations e)
    (he_jumps : ∀ i : Fin a, e i ∈ jumps κ a (RingHom.comp ιℓ.symm (ε.comp (algebraMap E Ω))))
    (w' : FinPlace E) (hw' : IsSplitPrimeToDisc (w'.below (QuadField d)) ∧
      (↑ℓ ∈ w'.asIdeal → w'.below (QuadField d) = w₀.below (QuadField d))) :
    ∃ r : GalRep ℓ E (Fin a),
      Continuous r ∧
      -- (a) characteristic polynomials along the filter `mostFrobenii E`
      (∀ᶠ y : FrobeniusDatum E in mostFrobenii E, (r y.frob).val.charpoly = (P y.place).map ιℓ) ∧
      -- (b) local behaviour at `w'`
      (w' ∉ S ∧ star w' ∉ S → IsSphericalAbove r Eq (jumps κ a) w' ((P w').map ιℓ)) := by
```

## Row 9: `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding`

**Dot's restatement** (report lines 27-28):

> 9. exists_padicRep_of_cuspidal_type_at_embedding
>
> For one complex embedding at a time, with the cuspidal-type and place hypotheses but without the free-jumps condition, obtains a continuous representation whose jumps contain the required multiset at that embedding. The Hecke polynomial annihilates Frobenius on the stated places/filter. This is weaker than row 8.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean`, lines 676-702](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L676-L702)

```lean
/-- The representation for one embedding. Under the hypotheses of
`New.GaloisRep.exists_rep_of_cuspidal_type` other than the free jumps, for each complex embedding
`τ₀` of `E` some continuous representation satisfies `IsSphericalAbove` at the places of the
Frobenius data along `mostFrobenii E`, at `v`, and at `w'` if `w'` and its conjugate are outside
`S`: the jumps of `κ` at `τ₀` occur among its jumps, with no condition at the other embeddings, and
`ιℓ (P w)` kills its Frobenius elements. -/
private lemma New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding {ℓ : ℕ} {E : Type}
    {a d : ℕ} [ThePrime ℓ] [PadicIso ℓ] [Field E] [CMType E] [EmbeddedNumberField E]
    [HasQuadSubfield d E] [HasPrimitiveRoot5040 E]
    (ha : Odd a) {κ : Weight E} {f : Gf E (Fin a) → WeylIndex (Fin a) κ.1 → ℂ}
    (hf : f ∈ (stdSpace E (Fin a)).forms κ) {S : Finset (FinPlace E)}
    {P : FinPlace E → Polynomial ℂ} (hP : IsSphericalOff S f P) {w₀ v : FinPlace E} (hS : w₀ ∈ S)
    (hw₀_split : IsSplitPrimeToDisc (w₀.below (QuadField d)))
    {χ : localCongruence (Fin a) w₀ 0 →* ℂ}
    (hχ_type : IsCuspidalType (localCongruence (Fin a) w₀ 0) χ)
    (hχ : ∀ j : localCongruence (Fin a) w₀ 0,
      rightRegular ℂ (Gf E (Fin a)) (WeylIndex (Fin a) κ.1 → ℂ)
        (ofSplitPlace hw₀_split.isSplit_of_below j.val) f = χ j • f)
    (hv : v ∉ S ∧ star v ∉ S ∧ v.below (QuadField d) = w₀.below (QuadField d))
    {ε : Ω →+* PadicAlgCl ℓ} (hε : placeOfEmb (ε.comp (algebraMap E Ω)) = v) (w' : FinPlace E)
    (hw' : IsSplitPrimeToDisc (w'.below (QuadField d)) ∧
      (↑ℓ ∈ w'.asIdeal → w'.below (QuadField d) = w₀.below (QuadField d))) (τ₀ : E →+* ℂ) :
    ∃ ρ : PadicRep Gal(Ω/E) ℓ,
      Continuous ρ.rep ∧
      ∀ᶠ w : FinPlace E in (mostFrobenii E).map (fun y : FrobeniusDatum E ↦ y.place) ⊔
          (pure v ⊔ Filter.principal {w : FinPlace E | w' = w ∧ w' ∉ S ∧ star w' ∉ S}),
        IsSphericalAbove ρ.rep OccursIn (Set.indicator {τ₀} (jumps κ a)) w ((P w).map ιℓ) := by
```

## Row 10: `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel`

**Dot's restatement** (report lines 29-30):

> 10. exists_padicRep_of_pel
>
> With neat PEL data, good models at safe places, and a nonnegative jump multiset (J) satisfying the occurrence condition, constructs a model over the indicated localization and invokes row 11. It imposes occurrence of (J) at the distinguished embedding, not exact jumps at all embeddings.

**The Lean source**, docstring and statement:

[`grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean`, lines 507-527](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L507-L527)

```lean
/-- Galois representations from the cohomology of a PEL model: for PEL data `D` with neat level,
`D.β = betaK d`, good at the safe places, a safe place `v`, and a multiset `J` of nonnegative
integers each occurring in weight `ν + 1` for `θ`, some continuous representation satisfies
`IsSphericalAbove` at every safe place `w`: the members of `J` occur among its jumps at the
embedding `algebraMap E ℂ`, with no condition at the other embeddings, and the Hecke polynomial of
`ιℓ ∘ θ w` kills its geometric Frobenius elements. The model lives over the localisation at the
integers that lie in no safe place. -/
private lemma New.GaloisRep.exists_padicRep_of_pel {ℓ : ℕ} {E : Type} {d : ℕ}
    [ThePrime ℓ] [PadicIso ℓ] [Field E] [CMBase E] [EmbeddedNumberField E] [HasQuadSubfield d E]
    [HasPrimitiveRoot5040 E] {D : PEL E} [NeZero D.rank] (h_neat : IsNeat (Fin D.rank) D.level)
    (hD_β : D.β = algebraMap (𝓞 (QuadField d)) (𝓞 E) (QuadField.betaK d))
    (hD_good : ∀ w : FinPlace E, IsSafe D.level w → D.IsGoodAt w.asIdeal) {v : FinPlace E}
    (hv_safe : IsSafe D.level v) (ν : ℕ) (θ : SafePlace D.level → ℕ → ℂ) (J : Multiset ℤ)
    (hJ_nonneg : ∀ u ∈ J, 0 ≤ u)
    (hJ_occurs : ∀ h : ℕ, (h : ℤ) ∈ J → OccursInWeight D.rank ν.succ θ h) :
    ∃ ρ : PadicRep Gal(Ω/E) ℓ,
      Continuous ρ.rep ∧
      ∀ w : SafePlace D.level,
        IsSphericalAbove ρ.rep OccursIn
          (fun τ : E →+* ℂ ↦ if algebraMap E ℂ = τ then J else 0) w.val.val
          (heckePoly w.val.val.q D.rank fun j : ℕ ↦ ιℓ (θ w j)) := by
```

## Row 11: `New.Variety.Model.exists_galois_rep`

**Dot's restatement** (report lines 31-32):

> 11. New.Variety.Model.exists_galois_rep · quotient construction
>
> On the model’s summed cohomology, take the largest quotient on which the Hecke operators act by the specified eigenvalue system. The resulting continuous (\ell)-adic representation has good local behavior at safe places, contains the prescribed jumps at the distinguished embedding, and satisfies (P_w(\rho(\mathrm{Frob}_w))=0) in the pinned local sense. Polynomial annihilation here is not the characteristic-polynomial equality of row 8.

**The Lean source**, docstring and statement:

[`grh/src/Lib/Shimura/Eigenspace.lean`, lines 682-701](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L682-L701)

```lean
/-- The Galois representation cut out of the cohomology of the model `X` by the system `θ` of Hecke
eigenvalues. Let `R` be the localization of `𝓞 E` at `M`, prime to every safe place, and `J` a set
of weights `h ≥ 0` in which `θ` occurs (`New.Variety.OccursInWeight`: no combination `c` of Hecke
words with `c(θ) = 1` makes every `b * c(τ)` `h`-null). Some continuous `ℓ`-adic representation `ρ`
then satisfies `IsSphericalAbove` at each safe place `w`: `ρ` is unramified or crystalline above
`w`, has each `h ∈ J` as a jump at `algebraMap E ℂ`, and the Hecke polynomial of `θ` at `w` kills
geometric Frobenius. -/
lemma New.Variety.Model.exists_galois_rep {E : Type} [Field E] [CMBase E] {a d₀ : ℕ}
    [HasQuadSubfield d₀ E] {𝔑 : 𝓞 E} {ν : ℕ} {R : Subalgebra (𝓞 E) E}
    (X : Model (Fin a) d₀ 𝔑 ν R) {ℓ : ℕ} [NeZero a] (hN : IsNeat (Fin a) 𝔑) [ThePrime ℓ]
    [Algebra E Ω] (M : Submonoid (𝓞 E))
    (hM : ∀ w : FinPlace E, IsSafe 𝔑 w → M ≤ w.asIdeal.primeCompl) [IsLocalization M R]
    [PadicIso ℓ] (θ : SafePlace 𝔑 → ℕ → ℂ) (J : Multiset ℤ) (hJ_nonneg : ∀ u ∈ J, 0 ≤ u)
    (hJ_occurs : ∀ h : ℕ, (h : ℤ) ∈ J → OccursInWeight a ν θ h) :
    ∃ ρ : PadicRep Gal(Ω/E) ℓ,
      Continuous ρ.rep ∧
      ∀ w : SafePlace 𝔑,
        IsSphericalAbove ρ.rep OccursIn
          (fun τ : E →+* ℂ ↦ if algebraMap E ℂ = τ then J else 0) w.val.val
          (heckePoly w.val.val.q a fun j : ℕ ↦ ιℓ (θ w j)) := by
```

## The three handoffs

### Representations → denominator bounds

**Dot's paragraph** (report line 34):

> Representations → denominator bounds. The finite families used for the twists come from good Hecke eigensystems and from the main-pair lines, not a single representation chosen once for all primes. The row construction invokes all-rank compatibility, which in turn uses odd rank via a theta lift. The trace identity is (\mathrm{tr},u(g)=\psi(g)\mathrm{tr},R(g)+\sum_{e<t}\mathrm{cyc}^{-1}(g)^e). One local (m)-fold twist controls crystalline Selmer lengths for both families; the clearing step uses those lengths to control the lift projection and the line. Row construction · odd-rank call · trace identity · joint twisting theorem · clearing calls.

**Lines Dot cites:** not in the file as received (titles only).

**Lines located by Claude Code from his titles:**

*Row construction*

[`grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean`, lines 475-485](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean#L475-L485)

```lean
/-- Let the Hecke eigenvalues `p (w, i)` occur in a nonzero good form on `D.spaceW D.m`: a form of
principal level at the chosen places, in the image of the idempotent `D.e₀`. Let `O` be the `j`-th
descent pair of the trivial twist, `1 ≤ j ≤ m = D.m`: its two spaces have dimensions `r = D.r` and
`r + t`, `t = D.t`, and its character has weight `-D.liftWeight j`. Then some `r`-dimensional
`ℓ`-adic Galois representation `T` of `D.E` has `IsMainSummand O` for `p`. -/
theorem exists_isMainSummand_descentPair {ℓ : ℕ} [ThePrime ℓ] (ι : PadicIso ℓ)
    {p : FinPlace D.E × ℕ → ℂ}
    (h_ne_bot : D.goodForms (D.spaceW D.m) ⊓ D.eigenPart (D.spaceW D.m) p ≠ ⊥) (j : D.LiftIndex) :
    ∃ T : GalRep ℓ D.E D.RowIndex,
      IsMainSummand (D.descentPair TameChar.one j) (fun (w : FinPlace D.E) (i : ℕ) ↦ p (w, i))
        T := by
```

*Row construction (its call of all-rank compatibility)*

[`grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean`, lines 521-522](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean#L521-L522)

```lean
  obtain ⟨R : GalRep ℓ D.E D.RowIndex, hR⟩ :=
    (sphericalCompat_std Classical.ofNonempty h_form h_eig).1
```

*odd-rank call*

[`grh/src/Lib/GaloisRep/Main/AllRanks.lean`, lines 386-397](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/AllRanks.lean#L386-L397)

```lean
  -- Lift `f` to rank `card n + t`; the lift has an attached representation `σ` since the rank is
  -- odd, and `ρ` is its twist by the avatar of `ν`.
  obtain ⟨hf_ne, hf_hecke⟩ := hP
  -- `ν` is the twisting character and `θ l` are the `t` extra characters.
  let ν : AlgHeckeChar E := hμ.toAlgebraic t t
  let θ (l : Fin t) : AlgHeckeChar E := hμ.toAlgebraic (card n + t) (t - l)
  let R (v : FinPlace E) : ℂ[X] := ∏ l : Fin t, (X - C (heckeCoeff (θ l).val.1 ∅ v))
  -- The theta lift `F ≠ 0` of rank `n + t`, spherical where `f` is (`hF_sph`). Its Hecke
  -- polynomials `Q` (`hQ`), with roots scaled by the value of `ν`, are `P * R` (`hQR`).
  choose! F hF hF₀ hF_sph Q hQ hQR using exists_theta_lift_heckePoly hμ hc rfl ⟨f, hf⟩ hf_ne ht
  have h_compat_odd : SphericalCompat (ℓ := ℓ) E (Fin (card n + t)) (card n + t) w :=
    sphericalCompat_of_odd ht_odd w
```

*trace identity*

[`grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean`, lines 609-614](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean#L609-L614)

```lean
/-- The trace of `u` is `ψ · tr R + ∑_{e < t} cyc⁻¹ ^ e`: on traces, `u` is the sum of the twist
`ψ R` and the first `t` powers of the inverse cyclotomic character. -/
def HasLiftTrace (ψ : AbsGal D →* PadicAlgCl ℓ) (R : GalRep ℓ D.E m) (t : ℕ)
    (u : GalRep ℓ D.E n) : Prop :=
  ∀ g : AbsGal D, (u g).val.trace =
    ψ g * (R g).val.trace + ∑ e ∈ Finset.range t, cyclotomicInv ℓ D.E (PadicAlgCl ℓ) g ^ e
```

*joint twisting theorem*

[`grh/src/New/Congruences/FitTwistsExist.lean`, lines 356-390](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L356-L390)

```lean
/-- **The twisting theorem for two families of main summands.** Let `ℓ` be a prime,
`ι : ℂ ≃ ℚ̄_ℓ`, and `e = twistError ℓ D = (4 f + 3) r v_ℓ(D.chosenGroupOrder) + 2 ^ (-ℓ)`, where
`f` is the number of infinite places of `D.E` and `D.chosenGroupOrder` the order of a product of
general linear groups over residue fields. Let `R a` and `R₁ b` be finitely many Galois
representations of rank `r` and one, each satisfying the conditions `IsMainSummandLike` on main
summands for some self-duality parameter `t` and some multisets `J` of Hodge–Tate jumps. There is a
twist `τ`, whose tame part has nontrivial powers up to `m` at each place of its modulus
(`MFoldTwist`), such that each power `ϑ = τ ^ j`, `1 ≤ j ≤ m`, has the following properties, where
`ψ = ϑ.invAvatar` is the `ℓ`-adic Galois character of `ϑ⁻¹`.
* The modulus `ϑ.Q` is auxiliary for the places dividing `ℓ p₀ p₁ N`, for the two level primes
  `p₀, p₁` and the level `N` (`badPlaces`): its places have prime norm, avoid these places and
  their conjugates, and no two are conjugate. The character `ψ` comes from the norm-one torus, and
  the valuations of `ψ σ - 1`, for tame generators `σ` at the places of `ϑ.Q`, sum to at most `e`
  (`IsAuxTwist`).
* For each given representation, some Galois element `γ` acts on a lattice in its twist by `ψ` as a
  scalar `ζ`, and the crystalline Selmer group of that lattice with coefficients in `Frac O / O`
  has length at most `e`, normalised so that `O / ℓ` has length one, for all large coefficient
  rings `O` (`HasDivisibleSelmerLengthLe`).
* For each pair `p = (ν, z)` ramified exactly at the chosen places and each sign `s`, the inverse of
  `p.ratio ϑ s = |L(z, (ν ϑ ^ s)⁻¹)| / |L(z, ν⁻¹)|`, a ratio of partial `L`-values, has norm at most
  `ℓ ^ e` at `ι`. -/
lemma New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le {P : Parameters} (D : Data P) {ℓ : ℕ}
    [ThePrime ℓ] (ι : PadicIso ℓ) {A B : Type} [Finite A] [Finite B]
    {R : A → GalRep ℓ D.E D.RowIndex} {R₁ : B → GalRep ℓ D.E Unit}
    (hR : ∀ a : A, ∃ (t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ), IsMainSummandLike D t J (R a))
    (hR₁ : ∀ b : B, ∃ (t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ), IsMainSummandLike D t J (R₁ b)) :
    ∃ τ : D.MFoldTwist, ∀ j : D.LiftIndex,
      let ϑ : D.Twist := τ.powTwist j
      IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar (twistError ℓ D) ∧
      (∀ a : A, ∃ (γ : AbsGal D) (ζ : intQpBar ℓ),
        HasDivisibleSelmerLengthLe ϑ.invAvatar (R a) ϑ.Q γ ζ (twistError ℓ D)) ∧
      (∀ b : B, ∃ (γ : AbsGal D) (ζ : intQpBar ℓ),
        HasDivisibleSelmerLengthLe ϑ.invAvatar (R₁ b) ϑ.Q γ ζ (twistError ℓ D)) ∧
      ∀ (p : D.CriticalPair) (s : ℤˣ), p.IsRamified →
        ‖ι.ιℓ (p.ratio ϑ s)⁻¹‖ ≤ exp (twistError ℓ D * log ℓ) := by
```

*clearing calls (space of lifts)*

[`grh/src/New/Congruences/FitTwistsExist.lean`, lines 429-434](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L429-L434)

```lean
  refine denominatorLe_clearingBound ι ϑ h_aux
    ((range_goodLift_le_span_hasLiftHeckePolynomial j ϑ).trans (span_mono ?_))
  rintro y ⟨h_mem, h_labels, q, hq, h_lifts⟩
  obtain ⟨R, hR, h_selmer⟩ := h_summand q hq
  -- `y` is a lift generator, with the system `q` and the main summand `R`
  exact ⟨h_mem, h_labels, _, h_lifts, R, D.descentPair TameChar.one j, hR, h_char, h_selmer⟩
```

*clearing calls (line of a main pair)*

[`grh/src/New/Congruences/FitTwistsExist.lean`, lines 458-462](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L458-L462)

```lean
  refine denominatorLe_clearingBound ι ϑ h_aux (span_mono (Set.singleton_subset_iff.2 ?_))
  -- `trivialLift` has the labels `X - 1` and lifts the eigensystem `1`
  refine ⟨mem_span_singleton_self _, ⟨fun _ ↦ Polynomial.X - 1, ?_, isLiftSetting_mainPair ϑ hp,
    le_rfl⟩,
    1, LValueData.hasLiftHeckePolynomial_trivialLift _, R, _, hR, h_char, h_selmer⟩
```

### Denominators → single and chained Gram determinants

**Dot's paragraph** (report line 35):

> Denominators → single and chained Gram determinants. If (\Delta(\vartheta)) is the determinant of the compressed comparison operator and (U_j(\vartheta)) the pinned product of Hecke values, the one-lift identity is [ \frac{Z_j(1)}{Z_j(\vartheta)} =\frac{\Delta(\vartheta)}{\Delta(1)}\left(\frac{U_j(1)}{U_j(\vartheta)}\right)^{d_}. ] The source uses the common multiplier (\Delta(1)) for the first factor; its archimedean bound and the local clearing bounds give a height estimate. The Hecke-value factor supplies the negative direction term. Multiplying the bounds for all (j) and adding the off-diagonal chained-factor cost yields (\mathrm{HeightLe}(d_(b+L-M_*),,\iota\mapsto Z(1)/Z(\theta_\iota))). Single lift · chained factorization and height.

**Lines Dot cites:** not in the file as received (titles only).

**Lines located by Claude Code from his titles:**

*Single lift (statement)*

[`grh/src/New/OneLift/LiftVolumeHeight.lean`, lines 722-732](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L732)

```lean
/-- The cost of one lift: for a family of twists `ξ_ι = θ ι` as in `IsRegularFamily`, the ratio
`Z_j (1) / Z_j (ξ_ι ^ j)` has height at most `d k (log b · denominatorBudget - directionAmount)`.
Here `d = D.targetDim` is the dimension of the good forms, `k = D.k = D.r + 1 - D.m`,
`log b = D.logB` is a parameter, `denominatorBudget = D.denominatorBudget` is the budget for
denominators and `directionAmount = D.directionAmount` is the sum over the infinite places `σ`, of
weight `κ = D.weight σ`, of `D.jetSize κ = log κ! + κ log (M / Ω)`, the size of a derivative of
order `κ`, less the prime sum `D.primeSum κ σ` that measures its divisibility. -/
lemma heightLe_liftDeterminant_ratio {θ : PrimePadicIso → D.MFoldTwist} (hθ : D.IsRegularFamily θ)
    (j : D.LiftIndex) :
    HeightLe (D.targetDim * (D.k * (D.logB * D.denominatorBudget - D.directionAmount)))
      fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j := by
```

*Single lift (the identity and the two bounds in its proof)*

[`grh/src/New/OneLift/LiftVolumeHeight.lean`, lines 740-753](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L740-L753)

```lean
  obtain ⟨C, hC, h_cancel⟩ : ∃ C : ℂ, C ≠ 0 ∧ ∀ ϑ : D.Twist,
      (D.goodLift ϑ j).normDet ^ 2 * (liftCompression (comparisonOp j) ϑ).det =
        C * (heckeValueProd j ϑ / heckeValueProd j 1) ^ d :=
    hU.exists_normDet_sq_mul_det_eq
  set A : ℝ := D.f * D.m * D.b * D.logB ^ 2
  let Δ (ϑ : D.Twist) : ℂ := (liftCompression (comparisonOp j) ϑ).det
  have h_ratio : ∀ ϑ : D.Twist, heckeValueProd j ϑ / heckeValueProd j 1 ≠ 0 := hU.ratio_ne_zero
  have hΔ_ne (ϑ : D.Twist) : Δ ϑ ≠ 0 :=
    right_ne_zero_of_mul ((h_cancel ϑ).trans_ne (mul_ne_zero hC (pow_ne_zero d (h_ratio ϑ))))
  have h_arch (σ : ℂ ≃+* ℂ) : ‖σ (Δ 1)‖ ≤ exp (d * (3 * A)) := hU.norm_map_det_liftCompression_le σ
  have h_padic (ι : PrimePadicIso) :
      ‖ι.iso (Δ ((θ ι).powTwist j))‖ ≤ exp (d * (D.r * β ι.prime)) :=
    hU.norm_padic_det_liftCompression_le ((θ ι).powTwist j) ι (hθ.coprime ι)
      (hβ_denom ι).clearsProjection
```

*chained factorization*

[`grh/src/New/Determinant/Twist/LongForms.lean`, lines 153-172](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L153-L172)

```lean
variable (D) in
/-- The inverted factorisation of the Gram determinant `D.chainDeterminant ϑ` of the lift `D.Θ ϑ`:
for an integer `e` independent of the `m`-fold twist `ϑ`, the quotient
`D.chainDeterminant 1 / D.chainDeterminant ϑ` is the product of the same quotients for the Gram
determinants `D.liftDeterminant` of the single lifts, times the `D.targetDim`-th power of the
inverse of a scalar. The scalar is the norm `ϑ.normQ` of the modulus of `ϑ` to the power `e / 2`,
times the numbers `D.quotientRatio i j ϑ` for `1 ≤ i < j ≤ m`, each the product of `D.t` ratios of
Hecke L-values of the character `D.untwistedLiftChar j / D.untwistedLiftChar i` at `ϑ ^ (j - i)`;
the characters `D.untwistedLiftChar j` of `U(1)(𝔸)` are those of the lifts at the trivial twist. -/
lemma exists_chainDeterminant_one_div_eq :
    ∃ e : ℤ, ∀ ϑ : D.MFoldTwist,
      D.chainDeterminant 1 / D.chainDeterminant ϑ =
        (((ϑ.normQ : ℝ) ^ (e / 2 : ℝ) *
            ∏ i ∈ Ioc 0 D.m, ∏ j ∈ Ioc i D.m, D.quotientRatio i j ϑ : ℝ) : ℂ)⁻¹ ^ D.targetDim *
          ∏ j ∈ Icc 1 D.m, D.liftDeterminant 1 j / D.liftDeterminant ϑ j := by
  obtain ⟨e, h_factor⟩ := D.exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq
  refine ⟨e, fun ϑ ↦ ?_⟩
  obtain ⟨-, -, h_ratio⟩ := h_factor ϑ
  rw [← inv_div, h_ratio, mul_inv, inv_pow, ← prod_inv_distrib]
  simp only [inv_div]
```

*chained height*

[`grh/src/New/Determinant/Twist/LongForms.lean`, lines 174-204](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L174-L204)

```lean
/-- **The inverse ratio.** Let the family of `m`-fold twists `ξ_ι = θ ι`, one for each
`ι : ℂ ≃ ℚ̄_l`, have small ratios, and suppose that for `1 ≤ j ≤ m` the family
`D.liftDeterminant 1 j / D.liftDeterminant ξ_ι j` of quotients of Gram determinants of the `j`-th
single lift has height at most `d (f a log⁴ b / m - k D.directionAmount)`. Then the family
`Z(1) / Z(ξ_ι)` has height at most `d (b + f a log⁴ b - D.mainAmount)`, where
`D.mainAmount = m k D.directionAmount`. -/
lemma heightLe_chainDeterminant_one_div {θ : PrimePadicIso → D.MFoldTwist} (hθ : D.HasSmallRatios θ)
    (h_single : ∀ j ∈ Icc 1 D.m,
      HeightLe (D.targetDim * (D.f * D.a * D.logB ^ 4 / D.m - D.k * D.directionAmount))
        fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j) :
    HeightLe (D.targetDim * (D.b + D.f * D.a * D.logB ^ 4 - D.mainAmount))
      fun ι : PrimePadicIso ↦ D.chainDeterminant (1 : D.MFoldTwist) / D.chainDeterminant (θ ι) := by
  -- Add the heights of the factors of `Z(1) / Z(ξ_ι)`.
  obtain ⟨e, h_factor⟩ := D.exists_chainDeterminant_one_div_eq
  let scalar (ϑ : D.MFoldTwist) : ℝ := (ϑ.normQ : ℝ) ^ (e / 2 : ℝ) *
    ∏ i ∈ Ioc 0 D.m, ∏ j ∈ Ioc i D.m, D.quotientRatio i j ϑ
  -- The power of `Nm Q` costs nothing, and each of the at most `m² t` inverse ratios of Hecke
  -- values costs `x₁`.
  have h_scalar : HeightLe D.b fun ι : PrimePadicIso ↦ (scalar (θ ι) : ℂ)⁻¹ := by
    have h_cost : D.m * D.m * (D.t * D.x₁) ≤ D.b := D.le_of_hasLogBound
    exact (hθ.heightLe_inv_rpow_mul_prod_quotientRatio e).mono h_cost fun _ ↦ le_rfl
  -- The `m` bounds for the single lifts add up, as `m k D.directionAmount = D.mainAmount`.
  have h_lifts : HeightLe (D.targetDim * (D.f * D.a * D.logB ^ 4 - D.mainAmount))
      (∏ j ∈ Icc 1 D.m, fun ι : PrimePadicIso ↦
        D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j) := by
    have hm : (D.m : ℝ) ≠ 0 := (HasLogBound.pos D).ne'
    refine (HeightLe.prod h_single).mono (le_of_eq ?_) fun _ ↦ le_rfl
    rw [sum_const, Nat.card_Icc, add_tsub_cancel_right, nsmul_eq_mul, mainAmount]
    field_simp
  refine ((h_scalar.pow D.targetDim).mul h_lifts).mono (le_of_eq (by ring)) fun ι ↦ le_of_eq ?_
  rw [h_factor, Pi.mul_apply, Pi.pow_apply, Finset.prod_apply]
```

### Theorem C → prime remainder

**Dot's paragraph** (report line 36):

> Theorem C → prime remainder. The lower bound goes into star_inequality on the same nearly full independent family built from normalized Poincaré images of short integral forms. The upper bounds there are (c=n(M_-m,\mathrm{rem}+L)) and (\delta=d_ I), where (I=10\log(1+2b^2),faB^3). The proof uses (n\le d_) and (M_+L\ge0), then (n\ge d_*/2>0), to get (m,\mathrm{rem}\le faB^5). This is a one-sided remainder estimate, not a bound on its absolute value. Exact consumer.

**Lines Dot cites:** not in the file as received (titles only).

**Lines located by Claude Code from his titles:**

*Exact consumer*

[`grh/src/New/Reduction/MainInequality.lean`, lines 96-156](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L96-L156)

```lean
  let logNormSq : ℝ := D.mainAmount - D.m * D.totalRemainder + loss
  let indexPerDim : ℝ := 10 * log (1 + 2 * D.b ^ 2) * D.errorUnit
  let short : Set D.ramifiedSourceForms :=
    {φ ∈ D.integralRamified | ∀ (g : D.chosenGL) (σ : ℂ ≃+* ℂ),
      (D.Θ 1 (D.normalizedPoincare g φ)).normSqAt σ ≤ exp logNormSq}
  have h_span : span ℂ short = ⊤ := D.span_short_integralRamified_eq_top
  -- The family: among the forms `D.normalizedPoincare g φ` with `g ∈ t` and `φ` short, a basis of
  -- their span.
  obtain ⟨n, y, h_indep, h_many, hy⟩ : ∃ (n : ℕ) (y : Fin n → D.targetForms),
      LinearIndependent ℂ y ∧ (1 - 4 / D.b ^ 2) * D.targetDim ≤ n ∧
      ∀ i : Fin n, ∃ g ∈ t, y i ∈ D.normalizedPoincare g '' short := by
    let images : Set D.targetForms := ⋃ g ∈ t, D.normalizedPoincare g '' short
    have span_eq : span ℂ images = ⨆ g ∈ t, (D.normalizedPoincare g).range := by
      simp only [images, span_iUnion₂, span_image, h_span, Submodule.map_top]
    obtain ⟨y, hy_mem, -, h_indep⟩ := exists_fun_fin_finrank_span_eq ℂ images
    refine ⟨finrank ℂ (span ℂ images), y, h_indep, by rwa [span_eq], fun i ↦ ?_⟩
    simpa only [images, Set.mem_iUnion, exists_prop] using hy_mem i
  have hn_le : (n : ℝ) ≤ D.targetDim := by simpa using h_indep.fintype_card_le_finrank
  -- Covolume: each form has squared length at most `exp logNormSq`.
  have h_cov : D.targetLattice.CovolumeLe y (n * logNormSq) := by
    refine TwistedLattice.covolumeLe_of_normSqAt_le fun i σ ↦ ?_
    obtain ⟨g, -, φ, ⟨-, hφ_short⟩, hφ_eq⟩ := hy i
    rw [normSqAt_targetLattice, ← hφ_eq]
    exact hφ_short g σ
  -- Index: each translate in `t` contributes `2 · errorUnit` per dimension of the source.
  have h_index : D.targetLattice.IndexLe y (D.targetDim * indexPerDim) := by
    have h_errorUnit_nonneg : 0 ≤ D.errorUnit := (HasLogBound.pos D).le
    have hy_int (i : Fin n) : ∃ g ∈ t, y i ∈ D.normalizedPoincare g '' D.integralRamified := by
      obtain ⟨g, hg, φ, ⟨hφ_int, -⟩, hφ_eq⟩ := hy i
      exact ⟨g, hg, φ, hφ_int, hφ_eq⟩
    refine (D.indexLe_normalizedPoincare t hy_int).mono ?_
    calc #t * finrank ℂ D.ramifiedSourceForms * (2 * D.errorUnit)
        ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) * (2 * D.errorUnit) := by grw [ht_card]
      _ = D.targetDim * indexPerDim := by ring
  -- Comparison: as `mainAmount + loss ≥ 0` and `n ≤ targetDim`, the terms `targetDim · mainAmount`
  -- cancel.
  have h_long :
      D.targetDim * (D.mainAmount - 3 * loss) ≤ n * logNormSq + 2 * (D.targetDim * indexPerDim) :=
    integral_forms_long h_indep h_many h_index h_cov
  have h_loss_pos : 0 < loss := HasLogBound.pos D
  have h_main : n * (D.mainAmount + loss) ≤ D.targetDim * (D.mainAmount + loss) :=
    mul_le_mul_of_nonneg_right hn_le (add_nonneg D.mainAmount_nonneg h_loss_pos.le)
  let err : ℝ := 4 * loss + 2 * indexPerDim
  have h_both : n * (D.m * D.totalRemainder) ≤ D.targetDim * err := by
    simp only [logNormSq, err] at h_long ⊢
    linarith [h_long, h_main]
  -- Divide by `n ≥ targetDim / 2 > 0`.
  have h_half : (D.targetDim : ℝ) ≤ n * 2 := by
    have h_share : 4 / D.b ^ 2 ≤ 2⁻¹ := D.le_of_hasLogBound
    calc (D.targetDim : ℝ) = (1 - 2⁻¹) * D.targetDim * 2 := by ring
      _ ≤ (1 - 4 / D.b ^ 2) * D.targetDim * 2 := by grw [h_share]
      _ ≤ n * 2 := by grw [h_many]
  have hn_pos : (0 : ℝ) < n :=
    pos_of_mul_pos_left ((Nat.cast_pos.2 h_dim_pos).trans_le h_half) zero_le_two
  -- The errors are of smaller order than `f a log⁵ b`.
  have h_err : |2 * err| ≤ D.f * D.a * D.logB ^ 5 := D.le_of_hasLogBound
  refine le_of_mul_le_mul_left ?_ hn_pos
  calc n * (D.m * D.totalRemainder) ≤ D.targetDim * |err| := by grw [h_both, ← le_abs_self]
    _ ≤ n * 2 * |err| := by grw [h_half]
    _ = n * |2 * err| := by rw [abs_mul, Nat.abs_ofNat, mul_assoc]
    _ ≤ n * (D.f * D.a * D.logB ^ 5) := by grw [h_err]
```
