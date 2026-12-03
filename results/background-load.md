# Background load: how much of the readable edition's proof leans on each "known result" file

**Weight inside this proof is not mathematical importance.** A file that many declarations use directly is one this particular Lean proof leans on; it says nothing about how deep or how famous the result is. **"Known in the literature" is the edition's own classification** (`INDEX.md`'s table "Known results"); I have not checked it.

Run 2 December 2026 by Claude Code (launch L3 of `specs/rh-field-guide-2026-12-02.md`), descriptive only, nothing pre-registered. Tool: `tools/background_load.py` (new; test `tests/check_background_load.py`; it uses `tools/spine_fast.py`'s walk). Inputs: the readable edition's export index (`D:\sernau-export\index`, fingerprint `d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9`), the module list of the same environment (`D:\sernau-spine\sernau-modules.tsv`), the saved spine tree (`D:\sernau-spine\spine-sernau-tree.md`) and `C:\sernau\grh-lean\grh\INDEX.md` at `72fead10…`. Full output: `D:\background-load\l3.json`.

## What was counted

- The table has **235 rows** (the task said 236; the file has one header row and 235 data rows) naming **218 different files**, taking the `file` column and ignoring `further files`: 210 of the files are in `src/Lib`, 8 in `src/New`. Every file was found in the module list.

- **The export has five roots, not one.** It is the export of the five theorems of `src/Main.lean`, with 216,567 declarations in its index. This file counts only what the walk from `riemannHypothesis` reaches: 216,559, that theorem included. The other 8 are in the index and in no column here except `defined`; I have not listed which they are.
- **defined**: constants the module list gives to the file (everything Lean defines there, helper lemmas and generated names included). **reached**: of those, the declarations `riemannHypothesis` reaches. A declaration it does not reach may still be in the export (through another of the five theorems) or in no export at all.
- **outside use**: distinct declarations in other files that use one of this file's declarations *directly* (the spine's own relation: B's name appears in A's type or value). Only declarations `riemannHypothesis` reaches are counted as users, so this counts users inside the proof of that theorem, not in the whole export or edition.
- **largest region**: the largest spine region among the file's reached declarations (structure, not an argument).
- **riemannHypothesis reaches it**: yes for all 218 files (each has at least one reached declaration). That is the only sense in which the question is answered here. How much of each file is reached is `reached` against `defined`.

## Summary

