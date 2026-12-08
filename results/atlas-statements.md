# The atlas nodes: Dot's words beside the Lean statements

Side by side, not judged. The Lean text is the source; the restatements are Dot's (GPT, Noesis scout)
reading, reported by Dot. Whether they match is Codex's review.

8 December 2026, Claude Code (JOB 191). Tool: `tools/atlas_sheet.py`. Expected beforehand:
`results/atlas-statements-prereg.md`. Nothing was built or checked by Lean.

- Atlas sha256 `9fa26637f1f367e2dd6d1b9d32772ca0aba8adedfcdcc141445dc754e3481f65`
- Node list sha256 `d633764e81a610b53da531a225abfb115a447df62f56f02d364bcf6eaa1caedf`
- Sernau `72fead102f663d5c7a407964a13dc0cf9d977207`, folder `grh/`
- Community `60ec51a6d9b038e15970cc32f0a131a8a98a03f8`
- Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`, one file (Sernau's own manifest pins `56a005855ea17e0b0958f73ec801ae140b0a1679`)

## Verdict on the pre-registered claim: NOT HELD

- Sernau's pin: 28 of 28 names declared in the listed file.
- Community pin: 26 of 27 names declared in the same path.

## Misses

- `eventually_primeRemainder_le_rpow`, `src/New/Reduction/OneSidedBound.lean`, community pin: no declaration of that name in the file.

## How to read a row

- The statement is the file's own text from the line of the declaration's keyword to its `:=` (or `where`).
  Section variables are not part of that text: each row lists the lines above it that start with
  `variable`, `include` or `omit` (which of them are in scope is not worked out).
- Dot's words are quoted in a code block so that no symbol is lost to Markdown.
- The note looks for formula delimiters or braces that do not pair, node names written without their
  underscores and unescaped `|`. It cannot see a symbol missing from a well-formed formula.
- Sections 1 and 2 of the atlas restate 18 of the 28 nodes.

## The atlas's opening lines of section 1

````text
Let \(B=\log b\), \(L=faB^4\), \(d_*\) be the target dimension, and \(M_*=mk\,D.\mathrm{directionAmount}\). Here \(d_*\) is not the discriminant prime \(d\). The remainder \(\mathrm{rem}\) is the sum of deviations of the prime sums from their expected value over the selected places of the admissible data. The analytic remainder \(R_q\), by contrast, uses the weight \(\lambda(n)=\mathbf1_{n\equiv1\bmod q}\Lambda(n)(1-(n/d))\). Its value at \(y\) is \(\sum_{n\le y}\lambda(n)(1/n-1/y)-\log y/\varphi(q)-c_q\). [Definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L59-L73) · [arithmetic remainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L43-L67).
````

## The atlas's opening lines of section 2

````text
These are mathematical restatements of pinned declarations. The region count identifies the measured graph region, not a count of steps in the mathematical argument. Names in the first column are suffixes of the full Shelf identifiers.
````

## 1. `riemannHypothesis`

Listed file: `src/Main.lean`

`riemannHypothesis`, [lines 5-5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5-L5)

````lean
theorem riemannHypothesis : RiemannHypothesis :=
````

Community pin: [lines 9-9](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Main.lean#L9-L9).

**Dot, atlas section 1**, row "GRH half-plane and RH", column "What the source states and uses":

````text
The one-sided criterion, applied after inducing the character to modulus \(18480q\), rules out Dirichlet \(L\)-zeros for \(\Re s>1/2\), with the principal pole excluded. The endpoint then invokes the zeta-specific symmetry result to put the nontrivial zeros on the line.
````

Note: no lost symbol or underscore seen.

## 2. `grh`

Listed file: `src/New/Reduction/OneSidedBound.lean`

`New.grh`, [lines 239-239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239-L239)

````lean
theorem grh : DirichletLNonvanishingRightOfHalf :=
````

Community pin: [lines 230-230](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Reduction/OneSidedBound.lean#L230-L230).

**Dot, atlas section 1**, row "GRH half-plane and RH", column "What the source states and uses":

````text
The one-sided criterion, applied after inducing the character to modulus \(18480q\), rules out Dirichlet \(L\)-zeros for \(\Re s>1/2\), with the principal pole excluded. The endpoint then invokes the zeta-specific symmetry result to put the nontrivial zeros on the line.
````

Note: no lost symbol or underscore seen.

## 3. `eventually_primeRemainder_le_rpow`

Listed file: `src/New/Reduction/OneSidedBound.lean`

`New.eventually_primeRemainder_le_rpow`, [lines 200-202](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L200-L202)

````lean
theorem eventually_primeRemainder_le_rpow {q₀ : ℕ} [NeZero q₀] (hq₀ : 18480 ∣ q₀) {d : ℕ}
    [hd_prime : Fact d.Prime] (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ y ≤ y ^ (-1 / 2 + ε) :=
````

Community pin: **NOT FOUND** (no declaration of that name in the file).

**Dot, atlas section 1**, row "Large real bound", column "What the source states and uses":

````text
For \(18480\mid q_0>0\), prime \(d\equiv q_0/2-1\pmod{q_0}\), and every \(\varepsilon>0\), eventually \(R_{q_0}(y)\le y^{-1/2+\varepsilon}\). The floor loss and constant are absorbed by slack in the exponent.
````

Note: no lost symbol or underscore seen.

## 4. `eventually_primeRemainder_natCast_le`

Listed file: `src/New/Reduction/OneSidedBound.lean`

`New.eventually_primeRemainder_natCast_le`, [lines 125-128](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L125-L128)

````lean
lemma eventually_primeRemainder_natCast_le (P : Parameters) {ε : ℝ} (hε : 0 < ε)
    (hε_lt : ε < 1 / 100) :
    ∀ᶠ x : ℕ in atTop,
      primeRemainder P.d P.q₀ x ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * ε) :=
````

Community pin: [lines 126-129](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Reduction/OneSidedBound.lean#L126-L129).

**Dot, atlas section 1**, row "Large integer bound", column "What the source states and uses":

````text
For \(0<\varepsilon<1/100\), admissible scales give \(m\ge\sqrt{x}\), \(B\le2x^\varepsilon\), and the prime number theorem makes each auxiliary error at most \(x^{-2}\). For all sufficiently large integer \(x\), \(R_{q_0}(x)\le(64\varphi(q_0)+3)x^{-1/2+6\varepsilon}\).
````

Note: no lost symbol or underscore seen.

## 5. `primeRemainder_le`

Listed file: `src/New/Reduction/OneSidedBound.lean`

`New.Data.primeRemainder_le`, [lines 33-35](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33-L35)

````lean
lemma Data.primeRemainder_le {P : Parameters} (D : Data P) :
    primeRemainder P.d P.q₀ D.x ≤ P.q₀.totient * D.logB ^ 6 / D.m +
      |primeRemainder P.d P.q₀ D.x₁| + D.logB * |primeRemainder P.d 1 D.x₁| :=
````

Community pin: [lines 51-53](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Reduction/OneSidedBound.lean#L51-L53).

**Dot, atlas section 1**, row "Admissible-data remainder", column "What the source states and uses":

````text
For fixed admissible data, \(R_{q_0}(x)=\mathrm{rem}/(a\#\Phi_b)+R_{q_0}(x_1)-(\#\Phi_a/\#\Phi_b)R_1(x_1)\). The upper bound is \(\varphi(q_0)B^6/m+|R_{q_0}(x_1)|+B|R_1(x_1)|\). The absolute values are on errors at the auxiliary cutoff, not on the target remainder.
````

Note: a `|` in Dot's table cell is not escaped, so GitHub's view of that table cuts the cell there; the quotation here is whole.

## 6. `star_inequality`

Listed file: `src/New/Reduction/MainInequality.lean`

`New.star_inequality`, [lines 87-88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)

````lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5 :=
````

Community pin: [lines 93-94](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Reduction/MainInequality.lean#L93-L94).

**Dot, atlas section 1**, row "Main inequality", column "What the source states and uses":

````text
Construct the **same** nearly full independent family from short normalized Poincaré images. The upper bounds on \(c\) and \(\delta\) are \(n(M_*-m\mathrm{rem}+L)\) and \(10d_*\log(1+2b^2)faB^3\). Compare with C: \(m\,\mathrm{rem}\le faB^5\).
````

Note: no lost symbol or underscore seen.

## 7. `integral_forms_long`

Listed file: `src/New/Determinant/Twist/LongForms.lean`

`New.Data.integral_forms_long`, [lines 214-217](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L214-L217); scope lines above: 35

````lean
theorem integral_forms_long {n : ℕ} {y : Fin n → D.targetForms} {δ c : ℝ}
    (hy : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * D.targetDim ≤ n)
    (hδ : D.targetLattice.IndexLe y δ) (hc : D.targetLattice.CovolumeLe y c) :
    D.targetDim * (D.mainAmount - 3 * (D.f * D.a * D.logB ^ 4)) ≤ c + 2 * δ :=
````

Community pin: [lines 306-308](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Determinant/Twist/LongForms.lean#L306-L308).

**Dot, atlas section 1**, row "Theorem C", column "What the source states and uses":

````text
If \(n\ge(1-4/b^2)d_*\) independent target forms have index at most \(\delta\) and log Gram determinant of their untwisted lifts at most \(c\) at every conjugate, then \(c+2\delta\ge d_*(M_*-3L)\).
````

Note: no lost symbol or underscore seen.

## 8. `exists_hasSmallRatios_heightLe_liftDeterminant_div`

Listed file: `src/New/Determinant/Twist/LongForms.lean`

`New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div`, [lines 139-142](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L139-L142); scope lines above: 35

````lean
theorem exists_hasSmallRatios_heightLe_liftDeterminant_div :
    ∃ θ : PrimePadicIso → D.MFoldTwist, D.HasSmallRatios θ ∧ ∀ j ∈ Icc 1 D.m,
      HeightLe (D.targetDim * (D.f * D.a * D.logB ^ 4 / D.m - D.k * D.directionAmount))
        fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j :=
````

Community pin: [lines 159-162](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Determinant/Twist/LongForms.lean#L159-L162).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 2 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 9. `exists_isRegularFamily`

Listed file: `src/New/Congruences/FitTwistsExist.lean`

`New.exists_isRegularFamily`, [lines 517-518](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L517-L518)

````lean
lemma New.exists_isRegularFamily {P : Parameters} (D : Data P) :
    ∃ θ : PrimePadicIso → D.MFoldTwist, D.IsRegularFamily θ :=
````

Community pin: [lines 542-543](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Congruences/FitTwistsExist.lean#L542-L543).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 3 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 10. `exists_mFoldTwist_hasDenominatorsLe`

Listed file: `src/New/Congruences/FitTwistsExist.lean`

`New.Selmer.exists_mFoldTwist_hasDenominatorsLe`, [lines 475-481](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L475-L481)

````lean
lemma New.Selmer.exists_mFoldTwist_hasDenominatorsLe {P : Parameters} (D : Data P) {ℓ : ℕ}
    [ThePrime ℓ] (ι : PadicIso ℓ) :
    ∃ τ : D.MFoldTwist, ℓ.Coprime τ.normQ ∧
      (∀ (j : D.LiftIndex) (p : D.CriticalPair) (s : ℤˣ), p.IsRamified →
        ‖ι.ιℓ (p.ratio (τ.powTwist j) s)⁻¹‖ ≤ exp (twistError ℓ D * log ℓ)) ∧
      ∀ j : D.LiftIndex, D.HasDenominatorsLe ι.ιℓ (τ.powTwist j) j (clearingBound D ℓ * log ℓ +
        padicValNat ℓ (Nat.card (StdClasses (n := Unit) D.chosenLevel)) * log ℓ) :=
````

Community pin: [lines 498-503](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Congruences/FitTwistsExist.lean#L498-L503).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 4 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 11. `sphericalCompat_of_odd`

Listed file: `src/Lib/GaloisRep/Main/OddRank.lean`

`New.GaloisRep.sphericalCompat_of_odd`, [lines 418-421](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L418-L421); scope lines above: 70

````lean
lemma New.GaloisRep.sphericalCompat_of_odd {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E]
    [EmbeddedNumberField E] [CMType E] [HasPrimitiveRoot5040 E] {a : ℕ} (ha : Odd a)
    (w : FinPlace E) :
    SphericalCompat (ℓ := ℓ) E (Fin a) a w :=
````

Community pin: [lines 563-566](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/OddRank.lean#L563-L566).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 5 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 12. `sphericalCompat_of_split`

Listed file: `src/Lib/GaloisRep/Main/SplitCase.lean`

`New.GaloisRep.sphericalCompat_of_split`, [lines 567-572](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L567-L572)

````lean
lemma New.GaloisRep.sphericalCompat_of_split {ℓ : ℕ} {E : Type} {a D : ℕ} [ThePrime ℓ] [PadicIso ℓ]
    [Field E] [CMType E] [EmbeddedNumberField E] [HasPrimitiveRoot5040 E] (ha : Odd a)
    [HasQuadSubfield D E] {u : FinPlace E}
    (hsp : ∀ v : FinPlace E,
      ↑ℓ ∈ v.asIdeal ∨ v = u → IsSplitPrimeToDisc (v.below (QuadField D))) :
    SphericalCompat (ℓ := ℓ) E (Fin a) a u :=
````

Community pin: [lines 750-755](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SplitCase.lean#L750-L755).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 6 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 13. `exists_rep_of_free_weight`

Listed file: `src/Lib/GaloisRep/Main/SplitCase.lean`

`_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight`, [lines 463-482](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L463-L482)

````lean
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
      (u ∉ U ∧ star u ∉ U → IsSphericalAbove r Eq (jumps κ a) u ((Q u).map ιℓ)) :=
````

Community pin: [lines 487-506](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SplitCase.lean#L487-L506).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 7 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 14. `exists_rep_of_cuspidal_type`

Listed file: `src/Lib/GaloisRep/Main/SeedRepresentation.lean`

`New.GaloisRep.exists_rep_of_cuspidal_type`, [lines 822-845](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L822-L845)

````lean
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
      (w' ∉ S ∧ star w' ∉ S → IsSphericalAbove r Eq (jumps κ a) w' ((P w').map ιℓ)) :=
````

Community pin: [lines 891-914](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L891-L914).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 8 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 15. `exists_padicRep_of_cuspidal_type_at_embedding`

Listed file: `src/Lib/GaloisRep/Main/SeedRepresentation.lean`

`_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding`, [lines 682-702](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L682-L702)

````lean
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
        IsSphericalAbove ρ.rep OccursIn (Set.indicator {τ₀} (jumps κ a)) w ((P w).map ιℓ) :=
````

Community pin: [lines 764-784](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L764-L784).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 9 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 16. `exists_padicRep_of_pel`

Listed file: `src/Lib/GaloisRep/Main/SeedRepresentation.lean`

`_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel`, [lines 514-527](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L514-L527)

````lean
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
          (heckePoly w.val.val.q D.rank fun j : ℕ ↦ ιℓ (θ w j)) :=
````

Community pin: [lines 536-549](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L536-L549).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 10 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 17. `exists_galois_rep`

Listed file: `src/Lib/Shimura/Eigenspace.lean`

`New.Variety.Model.exists_galois_rep`, [lines 689-701](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L689-L701); scope lines above: 122, 146, 211, 214

````lean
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
          (heckePoly w.val.val.q a fun j : ℕ ↦ ιℓ (θ w j)) :=
````

Community pin: [lines 763-775](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/Shimura/Eigenspace.lean#L763-L775).

**No restatement in sections 1 or 2 of the atlas.** Dot's earlier restatement is row 11 of [heavy-branch-statements.md](heavy-branch-statements.md).

## 18. `denominatorLe_clearingBound`

Listed file: `src/New/Congruences/FirstOrder/DenominatorBound.lean`

`New.Selmer.denominatorLe_clearingBound`, [lines 1321-1327](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1321-L1327)

````lean
theorem denominatorLe_clearingBound {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ]
    (ι : PadicIso ℓ) (ϑ : D.Twist)
    (hϑ : IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar (twistError ℓ D))
    {r n : Type} [Fintype r] [DecidableEq r] [Fintype n] [DecidableEq n] {O : DescentPair D.E r n}
    {E : MonoidAlgebra ℂ (O.ChosenGL r)} {Z : Submodule ℂ O.FormV}
    (h_span : Z ≤ span ℂ {y : O.FormV | IsLiftGenerator ϑ O E Z (twistError ℓ D) y}) :
    DenominatorLe ι.ιℓ O E Z (clearingBound D ℓ * log ℓ) :=
````

Community pin: [lines 1289-1295](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1289-L1295).

**Dot, atlas section 2**, row "denominatorLe_clearingBound", column "Input → mathematical output":

````text
Given the auxiliary twist and a subspace \(Z\) spanned as required by the controlled lift generators, there is a clearing operator with local determinant norm at least \(\exp[-\dim(Z)\,(\#r)\,\mathrm{clearingBound}(D,\ell)\log\ell]\). The projection of an integral test form becomes integral and pairs integrally against the specified forms.
````

Column "Where to place it when reading":

````text
This is not a bound on individual matrix entries. The two projections (full lifted space and rank-one line) are treated in the [caller](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L500-L512). Compact [`denominatorLe_rowBudget`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/DenominatorBound.lean#L42-L55) takes explicit finite-level Selmer length and uses its own budget; same role, not the same proposition.
````

Note: no lost symbol or underscore seen.

## 19. `heightLe_liftDeterminant_ratio`

Listed file: `src/New/OneLift/LiftVolumeHeight.lean`

`New.Data.heightLe_liftDeterminant_ratio`, [lines 729-732](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L729-L732); scope lines above: 166, 267

````lean
lemma heightLe_liftDeterminant_ratio {θ : PrimePadicIso → D.MFoldTwist} (hθ : D.IsRegularFamily θ)
    (j : D.LiftIndex) :
    HeightLe (D.targetDim * (D.k * (D.logB * D.denominatorBudget - D.directionAmount)))
      fun ι : PrimePadicIso ↦ D.liftDeterminant 1 j / D.liftDeterminant (θ ι) j :=
````

Community pin: [lines 767-770](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/OneLift/LiftVolumeHeight.lean#L767-L770).

**Dot, atlas section 2**, row "heightLe_liftDeterminant_ratio", column "Input → mathematical output":

````text
Given a regular family, \(Z_j(1)/Z_j(\theta_\iota^j)\) has height at most \(d_* k(B\beta-S)\), where \(\beta=faB^3/(mk)\) and \(S=D.\mathrm{directionAmount}\). The ratio equals the comparison-compression determinant ratio times the inverse Hecke-value ratio to power \(d_*\).
````

Column "Where to place it when reading":

````text
The bridge from the local denominator budgets to the signed height of a single lift. Compact [single-lift volume counterpart](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L97-L127) retains the determinant-compression and Hecke factors; do not identify the volume normalization without checking it.
````

Note: no lost symbol or underscore seen.

## 20. `exchange_identity`

Listed file: `src/New/Determinant/Exchange/TheoremForPartners.lean`

`New.Exchange.exchange_identity`, [lines 1051-1069](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1051-L1069); scope lines above: 80, 405, 489, 872

````lean
theorem exchange_identity (σ : b ⊕ a ≃ n) (h_signs : negCount s = negCount t + negCount t')
    {e : ℕ} (h_rank : card a = card b + 2 * e) (h_few_neg : 2 * negCount s + 2 ≤ card n)
    {μ : NumberField.InfinitePlace E → ℤ}
    (hμ : ∀ τ : NumberField.InfinitePlace E, card n ≤ 2 * μ τ + 2 * negCount s)
    {v : PairFock E t' s} (hv : IsSchwartzVector v) :
    ∃ C : ℝ, 0 < C ∧ ∃ x : PairFock E s t, IsSchwartzVector x ∧
      ∀ (𝔪 : Modulus E) (ν : AutChar E) (χ : MulChar 𝔪.ResidueRing ℂ), IsTameFor 𝔪 ν μ χ →
      ∃ c : ℂ,
        ‖c‖ ^ 2 = C * lValueProd 𝔪.places ν e ∧
        C * lValueProd 𝔪.places ν e ≠ 0 ∧
        ∀ α α' : AutChar E,
          α.spaceChar (card a) * α'.spaceChar (card b) = ν.baseChange⁻¹ →
          ∀ (Φ : Matrix a n 𝔪.ResidueRing → ℂ) (Ψ : Matrix n b 𝔪.ResidueRing → ℂ),
            AreMatched ⊤ σ χ Φ Ψ →
            ∀ g : G E s,
              thetaIntegral W V (rankTwist ν⁻¹ n) α (modDatum W V 𝔪 Φ x) g =
                c * ∫ h : G E t',
                  pairTheta V' W α' (rankTwist ν⁻¹ n) (modDatum V' W 𝔪 Ψ v) (h, g)
                  ∂V'.quotMeasure :=
````

Community pin: [lines 1094-1112](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/New/Determinant/Exchange/TheoremForPartners.lean#L1094-L1112).

**Dot, atlas section 2**, row "exchange_identity", column "Input → mathematical output":

````text
For complementary ranks \(n=a+b\), \(a=b+2e\), matching negative signatures, suitable weight and matched test functions, two theta integrals on the same \(U(W)\) differ by scalar \(c\), with \(|c|^2=C\mathcal L\ne0\); \(C>0\) and an auxiliary Schwartz vector are chosen before the tame modulus and character; \(\mathcal L\) is the pinned `lValueProd`.
````

Column "Where to place it when reading":

````text
This is an identity of functions, not a size bound for arbitrary data. Compact [`exchange_theorem`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/ExchangeTheorem.lean#L11-L21) makes a specific splitting-character choice, rather than quantifying over the pair as the readable theorem does.
````

Note: a `|` in Dot's table cell is not escaped, so GitHub's view of that table cuts the cell there; the quotation here is whole.

## 21. `enoughInjectives`

Listed file: `Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean` (Mathlib; listed as `-`

`CategoryTheory.IsGrothendieckAbelian.enoughInjectives`, [lines 380-380](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean#L380-L380); scope lines above: 72, 94, 101, 105, 107, 152, 198, 215, 270, 290, 309, 322

````lean
instance enoughInjectives : EnoughInjectives C where
````

**Dot, atlas section 2**, row "enoughInjectives", column "Input → mathematical output":

````text
Every object in a Grothendieck abelian category has a monomorphism into an injective object.
````

Column "Where to place it when reading":

````text
A general homological-algebra dependency, not an RH-specific hypothesis. Same instance statement and immediate construction in [the community Mathlib pin](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean#L375-L378); files differ.
````

Note: no lost symbol or underscore seen.

## 22. `nonempty_universalFamily`

Listed file: `src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`

`New.Variety.ThetaNull.nonempty_universalFamily`, [lines 503-505](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean#L503-L505); scope lines above: 189, 239, 273, 359, 404

````lean
theorem nonempty_universalFamily {M : Submonoid (𝓞 E)} [IsLocalization M R]
    (hM_le : M ≤ nonZeroDivisors (𝓞 E)) (hR_good : IsGoodOver D R) :
    Nonempty (UniversalFamily D R) :=
````

Community pin: [lines 528-530](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean#L528-L530).

**Dot, atlas section 2**, row "nonempty_universalFamily", column "Input → mathematical output":

````text
Good reduction of the PEL data at all maximal ideals of the localization gives a theta family over a smooth projective base of relative dimension \(\#D.\mathrm{Index}-1\), with complex fibers uniformized on the family specified in the source.
````

Column "Where to place it when reading":

````text
Supplies the geometric model before extracting a representation, not the representation itself. Its [compact namesake](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean#L152-L166) has the same construction role.
````

Note: no lost symbol or underscore seen.

## 23. `exists_length_shaOdd_le`

Listed file: `src/Lib/Cyclotomic/OddSha.lean`

`New.exists_length_shaOdd_le`, [lines 645-651](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/OddSha.lean#L645-L651)

````lean
lemma New.exists_length_shaOdd_le (N t : ℕ) [NeZero N] (E : Type) [Field E] [NumberField E]
    [IsCMField E] [Algebra E Ω] (h_sub : ∀ x : E, algebraMap E Ω x ∈ cycloField N) :
    ∃ X : ℕ, X ≠ 0 ∧
      X ≤ 2 ^ (4 * (N + t + 3) ^ 27) * classNumber E ∧
      ∀ (l : ℕ) [ThePrime l] (O : Type) [CommRing O] [PadicIntegerRing O l],
        HasEnoughRootsOfUnity O (Monoid.exponent (ZMod N)ˣ) →
        ∀ e : ℕ, e < t → ∀ n : ℕ, length O (shaOdd l E O e n) ≤ addVal O X :=
````

Community pin: [lines 638-644](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/Cyclotomic/OddSha.lean#L638-L644).

**Dot, atlas section 2**, row "exists_length_shaOdd_le", column "Input → mathematical output":

````text
If the CM field embeds in the \(N\)th cyclotomic field, there is **one** nonzero integer \(X\le2^{4(N+t+3)^{27}}h_E\) with \(\operatorname{length}_O\mathrm{shaOdd}(\ell,E,O,e,n)\le\operatorname{addVal}_O(X)\) at every coefficient prime, for the specified coefficient rings, \(e<t\), and every depth \(n\). For nonzero \(e\) the source bounds a module of cocycles, not its quotient by coboundaries. At zero twist it uses everywhere unramified homomorphisms.
````

Column "Where to place it when reading":

````text
Lets local lengths share an integer budget. [Compact counterpart](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean#L61-L77) displays the same exponent, class number and quantifiers; compact [fit-family proof uses it](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L35-L54). This does not identify the module with the original Askianakis G13 object.
````

Note: no lost symbol or underscore seen.

## 24. `exists_place_above_ne`

Listed file: `src/Lib/GaloisRep/Main/QuadraticStep.lean`

`New.GaloisRep.IsSplitPrimeToDisc.exists_place_above_ne`, [lines 73-75](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/QuadraticStep.lean#L73-L75); scope lines above: 52

````lean
lemma IsSplitPrimeToDisc.exists_place_above_ne [U : HasPrimitiveRoot5040 E]
    {u : FinPlace (QuadField d)} (hu : IsSplitPrimeToDisc u) (a b : FinPlace E) :
    ∃ v : FinPlace E, v.below (QuadField d) = u ∧ v ≠ a ∧ star v ≠ a ∧ v ≠ b ∧ star v ≠ b :=
````

Community pin: [lines 103-105](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/QuadraticStep.lean#L103-L105).

**Dot, atlas section 2**, row "IsSplitPrimeToDisc.exists_place_above_ne", column "Input → mathematical output":

````text
Above the chosen split place of the quadratic field, find a place whose conjugate pair avoids the two forbidden places. The primitive 5040th root of unity supplies room.
````

Column "Where to place it when reading":

````text
Place selection for the split case, not an unqualified assertion that every prime splits. [Compact counterpart](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/GaloisRep/Main/SplitPlaceCount.lean#L18-L29) gives the same avoidance role.
````

Note: no lost symbol or underscore seen.

## 25. `exists_isCoefficientSystem`

Listed file: `src/Lib/Shimura/Transfer/WeightOccurs.lean`

`New.Variety.exists_isCoefficientSystem`, [lines 638-642](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Transfer/WeightOccurs.lean#L638-L642)

````lean
lemma New.Variety.exists_isCoefficientSystem {E : Type} [Field E] [CMType E] {a d₀ : ℕ}
    [HasQuadSubfield d₀ E] (ha : Odd a) (i : QuadField d₀ →+* E) (s₀ : QuadField d₀ →+* ℂ)
    (κ : Weight E) :
    ∃ (ξ : Representation ℂ (GL (Fin a) E) (WeylIndex (Fin a) κ.1 → ℂ)) (μ N : ℕ)
      (A : (QuadField d₀ →+* ℂ) → ℤ), IsCoefficientSystem i s₀ κ ξ μ N A :=
````

Community pin: [lines 649-652](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/Shimura/Transfer/WeightOccurs.lean#L649-L652).

**Dot, atlas section 2**, row "exists_isCoefficientSystem", column "Input → mathematical output":

````text
In odd rank and for the specified quadratic embeddings, extend the weight to a coefficient representation with prescribed scalar exponents and occurrence of test eigenvalues at shifted weights \(z+\mu\) for the chosen jumps \(z\).
````

Column "Where to place it when reading":

````text
Supplies occurrence in cohomology; it is not local–global compatibility. The source documents a direct trace comparison, with a literature route through the description of automorphic representations. No compact same-name declaration found.
````

Note: no lost symbol or underscore seen.

## 26. `exists_weak_baseChange`

Listed file: `src/Lib/GaloisRep/Main/OddRank.lean`

`New.GaloisRep.exists_weak_baseChange`, [lines 272-277](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L272-L277); scope lines above: 70

````lean
lemma New.GaloisRep.exists_weak_baseChange {E E' n : Type} [Field E] [CMType E] [Field E']
    [Algebra E E'] [CMTypeOver E E'] [Fintype n] [DecidableEq n] [HasPrimitiveRoot5040 E']
    {μ : (𝔸f E)ˣ →* ℂˣ} (hμ : IsStep (E := E) E' μ) {κ : Weight E}
    {f : Gf E n → WeylIndex n κ.1 → ℂ} (hf : f ∈ (stdSpace E n).forms κ) (hf_ne : f ≠ 0) :
    ∃ (F : (stdSpace E' n).forms κ.baseChange) (P' : FinPlace E' → Polynomial ℂ),
      IsEigenform F.val P' ∧ IsWeakBaseChange μ ∅ f F.val :=
````

Community pin: [lines 288-293](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/OddRank.lean#L288-L293).

**Dot, atlas section 2**, row "exists_weak_baseChange", column "Input → mathematical output":

````text
For the specified CM step \(E'/E\) with prime degree and the primitive-root condition upstairs, a nonzero form supplies an eigenform upstairs of pulled-back weight with weak base change at empty exceptional set in the pinned predicate.
````

Column "Where to place it when reading":

````text
This is the base change of forms in the odd-rank route; extending their Galois representations back down is a separate step.
````

Note: no lost symbol or underscore seen.

## 27. `exists_galRep_charpoly_eq_of_forall_embedding`

Listed file: `src/Lib/GaloisRep/Main/SeedRepresentation.lean`

`New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding`, [lines 317-332](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L317-L332)

````lean
lemma New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding {ℓ : ℕ} {E : Type} {a : ℕ}
    [ThePrime ℓ] [PadicIso ℓ] [Field E] [CMType E] [EmbeddedNumberField E] [NeZero a] (κ : Weight E)
    {P : FinPlace E → Polynomial (PadicAlgCl ℓ)}
    (h_monic : ∀ᶠ y : FrobeniusDatum E in mostFrobenii E,
      ↑ℓ ∉ y.place.asIdeal ∧ (P y.place).IsMonicOfDegree a)
    {ε : Ω →+* PadicAlgCl ℓ} {e : Fin a → ℤ} (he_free : HasNoSmallRelations e)
    (he_jumps : ∀ i : Fin a, e i ∈ jumps κ a (RingHom.comp ιℓ.symm (ε.comp (algebraMap E Ω))))
    {F : Filter (FinPlace E)} (hF : pure (placeOfEmb (ε.comp (algebraMap E Ω))) ≤ F)
    (h_one : ∀ τ₀ : E →+* ℂ, ∃ ρ : PadicRep Gal(Ω/E) ℓ,
      Continuous ρ.rep ∧
      ∀ᶠ w : FinPlace E in (mostFrobenii E).map (fun y : FrobeniusDatum E ↦ y.place) ⊔ F,
        IsSphericalAbove ρ.rep OccursIn (Set.indicator {τ₀} (jumps κ a)) w (P w)) :
    ∃ r : GalRep ℓ E (Fin a),
      Continuous r ∧
      (∀ᶠ y : FrobeniusDatum E in mostFrobenii E, (r y.frob).val.charpoly = P y.place) ∧
      ∀ᶠ w : FinPlace E in F, IsSphericalAbove r Eq (jumps κ a) w (P w) :=
````

Community pin: [lines 344-359](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L344-L359).

**Dot, atlas section 2**, row "exists_galRep_charpoly_eq_of_forall_embedding", column "Input → mathematical output":

````text
Monic degree-\(a\) Hecke polynomials on the stated Frobenius filter, \(a\) free jumps at a specified embedding, and per-embedding continuous representations that contain the prescribed jumps and are annihilated by the Hecke polynomials yield **one** continuous rank-\(a\) representation with characteristic polynomial **equal** to the Hecke polynomial on that filter and exact jumps eventually on \(F\).
````

Column "Where to place it when reading":

````text
The precise jump from annihilation and inclusion to equality. An annihilating polynomial alone does not establish the characteristic polynomial.
````

Note: no lost symbol or underscore seen.

## 28. `exists_mem_jumps`

Listed file: `src/Lib/GaloisRep/Main/SplitCase.lean`

`New.HasNoSmallRelations.exists_mem_jumps`, [lines 239-243](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L239-L243)

````lean
lemma New.HasNoSmallRelations.exists_mem_jumps {E : Type} {a : ℕ} [Field E] [CMType E]
    {κ : Weight E} {σ : E →+* ℂ}
    (h_free : HasNoSmallRelations fun j : Fin a ↦
      -∑ h ∈ Finset.Ioo ↑j a, (κ.1 (NumberField.InfinitePlace.mk σ) h + 1)) :
    ∃ e : Fin a → ℤ, HasNoSmallRelations e ∧ ∀ i : Fin a, e i ∈ jumps κ a σ :=
````

Community pin: [lines 260-264](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/src/Lib/GaloisRep/Main/SplitCase.lean#L260-L264).

**Dot, atlas section 2**, row "HasNoSmallRelations.exists_mem_jumps", column "Input → mathematical output":

````text
If the negative partial sums \(-\sum_{j<h<a}(\kappa_h+1)\) form a free family, the jumps contain a free family of size \(a\). Here [free](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/LinearAlgebra/MatrixPolynomials.lean#L73-L76) means the weighted sum distinguishes nonnegative integer multiplicity vectors of the same total degree \(\le(a+1)^2\).
````

Column "Where to place it when reading":

````text
This is a finite combinatorial property of the jumps, not linear independence of integers over the rationals.
````

Note: no lost symbol or underscore seen.