- Outside use across the 218 files: median 17, largest 14,428, smallest 1. 47 files have outside use of 100 or more.
- Largest spine region among any known-result file's declarations: 32,974 declarations (`New.GaloisRep.sphericalCompat_of_odd`, in `Lib/GaloisRep/Main/OddRank`). That is 15.23% of the 216,558 reached, on the spine's trunk (trunk step 10 of `results/sernau-spine.md` on branch `sernau-spine`).
- The five files whose declarations have the largest regions: `Lib/GaloisRep/Main/OddRank` (32,974, `New.GaloisRep.sphericalCompat_of_odd`); `Lib/Shimura/Eigenspace` (13,708, `New.Variety.Model.exists_galois_rep`); `Lib/Shimura/ThetaModuli/UniversalFamily` (1,784, `New.Variety.ThetaNull.nonempty_universalFamily`); `Lib/Cohomology/WoodsHole` (877, `New.Variety.ellAdicCohom.woods_hole`); `Lib/General/LinearAlgebra/Eigenvalues` (747, `New.exists_eigenvector_of_commute`).
- The `src/New` files in the table (these are the edition's "known results stated on the data of this proof"): `New/Reduction/Zeros/PrimeNumberTheorem` (outside use 2, reached 15 of 38); `New/Reduction/Data/Existence` (outside use 3, reached 108 of 142); `New/UpperBound/ElementaryDivisors/InvariantAverage` (outside use 14, reached 110 of 125); `New/Spanning/Bessel/SchurBound` (outside use 1, reached 15 of 22); `New/Spanning/RemainingTerms/SiegelLemma` (outside use 138, reached 56 of 72); `New/Congruences/Selmer/SelmerData` (outside use 160, reached 97 of 133); `New/Congruences/Selmer/ClassSums` (outside use 9, reached 46 of 88); `New/Main` (outside use 1, reached 4 of 7).

## The 20 files with the most outside use

| Rank | File | Outside use | Reached / defined | Largest region |
|---|---|---|---|---|
| 1 | `Lib/Adelic/Adeles/Basic` | 14,428 | 265 / 312 | 80 |
| 2 | `Lib/General/LinearAlgebra/IntegralLattices` | 1,333 | 114 / 136 | 16 |
| 3 | `Lib/General/Algebra/FittingIdealsAndLengths` | 1,146 | 92 / 111 | 52 |
| 4 | `Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms` | 875 | 80 / 84 | 7 |
| 5 | `Lib/General/Analysis/GaussianIntegral` | 782 | 36 / 57 | 10 |
| 6 | `Lib/DiscreteSeries/Bruhat/FloorGroups` | 763 | 185 / 203 | 6 |
| 7 | `Lib/Adelic/AutomorphicForms/Basic` | 744 | 111 / 134 | 25 |
| 8 | `Lib/Adelic/Adeles/AdditiveCharacter` | 729 | 98 / 119 | 5 |
| 9 | `Lib/PadicHodge/Kisin/Modules` | 699 | 174 / 219 | 18 |
| 10 | `Lib/Adelic/Unitary/CongruenceLevels` | 671 | 93 / 102 | 43 |
| 11 | `Lib/Adelic/QuotientMeasure/Basic` | 654 | 116 / 143 | 31 |
| 12 | `Lib/ClassField/LocalDuality/CrystallineDuality` | 609 | 110 / 164 | 80 |
| 13 | `Lib/DiscreteSeries/Haar/CayleyChart` | 575 | 79 / 95 | 11 |
| 14 | `Lib/General/Geometry/LineBundles` | 573 | 169 / 191 | 21 |
| 15 | `Lib/CM/Sigma/Basic` | 572 | 193 / 264 | 81 |
| 16 | `Lib/PadicHodge/ArtinSchreierSequence` | 459 | 84 / 91 | 18 |
| 17 | `Lib/Weil/Construction/VacuumProjections` | 436 | 98 / 119 | 6 |
| 18 | `Lib/Adelic/Adeles/StrongApproximation` | 418 | 76 / 79 | 26 |
| 19 | `Lib/ClassField/Local/ArtinMap` | 406 | 69 / 122 | 9 |
| 20 | `Lib/Adelic/Adeles/IdeleModulus` | 325 | 72 / 85 | 11 |

## All 235 rows, ranked by outside use

Rows that name the same file repeat that file's numbers. Result text is the edition's, shortened.

| Rank | Result (the edition's words, shortened) | File | Outside use | Reached / defined | Largest region |
|---|---|---|---|---|---|
| 1 | The topology of the finite adeles of a number field, strong approximation and base change | `Lib/Adelic/Adeles/Basic` | 14,428 | 265 / 312 | 80 |
| 2 | Commutativity of the spherical Hecke algebra of GL_n | `Lib/General/LinearAlgebra/IntegralLattices` | 1,333 | 114 / 136 | 16 |
| 3 | Fitting ideals: base change, product rule for exact sequences, bound by length (fixed gene... | `Lib/General/Algebra/FittingIdealsAndLengths` | 1,146 | 92 / 111 | 52 |
| 4 | Algebraic modular forms on definite unitary groups, their invariant pairing and Harish-Cha... | `Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms` | 875 | 80 / 84 | 7 |
| 5 | Ostrowski–Taussky inequality and the complex Gaussian integral | `Lib/General/Analysis/GaussianIntegral` | 782 | 36 / 57 | 10 |
| 6 | Floor groups, Weyl elements and the Bessel subgroup of a split unitary group (for Poincaré... | `Lib/DiscreteSeries/Bruhat/FloorGroups` | 763 | 185 / 203 | 6 |
| 7 | Automorphic forms on unitary groups and their rapid decay | `Lib/Adelic/AutomorphicForms/Basic` | 744 | 111 / 134 | 25 |
| 8 | A number field is a cocompact lattice in its adeles, of covolume one for a suitable measur... | `Lib/Adelic/Adeles/AdditiveCharacter` | 729 | 98 / 119 | 5 |
| 9 | Hodge–Tate weights of Kisin modules | `Lib/PadicHodge/Kisin/Modules` | 699 | 174 / 219 | 18 |
| 10 | Congruence subgroups and level structures of adelic groups | `Lib/Adelic/Unitary/CongruenceLevels` | 671 | 93 / 102 | 43 |
| 11 | Invariant integration on a quotient (Weil's formula), unfolding and unimodularity | `Lib/Adelic/QuotientMeasure/Basic` | 654 | 116 / 143 | 31 |
| 12 | Local Tate duality in degree 1 as an upper bound for orthogonal cocycle groups | `Lib/ClassField/LocalDuality/CrystallineDuality` | 609 | 110 / 164 | 80 |
| 13 | Explicit Haar measure on the unitary group U(J) via the Cayley chart | `Lib/DiscreteSeries/Haar/CayleyChart` | 575 | 79 / 95 | 11 |
| 14 | Line bundles and faithfully flat descent via ring-valued points | `Lib/General/Geometry/LineBundles` | 573 | 169 / 191 | 21 |
| 15 | Sigma and theta functions of a lattice, their addition and doubling formulas, and uniformi... | `Lib/CM/Sigma/Basic` | 572 | 193 / 264 | 81 |
| 16 | The Artin–Schreier–Witt resolution over the tilt | `Lib/PadicHodge/ArtinSchreierSequence` | 459 | 84 / 91 | 18 |
| 17 | Vacuum projections and the finite part of the Weil representation | `Lib/Weil/Construction/VacuumProjections` | 436 | 98 / 119 | 6 |
| 18 | Self-duality of a number field in its adeles, strong approximation and a Poisson inequalit... | `Lib/Adelic/Adeles/StrongApproximation` | 418 | 76 / 79 | 26 |
| 19 | Local class field theory, with Brauer invariant, Artin map, norms and tame symbol | `Lib/ClassField/Local/ArtinMap` | 406 | 69 / 122 | 9 |
| 20 | The module of an idele, the product formula and the scaling of Haar measure | `Lib/Adelic/Adeles/IdeleModulus` | 325 | 72 / 85 | 11 |
| 21 | The module of an idele is preserved by the norm map on finite adeles (functoriality, restr... | `Lib/Adelic/Adeles/IdeleModulus` | 325 | 72 / 85 | 11 |
| 22 | Splitting character on U(1), characters tamely ramified at split places, and theta integra... | `Lib/ClassField/HeckeCharacter/SplitTameCharacters` | 300 | 92 / 115 | 14 |
| 23 | Weighted class sums for a pair (G,K), as in the theory of abstract Hecke operators and of ... | `Lib/Adelic/Hecke/ClassSums` | 286 | 91 / 111 | 12 |
| 24 | The theta functions of the Fock model of the adelic Weil representation | `Lib/Weil/Construction/ThetaJets` | 267 | 47 / 76 | 6 |
| 25 | Cup product with a degree-two class and closed supports, for mod-ℓ cohomology as Ext | `Lib/Cohomology/TorsionTheories` | 265 | 124 / 180 | 8 |
| 26 | Fontaine's period rings and the fundamental exact sequence | `Lib/PadicHodge/PeriodRings/DeRhamPeriods` | 244 | 86 / 89 | 9 |
| 27 | Teichmüller representatives as limits of powers | `Lib/General/NumberTheory/PadicLimitsValuation` | 217 | 51 / 56 | 99 |
| 28 | Transference theorem for the covering radius of a lattice against its dual's first minimum | `Lib/Adelic/Reduction/FirstMinimumShortBases` | 211 | 80 / 99 | 71 |
| 29 | Theta kernels of unitary pairs modulo an ideal: formal laws and seesaw identities | `Lib/Weil/DualPair/KernelLaws` | 203 | 47 / 62 | 5 |
| 30 | Iwasawa–Bruhat decomposition of GL_n over a local field, and the Iwahori factorisation | `Lib/LocalGL/Iwahori/ParahoricStructure` | 190 | 134 / 156 | 43 |
| 31 | The decomposition of the double coset of diag(ϖ 1_j, 1) in GL_n(E_w) into single cosets, i... | `Lib/Weil/Unramified/HeckeGL` | 182 | 80 / 109 | 243 |
| 32 | Zero term and mixed model of the Weil representation: slices and θ as a sum of slices | `Lib/Weil/MixedModel/ZeroTerm` | 161 | 77 / 87 | 9 |
| 33 | Polar coordinates on ℂ^κ, Cartan decomposition of rank-one unitary group, invariant measur... | `Lib/DiscreteSeries/Bruhat/ComplexPlace` | 160 | 98 / 106 | 68 |
| 34 | Chain rule and exponential functional equation for formal power series; Legendre's formula | `Lib/General/Algebra/IntegralPowerSeries` | 160 | 28 / 36 | 24 |
| 35 | Sah's lemma, by which cocycles vanishing at an element that acts by a scalar 'ζ' with 'ζ -... | `New/Congruences/Selmer/SelmerData` | 160 | 97 / 133 | 8 |
| 36 | Witt's extension theorem for hermitian forms and unimodular hermitian lattices; Iwasawa de... | `Lib/Adelic/Witt/IwasawaDecomposition` | 154 | 46 / 65 | 11 |
| 37 | Growth of theta kernels and convergence of theta lifts | `Lib/Weil/DualPair/ThetaLiftConvergence` | 150 | 49 / 67 | 16 |
| 38 | Siegel's lemma over number fields (Bombieri–Vaaler) | `New/Spanning/RemainingTerms/SiegelLemma` | 138 | 56 / 72 | 23 |
| 39 | An upper bound for Hua's determinant integral | `Lib/General/Analysis/HolomorphicIntegrals` | 136 | 40 / 54 | 74 |
| 40 | Decomposition of primes in 'ℚ(√-d)' and elements of prime-power norm at split primes | `Lib/CM/FormalGroup/PrimeNotation` | 134 | 80 / 86 | 51 |
| 41 | Joint harmonics and global theta lifts between discrete series types | `Lib/Weil/Lift` | 134 | 86 / 105 | 211 |
| 42 | The parts of Galois cohomology in degrees ≤ 2 listed above, namely cup products, Hilbert 9... | `Lib/ClassField/GaloisCohomology/KummerCyclicClasses` | 120 | 80 / 107 | 19 |
| 43 | Type A₀ Hecke characters and extension of a CM field's quadratic character | `Lib/ClassField/Global/CMSplittingCharacters` | 119 | 66 / 77 | 24 |
| 44 | The Ax–Sen–Tate theorem and Tate's vanishing of the invariants of C_p(i) | `Lib/PadicHodge/TateSen` | 114 | 51 / 66 | 50 |
| 45 | Addition formula and Weierstrass equation for CM theta functions; monomials span the theta... | `Lib/CM/Sigma/ThetaSections` | 113 | 107 / 170 | 8 |
| 46 | Green's characters of GL_n(F_q) and the parabolic-induction ring | `Lib/LocalGL/Green/TauFunctions` | 112 | 91 / 135 | 26 |
| 47 | Convolution over real points, cusp kernels, the Petersson product and Poincaré series proj... | `Lib/Adelic/AutomorphicForms/RealConvolution` | 106 | 62 / 72 | 7 |
| 48 | Flensted-Jensen's function c_λ on U(p,q), classically the coefficient of the lowest K-type... | `Lib/DiscreteSeries/FlenstedJensen/PsiKTypes` | 101 | 47 / 62 | 27 |
| 49 | Hecke algebra of a pair acting by correspondences on the base of a tower | `Lib/Shimura/HeckeTower/Model` | 98 | 100 / 139 | 9 |
| 50 | Elementary facts on power series; the induction is that of the functional equation of a Lu... | `Lib/CM/FormalGroup/IntegralParameter` | 96 | 84 / 91 | 23 |
| 51 | Volume of U(n), polynomial volume growth of U(J) | `Lib/DiscreteSeries/Haar/TotalMass` | 87 | 46 / 61 | 20 |
| 52 | Taylor–Wiles freeness at auxiliary primes, up to the orders of the stabilisers | `Lib/GaloisRep/TaylorWiles` | 78 | 120 / 160 | 14 |
| 53 | Weyl character formula for U(n) and products of unitary groups | `Lib/DiscreteSeries/Character/WeylCharacterFormula` | 77 | 111 / 127 | 26 |
| 54 | Dual of a Weyl module by Jacobi's complementary minors, and the Cartan component | `Lib/GLn/Dual` | 77 | 129 / 171 | 50 |
| 55 | Seesaw identity for periods of theta lifts | `Lib/Weil/Seesaw` | 73 | 70 / 77 | 12 |
| 56 | Witt's theorem for the hermitian form of a space, in matrix form | `Lib/Adelic/Unitary/RationalPoints` | 71 | 27 / 31 | 3 |
| 57 | Finite dimension of spaces of algebraic modular forms and the Hecke eigenforms spanning th... | `Lib/Adelic/AutomorphicForms/HeckeEigenforms` | 68 | 49 / 59 | 8 |
| 58 | Landherr's Hasse principle for hermitian forms | `Lib/Adelic/Landherr` | 67 | 40 / 44 | 187 |
| 59 | The Weyl module over 'ℤ' as a direct summand as a ℤ-module of a tensor product of exterior... | `Lib/GLn/SchurModule/TensorModel` | 65 | 24 / 31 | 2 |
| 60 | Stone–Weierstrass for monoids of functions; Fourier inversion on compact quotients; Fourie... | `Lib/General/Analysis/FourierTransforms` | 64 | 30 / 51 | 511 |
| 61 | Extension of embeddings of countable rings into ℂ, Zariski generic members and Galois/étal... | `Lib/General/Geometry/GaloisCovers` | 64 | 49 / 66 | 48 |
| 62 | Bloch–Kato finite local condition, rank formula | `Lib/PadicHodge/BlochKato` | 63 | 107 / 131 | 48 |
| 63 | The coefficient of the highest vector of a holomorphic discrete series representation and ... | `Lib/DiscreteSeries/Holomorphic/HighestVectorExtension` | 61 | 93 / 114 | 67 |
| 64 | The second logarithmic derivative of a theta function is a Weierstrass function up to a co... | `Lib/CM/Integrality/LogTheta` | 59 | 65 / 70 | 19 |
| 65 | The formal group law of a Weierstrass curve has integral coefficients | `Lib/CM/Integrality/LogTheta` | 59 | 65 / 70 | 19 |
| 66 | Flat base change in functor cohomology; base change of algebras is left adjoint to restric... | `Lib/General/Algebra/CohomologyBaseChange` | 57 | 38 / 42 | 12 |
| 67 | Q-binomial theorem over subspaces of a finite vector space; bialternant formula for Schur ... | `Lib/General/Combinatorics` | 55 | 38 / 47 | 22 |
| 68 | Self-dual lattices of finite points: duality of intersection and projection, Witt conjugac... | `Lib/Weil/Periods/PointLattice` | 55 | 67 / 76 | 6 |
| 69 | The invariant measure 'dY / dT' on tuples of vectors with a given Gram matrix | `Lib/DiscreteSeries/Haar/GramPolar` | 54 | 32 / 46 | 23 |
| 70 | Harmonic highest vectors for (U(p,q), U(n)) give holomorphic vectors | `Lib/Weil/DualPair/HolomorphicData` | 53 | 33 / 37 | 8 |
| 71 | Mean value property of holomorphic functions; entire function determined by its Taylor ser... | `Lib/General/Analysis/MeanValueAndTaylor` | 51 | 22 / 38 | 7 |
| 72 | Weak approximation for unitary groups | `Lib/Adelic/Unitary/WeakApproximation` | 48 | 36 / 42 | 32 |
| 73 | Gauss sums of a character of the determinant over matrix rings | `Lib/Weil/TameGaussSum` | 48 | 35 / 61 | 3 |
| 74 | Algebraic modular forms as functions on the adelic group | `Lib/Adelic/AutomorphicForms/AutomorphicAsAlgebraic` | 47 | 29 / 40 | 7 |
| 75 | Descent of torsion étale cohomology along v-covers, with excision, transfer and limits | `Lib/Cohomology/Etale/FilteredLimits` | 46 | 75 / 108 | 137 |
| 76 | Tilting and untilting for products of perfectoid valuation rings over O_C | `Lib/PadicComparison/Descent/TestCovers` | 45 | 62 / 65 | 127 |
| 77 | Characters with finite image on inertia are potentially crystalline of weight 0 | `Lib/PadicHodge/Characters` | 44 | 101 / 111 | 25 |
| 78 | Amitsur's theorem that integral characteristic polynomials on a spanning set give them on ... | `Lib/General/LinearAlgebra/Eigenvalues` | 41 | 60 / 63 | 747 |
| 79 | Singular forms are governed by their coefficients at unimodular indices | `Lib/SiegelWeil/SingularForms/UnimodularCoefficients` | 41 | 100 / 127 | 119 |
| 80 | Lattices stable under '𝓞 K' are the multiples of fractional ideals | `Lib/CM/GoodReduction` | 40 | 100 / 143 | 54 |
| 81 | Siegel units | `Lib/CM/GoodReduction` | 40 | 100 / 143 | 54 |
| 82 | Global class field theory, comprising Albert–Brauer–Hasse–Noether, reciprocity, existence ... | `Lib/ClassField/Global/AlbertBrauerHasseNoether` | 40 | 58 / 69 | 18 |
| 83 | Hilbert ramification theory for infinite Galois extensions, here for local fields | `Lib/ClassField/Places/LocalFields` | 40 | 58 / 81 | 46 |
| 84 | The unramified theta correspondence for GL_n, stated for operators | `Lib/Weil/Unramified/HeckeTransfer` | 38 | 44 / 50 | 18 |
| 85 | The elements of a group algebra that keep the vectors fixed by a subgroup, and their actio... | `Lib/Adelic/TraceFormula/LevelAlgebra` | 36 | 32 / 34 | 16 |
| 86 | The values of characters of type A₀ | `Lib/ClassField/HeckeCharacter/AlgebraicValues` | 36 | 45 / 68 | 6 |
| 87 | Potentially crystalline representations, Hodge–Tate weights and Weil–Deligne Frobenius | `Lib/PadicHodge/Crystalline/Regularity` | 33 | 42 / 51 | 7 |
| 88 | The passage between the Fock model of the Weil representation and classical theta function... | `Lib/Weil/Construction/ThetaDictionary` | 33 | 108 / 127 | 24 |
| 89 | Bargmann–Fock model of the harmonic (oscillator) representation of U(p,q) | `Lib/Weil/Fock/OscillatorPair` | 33 | 59 / 75 | 90 |
| 90 | Grunwald–Wang theorem in prime exponent | `Lib/ClassField/Grunwald` | 32 | 73 / 99 | 59 |
| 91 | Dirichlet's S-unit theorem and an explicit class number bound from Minkowski's bound | `Lib/General/NumberTheory/SUnitsAndClassNumber` | 32 | 20 / 31 | 52 |
| 92 | The contravariant form on Weyl's lattice, the Fischer product, and irreducibility under U(... | `Lib/GLn/SchurModule/SchurNorm` | 31 | 31 / 43 | 30 |
| 93 | The Weber invariants of discriminant '-d' with 'd ≡ 7 mod 8' are integral | `Lib/CM/Integrality/TorsionValues` | 30 | 50 / 54 | 8 |
| 94 | The integrality of Siegel functions at torsion points | `Lib/CM/Integrality/TorsionValues` | 30 | 50 / 54 | 8 |
| 95 | Leray–Hirsch theorem that a local basis of cohomology classes is a global basis | `Lib/Cohomology/LerayHirsch` | 30 | 48 / 57 | 23 |
| 96 | Derived completeness for a principal ideal, covering Nakayama, finiteness and completed ba... | `Lib/PadicComparison/Completion` | 30 | 65 / 74 | 14 |
| 97 | The shape of the theta correspondence of discrete series parameters | `Lib/DiscreteSeries/Theta/BlockRule` | 28 | 82 / 88 | 30 |
| 98 | The Cartan map has finite cokernel | `Lib/General/Algebra/CartanMap` | 28 | 64 / 72 | 37 |
| 99 | Almost acyclicity of the structure sheaf for the v-topology | `Lib/PadicComparison/Descent/AlmostDescent` | 27 | 57 / 64 | 374 |
| 100 | Gauss norms and Gauss's lemma for polynomials over the integral elements of ℚ̄_ℓ | `Lib/General/NumberTheory/GaussValuation` | 26 | 56 / 58 | 11 |
| 101 | Weighted Combinatorial Nullstellensatz with multiplicity over any field | `Lib/General/Algebra/MultivariatePolynomials` | 25 | 33 / 37 | 24 |
| 102 | Elementary facts on power series in characteristic 'p' | `Lib/General/Algebra/SeriesCongruences` | 25 | 40 / 42 | 41 |
| 103 | Elementary facts on formal power series with the topology of coefficientwise convergence | `Lib/General/Algebra/SeriesCongruences` | 25 | 40 / 42 | 41 |
| 104 | The sections of an ample line bundle on an abelian variety are spanned by theta functions | `Lib/Shimura/IntegralModel/UniversalFamily` | 24 | 87 / 116 | 36 |
| 105 | Fibre measures | `Lib/General/Measure/FibreMeasure` | 21 | 12 / 14 | 11 |
| 106 | Brauer lift is a virtual character; cuspidal times Steinberg is induced from a torus | `Lib/LocalGL/Green/CuspidalFunctions` | 21 | 71 / 95 | 46 |
| 107 | The transformation formula and the Mellin transform of the theta series of a Dirichlet cha... | `Lib/Analytic/DirichletTheta` | 20 | 45 / 95 | 12 |
| 108 | Künneth formula over a field for mod-ℓ étale cohomology, in Leray–Hirsch form | `Lib/Cohomology/ProjectiveLine/TiltedLineFormula` | 20 | 30 / 41 | 29 |
| 109 | Multiplication by 'π_p' on the formal group of a curve with complex multiplication is an e... | `Lib/CM/FormalGroup/FormalParameter` | 19 | 31 / 32 | 100 |
| 110 | Schur orthogonality for the theta group of a polarised complex torus | `Lib/Shimura/ThetaNormality/NormalGeneration` | 19 | 40 / 50 | 29 |
| 111 | A case of the surjectivity half of Serre's theorem on sections of powers of a projective e... | `Lib/General/Geometry/SerreTheorem` | 18 | 28 / 36 | 142 |
| 112 | Lowest K-type and Casimir value determine a discrete series coefficient, via analytic vect... | `Lib/DiscreteSeries/Rigidity/HighestVectorsAndFiltration` | 17 | 80 / 101 | 42 |
| 113 | Auerbach's lemma, here for a compact family of linear forms | `Lib/General/LinearAlgebra/MatrixNormBounds` | 17 | 8 / 9 | 8 |
| 114 | Faltings' toric towers and their Koszul complexes | `Lib/PadicComparison/ToricTower` | 17 | 90 / 102 | 75 |
| 115 | Critical Hecke L-values of CM fields as squared norms of theta lifts from U(1) | `Lib/SiegelWeil/RallisInner/SharpData` | 17 | 84 / 127 | 80 |
| 116 | The tower property for the constant term of a theta lift along an isotropic line | `Lib/SiegelWeil/Tower/LargeSideConstantTerm` | 17 | 73 / 103 | 250 |
| 117 | The fixed point formula in Hodge cohomology, with local terms computed by (Grothendieck sy... | `Lib/Cohomology/Hodge/FixedPointFormula` | 16 | 54 / 58 | 121 |
| 118 | Stickelberger's factorisation of Gauss sums and the Davenport–Hasse product relation | `Lib/Cyclotomic/Stickelberger` | 15 | 49 / 71 | 55 |
| 119 | Iwahori degrees, partial Hecke sums and Satake's formula | `Lib/LocalGL/Iwahori/HeckeDegrees` | 15 | 78 / 119 | 28 |
| 120 | Voronoi's congruence for twisted power sums and the trivial zeros of Dirichlet L-functions | `Lib/Cyclotomic/Voronoi` | 14 | 51 / 72 | 289 |
| 121 | The fibre measure of the Gram map on tuples of vectors, in terms of Haar measure of the un... | `Lib/DiscreteSeries/Bessel/FrameFibre` | 14 | 31 / 46 | 11 |
| 122 | Hilbert 90 for GL_n and norm surjectivity on units, cyclic action, congruence level | `Lib/GaloisRep/Hilbert90/TameActions` | 14 | 63 / 64 | 12 |
| 123 | Fourier coefficients of theta lifts as periods over stabilisers | `Lib/Weil/Periods/DescentVanishing` | 14 | 88 / 98 | 115 |
| 124 | The Schur algebra, and that group elements span it in degrees below the size of the field | `New/UpperBound/ElementaryDivisors/InvariantAverage` | 14 | 110 / 125 | 127 |
| 125 | Hecke L-functions with Euler product, continuation to s = 1, non-vanishing and prime densi... | `Lib/ClassField/HeckeL/ContinuationAtOne` | 13 | 54 / 57 | 81 |
| 126 | The unfolding trick and the integration formula in Iwasawa coordinates on a quotient by a ... | `Lib/Adelic/QuotientMeasure/IwasawaUnfolding` | 12 | 33 / 33 | 18 |
| 127 | Test functions with a deeper level at an auxiliary split place, by removing the components... | `Lib/Adelic/TraceFormula/OffPlace` | 12 | 8 / 10 | 4 |
| 128 | Cyclic base change of prime degree for definite unitary groups (weak lift, local matching) | `Lib/GaloisRep/BaseChange/PrimeDegreeTransfer` | 12 | 71 / 84 | 456 |
| 129 | Normal generation of sections on abelian varieties, kept under good reduction | `Lib/Shimura/ThetaNormality/RiemannRelation` | 12 | 47 / 82 | 28 |
| 130 | Riemann's theta relations | `Lib/Shimura/ThetaNormality/RiemannRelation` | 12 | 47 / 82 | 28 |
| 131 | Proper base change and invariance under extension of algebraically closed fields | `Lib/Cohomology/ProperBaseChange/Theorem` | 11 | 76 / 86 | 295 |
| 132 | The invariant measure 'dY / dT' on tuples of vectors with a given Gram matrix | `Lib/DiscreteSeries/Haar/GramFibre` | 11 | 29 / 29 | 17 |
| 133 | Local-global compatibility at tame level, away from ℓ and at ℓ | `Lib/GaloisRep/LocalGlobal/LabelCompatibility` | 11 | 31 / 32 | 174 |
| 134 | Galois action on CM theta functions and on the finite Weil representation | `Lib/Weil/DualPair/GaloisLaw` | 11 | 29 / 40 | 6 |
| 135 | Schrödinger and mixed models of the Weil representation and the action of parabolic subgro... | `Lib/Weil/MixedModel/ThetaInvariance` | 11 | 71 / 101 | 45 |
| 136 | Adelic Weil representation of a unitary group and the invariant theta functional | `Lib/Weil/MixedModel/ThetaInvariance` | 11 | 71 / 101 | 45 |
| 137 | Sum over the rational points of a majorant of a test function, bounded by a power of the h... | `Lib/Adelic/TraceFormula/KernelBound` | 10 | 20 / 23 | 16 |
| 138 | Bruhat decomposition of a unitary group on its big cell | `Lib/DiscreteSeries/Bruhat/BigCell` | 10 | 30 / 37 | 10 |
| 139 | The Gauss norm equals the supremum norm on the unit polydisc over an algebraically closed ... | `Lib/General/Algebra/SeriesBounds` | 10 | 34 / 34 | 22 |
| 140 | The integrality of the 'p'-adic exponential and logarithm on series of large enough valuat... | `Lib/General/Algebra/SeriesBounds` | 10 | 34 / 34 | 22 |
| 141 | The Satake parameters of unitary unramified representations of GL_N come in chains | `Lib/LocalGL/SphericalChainLemma` | 10 | 42 / 78 | 35 |
| 142 | Crystalline comparison for p-adic étale cohomology with good reduction | `Lib/PadicComparison/Crystalline/ComparisonMap` | 10 | 99 / 116 | 346 |
| 143 | The series of translates weighted by the coefficients of the vacuum | `Lib/SiegelWeil/UnramifiedSeries/RallisSeries` | 10 | 39 / 39 | 22 |
| 144 | The projective line formula for ℤ/ℓ coefficients, where the degree two class is the Chern ... | `Lib/Cohomology/ProjectiveLine/ConstantLineFormula` | 9 | 23 / 23 | 14 |
| 145 | A function obeying the trace identities is the trace of a representation (pseudocharacters... | `Lib/GaloisRep/Pseudocharacter/Pseudorepresentations` | 9 | 51 / 56 | 25 |
| 146 | Integral group-ring elements interpolating twisted Hecke L-values, with norm relations | `New/Congruences/Selmer/ClassSums` | 9 | 46 / 88 | 91 |
| 147 | The bound 'L(s, χ) ≪ log (N \/s\/)' near 're s = 1' and away from the pole | `Lib/Analytic/PrimeNumberTheorem/LFunctionGrowth` | 8 | 25 / 48 | 25 |
| 148 | The duplication formulas for theta and sigma functions | `Lib/CM/Integrality/Doubling` | 8 | 29 / 30 | 6 |
| 149 | Good reduction of the duplication map on the 'x'-coordinate of an elliptic curve | `Lib/CM/Integrality/Doubling` | 8 | 29 / 30 | 6 |
| 150 | Splitting characters of a CM extension, described through Hilbert's Theorem 90 | `Lib/ClassField/HeckeCharacter/SplittingCharacters` | 8 | 7 / 43 | 8 |
| 151 | Non-archimedean Stone–Weierstrass theorem for modules (localisation form) | `Lib/GaloisRep/WeightCongruence` | 8 | 62 / 79 | 67 |
| 152 | Density of algebraic vectors, congruences to supercuspidal types, and limits of eigensyste... | `Lib/GaloisRep/WeightCongruence` | 8 | 62 / 79 | 67 |
| 153 | Basis problem in the stable range, as a reproducing formula | `Lib/SiegelWeil/Reproduction` | 8 | 30 / 39 | 23 |
| 154 | Theta lift for a definite unitary pair as a class sum on algebraic modular forms | `Lib/Weil/CompactLift/DefiniteThetaLift` | 8 | 23 / 35 | 16 |
| 155 | An isogeny of elliptic curves with good reduction acts on the formal groups by an integral... | `Lib/CM/Integrality/IsogenyIntegrality` | 7 | 6 / 7 | 4 |
| 156 | Chebotarev's density theorem, existence form | `Lib/ClassField/Global/Chebotarev` | 7 | 2 / 2 | 2 |
| 157 | Kolyvagin's derivative classes of the Euler system of Gauss sums | `Lib/Cyclotomic/Kolyvagin/DerivativeCocycles` | 7 | 74 / 84 | 82 |
| 158 | Theta correspondence of discrete series for real unitary dual pairs, with joint harmonics | `Lib/DiscreteSeries/Theta/LocalCorrespondence` | 7 | 64 / 75 | 77 |
| 159 | Exponents, U-operators and spherical vectors at pro-p Iwahori level | `Lib/LocalGL/Iwahori/SphericalExponents` | 7 | 90 / 131 | 80 |
| 160 | Homomorphisms and line bundles of abelian schemes extend from the generic fibre | `Lib/Shimura/ArcExtension` | 7 | 49 / 217 | 31 |
| 161 | The class number of an imaginary quadratic field of prime discriminant is odd | `Lib/CM/ChowlaSelberg` | 6 | 59 / 113 | 208 |
| 162 | The Dedekind zeta function of a quadratic field is the product of the Riemann zeta functio... | `Lib/CM/ChowlaSelberg` | 6 | 59 / 113 | 208 |
| 163 | The formula of Lerch and of Chowla and Selberg for the geometric mean of area · \/disc\/^(... | `Lib/CM/ChowlaSelberg` | 6 | 59 / 113 | 208 |
| 164 | The main theorem of complex multiplication for elliptic curves, without the reciprocity la... | `Lib/CM/ChowlaSelberg` | 6 | 59 / 113 | 208 |
| 165 | Selmer module with O/a coefficients is the a-torsion of the Selmer module with Frac(O)/O c... | `Lib/GaloisRep/Main/DivisibleSelmerModules` | 6 | 16 / 16 | 4 |
| 166 | Shintani lifting of characters of GL_n(F_q) to an extension field, with the lift identifie... | `Lib/LocalGL/Shintani/LiftingGreenCharacters` | 6 | 56 / 76 | 65 |
| 167 | Comparison of cohomology theories by duality, via a diagonal kernel on products of P¹ | `Lib/PadicComparison/Duality/GoodPairs` | 6 | 52 / 56 | 122 |
| 168 | Factorisation through an isogeny, and quasi-finite surjective homomorphisms of abelian sch... | `Lib/Shimura/AbelianScheme/IsogenyFlatness` | 6 | 16 / 17 | 29 |
| 169 | Kneser's neighbours | `Lib/SiegelWeil/NeighbourLattices` | 6 | 51 / 62 | 22 |
| 170 | A local density bound for hermitian forms | `Lib/SiegelWeil/OneVector/StandardQuadrics` | 6 | 11 / 12 | 35 |
| 171 | Integral expansions of theta functions of CM elliptic curves, at ordinary primes 'p ≥ 5' | `Lib/CM/Integrality/IntegralSections` | 5 | 55 / 67 | 35 |
| 172 | For a lattice with complex multiplication, the value of the Siegel function at a torsion p... | `Lib/CM/Integrality/IntegralSections` | 5 | 55 / 67 | 35 |
| 173 | Smooth base change, with restriction to the generic fibre bijective on cohomology | `Lib/Cohomology/SmoothBaseChange` | 5 | 17 / 19 | 137 |
| 174 | The Hodge-Tate cocharacter lies in the algebraic monodromy group | `Lib/GaloisRep/Main/CuspidalTypes` | 5 | 39 / 45 | 27 |
| 175 | Length of a matrix kernel modulo 'a' over a discrete valuation ring via maximal minors | `Lib/General/Algebra/SharpMinors` | 5 | 21 / 24 | 20 |
| 176 | The index of a product of subgroups in a finite product of groups is the product of the in... | `Lib/General/Groups/IndexOfProduct` | 5 | 1 / 1 | 5 |
| 177 | Finiteness and Galois continuity of p-adic étale cohomology | `Lib/PadicComparison/Primitive/ComparisonTheorem` | 5 | 33 / 37 | 51 |
| 178 | Siegel's formula for representing a number by a hermitian form | `Lib/SiegelWeil/OneVector/SiegelClassSum` | 5 | 91 / 109 | 90 |
| 179 | Mass formula for unimodular hermitian lattices, as the ratio of consecutive masses | `Lib/SiegelWeil/OneVector/SiegelClassSum` | 5 | 91 / 109 | 90 |
| 180 | Analytic continuation and functional equation of Hecke 'L'-functions | `Lib/SiegelWeil/Tower/FunctionalEquation` | 5 | 35 / 51 | 65 |
| 181 | Theta functions for a sublattice are spanned by translates of the theta function of a prin... | `Lib/Weil/Construction/FourierInversion` | 5 | 44 / 49 | 32 |
| 182 | The existence of the ℓ-adic avatar of an algebraic Hecke character and its local behaviour | `Lib/ClassField/Avatar/LocalGlobalCompatibility` | 4 | 14 / 25 | 30 |
| 183 | Siegel's argument that a cusp form is large only away from the cusps | `Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp` | 4 | 59 / 71 | 61 |
| 184 | Branching GL(n+1) to GL(n): leading-row fillings map the smaller Weyl module into the larg... | `Lib/GLn/SchurModule/LeadingRows` | 4 | 44 / 59 | 35 |
| 185 | The standard basis theorem for Schur (dual Weyl) modules over any ring, with their charact... | `Lib/GLn/SchurModule/MinorBasis` | 4 | 90 / 102 | 149 |
| 186 | Galois reps for eigenforms on odd-rank definite unitary groups over stably unramified CM f... | `Lib/GaloisRep/Main/OddRank` | 4 | 30 / 34 | 32,974 |
| 187 | The primitive comparison theorem and the period isomorphism | `Lib/PadicComparison/HodgeTate/PeriodMap` | 4 | 24 / 29 | 28 |
| 188 | The Hodge–Tate map from Hodge cohomology to p-adic étale cohomology | `Lib/PadicComparison/HodgeTate/PeriodMap` | 4 | 24 / 29 | 28 |
| 189 | Dwork's trick, giving an integral crystalline comparison with a uniform denominator | `Lib/PadicHodge/RadiusLemma` | 4 | 54 / 68 | 41 |
| 190 | Descent of invariant distributions to a slice, after Harish-Chandra | `Lib/Adelic/TraceFormula/FibreIntegral` | 3 | 61 / 87 | 44 |
| 191 | The symmetry of the zeros, a consequence of the functional equation for Dirichlet L-functi... | `Lib/Analytic/ZeroSymmetry` | 3 | 4 / 4 | 81 |
| 192 | Stickelberger annihilation and the Kolyvagin–Rubin bound for odd twisted components | `Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds` | 3 | 90 / 101 | 158 |
| 193 | Discrete series character on the compact Cartan via orbital integrals, and formal degree | `Lib/DiscreteSeries/Character/FormalDegree` | 3 | 53 / 58 | 455 |
| 194 | Congruence relation for the crystalline Frobenius | `Lib/PadicComparison/CrystallineFrobenius` | 3 | 42 / 42 | 476 |
| 195 | Limits of crystalline representations with bounded weights are crystalline | `Lib/PadicHodge/Limit/TraceLimit` | 3 | 58 / 67 | 42 |
| 196 | Siegel–Weil formula in the convergent range for unitary groups over CM fields | `Lib/SiegelWeil/Formula/WeilRange` | 3 | 51 / 71 | 134 |
| 197 | Reduction theory: existence of Siegel sets for unitary groups | `Lib/SiegelWeil/Formula/WeilRange` | 3 | 51 / 71 | 134 |
| 198 | Behrend's construction for several equations at once | `New/Reduction/Data/Existence` | 3 | 108 / 142 | 287 |
| 199 | Integral over Λ\(R×G) computed over R×(Λ\G) or (Λ\R)×G, independent of cutoff | `Lib/Adelic/QuotientMeasure/MovingTheQuotient` | 2 | 3 / 3 | 1 |
| 200 | The Pólya–Vinogradov inequality for sums of a non-principal Dirichlet character | `Lib/Analytic/PolyaVinogradov` | 2 | 25 / 39 | 58 |
| 201 | The classical zero-free region, in the crude form with a power of the logarithm that the 3... | `Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion` | 2 | 7 / 14 | 39 |
| 202 | Primes congruent to '1' modulo 'M ^ k' with logarithm in a prescribed window | `Lib/Analytic/Primes` | 2 | 27 / 63 | 110 |
| 203 | The inseparable degree of the reduction of an isogeny is at most its degree | `Lib/CM/FormalGroup/InseparableDegree` | 2 | 36 / 46 | 22 |
| 204 | Coefficients of integrable discrete series are cusp forms | `Lib/DiscreteSeries/CuspKernel` | 2 | 32 / 39 | 119 |
| 205 | Theta lift to larger rank, the step that reduces even rank to odd rank | `Lib/GaloisRep/Main/ThetaLift` | 2 | 35 / 62 | 46 |
| 206 | Kisin lattice (Breuil–Kisin module) of a crystalline lattice | `Lib/PadicHodge/Kisin/PeriodMatrixFrame` | 2 | 37 / 40 | 98 |
| 207 | Smooth proper reduction gives unramified ℓ-adic cohomology, and Frobenius relations pass t... | `Lib/Shimura/CongruenceRelation/EichlerShimura` | 2 | 10 / 14 | 18 |
| 208 | Appell–Humbert theorem, a step in the complex uniformisation of PEL abelian varieties | `Lib/Shimura/Uniformisation/AppellHumbert` | 2 | 18 / 62 | 41 |
| 209 | Bounds for local densities of hermitian forms by Gauss sums, part of Siegel's formula for ... | `Lib/SiegelWeil/OneVector/ClassGaussSums` | 2 | 12 / 13 | 6 |
| 210 | Prime number theorem in arithmetic progressions with an error term that saves every power ... | `New/Reduction/Zeros/PrimeNumberTheorem` | 2 | 15 / 38 | 28 |
| 211 | Invariant distributions on coprime-factor classes kill test functions cuspidal at a split ... | `Lib/Adelic/TraceFormula/CoprimeFactors` | 1 | 81 / 91 | 157 |
| 212 | Traces of A^l T⁺^m at the line-stabiliser level determine the trace of A at maximal level ... | `Lib/Adelic/TraceFormula/LevelCut` | 1 | 47 / 57 | 197 |
| 213 | Witt's extension theorem for hermitian forms, here in a smooth local form for isotropic ve... | `Lib/Adelic/Witt/SmoothWitt` | 1 | 4 / 4 | 6 |
| 214 | Landau's lemma on Dirichlet integrals of one sign | `Lib/Analytic/Landau` | 1 | 14 / 31 | 40 |
| 215 | The passage from a zero-free region to the error term of the prime number theorem | `Lib/Analytic/PrimeNumberTheorem/Tauberian` | 1 | 15 / 50 | 21 |
| 216 | Zero density for quadratic twists by mean values over real characters | `Lib/Analytic/QuadraticTwist` | 1 | 63 / 83 | 234 |
| 217 | Lattices with complex multiplication by '𝓞_K' up to homothety correspond to the ideal clas... | `Lib/CM/FiniteLattices` | 1 | 15 / 15 | 15 |
| 218 | Kronecker's first limit formula | `Lib/CM/KroneckerLimit` | 1 | 38 / 55 | 130 |
| 219 | Hodge–Tate images of point classes are non-zero and detect degrees of zero-cycles | `Lib/Cohomology/PointClass/LinearIndependence` | 1 | 30 / 50 | 363 |
| 220 | Half of the holomorphic Lefschetz (Woods Hole) formula for h-forms and correspondences | `Lib/Cohomology/WoodsHole` | 1 | 7 / 9 | 877 |
| 221 | The constant difference of the centred Casimir elements of the two groups of an oscillator... | `Lib/DiscreteSeries/Theta/CasimirComparison` | 1 | 47 / 50 | 17 |
| 222 | Rank n and characteristic polynomials from Frobenius polynomial relations | `Lib/GaloisRep/KillingPolynomials` | 1 | 35 / 36 | 74 |
| 223 | Pointwise step of the Eichler–Shimura congruence relation for GU(1,n−1) at a split place | `Lib/Shimura/CongruenceRelation/HeckeNeighbours` | 1 | 78 / 100 | 80 |
| 224 | Deformations of the PEL object have at most n - 1 parameters, where n is the size of the i... | `Lib/Shimura/Deformation/TangentBound` | 1 | 84 / 129 | 192 |
| 225 | Galois representation cut out of cohomology by a Hecke eigensystem, and the Eichler-Shimur... | `Lib/Shimura/Eigenspace` | 1 | 26 / 37 | 13,708 |
| 226 | Good reduction of unitary PEL abelian varieties, in analytic form without toric degenerati... | `Lib/Shimura/GoodReduction/MultiplicativeNorm` | 1 | 86 / 127 | 205 |
| 227 | Integral Kuga–Sato models for GU(1,n−1) with level covers and the congruence relation | `Lib/Shimura/IntegralModel/TowerExistence` | 1 | 34 / 35 | 440 |
| 228 | Moduli of abelian varieties by theta values via theta-null embedding and universal family | `Lib/Shimura/ThetaModuli/UniversalFamily` | 1 | 44 / 44 | 1,784 |
| 229 | Simple trace formula on a definite group, with vanishing non-elliptic terms | `Lib/Shimura/TraceFormula/MarkedDefiniteSums` | 1 | 87 / 99 | 100 |
| 230 | Transfer of eigensystems between unitary inner forms differing at a real place | `Lib/Shimura/Transfer/WeightOccurs` | 1 | 61 / 79 | 268 |
| 231 | Bounds for local densities of hermitian forms by Gauss sums, part of Siegel's formula for ... | `Lib/SiegelWeil/OneVector/SemilocalDensityBounds` | 1 | 7 / 10 | 22 |
| 232 | The Iwasawa decomposition of an unramified unitary group | `Lib/Weil/Periods/GradedLattice` | 1 | 41 / 51 | 41 |
| 233 | There are finitely many lattices between two given ones, and a lattice is determined by it... | `Lib/Weil/Periods/LatticeBounds` | 1 | 14 / 17 | 27 |
| 234 | The passage from the half-plane to the critical line by the functional equation | `New/Main` | 1 | 4 / 7 | 8 |
| 235 | Smoothness and Schur's orthogonality relations for vectors of a discrete series representa... | `New/Spanning/Bessel/SchurBound` | 1 | 15 / 22 | 45 |

## After Codex's batch 7 fixes (2 December 2026)

Review C18: the earlier text said the export holds only what `riemannHypothesis` reaches (corrected above; it has five roots), and the tool joined its three inputs by name without complaint. The tool now stops on an untrustworthy join. Rerun under the receipt wrapper on the same inputs (the `INDEX.md` table from the copy in `codex-lane/sernau-docs/`, since `C:/sernau` has been deleted): it did not stop, and **the output is byte for byte the earlier one** (`a3149da94e5b9412…`), so no number here moves. Receipt: `results/background-load-batch7.receipt.json`.
