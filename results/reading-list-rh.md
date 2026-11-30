# Reading list for `riemannHypothesis`

Made by `tools/reading_list.py` (its docstring has the rules). Index `5a4ed377f5628622...`.

**These are the definitions to read to trust what the statement SAYS. This does not check any proof, and it does not say the definitions are right.**

| | |
|---|---|
| Declarations to read | **2,448** |
| By kind | axiom 2, def 2,064, inductive 357, opaque 22, quot 3 |
| Name prefixes | 525 |
| Theorems met and not entered | 1,893 |
| Longest shortest route to the top | 22 hops |
| Names used but not defined in the export | 0 |

An inductive block counts once, under its first type.

## What this shows, and what it does not

- **2,448 declarations, against 1,468,390 that the whole proof needs**
  ([stage4-reductor-first.md](stage4-reductor-first.md)). Everything on the list is also in that
  larger set.
- **Nothing on the list carries one of the project's large name prefixes** (`GlobalTheory`,
  `Formalism`, `GroundTheory` and the rest). Where a private or auto-scoped name says which
  module it is from (63 names), it is Mathlib's. That fits a statement written in Mathlib's own
  terms. It is a reading of names, not a check of which library each declaration came from.
- The two axioms met are `Classical.choice` and `Quot.sound`. `propext` is not on the list: the
  statement's definitions do not need it by name; the proof does.
- The 22 `opaque` entries are `wrapped...` constants, the pattern behind Mathlib's
  `irreducible_def`. Their type names the underlying `definition...` constant, which is on the
  list, so read that one.
- Some entries (`Lean.Syntax` and its neighbours) are there because they appear in a type or a
  definition body, not because a mathematician would read them.
- 2,448 is an upper bound under these rules, not the smallest possible list (see LIMITS in the
  tool). No second method was run on the real data; the rules were checked against an
  independent walk on small fixtures (`tests/check_reading_list.py`), by the same author.

## The 50 nearest

Hops from the top; ties in alphabetical order.

| Hops | Kind | Name |
|---|---|---|
| 1 | def | `RiemannHypothesis` |
| 2 | inductive | `Complex` |
| 2 | def | `Complex.instAdd` |
| 2 | def | `Complex.instMul` |
| 2 | def | `Complex.instNatCast` |
| 2 | def | `Complex.instNeg` |
| 2 | def | `Complex.instOne` |
| 2 | def | `Complex.instZero` |
| 2 | def | `Complex.re` |
| 2 | def | `DivInvMonoid.toDiv` |
| 2 | inductive | `Eq` |
| 2 | inductive | `Exists` |
| 2 | def | `HAdd.hAdd` |
| 2 | def | `HDiv.hDiv` |
| 2 | def | `HMul.hMul` |
| 2 | inductive | `Nat` |
| 2 | def | `Nat.cast` |
| 2 | def | `Ne` |
| 2 | def | `Neg.neg` |
| 2 | def | `Not` |
| 2 | def | `OfNat.ofNat` |
| 2 | def | `One.toOfNat1` |
| 2 | inductive | `Real` |
| 2 | def | `Real.instDivInvMonoid` |
| 2 | def | `Real.instNatCast` |
| 2 | def | `Real.instOne` |
| 2 | def | `Zero.toOfNat0` |
| 2 | def | `instHAdd` |
| 2 | def | `instHDiv` |
| 2 | def | `instHMul` |
| 2 | def | `instOfNatAtLeastTwo` |
| 2 | def | `riemannZeta` |
| 3 | inductive | `Add` |
| 3 | def | `Add.add` |
| 3 | def | `AddCommGroup.toAddGroup` |
| 3 | def | `AddCommGroup.toDivisionAddCommMonoid` |
| 3 | def | `AddSubgroup.zmultiples` |
| 3 | def | `CauSeq.Completion.Cauchy` |
| 3 | def | `CauSeq.Completion.instNatCastCauchy` |
| 3 | def | `Complex.im` |
| 3 | def | `Complex.mulAux` |
| 3 | def | `Complex.ofReal` |
| 3 | inductive | `Div` |
| 3 | def | `Div.div` |
| 3 | inductive | `DivInvMonoid` |
| 3 | def | `DivInvMonoid.div'` |
| 3 | def | `DivisionRing.toRing` |
| 3 | inductive | `False` |
| 3 | inductive | `HAdd` |
| 3 | inductive | `HDiv` |

## The whole list, by name prefix

The prefix is the first part of the name. **Names only, not modules**: a prefix does not say which library or file a declaration came from.

| Prefix | Count |
|---|---|
| `MeasureTheory` | 129 |
| `Real` | 87 |
| `Nat` | 82 |
| `List` | 59 |
| `Set` | 58 |
| `Filter` | 56 |
| `Complex` | 53 |
| `ENNReal` | 49 |
| `Rat` | 49 |
| `Function` | 43 |
| `Int` | 43 |
| `Pi` | 37 |
| `CauSeq` | 32 |
| `NNReal` | 32 |
| `WithTop` | 31 |
| `Equiv` | 30 |
| `Finsupp` | 26 |
| `TopologicalSpace` | 22 |
| `Cardinal` | 21 |
| `Multiset` | 18 |
| `OrderDual` | 18 |
| `Quotient` | 17 |
| `_private` | 17 |
| `Finset` | 16 |
| `Module` | 16 |
| `LinearMap` | 15 |
| `AddSubgroup` | 14 |
| `DivisionRing` | 14 |
| `AddOpposite` | 12 |
| `LinearOrder` | 12 |
| `PseudoMetricSpace` | 12 |
| `UniformSpace` | 12 |
| `BooleanAlgebra` | 11 |
| `Field` | 11 |
| `Lean` | 11 |
| `Quot` | 11 |
| `Classical` | 10 |
| `DivInvMonoid` | 10 |
| `Fin` | 10 |
| `Option` | 10 |
| `PiLp` | 10 |
| `SubNegMonoid` | 10 |
| `WithLp` | 10 |
| `AddGroupWithOne` | 9 |
| `ByteArray` | 9 |
| `DivisionSemiring` | 9 |
| `LinearEquiv` | 9 |
| `RingHom` | 9 |
| `Subtype` | 9 |
| `WeakFEPair` | 9 |
| `AddMonoid` | 8 |
| `Bool` | 8 |
| `CompleteLattice` | 8 |
| `CompleteLinearOrder` | 8 |
| `ConditionallyCompleteLinearOrder` | 8 |
| `ContinuousLinearMap` | 8 |
| `GaloisCoinsertion` | 8 |
| `MeasurableSpace` | 8 |
| `Monoid` | 8 |
| `QuotientAddGroup` | 8 |
| `Ring` | 8 |
| `Semifield` | 8 |
| `Semiring` | 8 |
| `AddSubmonoid` | 7 |
| `Bornology` | 7 |
| `CompleteBooleanAlgebra` | 7 |
| `GroupWithZero` | 7 |
| `RCLike` | 7 |
| `SeminormedAddGroup` | 7 |
| `String` | 7 |
| `Submodule` | 7 |
| `Trunc` | 7 |
| `WellFounded` | 7 |
| `AddMonoidWithOne` | 6 |
| `Array` | 6 |
| `Asymptotics` | 6 |
| `Fintype` | 6 |
| `FloorRing` | 6 |
| `GeneralizedBooleanAlgebra` | 6 |
| `Lattice` | 6 |
| `LinearIsometryEquiv` | 6 |
| `NNRat` | 6 |
| `NonAssocSemiring` | 6 |
| `Nonneg` | 6 |
| `NormedAddCommGroup` | 6 |
| `NormedField` | 6 |
| `Prod` | 6 |
| `PseudoEMetricSpace` | 6 |
| `RelIso` | 6 |
| `SeminormedAddCommGroup` | 6 |
| `AddAction` | 5 |
| `AddCon` | 5 |
| `AddMonoidHom` | 5 |
| `AddSubgroupClass` | 5 |
| `Algebra` | 5 |
| `ConditionallyCompleteLattice` | 5 |
| `Eq` | 5 |
| `HurwitzZeta` | 5 |
| `InnerProductSpace` | 5 |
| `MonoidWithZeroHom` | 5 |
| `NonUnitalNonAssocSemiring` | 5 |
| `NonUnitalSeminormedRing` | 5 |
| `NormedAddGroup` | 5 |
| `NormedRing` | 5 |
| `Order` | 5 |
| `OrderIso` | 5 |
| `OrthonormalBasis` | 5 |
| `Preorder` | 5 |
| `RingEquiv` | 5 |
| `SemilatticeInf` | 5 |
| `SemilatticeSup` | 5 |
| `SeminormedRing` | 5 |
| `SetRel` | 5 |
| `SummationFilter` | 5 |
| `WithBot` | 5 |
| `definition` | 5 |
| `wrapped` | 5 |
| `AddCommGroup` | 4 |
| `AddCommMonoid` | 4 |
| `AddGroupNorm` | 4 |
| `AddGroupSeminorm` | 4 |
| `BitVec` | 4 |
| `CommGroupWithZero` | 4 |
| `CommRing` | 4 |
| `CommSemiring` | 4 |
| `ConditionallyCompletePartialOrder` | 4 |
| `DistribMulAction` | 4 |
| `ENat` | 4 |
| `GeneralizedHeytingAlgebra` | 4 |
| `MonoidHom` | 4 |
| `MonoidWithZero` | 4 |
| `MulActionWithZero` | 4 |
| `MulHom` | 4 |
| `MulZeroOneClass` | 4 |
| `NSMul` | 4 |
| `NonUnitalNonAssocRing` | 4 |
| `NonUnitalRingHom` | 4 |
| `NormedAlgebra` | 4 |
| `NormedSpace` | 4 |
| `One` | 4 |
| `PSigma` | 4 |
| `PartialOrder` | 4 |
| `Prop` | 4 |
| `Sum` | 4 |
| `UInt32` | 4 |
| `ZSMul` | 4 |
| `Zero` | 4 |
| `instAddMonoidWithOneENat` | 4 |
| `Add` | 3 |
| `AddCommMonoidWithOne` | 3 |
| `AddCommSemigroup` | 3 |
| `AddEquiv` | 3 |
| `AddGroup` | 3 |
| `AddMemClass` | 3 |
| `AddSubmonoidClass` | 3 |
| `AddZero` | 3 |
| `BoundedOrder` | 3 |
| `ChainCompletePartialOrder` | 3 |
| `CommMonoidWithZero` | 3 |
| `CommSemigroup` | 3 |
| `CompleteSemilatticeInf` | 3 |
| `CompleteSemilatticeSup` | 3 |
| `ConditionallyCompleteLinearOrderBot` | 3 |
| `ConditionallyCompletePartialOrderSup` | 3 |
| `Decidable` | 3 |
| `Distrib` | 3 |
| `DistribSMul` | 3 |
| `DivInvOneMonoid` | 3 |
| `DivisionMonoid` | 3 |
| `EquivLike` | 3 |
| `Exists` | 3 |
| `HeytingAlgebra` | 3 |
| `Inner` | 3 |
| `LE` | 3 |
| `MetricSpace` | 3 |
| `MulAction` | 3 |
| `MulActionHom` | 3 |
| `MulEquiv` | 3 |
| `MulOne` | 3 |
| `MulZeroClass` | 3 |
| `NNNorm` | 3 |
| `NPow` | 3 |
| `NegZeroClass` | 3 |
| `NonUnitalCommRing` | 3 |
| `NonUnitalCommSemiring` | 3 |
| `NormedCommRing` | 3 |
| `OrderRingHom` | 3 |
| `RelEmbedding` | 3 |
| `SMul` | 3 |
| `SMulWithZero` | 3 |
| `SMulZeroClass` | 3 |
| `SeminormedCommRing` | 3 |
| `SetLike` | 3 |
| `StarRing` | 3 |
| `StrictMono` | 3 |
| `SubNegZeroMonoid` | 3 |
| `SubtractionMonoid` | 3 |
| `ZPow` | 3 |
| `ZeroHom` | 3 |
| `instCommSemiringENat` | 3 |
| `instDecidableEqRat` | 3 |
| `npowRec` | 3 |
| `AddCancelCommMonoid` | 2 |
| `AddCommMagma` | 2 |
| `AddHom` | 2 |
| `AddSemigroup` | 2 |
| `AddSemigroupAction` | 2 |
| `AddSubsemigroup` | 2 |
| `AddZeroClass` | 2 |
| `And` | 2 |
| `Archimedean` | 2 |
| `BEq` | 2 |
| `BiheytingAlgebra` | 2 |
| `Bot` | 2 |
| `Char` | 2 |
| `CommMagma` | 2 |
| `CommMonoid` | 2 |
| `Compl` | 2 |
| `CompleteAtomicBooleanAlgebra` | 2 |
| `CompleteDistribLattice` | 2 |
| `ConditionallyCompletePartialOrderInf` | 2 |
| `ContinuousENorm` | 2 |
| `DFunLike` | 2 |
| `DenselyNormedField` | 2 |
| `Dist` | 2 |
| `DistribLattice` | 2 |
| `DistribMulActionHom` | 2 |
| `Div` | 2 |
| `Dvd` | 2 |
| `EDist` | 2 |
| `ENorm` | 2 |
| `EmptyCollection` | 2 |
| `EuclideanSpace` | 2 |
| `False` | 2 |
| `FloorSemiring` | 2 |
| `GaloisConnection` | 2 |
| `HAdd` | 2 |
| `HDiv` | 2 |
| `HImp` | 2 |
| `HMod` | 2 |
| `HMul` | 2 |
| `HNot` | 2 |
| `HPow` | 2 |
| `HSMul` | 2 |
| `HSub` | 2 |
| `HVAdd` | 2 |
| `HasEquiv` | 2 |
| `HasQuotient` | 2 |
| `InfSet` | 2 |
| `Inhabited` | 2 |
| `Insert` | 2 |
| `IntCast` | 2 |
| `Inter` | 2 |
| `Inv` | 2 |
| `InvOneClass` | 2 |
| `InvolutiveStar` | 2 |
| `IsDenseInducing` | 2 |
| `LT` | 2 |
| `Max` | 2 |
| `Membership` | 2 |
| `Min` | 2 |
| `Mod` | 2 |
| `MonoidHomClass` | 2 |
| `Mul` | 2 |
| `MulHomClass` | 2 |
| `MulOneClass` | 2 |
| `NNRatCast` | 2 |
| `NatCast` | 2 |
| `NatPow` | 2 |
| `Neg` | 2 |
| `NegMemClass` | 2 |
| `NonUnitalNonAssocCommRing` | 2 |
| `NonUnitalRing` | 2 |
| `NonUnitalSeminormedCommRing` | 2 |
| `NonUnitalSemiring` | 2 |
| `Nonempty` | 2 |
| `NonemptyChain` | 2 |
| `Norm` | 2 |
| `OfNat` | 2 |
| `OneHom` | 2 |
| `OneHomClass` | 2 |
| `Ord` | 2 |
| `OrderBot` | 2 |
| `OrderTop` | 2 |
| `PLift` | 2 |
| `Pow` | 2 |
| `PreOpposite` | 2 |
| `Pure` | 2 |
| `RatCast` | 2 |
| `SDiff` | 2 |
| `SProd` | 2 |
| `Semigroup` | 2 |
| `SemigroupAction` | 2 |
| `Setoid` | 2 |
| `Singleton` | 2 |
| `Star` | 2 |
| `StarAddMonoid` | 2 |
| `StarMul` | 2 |
| `StrictMonoOn` | 2 |
| `Sub` | 2 |
| `SubtractionCommMonoid` | 2 |
| `SupSet` | 2 |
| `Top` | 2 |
| `UInt8` | 2 |
| `ULift` | 2 |
| `Union` | 2 |
| `Unit` | 2 |
| `VAdd` | 2 |
| `WeakPseudoEMetricSpace` | 2 |
| `WellFoundedLT` | 2 |
| `ZeroHomClass` | 2 |
| `ZeroMemClass` | 2 |
| `cond` | 2 |
| `decidableEqOfDecidableLE` | 2 |
| `instAddENat` | 2 |
| `instDecidableAnd` | 2 |
| `instLEENat` | 2 |
| `instLTENat` | 2 |
| `instTopENat` | 2 |
| `nsmulRec` | 2 |
| `zpowRec` | 2 |
| `Acc` | 1 |
| `AddCircle` | 1 |
| `AddLeftMono` | 1 |
| `BddAbove` | 1 |
| `BddBelow` | 1 |
| `BorelSpace` | 1 |
| `Cauchy` | 1 |
| `ClusterPt` | 1 |
| `CompleteSpace` | 1 |
| `Continuous` | 1 |
| `ContinuousAdd` | 1 |
| `ContinuousConstSMul` | 1 |
| `ContinuousNeg` | 1 |
| `Countable` | 1 |
| `Covariant` | 1 |
| `CovariantClass` | 1 |
| `DFinsupp` | 1 |
| `DecidableEq` | 1 |
| `DecidableLE` | 1 |
| `DecidableLT` | 1 |
| `DecidablePred` | 1 |
| `DecidableRel` | 1 |
| `Dense` | 1 |
| `DenseRange` | 1 |
| `DirectedOn` | 1 |
| `Disjoint` | 1 |
| `Equivalence` | 1 |
| `Fact` | 1 |
| `Finite` | 1 |
| `FiniteDimensional` | 1 |
| `FunLike` | 1 |
| `GE` | 1 |
| `GT` | 1 |
| `GeneralizedCoheytingAlgebra` | 1 |
| `HEq` | 1 |
| `HasSum` | 1 |
| `Iff` | 1 |
| `Inseparable` | 1 |
| `InvImage` | 1 |
| `IsAbsoluteValue` | 1 |
| `IsAddLeftRegular` | 1 |
| `IsBoundedSMul` | 1 |
| `IsCauSeq` | 1 |
| `IsChain` | 1 |
| `IsClosed` | 1 |
| `IsCompact` | 1 |
| `IsGLB` | 1 |
| `IsGreatest` | 1 |
| `IsLUB` | 1 |
| `IsLeast` | 1 |
| `IsLeftCancelAdd` | 1 |
| `IsOpen` | 1 |
| `IsOrderedAddMonoid` | 1 |
| `IsOrderedCancelAddMonoid` | 1 |
| `IsOrderedRing` | 1 |
| `IsScalarTower` | 1 |
| `IsStrictOrderedRing` | 1 |
| `IsTopologicalAddGroup` | 1 |
| `IsUniformAddGroup` | 1 |
| `IsUniformInducing` | 1 |
| `IsWellFounded` | 1 |
| `LeftCommutative` | 1 |
| `LinearIndepOn` | 1 |
| `LinearIndependent` | 1 |
| `MeasurableSet` | 1 |
| `Metric` | 1 |
| `MonoidWithZeroHomClass` | 1 |
| `Monotone` | 1 |
| `MulAut` | 1 |
| `MulPosMono` | 1 |
| `MulPosStrictMono` | 1 |
| `Ne` | 1 |
| `Nontrivial` | 1 |
| `Not` | 1 |
| `Or` | 1 |
| `Ordering` | 1 |
| `PProd` | 1 |
| `PUnit` | 1 |
| `Pairwise` | 1 |
| `PosMulMono` | 1 |
| `PosMulStrictMono` | 1 |
| `R1Space` | 1 |
| `Relator` | 1 |
| `RiemannHypothesis` | 1 |
| `RingAut` | 1 |
| `RingHomCompTriple` | 1 |
| `RingHomInvPair` | 1 |
| `SMulCommClass` | 1 |
| `SemigroupWithZero` | 1 |
| `Specializes` | 1 |
| `Std` | 1 |
| `Subsingleton` | 1 |
| `Substring` | 1 |
| `Summable` | 1 |
| `T0Space` | 1 |
| `Topology` | 1 |
| `True` | 1 |
| `UniformContinuous` | 1 |
| `UnitAddCircle` | 1 |
| `ZeroLEOneClass` | 1 |
| `abs` | 1 |
| `absurd` | 1 |
| `autoParam` | 1 |
| `borel` | 1 |
| `closure` | 1 |
| `compareOfLessAndEq` | 1 |
| `conditionallyCompleteLatticeOfLatticeOfsInf` | 1 |
| `conditionallyCompleteLatticeOfsInf` | 1 |
| `decEq` | 1 |
| `decidableLTOfDecidableLE` | 1 |
| `decidable_of_decidable_of_iff` | 1 |
| `decidable_of_iff` | 1 |
| `decidable_of_iff'` | 1 |
| `dite` | 1 |
| `essSup` | 1 |
| `finCongr` | 1 |
| `finsum` | 1 |
| `iInf` | 1 |
| `iSup` | 1 |
| `id` | 1 |
| `inferInstance` | 1 |
| `instAddNat` | 1 |
| `instBEqOfDecidableEq` | 1 |
| `instCompleteSemilatticeInfOrderDualOfCompleteSemilatticeSup` | 1 |
| `instCompleteSemilatticeSupOrderDualOfCompleteSemilatticeInf` | 1 |
| `instDecidableEqBool` | 1 |
| `instDecidableEqList` | 1 |
| `instDecidableEqNat` | 1 |
| `instDecidableEqProd` | 1 |
| `instDecidableNot` | 1 |
| `instDecidableOr` | 1 |
| `instDistribLatticeOfLinearOrder` | 1 |
| `instDistribOfSemiring` | 1 |
| `instFunLikeOrderIso` | 1 |
| `instHAdd` | 1 |
| `instHDiv` | 1 |
| `instHMod` | 1 |
| `instHMul` | 1 |
| `instHPow` | 1 |
| `instHSMul` | 1 |
| `instHSub` | 1 |
| `instHVAdd` | 1 |
| `instHasEquivOfSetoid` | 1 |
| `instInfSetUniformSpace` | 1 |
| `instInnerProductSpaceRealComplex` | 1 |
| `instLENat` | 1 |
| `instLTNat` | 1 |
| `instLatticeInt` | 1 |
| `instMinNat` | 1 |
| `instMinUniformSpace` | 1 |
| `instMulActionNatOfAddMonoid` | 1 |
| `instMulNat` | 1 |
| `instMulZeroClassOfSemiring` | 1 |
| `instMulZeroOneClassOfSemiring` | 1 |
| `instNatCastInt` | 1 |
| `instNatPowNat` | 1 |
| `instOfNat` | 1 |
| `instOfNatAtLeastTwo` | 1 |
| `instOfNatNat` | 1 |
| `instOrdInt` | 1 |
| `instOrdNat` | 1 |
| `instPowNat` | 1 |
| `instPreorderENat` | 1 |
| `instRatCastRat` | 1 |
| `instSMulOfMul` | 1 |
| `instSetLikeNonemptyChain` | 1 |
| `instStarRingReal` | 1 |
| `instSubNat` | 1 |
| `instTopologicalSpaceProd` | 1 |
| `instTopologicalSpaceSubtype` | 1 |
| `instUniformSpaceProd` | 1 |
| `instUniformSpaceSubtype` | 1 |
| `instZeroAddMonoidHom` | 1 |
| `interior` | 1 |
| `ite` | 1 |
| `jacobiTheta₂` | 1 |
| `jacobiTheta₂_term` | 1 |
| `lowerBounds` | 1 |
| `maxOfLe` | 1 |
| `measureSpaceOfInnerProductSpace` | 1 |
| `mellin` | 1 |
| `minOfLe` | 1 |
| `namedPattern` | 1 |
| `nhds` | 1 |
| `nhdsWithin` | 1 |
| `optParam` | 1 |
| `outParam` | 1 |
| `parallelepiped` | 1 |
| `rfl` | 1 |
| `riemannZeta` | 1 |
| `semiOutParam` | 1 |
| `starAddEquiv` | 1 |
| `starMulAut` | 1 |
| `starMulOfComm` | 1 |
| `starRingAut` | 1 |
| `starRingEnd` | 1 |
| `starRingOfComm` | 1 |
| `stdOrthonormalBasis` | 1 |
| `trueSetoid` | 1 |
| `tsum` | 1 |
| `uniformSpaceOfEDist` | 1 |
| `uniformity` | 1 |
| `upperBounds` | 1 |
| `zsmulRec` | 1 |

### `MeasureTheory` (129)

`MeasureTheory.AEEqFun`, `MeasureTheory.AEEqFun.cast`, `MeasureTheory.AEEqFun.comp`, `MeasureTheory.AEEqFun.comp₂`, `MeasureTheory.AEEqFun.const`, `MeasureTheory.AEEqFun.instAdd`, `MeasureTheory.AEEqFun.instAddCommGroup`, `MeasureTheory.AEEqFun.instAddCommMonoid`, `MeasureTheory.AEEqFun.instAddGroup`, `MeasureTheory.AEEqFun.instAddMonoid`, `MeasureTheory.AEEqFun.instModule`, `MeasureTheory.AEEqFun.instNeg`, `MeasureTheory.AEEqFun.instSMul`, `MeasureTheory.AEEqFun.instSub`, `MeasureTheory.AEEqFun.instZero`, `MeasureTheory.AEEqFun.mk`, `MeasureTheory.AEEqFun.pair`, `MeasureTheory.AEEqFun.toGerm`, `MeasureTheory.AEEqFun.toGermAddMonoidHom`, `MeasureTheory.AEStronglyMeasurable`, `MeasureTheory.AEStronglyMeasurable._auto_1`, `MeasureTheory.AEStronglyMeasurable.mk`, `MeasureTheory.Content`, `MeasureTheory.Content.innerContent`, `MeasureTheory.Content.instFunLikeCompactsENNReal`, `MeasureTheory.Content.measure`, `MeasureTheory.Content.outerMeasure`, `MeasureTheory.Content.toFun`, `MeasureTheory.HasFiniteIntegral`, `MeasureTheory.HasFiniteIntegral._auto_1`, `MeasureTheory.Integrable`, `MeasureTheory.Integrable._auto_1`, `MeasureTheory.Integrable.toL1`, `MeasureTheory.IntegrableAtFilter`, `MeasureTheory.IntegrableAtFilter._auto_1`, `MeasureTheory.IntegrableOn`, `MeasureTheory.IntegrableOn._auto_1`, `MeasureTheory.L1.SimpleFunc.integral`, `MeasureTheory.L1.SimpleFunc.integralCLM'`, `MeasureTheory.L1.definition._@.Mathlib.MeasureTheory.Integral.Bochner.L1.1479606858._hygCtx._hyg.2`, `MeasureTheory.L1.integral`, `MeasureTheory.L1.integralCLM`, `MeasureTheory.L1.integralCLM'`, `MeasureTheory.L1.wrapped._@.Mathlib.MeasureTheory.Integral.Bochner.L1.1479606858._hygCtx._hyg.2`, `MeasureTheory.LocallyIntegrableOn`, `MeasureTheory.LocallyIntegrableOn._auto_1`, `MeasureTheory.Lp`, `MeasureTheory.Lp.LpSubmodule`, `MeasureTheory.Lp._auto_1`, `MeasureTheory.Lp.instAddCommGroup`, `MeasureTheory.Lp.instDist`, `MeasureTheory.Lp.instModule`, `MeasureTheory.Lp.instNorm`, `MeasureTheory.Lp.instNormedAddCommGroup`, `MeasureTheory.Lp.simpleFunc`, `MeasureTheory.Lp.simpleFunc.coeToLp`, `MeasureTheory.Lp.simpleFunc.module`, `MeasureTheory.Lp.simpleFunc.smul`, `MeasureTheory.Lp.simpleFunc.toSimpleFunc`, `MeasureTheory.Measure`, `MeasureTheory.Measure.addHaarMeasure`, `MeasureTheory.Measure.aeEqSetoid`, `MeasureTheory.Measure.haar.addCHaar`, `MeasureTheory.Measure.haar.addHaarContent`, `MeasureTheory.Measure.haar.addHaarProduct`, `MeasureTheory.Measure.haar.addIndex`, `MeasureTheory.Measure.haar.addPrehaar`, `MeasureTheory.Measure.haar.clAddPrehaar`, `MeasureTheory.Measure.instAdd`, `MeasureTheory.Measure.instAddCommMonoid`, `MeasureTheory.Measure.instFunLike`, `MeasureTheory.Measure.instModule`, `MeasureTheory.Measure.instSMul`, `MeasureTheory.Measure.instZero`, `MeasureTheory.Measure.liftLinear`, `MeasureTheory.Measure.ofMeasurable`, `MeasureTheory.Measure.real`, `MeasureTheory.Measure.restrict`, `MeasureTheory.Measure.restrictₗ`, `MeasureTheory.Measure.toOuterMeasure`, `MeasureTheory.MeasureSpace`, `MeasureTheory.MeasureSpace.toMeasurableSpace`, `MeasureTheory.MeasureSpace.volume`, `MeasureTheory.MemLp`, `MeasureTheory.MemLp._auto_1`, `MeasureTheory.MemLp.toLp`, `MeasureTheory.OuterMeasure`, `MeasureTheory.OuterMeasure.IsCaratheodory`, `MeasureTheory.OuterMeasure.addCommMonoid`, `MeasureTheory.OuterMeasure.caratheodory`, `MeasureTheory.OuterMeasure.caratheodoryDynkin`, `MeasureTheory.OuterMeasure.comap`, `MeasureTheory.OuterMeasure.instAdd`, `MeasureTheory.OuterMeasure.instDistribMulAction`, `MeasureTheory.OuterMeasure.instFunLikeSetENNReal`, `MeasureTheory.OuterMeasure.instModule`, `MeasureTheory.OuterMeasure.instMulAction`, `MeasureTheory.OuterMeasure.instPartialOrder`, `MeasureTheory.OuterMeasure.instSMul`, `MeasureTheory.OuterMeasure.instZero`, `MeasureTheory.OuterMeasure.map`, `MeasureTheory.OuterMeasure.measureOf`, `MeasureTheory.OuterMeasure.ofFunction`, `MeasureTheory.OuterMeasure.restrict`, `MeasureTheory.OuterMeasure.toMeasure`, `MeasureTheory.OuterMeasure.trim`, `MeasureTheory.OuterMeasureClass`, `MeasureTheory.SimpleFunc`, `MeasureTheory.SimpleFunc.instFunLike`, `MeasureTheory.SimpleFunc.integral`, `MeasureTheory.SimpleFunc.lintegral`, `MeasureTheory.SimpleFunc.range`, `MeasureTheory.SimpleFunc.setToSimpleFunc`, `MeasureTheory.SimpleFunc.toFun`, `MeasureTheory.StronglyMeasurable`, `MeasureTheory.ae`, `MeasureTheory.definition._@.Mathlib.MeasureTheory.Integral.Bochner.Basic.266965040._hygCtx._hyg.8`, `MeasureTheory.definition._@.Mathlib.MeasureTheory.Integral.Lebesgue.Basic.3365958504._hygCtx._hyg.2`, `MeasureTheory.eLpNorm`, `MeasureTheory.eLpNorm'`, `MeasureTheory.eLpNorm._auto_1`, `MeasureTheory.eLpNormEssSup`, `MeasureTheory.extend`, `MeasureTheory.inducedOuterMeasure`, `MeasureTheory.integral`, `MeasureTheory.lintegral`, `MeasureTheory.weightedSMul`, `MeasureTheory.wrapped._@.Mathlib.MeasureTheory.Integral.Bochner.Basic.266965040._hygCtx._hyg.8`, `MeasureTheory.wrapped._@.Mathlib.MeasureTheory.Integral.Lebesgue.Basic.3365958504._hygCtx._hyg.2`

### `Real` (87)

`Real`, `Real.arcsin`, `Real.casesOn`, `Real.commRing`, `Real.cos`, `Real.decidableEq`, `Real.decidableLE`, `Real.decidableLT`, `Real.definition._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1175651576._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1279875089._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1850581184._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.1934218611._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.3793047190._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.4214226450._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.4277896327._hygCtx._hyg.8`, `Real.definition._@.Mathlib.Data.Real.Basic.702802587._hygCtx._hyg.8`, `Real.definition.match_1._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.definition.match_1._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.denselyNormedField`, `Real.exp`, `Real.expOrderIso`, `Real.instAdd`, `Real.instAddCommGroup`, `Real.instAddCommMonoid`, `Real.instAddGroup`, `Real.instAddMonoid`, `Real.instCommSemiring`, `Real.instConditionallyCompleteLinearOrder`, `Real.instDistribLattice`, `Real.instDivInvMonoid`, `Real.instDivisionRing`, `Real.instField`, `Real.instFloorRing`, `Real.instInfSet`, `Real.instIntCast`, `Real.instInv`, `Real.instLE`, `Real.instLT`, `Real.instMax`, `Real.instMin`, `Real.instMonoid`, `Real.instMul`, `Real.instNNRatCast`, `Real.instNatCast`, `Real.instNeg`, `Real.instOne`, `Real.instPow`, `Real.instPreorder`, `Real.instRCLike`, `Real.instRatCast`, `Real.instRing`, `Real.instSemilatticeInf`, `Real.instSemilatticeSup`, `Real.instSub`, `Real.instSupSet`, `Real.instZero`, `Real.lattice`, `Real.linearOrder`, `Real.log`, `Real.measurableSpace`, `Real.measureSpace`, `Real.metricSpace`, `Real.norm`, `Real.normedAddCommGroup`, `Real.normedCommRing`, `Real.normedField`, `Real.partialOrder`, `Real.pi`, `Real.pseudoMetricSpace`, `Real.rpow`, `Real.semiring`, `Real.sin`, `Real.sinOrderIso`, `Real.sqrt`, `Real.toNNReal`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1138242547._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1175651576._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1279875089._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1850581184._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.1934218611._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.2451848184._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.3793047190._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.4214226450._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.4277896327._hygCtx._hyg.8`, `Real.wrapped._@.Mathlib.Data.Real.Basic.702802587._hygCtx._hyg.8`

### `Nat` (82)

`Nat`, `Nat.AtLeastTwo`, `Nat.Coprime`, `Nat.add`, `Nat.add._f`, `Nat.add.match_1`, `Nat.below`, `Nat.beq`, `Nat.beq._f`, `Nat.beq.match_1`, `Nat.ble`, `Nat.ble._f`, `Nat.ble.match_1`, `Nat.brecOn`, `Nat.brecOn.go`, `Nat.casesOn`, `Nat.cast`, `Nat.ctorIdx`, `Nat.decEq`, `Nat.decEq.match_1`, `Nat.decLe`, `Nat.decLt`, `Nat.div`, `Nat.div.go`, `Nat.div.go._f`, `Nat.div.go.match_1`, `Nat.divExact`, `Nat.factorial`, `Nat.factorial._f`, `Nat.factorial.match_1`, `Nat.find`, `Nat.findX`, `Nat.floor`, `Nat.gcd`, `Nat.gcd._unary`, `Nat.instAddCancelCommMonoid`, `Nat.instAddCommMonoid`, `Nat.instAddCommMonoidWithOne`, `Nat.instAddMonoid`, `Nat.instAddMonoidWithOne`, `Nat.instCommMonoid`, `Nat.instCommSemiring`, `Nat.instDecidableCoprime`, `Nat.instDistrib`, `Nat.instDiv`, `Nat.instDvd`, `Nat.instInfSet`, `Nat.instLinearOrder`, `Nat.instMax`, `Nat.instMod`, `Nat.instMonoid`, `Nat.instMonoidWithZero`, `Nat.instMulOneClass`, `Nat.instMulZeroClass`, `Nat.instMulZeroOneClass`, `Nat.instNonAssocSemiring`, `Nat.instNonUnitalNonAssocSemiring`, `Nat.instNonUnitalSemiring`, `Nat.instOne`, `Nat.instPreorder`, `Nat.instSemigroup`, `Nat.instSemigroupWithZero`, `Nat.instSemiring`, `Nat.isValidChar`, `Nat.le`, `Nat.le.casesOn`, `Nat.lt`, `Nat.mod`, `Nat.mod.match_1`, `Nat.modCore`, `Nat.modCore.go`, `Nat.modCore.go._f`, `Nat.mul`, `Nat.mul._f`, `Nat.mul.match_1`, `Nat.pow`, `Nat.pow._f`, `Nat.pow.match_1`, `Nat.pred`, `Nat.recOn`, `Nat.sub`, `Nat.sub._f`

### `List` (59)

`List`, `List.Mem`, `List.Nodup`, `List.Nodup.getEquivOfForallMemList`, `List.Pairwise`, `List.Perm`, `List.append`, `List.append._f`, `List.append.match_1`, `List.below`, `List.brecOn`, `List.brecOn.go`, `List.casesOn`, `List.concat`, `List.concat._f`, `List.concat.match_1`, `List.contains`, `List.elem`, `List.elem._f`, `List.filter`, `List.filter._f`, `List.filter.match_1`, `List.finRange`, `List.findIdx`, `List.findIdx.go`, `List.findIdx.go._f`, `List.findIdx.go.match_1`, `List.flatMap`, `List.flatten`, `List.flatten._f`, `List.flatten.match_1`, `List.foldr`, `List.foldr._f`, `List.get`, `List.get._f`, `List.get.match_1`, `List.getLast?.match_1`, `List.idxOf`, `List.insert`, `List.instMembership`, `List.isSetoid`, `List.length`, `List.length._f`, `List.map`, `List.map._f`, `List.ofFn`, `List.pmap`, `List.pmap._f`, `List.pmap.match_1`, `List.range`, `List.range.loop`, `List.range.loop._f`, `List.range.loop.match_1`, `List.toByteArray`, `List.toByteArray.loop`, `List.toByteArray.loop._f`, `List.toByteArray.match_1`, `List.union`, `List.utf8Encode`

### `Set` (58)

`Set`, `Set.BijOn`, `Set.BijOn.equiv`, `Set.Countable`, `Set.Elem`, `Set.Finite`, `Set.Finite.fintype`, `Set.Finite.toFinset`, `Set.Icc`, `Set.IccExtend`, `Set.Ici`, `Set.Iio`, `Set.InjOn`, `Set.Ioi`, `Set.Ioo`, `Set.MapsTo`, `Set.MapsTo.restrict`, `Set.Mem`, `Set.Nonempty`, `Set.Pairwise`, `Set.Subset`, `Set.SurjOn`, `Set.codRestrict`, `Set.diff`, `Set.iInter`, `Set.iUnion`, `Set.image`, `Set.indicator`, `Set.insert`, `Set.instBooleanAlgebra`, `Set.instBoundedOrder`, `Set.instCompl`, `Set.instCompleteAtomicBooleanAlgebra`, `Set.instDistribLattice`, `Set.instEmptyCollection`, `Set.instHImp`, `Set.instInfSet`, `Set.instInsert`, `Set.instInter`, `Set.instLE`, `Set.instMembership`, `Set.instSDiff`, `Set.instSingletonSet`, `Set.instSupSet`, `Set.instUnion`, `Set.inter`, `Set.neg`, `Set.ofPred`, `Set.pi`, `Set.preimage`, `Set.projIcc`, `Set.range`, `Set.sInter`, `Set.sUnion`, `Set.singleton`, `Set.toFinset`, `Set.union`, `Set.univ`

### `Filter` (56)

`Filter`, `Filter.Eventually`, `Filter.EventuallyEq`, `Filter.Germ`, `Filter.Germ.const`, `Filter.Germ.instAdd`, `Filter.Germ.instAddCommMonoid`, `Filter.Germ.instAddGroup`, `Filter.Germ.instAddMonoid`, `Filter.Germ.instAddSemigroup`, `Filter.Germ.instAddZeroClass`, `Filter.Germ.instDistribMulAction`, `Filter.Germ.instModule`, `Filter.Germ.instMulAction`, `Filter.Germ.instNeg`, `Filter.Germ.instSMul`, `Filter.Germ.instSub`, `Filter.Germ.instZero`, `Filter.Germ.map`, `Filter.Germ.map'`, `Filter.Germ.map₂`, `Filter.Germ.ofFun`, `Filter.Germ.subNegMonoid`, `Filter.NeBot`, `Filter.Tendsto`, `Filter.atTop`, `Filter.cofinite`, `Filter.comap`, `Filter.comk`, `Filter.coprodᵢ`, `Filter.copy`, `Filter.germSetoid`, `Filter.instBot`, `Filter.instCompleteLatticeFilter`, `Filter.instInf`, `Filter.instInfSet`, `Filter.instMembership`, `Filter.instPartialOrder`, `Filter.instPure`, `Filter.instSProd`, `Filter.instSup`, `Filter.instSupSet`, `Filter.instTop`, `Filter.join`, `Filter.lift`, `Filter.lift'`, `Filter.lim`, `Filter.limUnder`, `Filter.limsSup`, `Filter.limsup`, `Filter.map`, `Filter.ofCountableInter`, `Filter.ofCountableUnion`, `Filter.principal`, `Filter.sInf`, `Filter.sets`

### `Complex` (53)

`Complex`, `Complex.Gamma`, `Complex.GammaIntegral`, `Complex.Gammaℝ`, `Complex.I`, `Complex.SMul.instSMulRealComplex`, `Complex.addCommGroup`, `Complex.addGroupWithOne`, `Complex.arg`, `Complex.commRing`, `Complex.cos`, `Complex.cpow`, `Complex.definition._@.Mathlib.Analysis.Complex.Exponential.867311647._hygCtx._hyg.2`, `Complex.exp`, `Complex.exp'`, `Complex.im`, `Complex.instAdd`, `Complex.instAddCommMonoid`, `Complex.instAlgebraOfReal`, `Complex.instCommSemiring`, `Complex.instDecidableEq`, `Complex.instDenselyNormedField`, `Complex.instDivInvMonoid`, `Complex.instField`, `Complex.instIntCast`, `Complex.instInv`, `Complex.instMul`, `Complex.instNNRatCast`, `Complex.instNatCast`, `Complex.instNeg`, `Complex.instNonUnitalCommRing`, `Complex.instNorm`, `Complex.instNormedAddCommGroup`, `Complex.instNormedAlgebraOfReal`, `Complex.instNormedField`, `Complex.instOne`, `Complex.instPow`, `Complex.instRCLike`, `Complex.instRatCast`, `Complex.instRing`, `Complex.instSemiring`, `Complex.instStarRing`, `Complex.instSub`, `Complex.instZero`, `Complex.log`, `Complex.mulAux`, `Complex.normSq`, `Complex.ofReal`, `Complex.ofRealHom`, `Complex.partialOrder`, `Complex.re`, `Complex.sin`, `Complex.wrapped._@.Mathlib.Analysis.Complex.Exponential.867311647._hygCtx._hyg.2`

### `ENNReal` (49)

`ENNReal`, `ENNReal.instAdd`, `ENNReal.instAdd._aux_1`, `ENNReal.instAddCommMonoid`, `ENNReal.instAddCommMonoidWithOne`, `ENNReal.instAddCommMonoidWithOne._aux_1`, `ENNReal.instAddCommMonoidWithOne._aux_6`, `ENNReal.instBot`, `ENNReal.instBoundedOrder`, `ENNReal.instCommSemiring`, `ENNReal.instCommSemiring._aux_1`, `ENNReal.instCommSemiring._aux_6`, `ENNReal.instCompleteLinearOrder`, `ENNReal.instCompleteLinearOrder._aux_1`, `ENNReal.instCompleteLinearOrder._aux_10`, `ENNReal.instCompleteLinearOrder._aux_13`, `ENNReal.instCompleteLinearOrder._aux_16`, `ENNReal.instCompleteLinearOrder._aux_19`, `ENNReal.instCompleteLinearOrder._aux_22`, `ENNReal.instCompleteLinearOrder._aux_24`, `ENNReal.instCompleteLinearOrder._aux_26`, `ENNReal.instCompleteLinearOrder._aux_4`, `ENNReal.instCompleteLinearOrder._aux_7`, `ENNReal.instDistribLattice`, `ENNReal.instDistribLattice._aux_1`, `ENNReal.instInv`, `ENNReal.instLE`, `ENNReal.instLE._aux_1`, `ENNReal.instLinearOrder`, `ENNReal.instMax`, `ENNReal.instMin`, `ENNReal.instOne`, `ENNReal.instOrderBot`, `ENNReal.instOrderTop`, `ENNReal.instPartialOrder`, `ENNReal.instPartialOrder._aux_1`, `ENNReal.instPowReal`, `ENNReal.instSemilatticeSup`, `ENNReal.instSemilatticeSup._aux_1`, `ENNReal.instTop`, `ENNReal.instTop._aux_1`, `ENNReal.instTopologicalSpace`, `ENNReal.instZero`, `ENNReal.ofNNReal`, `ENNReal.ofReal`, `ENNReal.rpow`, `ENNReal.rpow.match_1`, `ENNReal.toNNReal`, `ENNReal.toReal`

### `Rat` (49)

`Rat`, `Rat.add`, `Rat.addCommGroup`, `Rat.addGroup`, `Rat.blt`, `Rat.casesOn`, `Rat.cast`, `Rat.commGroupWithZero`, `Rat.commMonoid`, `Rat.commRing`, `Rat.den`, `Rat.den_nz._autoParam`, `Rat.div`, `Rat.instAdd`, `Rat.instDecidableLe`, `Rat.instDecidableLt`, `Rat.instDistribLattice`, `Rat.instDistribSMul`, `Rat.instDiv`, `Rat.instDivisionRing`, `Rat.instField`, `Rat.instIntCast`, `Rat.instInv`, `Rat.instLE`, `Rat.instLT`, `Rat.instLattice`, `Rat.instMax`, `Rat.instMin`, `Rat.instMul`, `Rat.instNNRatCast`, `Rat.instNatCast`, `Rat.instNeg`, `Rat.instOfNat`, `Rat.instPowInt`, `Rat.instPowNat`, `Rat.instSub`, `Rat.inv`, `Rat.linearOrder`, `Rat.maybeNormalize`, `Rat.mul`, `Rat.neg`, `Rat.num`, `Rat.ofInt`, `Rat.pow`, `Rat.reduced._autoParam`, `Rat.smulDivisionRing`, `Rat.sub`, `Rat.zpow`, `Rat.zpow.match_1`

### `Function` (43)

`Function.Bijective`, `Function.Embedding`, `Function.Embedding.subtype`, `Function.Embedding.toFun`, `Function.HasFiniteSupport`, `Function.Injective`, `Function.Injective.addCommGroup`, `Function.Injective.addCommMagma`, `Function.Injective.addCommMonoid`, `Function.Injective.addCommSemigroup`, `Function.Injective.addGroup`, `Function.Injective.addMonoid`, `Function.Injective.addSemigroup`, `Function.Injective.addZeroClass`, `Function.Injective.distribMulAction`, `Function.Injective.distribSMul`, `Function.Injective.module`, `Function.Injective.mulAction`, `Function.Injective.partialOrder`, `Function.Injective.preorder`, `Function.Injective.smulZeroClass`, `Function.Injective.subNegMonoid`, `Function.Involutive`, `Function.Involutive.toPerm`, `Function.LeftInverse`, `Function.Periodic`, `Function.Periodic.lift`, `Function.RightInverse`, `Function.Surjective`, `Function.Surjective.addMonoid`, `Function.Surjective.addSemigroup`, `Function.Surjective.addZeroClass`, `Function.comp`, `Function.const`, `Function.eval`, `Function.extend`, `Function.instFunLikeEmbedding`, `Function.invFun`, `Function.onFun`, `Function.support`, `Function.surjInv`, `Function.uncurry`, `Function.update`

### `Int` (43)

`Int`, `Int.NonNeg`, `Int.add`, `Int.add.match_1`, `Int.casesOn`, `Int.cast`, `Int.ceil`, `Int.decEq`, `Int.decEq.match_1`, `Int.decLe`, `Int.decLt`, `Int.decNonneg`, `Int.divExact`, `Int.ediv`, `Int.ediv.match_1`, `Int.floor`, `Int.instAdd`, `Int.instDecidableEq`, `Int.instDiv`, `Int.instDvd`, `Int.instLEInt`, `Int.instLTInt`, `Int.instLinearOrder`, `Int.instMax`, `Int.instMin`, `Int.instMul`, `Int.instNatPow`, `Int.instNegInt`, `Int.instSub`, `Int.le`, `Int.lt`, `Int.mul`, `Int.natAbs`, `Int.neg`, `Int.neg.match_1`, `Int.negOfNat`, `Int.negOfNat.match_1`, `Int.pow`, `Int.pow.match_1`, `Int.sub`, `Int.subNatNat`, `Int.toNat`, `Int.toNat.match_1`

### `Pi` (37)

`Pi.Function.module`, `Pi.addCommGroup`, `Pi.addCommMonoid`, `Pi.addGroup`, `Pi.addMonoid`, `Pi.addSemigroup`, `Pi.addZeroClass`, `Pi.distribMulAction`, `Pi.distribSMul`, `Pi.hasLe`, `Pi.instAdd`, `Pi.instBornology`, `Pi.instBotForall`, `Pi.instBoundedOrder`, `Pi.instDistribLattice`, `Pi.instLattice`, `Pi.instMaxForall_mathlib`, `Pi.instMinForall_mathlib`, `Pi.instMul`, `Pi.instNeg`, `Pi.instOne`, `Pi.instOrderBot`, `Pi.instOrderTop`, `Pi.instSMul`, `Pi.instSemilatticeInf`, `Pi.instSemilatticeSup`, `Pi.instSub`, `Pi.instTopForall`, `Pi.instZero`, `Pi.module`, `Pi.mulAction`, `Pi.partialOrder`, `Pi.preorder`, `Pi.single`, `Pi.subNegMonoid`, `Pi.topologicalSpace`, `Pi.uniformSpace`

### `CauSeq` (32)

`CauSeq`, `CauSeq.Completion.Cauchy`, `CauSeq.Completion.instAddCauchy`, `CauSeq.Completion.instIntCastCauchy`, `CauSeq.Completion.instInvCauchy`, `CauSeq.Completion.instMulCauchy`, `CauSeq.Completion.instNNRatCast`, `CauSeq.Completion.instNatCastCauchy`, `CauSeq.Completion.instNegCauchy`, `CauSeq.Completion.instOneCauchy`, `CauSeq.Completion.instRatCast`, `CauSeq.Completion.instZeroCauchy`, `CauSeq.Completion.mk`, `CauSeq.Completion.ofRat`, `CauSeq.IsComplete`, `CauSeq.LimZero`, `CauSeq.Pos`, `CauSeq.const`, `CauSeq.equiv`, `CauSeq.instAdd`, `CauSeq.instIntCast`, `CauSeq.instLTAbs`, `CauSeq.instMaxAbs`, `CauSeq.instMinAbs`, `CauSeq.instMul`, `CauSeq.instNatCast`, `CauSeq.instNeg`, `CauSeq.instSub`, `CauSeq.instZero`, `CauSeq.inv`, `CauSeq.lim`, `CauSeq.ofEq`

### `NNReal` (32)

`NNReal`, `NNReal.instBot`, `NNReal.instCommSemiring`, `NNReal.instConditionallyCompleteLinearOrderBot`, `NNReal.instDistribLattice`, `NNReal.instLinearOrder`, `NNReal.instLinearOrder._aux_1`, `NNReal.instLinearOrder._aux_4`, `NNReal.instLinearOrder._aux_6`, `NNReal.instLinearOrder._aux_8`, `NNReal.instOne`, `NNReal.instOrderBot`, `NNReal.instPartialOrder`, `NNReal.instPartialOrder._aux_1`, `NNReal.instPartialOrder._aux_3`, `NNReal.instPowReal`, `NNReal.instSemilatticeInf`, `NNReal.instSemilatticeInf._aux_1`, `NNReal.instSemilatticeSup`, `NNReal.instSemilatticeSup._aux_1`, `NNReal.instSemiring`, `NNReal.instSemiring._aux_1`, `NNReal.instSemiring._aux_11`, `NNReal.instSemiring._aux_16`, `NNReal.instSemiring._aux_24`, `NNReal.instSemiring._aux_6`, `NNReal.instZero`, `NNReal.mk`, `NNReal.powOrderIso`, `NNReal.rpow`, `NNReal.sqrt`, `NNReal.toReal`

### `WithTop` (31)

`WithTop`, `WithTop.addMonoid.match_1`, `WithTop.decidableEq`, `WithTop.decidableEq._aux_1`, `WithTop.decidableLE`, `WithTop.decidableLE.match_1`, `WithTop.decidableLT`, `WithTop.decidableLT.match_1`, `WithTop.instBot`, `WithTop.instBoundedOrder`, `WithTop.instLE`, `WithTop.instLT`, `WithTop.instMonoidWithZero.match_1`, `WithTop.instMulZeroClass.match_1`, `WithTop.instOrderBot`, `WithTop.instOrderTop`, `WithTop.instPartialOrder`, `WithTop.instPreorder`, `WithTop.instRepr.match_1`, `WithTop.lattice`, `WithTop.linearOrder`, `WithTop.map₂`, `WithTop.one`, `WithTop.recTopCoe`, `WithTop.semilatticeInf`, `WithTop.semilatticeInf.match_1`, `WithTop.semilatticeSup`, `WithTop.some`, `WithTop.top`, `WithTop.untopD`, `WithTop.zero`

### `Equiv` (30)

`Equiv`, `Equiv.Neg`, `Equiv.Perm`, `Equiv.Perm.star`, `Equiv.Set.univ`, `Equiv.add`, `Equiv.addCommGroup`, `Equiv.arrowCongr`, `Equiv.instEquivLike`, `Equiv.invFun`, `Equiv.left_inv._autoParam`, `Equiv.ofBijective`, `Equiv.ofInjective`, `Equiv.ofLeftInverse`, `Equiv.piCongrLeft'`, `Equiv.prodCongr`, `Equiv.refl`, `Equiv.right_inv._autoParam`, `Equiv.setCongr`, `Equiv.smul`, `Equiv.sub`, `Equiv.subtypeEquiv`, `Equiv.subtypeEquivProp`, `Equiv.sumCongr`, `Equiv.symm`, `Equiv.toEmbedding`, `Equiv.toFun`, `Equiv.trans`, `Equiv.ulift`, `Equiv.zero`

### `Finsupp` (26)

`Finsupp`, `Finsupp.distribMulAction`, `Finsupp.distribSMul`, `Finsupp.equivFunOnFinite`, `Finsupp.instAdd`, `Finsupp.instAddCommMonoid`, `Finsupp.instAddMonoid`, `Finsupp.instAddZeroClass`, `Finsupp.instFunLike`, `Finsupp.instNatSMul`, `Finsupp.instZero`, `Finsupp.linearCombination`, `Finsupp.linearEquivFunOnFinite`, `Finsupp.lsingle`, `Finsupp.lsum`, `Finsupp.mapRange`, `Finsupp.module`, `Finsupp.onFinset`, `Finsupp.onFinsetSupport`, `Finsupp.single`, `Finsupp.singleAddHom`, `Finsupp.smulZeroClass`, `Finsupp.sum`, `Finsupp.support`, `Finsupp.toFun`, `Finsupp.zipWith`

### `TopologicalSpace` (22)

`TopologicalSpace`, `TopologicalSpace.Compacts`, `TopologicalSpace.Compacts.carrier`, `TopologicalSpace.Compacts.instMax`, `TopologicalSpace.Compacts.instSetLike`, `TopologicalSpace.GenerateOpen`, `TopologicalSpace.IsOpen`, `TopologicalSpace.OpenNhdsOf`, `TopologicalSpace.OpenNhdsOf.toOpens`, `TopologicalSpace.Opens`, `TopologicalSpace.Opens.carrier`, `TopologicalSpace.Opens.instSetLike`, `TopologicalSpace.PositiveCompacts`, `TopologicalSpace.PositiveCompacts.instSetLike`, `TopologicalSpace.PositiveCompacts.toCompacts`, `TopologicalSpace.gciGenerateFrom`, `TopologicalSpace.generateFrom`, `TopologicalSpace.induced`, `TopologicalSpace.instCompleteLattice`, `TopologicalSpace.instPartialOrder`, `TopologicalSpace.mkOfClosure`, `TopologicalSpace.mkOfNhds`

### `Cardinal` (21)

`Cardinal`, `Cardinal.commSemiring`, `Cardinal.instAdd`, `Cardinal.instConditionallyCompleteLinearOrderBot`, `Cardinal.instLE`, `Cardinal.instMul`, `Cardinal.instNatCast`, `Cardinal.instOne`, `Cardinal.instPowCardinal`, `Cardinal.instZero`, `Cardinal.isEquivalent`, `Cardinal.lift`, `Cardinal.linearOrder`, `Cardinal.map`, `Cardinal.map₂`, `Cardinal.mk`, `Cardinal.orderBot`, `Cardinal.partialOrder`, `Cardinal.toENat`, `Cardinal.toENatAux`, `Cardinal.toNat`

### `Multiset` (18)

`Multiset`, `Multiset.Mem`, `Multiset.Nodup`, `Multiset.attach`, `Multiset.card`, `Multiset.cons`, `Multiset.filter`, `Multiset.foldr`, `Multiset.instMembership`, `Multiset.instSingleton`, `Multiset.instZero`, `Multiset.map`, `Multiset.ndunion`, `Multiset.ofList`, `Multiset.pmap`, `Multiset.range`, `Multiset.sum`, `Multiset.zero`

### `OrderDual` (18)

`OrderDual`, `OrderDual.infSet`, `OrderDual.instBotOfTop`, `OrderDual.instBoundedOrder`, `OrderDual.instCompleteLattice`, `OrderDual.instLE`, `OrderDual.instLT`, `OrderDual.instLattice`, `OrderDual.instOrderBotOfOrderTop`, `OrderDual.instOrderTopOfOrderBot`, `OrderDual.instPartialOrder`, `OrderDual.instPreorder`, `OrderDual.instSemilatticeInf`, `OrderDual.instSemilatticeSup`, `OrderDual.instTopOfBot`, `OrderDual.ofDual`, `OrderDual.supSet`, `OrderDual.toDual`

### `Quotient` (17)

`Quotient`, `Quotient.decidableEq`, `Quotient.decidableEq.match_1`, `Quotient.lift`, `Quotient.liftOn`, `Quotient.liftOn'`, `Quotient.liftOn₂`, `Quotient.liftOn₂'`, `Quotient.lift₂`, `Quotient.map`, `Quotient.map'`, `Quotient.map₂`, `Quotient.mk`, `Quotient.mk'`, `Quotient.mk''`, `Quotient.out`, `Quotient.recOnSubsingleton₂`

### `_private` (17)

`_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux`, `_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux._f`, `_private.Mathlib.Analysis.SpecialFunctions.Gamma.Basic.0.Complex.GammaAux.match_1`, `_private.Mathlib.Data.Nat.Find.0.Nat.lbp`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp.match_1`, `_private.Mathlib.Data.Nat.Find.0.Nat.wf_lbp.match_3`, `_private.Mathlib.Data.Real.Basic.0.Real.add`, `_private.Mathlib.Data.Real.Basic.0.Real.inf`, `_private.Mathlib.Data.Real.Basic.0.Real.inv'`, `_private.Mathlib.Data.Real.Basic.0.Real.le`, `_private.Mathlib.Data.Real.Basic.0.Real.lt`, `_private.Mathlib.Data.Real.Basic.0.Real.mul`, `_private.Mathlib.Data.Real.Basic.0.Real.neg`, `_private.Mathlib.Data.Real.Basic.0.Real.one`, `_private.Mathlib.Data.Real.Basic.0.Real.sup`, `_private.Mathlib.Data.Real.Basic.0.Real.zero`

### `Finset` (16)

`Finset`, `Finset.Subtype.fintype`, `Finset.attach`, `Finset.card`, `Finset.empty`, `Finset.filter`, `Finset.instEmptyCollection`, `Finset.instPartialOrder`, `Finset.instSetLike`, `Finset.instSingleton`, `Finset.instUnion`, `Finset.map`, `Finset.range`, `Finset.sum`, `Finset.univ`, `Finset.val`

### `Module` (16)

`Module`, `Module.Basis`, `Module.Basis.addHaar`, `Module.Basis.definition._@.Mathlib.MeasureTheory.Measure.Haar.OfBasis.29914027._hygCtx._hyg.2`, `Module.Basis.instFunLike`, `Module.Basis.ofEquivFun`, `Module.Basis.parallelepiped`, `Module.Basis.repr`, `Module.Basis.wrapped._@.Mathlib.MeasureTheory.Measure.Haar.OfBasis.29914027._hygCtx._hyg.2`, `Module.Finite`, `Module.compHom`, `Module.finrank`, `Module.rank`, `Module.restrictScalars`, `Module.toDistribMulAction`, `Module.toMulActionWithZero`

### `LinearMap` (15)

`LinearMap`, `LinearMap.addCommMonoid`, `LinearMap.addMonoid`, `LinearMap.comp`, `LinearMap.id`, `LinearMap.instAdd`, `LinearMap.instDistribMulAction`, `LinearMap.instFunLike`, `LinearMap.instSMul`, `LinearMap.instZero`, `LinearMap.inverse`, `LinearMap.mkContinuous`, `LinearMap.module`, `LinearMap.smulRight`, `LinearMap.toAddHom`

### `AddSubgroup` (14)

`AddSubgroup`, `AddSubgroup.Normal`, `AddSubgroup.add`, `AddSubgroup.decidableMemZMultiples`, `AddSubgroup.instSetLike`, `AddSubgroup.neg`, `AddSubgroup.op`, `AddSubgroup.seminormedAddCommGroup`, `AddSubgroup.seminormedAddGroup`, `AddSubgroup.subtype`, `AddSubgroup.toAddCommGroup`, `AddSubgroup.toAddGroup`, `AddSubgroup.toAddSubmonoid`, `AddSubgroup.zmultiples`

### `DivisionRing` (14)

`DivisionRing`, `DivisionRing.nnqsmul`, `DivisionRing.nnqsmul_def._autoParam`, `DivisionRing.nnratCast_def._autoParam`, `DivisionRing.qsmul`, `DivisionRing.qsmul_def._autoParam`, `DivisionRing.ratCast_def._autoParam`, `DivisionRing.toDiv`, `DivisionRing.toDivisionSemiring`, `DivisionRing.toInv`, `DivisionRing.toNNRatCast`, `DivisionRing.toRatCast`, `DivisionRing.toRing`, `DivisionRing.toZPow`

### `AddOpposite` (12)

`AddOpposite`, `AddOpposite.instAdd`, `AddOpposite.instAddGroup`, `AddOpposite.instAddMonoid`, `AddOpposite.instAddSemigroup`, `AddOpposite.instAddZero`, `AddOpposite.instAddZeroClass`, `AddOpposite.instNeg`, `AddOpposite.instSubNegMonoid`, `AddOpposite.instZero`, `AddOpposite.op`, `AddOpposite.unop`

### `LinearOrder` (12)

`LinearOrder`, `LinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `LinearOrder.max_def._autoParam`, `LinearOrder.min_def._autoParam`, `LinearOrder.toDecidableEq`, `LinearOrder.toDecidableLE`, `LinearOrder.toDecidableLT`, `LinearOrder.toLattice`, `LinearOrder.toMax`, `LinearOrder.toMin`, `LinearOrder.toOrd`, `LinearOrder.toPartialOrder`

### `PseudoMetricSpace` (12)

`PseudoMetricSpace`, `PseudoMetricSpace.cobounded_sets._autoParam`, `PseudoMetricSpace.edist`, `PseudoMetricSpace.edist_dist._autoParam`, `PseudoMetricSpace.induced`, `PseudoMetricSpace.replaceBornology`, `PseudoMetricSpace.replaceUniformity`, `PseudoMetricSpace.toBornology`, `PseudoMetricSpace.toDist`, `PseudoMetricSpace.toPseudoEMetricSpace`, `PseudoMetricSpace.toUniformSpace`, `PseudoMetricSpace.uniformity_dist._autoParam`

### `UniformSpace` (12)

`UniformSpace`, `UniformSpace.Core`, `UniformSpace.Core.toTopologicalSpace`, `UniformSpace.Core.uniformity`, `UniformSpace.comap`, `UniformSpace.ofCore`, `UniformSpace.ofCoreEq`, `UniformSpace.ofDist`, `UniformSpace.ofFun`, `UniformSpace.toCore`, `UniformSpace.toTopologicalSpace`, `UniformSpace.uniformity`

### `BooleanAlgebra` (11)

`BooleanAlgebra`, `BooleanAlgebra.himp_eq._autoParam`, `BooleanAlgebra.sdiff_eq._autoParam`, `BooleanAlgebra.toBiheytingAlgebra`, `BooleanAlgebra.toBot`, `BooleanAlgebra.toCompl`, `BooleanAlgebra.toDistribLattice`, `BooleanAlgebra.toGeneralizedBooleanAlgebra`, `BooleanAlgebra.toHImp`, `BooleanAlgebra.toSDiff`, `BooleanAlgebra.toTop`

### `Field` (11)

`Field`, `Field.nnqsmul`, `Field.qsmul`, `Field.toCommRing`, `Field.toDiv`, `Field.toDivisionRing`, `Field.toInv`, `Field.toNNRatCast`, `Field.toRatCast`, `Field.toSemifield`, `Field.toZPow`

### `Lean` (11)

`Lean.Name`, `Lean.Name.mkStr1`, `Lean.Name.mkStr2`, `Lean.Name.mkStr3`, `Lean.Name.mkStr4`, `Lean.Name.mkStr5`, `Lean.SourceInfo`, `Lean.Syntax`, `Lean.Syntax.Preresolved`, `Lean.SyntaxNodeKind`, `Lean.mkAtom`

### `Quot` (11)

`Quot`, `Quot.indep`, `Quot.lift`, `Quot.liftOn`, `Quot.map`, `Quot.mk`, `Quot.out`, `Quot.rec`, `Quot.recOn`, `Quot.recOnSubsingleton`, `Quot.sound`

### `Classical` (10)

`Classical.arbitrary`, `Classical.choice`, `Classical.choose`, `Classical.decEq`, `Classical.decPred`, `Classical.decRel`, `Classical.epsilon`, `Classical.indefiniteDescription`, `Classical.propDecidable`, `Classical.strongIndefiniteDescription`

### `DivInvMonoid` (10)

`DivInvMonoid`, `DivInvMonoid.div'`, `DivInvMonoid.div_eq_mul_inv._autoParam`, `DivInvMonoid.toDiv`, `DivInvMonoid.toInv`, `DivInvMonoid.toMonoid`, `DivInvMonoid.toZPow`, `DivInvMonoid.zpow_neg'._autoParam`, `DivInvMonoid.zpow_succ'._autoParam`, `DivInvMonoid.zpow_zero'._autoParam`

### `Fin` (10)

`Fin`, `Fin.Internal.ofNat`, `Fin.casesOn`, `Fin.cast`, `Fin.fintype`, `Fin.foldr`, `Fin.foldr.loop`, `Fin.foldr.loop._f`, `Fin.foldr.loop.match_1`, `Fin.val`

### `Option` (10)

`Option`, `Option.bind`, `Option.bind.match_1`, `Option.casesOn`, `Option.getD.match_1`, `Option.instDecidableEq`, `Option.instDecidableEq.match_1`, `Option.instDecidableEq.match_3`, `Option.map`, `Option.map₂`

### `PiLp` (10)

`PiLp`, `PiLp.bornology`, `PiLp.instDist`, `PiLp.instEDist`, `PiLp.instNorm`, `PiLp.instPseudoMetricSpace`, `PiLp.pseudoEmetricAux`, `PiLp.pseudoMetricAux`, `PiLp.seminormedAddCommGroup`, `PiLp.single`

### `SubNegMonoid` (10)

`SubNegMonoid`, `SubNegMonoid.sub'`, `SubNegMonoid.sub_eq_add_neg._autoParam`, `SubNegMonoid.toAddMonoid`, `SubNegMonoid.toNeg`, `SubNegMonoid.toSub`, `SubNegMonoid.toZSMul`, `SubNegMonoid.zsmul_neg'._autoParam`, `SubNegMonoid.zsmul_succ'._autoParam`, `SubNegMonoid.zsmul_zero'._autoParam`

### `WithLp` (10)

`WithLp`, `WithLp.addEquiv`, `WithLp.equiv`, `WithLp.instAddCommGroup`, `WithLp.instDistribMulAction`, `WithLp.instModule`, `WithLp.instMulAction`, `WithLp.instSMul`, `WithLp.linearEquiv`, `WithLp.ofLp`

### `AddGroupWithOne` (9)

`AddGroupWithOne`, `AddGroupWithOne.intCast_negSucc._autoParam`, `AddGroupWithOne.intCast_ofNat._autoParam`, `AddGroupWithOne.toAddGroup`, `AddGroupWithOne.toAddMonoidWithOne`, `AddGroupWithOne.toIntCast`, `AddGroupWithOne.toNeg`, `AddGroupWithOne.toSub`, `AddGroupWithOne.toZSMul`

### `ByteArray` (9)

`ByteArray`, `ByteArray.IsValidUTF8`, `ByteArray.casesOn`, `ByteArray.empty`, `ByteArray.emptyWithCapacity`, `ByteArray.push`, `ByteArray.push.match_1`, `ByteArray.size`, `ByteArray.size.match_1`

### `DivisionSemiring` (9)

`DivisionSemiring`, `DivisionSemiring.nnqsmul`, `DivisionSemiring.nnqsmul_def._autoParam`, `DivisionSemiring.nnratCast_def._autoParam`, `DivisionSemiring.toDiv`, `DivisionSemiring.toGroupWithZero`, `DivisionSemiring.toInv`, `DivisionSemiring.toSemiring`, `DivisionSemiring.toZPow`

### `LinearEquiv` (9)

`LinearEquiv`, `LinearEquiv.instEquivLike`, `LinearEquiv.invFun`, `LinearEquiv.piCongrLeft'`, `LinearEquiv.symm`, `LinearEquiv.toAddEquiv`, `LinearEquiv.toEquiv`, `LinearEquiv.toLinearMap`, `LinearEquiv.trans`

### `RingHom` (9)

`RingHom`, `RingHom.comp`, `RingHom.id`, `RingHom.instFunLike`, `RingHom.toAlgebra`, `RingHom.toAlgebra'`, `RingHom.toMonoidHom`, `RingHom.toMonoidWithZeroHom`, `RingHom.toNonUnitalRingHom`

### `Subtype` (9)

`Subtype`, `Subtype.casesOn`, `Subtype.instDecidableEq.match_1`, `Subtype.instLE`, `Subtype.instLT`, `Subtype.map`, `Subtype.preorder`, `Subtype.pseudoMetricSpace`, `Subtype.val`

### `WeakFEPair` (9)

`WeakFEPair`, `WeakFEPair.f`, `WeakFEPair.f_modif`, `WeakFEPair.f₀`, `WeakFEPair.g₀`, `WeakFEPair.k`, `WeakFEPair.Λ`, `WeakFEPair.Λ₀`, `WeakFEPair.ε`

### `AddMonoid` (8)

`AddMonoid`, `AddMonoid.nsmul_succ._autoParam`, `AddMonoid.nsmul_zero._autoParam`, `AddMonoid.toAddSemigroup`, `AddMonoid.toAddZeroClass`, `AddMonoid.toNSMul`, `AddMonoid.toOppositeAddAction`, `AddMonoid.toZero`

### `Bool` (8)

`Bool`, `Bool.and`, `Bool.and.match_1`, `Bool.casesOn`, `Bool.decEq`, `Bool.decEq.match_1`, `Bool.noConfusion`, `Bool.noConfusionType`

### `CompleteLattice` (8)

`CompleteLattice`, `CompleteLattice.toBoundedOrder`, `CompleteLattice.toCompleteSemilatticeInf`, `CompleteLattice.toCompleteSemilatticeSup`, `CompleteLattice.toConditionallyCompleteLattice`, `CompleteLattice.toInfSet`, `CompleteLattice.toLattice`, `CompleteLattice.toSupSet`

### `CompleteLinearOrder` (8)

`CompleteLinearOrder`, `CompleteLinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `CompleteLinearOrder.toCompleteLattice`, `CompleteLinearOrder.toConditionallyCompleteLinearOrderBot`, `CompleteLinearOrder.toDecidableEq`, `CompleteLinearOrder.toDecidableLE`, `CompleteLinearOrder.toDecidableLT`, `CompleteLinearOrder.toOrd`

### `ConditionallyCompleteLinearOrder` (8)

`ConditionallyCompleteLinearOrder`, `ConditionallyCompleteLinearOrder.compare_eq_compareOfLessAndEq._autoParam`, `ConditionallyCompleteLinearOrder.toConditionallyCompleteLattice`, `ConditionallyCompleteLinearOrder.toDecidableEq`, `ConditionallyCompleteLinearOrder.toDecidableLE`, `ConditionallyCompleteLinearOrder.toDecidableLT`, `ConditionallyCompleteLinearOrder.toLinearOrder`, `ConditionallyCompleteLinearOrder.toOrd`

### `ContinuousLinearMap` (8)

`ContinuousLinearMap`, `ContinuousLinearMap.cont._autoParam`, `ContinuousLinearMap.extend`, `ContinuousLinearMap.funLike`, `ContinuousLinearMap.id`, `ContinuousLinearMap.instSMul`, `ContinuousLinearMap.toLinearMap`, `ContinuousLinearMap.zero`

### `GaloisCoinsertion` (8)

`GaloisCoinsertion`, `GaloisCoinsertion.choice`, `GaloisCoinsertion.liftBoundedOrder`, `GaloisCoinsertion.liftCompleteLattice`, `GaloisCoinsertion.liftLattice`, `GaloisCoinsertion.liftOrderBot`, `GaloisCoinsertion.liftSemilatticeInf`, `GaloisCoinsertion.liftSemilatticeSup`

### `MeasurableSpace` (8)

`MeasurableSpace`, `MeasurableSpace.DynkinSystem`, `MeasurableSpace.DynkinSystem.Has`, `MeasurableSpace.DynkinSystem.toMeasurableSpace`, `MeasurableSpace.GenerateMeasurable`, `MeasurableSpace.MeasurableSet'`, `MeasurableSpace.generateFrom`, `MeasurableSpace.instLE`

### `Monoid` (8)

`Monoid`, `Monoid.npow_succ._autoParam`, `Monoid.npow_zero._autoParam`, `Monoid.toMulAction`, `Monoid.toMulOneClass`, `Monoid.toNPow`, `Monoid.toOne`, `Monoid.toSemigroup`

### `QuotientAddGroup` (8)

`QuotientAddGroup.Quotient.addCommGroup`, `QuotientAddGroup.Quotient.addGroup`, `QuotientAddGroup.Quotient.addGroup._aux_4`, `QuotientAddGroup.Quotient.addGroup._aux_8`, `QuotientAddGroup.instDecidableEqQuotientAddSubgroupOfDecidablePredMem`, `QuotientAddGroup.instHasQuotientAddSubgroup`, `QuotientAddGroup.leftRel`, `QuotientAddGroup.leftRelDecidable`

### `Ring` (8)

`Ring`, `Ring.toAddCommGroup`, `Ring.toAddGroupWithOne`, `Ring.toIntCast`, `Ring.toNeg`, `Ring.toSemiring`, `Ring.toSub`, `Ring.toZSMul`

### `Semifield` (8)

`Semifield`, `Semifield.nnqsmul`, `Semifield.toCommSemiring`, `Semifield.toDiv`, `Semifield.toDivisionSemiring`, `Semifield.toInv`, `Semifield.toNNRatCast`, `Semifield.toZPow`

### `Semiring` (8)

`Semiring`, `Semiring.toAddCommMonoid`, `Semiring.toModule`, `Semiring.toMonoid`, `Semiring.toMonoidWithZero`, `Semiring.toNatCast`, `Semiring.toNonAssocSemiring`, `Semiring.toNonUnitalSemiring`

### `AddSubmonoid` (7)

`AddSubmonoid`, `AddSubmonoid.add`, `AddSubmonoid.instAddActionSubtypeMem`, `AddSubmonoid.instSetLike`, `AddSubmonoid.instTop`, `AddSubmonoid.instVAddSubtypeMem`, `AddSubmonoid.toAddSubsemigroup`

### `Bornology` (7)

`Bornology`, `Bornology.IsBounded`, `Bornology.IsCobounded`, `Bornology.cobounded`, `Bornology.induced`, `Bornology.ofBounded`, `Bornology.ofDist`

### `CompleteBooleanAlgebra` (7)

`CompleteBooleanAlgebra`, `CompleteBooleanAlgebra.toBooleanAlgebra`, `CompleteBooleanAlgebra.toCompl`, `CompleteBooleanAlgebra.toCompleteDistribLattice`, `CompleteBooleanAlgebra.toCompleteLattice`, `CompleteBooleanAlgebra.toHImp`, `CompleteBooleanAlgebra.toSDiff`

### `GroupWithZero` (7)

`GroupWithZero`, `GroupWithZero.toDiv`, `GroupWithZero.toDivInvMonoid`, `GroupWithZero.toDivisionMonoid`, `GroupWithZero.toInv`, `GroupWithZero.toMonoidWithZero`, `GroupWithZero.toZPow`

### `RCLike` (7)

`RCLike`, `RCLike.innerProductSpace`, `RCLike.re`, `RCLike.toDenselyNormedField`, `RCLike.toInnerProductSpaceReal`, `RCLike.toNormedAlgebra`, `RCLike.toStarRing`

### `SeminormedAddGroup` (7)

`SeminormedAddGroup`, `SeminormedAddGroup.dist_eq._autoParam`, `SeminormedAddGroup.toAddGroup`, `SeminormedAddGroup.toContinuousENorm`, `SeminormedAddGroup.toNNNorm`, `SeminormedAddGroup.toNorm`, `SeminormedAddGroup.toPseudoMetricSpace`

### `String` (7)

`String`, `String.Pos.Raw`, `String.rawEndPos`, `String.toByteArray`, `String.toRawSubstring`, `String.utf8ByteSize`, `String.utf8EncodeChar`

### `Submodule` (7)

`Submodule`, `Submodule.FG`, `Submodule.instInfSet`, `Submodule.instTop`, `Submodule.setLike`, `Submodule.span`, `Submodule.toAddSubmonoid`

### `Trunc` (7)

`Trunc`, `Trunc.bind`, `Trunc.lift`, `Trunc.liftOn`, `Trunc.map`, `Trunc.mk`, `Trunc.out`

### `WellFounded` (7)

`WellFounded`, `WellFounded.Nat.eager`, `WellFounded.Nat.fix`, `WellFounded.Nat.fix.go`, `WellFounded.fix`, `WellFounded.fixF`, `WellFounded.min`

### `AddMonoidWithOne` (6)

`AddMonoidWithOne`, `AddMonoidWithOne.natCast_succ._autoParam`, `AddMonoidWithOne.natCast_zero._autoParam`, `AddMonoidWithOne.toAddMonoid`, `AddMonoidWithOne.toNatCast`, `AddMonoidWithOne.toOne`

### `Array` (6)

`Array`, `Array.empty`, `Array.emptyWithCapacity`, `Array.push`, `Array.size`, `Array.toList`

### `Asymptotics` (6)

`Asymptotics.IsBigO`, `Asymptotics.IsBigOWith`, `Asymptotics.definition._@.Mathlib.Analysis.Asymptotics.Defs.126441222._hygCtx._hyg.2`, `Asymptotics.definition._@.Mathlib.Analysis.Asymptotics.Defs.2970832229._hygCtx._hyg.2`, `Asymptotics.wrapped._@.Mathlib.Analysis.Asymptotics.Defs.126441222._hygCtx._hyg.2`, `Asymptotics.wrapped._@.Mathlib.Analysis.Asymptotics.Defs.2970832229._hygCtx._hyg.2`

### `Fintype` (6)

`Fintype`, `Fintype.card`, `Fintype.elems`, `Fintype.equivFinOfCardEq`, `Fintype.truncEquivFin`, `Fintype.truncEquivFinOfCardEq`

### `FloorRing` (6)

`FloorRing`, `FloorRing.ceil`, `FloorRing.floor`, `FloorRing.ofBounded`, `FloorRing.ofFloor`, `FloorRing.toFloorSemiring`

### `GeneralizedBooleanAlgebra` (6)

`GeneralizedBooleanAlgebra`, `GeneralizedBooleanAlgebra.toBot`, `GeneralizedBooleanAlgebra.toDistribLattice`, `GeneralizedBooleanAlgebra.toGeneralizedCoheytingAlgebra`, `GeneralizedBooleanAlgebra.toOrderBot`, `GeneralizedBooleanAlgebra.toSDiff`

### `Lattice` (6)

`Lattice`, `Lattice.inf`, `Lattice.ofIsLUBofIsGLB`, `Lattice.toLinearOrder`, `Lattice.toSemilatticeInf`, `Lattice.toSemilatticeSup`

### `LinearIsometryEquiv` (6)

`LinearIsometryEquiv`, `LinearIsometryEquiv.instEquivLike`, `LinearIsometryEquiv.piLpCongrLeft`, `LinearIsometryEquiv.symm`, `LinearIsometryEquiv.toLinearEquiv`, `LinearIsometryEquiv.trans`

### `NNRat` (6)

`NNRat`, `NNRat.cast`, `NNRat.den`, `NNRat.instDistribSMul`, `NNRat.num`, `NNRat.smulDivisionSemiring`

### `NonAssocSemiring` (6)

`NonAssocSemiring`, `NonAssocSemiring.toAddCommMonoidWithOne`, `NonAssocSemiring.toMulZeroOneClass`, `NonAssocSemiring.toNatCast`, `NonAssocSemiring.toNonUnitalNonAssocSemiring`, `NonAssocSemiring.toOne`

### `Nonneg` (6)

`Nonneg.conditionallyCompleteLinearOrder._aux_1`, `Nonneg.conditionallyCompleteLinearOrder._aux_3`, `Nonneg.nsmul`, `Nonneg.pow`, `Nonneg.semilatticeInf._aux_1`, `Nonneg.semilatticeSup._aux_1`

### `NormedAddCommGroup` (6)

`NormedAddCommGroup`, `NormedAddCommGroup.dist_eq._autoParam`, `NormedAddCommGroup.toAddCommGroup`, `NormedAddCommGroup.toMetricSpace`, `NormedAddCommGroup.toNorm`, `NormedAddCommGroup.toSeminormedAddCommGroup`

### `NormedField` (6)

`NormedField`, `NormedField.toField`, `NormedField.toMetricSpace`, `NormedField.toNorm`, `NormedField.toNormedCommRing`, `NormedField.toNormedSpace`

### `Prod` (6)

`Prod`, `Prod.casesOn`, `Prod.fst`, `Prod.map`, `Prod.snd`, `Prod.swap`

### `PseudoEMetricSpace` (6)

`PseudoEMetricSpace`, `PseudoEMetricSpace.toEDist`, `PseudoEMetricSpace.toPseudoMetricSpaceOfDist`, `PseudoEMetricSpace.toUniformSpace`, `PseudoEMetricSpace.toWeakPseudoEMetricSpace`, `PseudoEMetricSpace.uniformity_edist._autoParam`

### `RelIso` (6)

`RelIso`, `RelIso.instFunLike`, `RelIso.symm`, `RelIso.toEquiv`, `RelIso.toRelEmbedding`, `RelIso.trans`

### `SeminormedAddCommGroup` (6)

`SeminormedAddCommGroup`, `SeminormedAddCommGroup.dist_eq._autoParam`, `SeminormedAddCommGroup.toAddCommGroup`, `SeminormedAddCommGroup.toNorm`, `SeminormedAddCommGroup.toPseudoMetricSpace`, `SeminormedAddCommGroup.toSeminormedAddGroup`

### `AddAction` (5)

`AddAction`, `AddAction.instAddAction`, `AddAction.orbit`, `AddAction.orbitRel`, `AddAction.toAddSemigroupAction`

### `AddCon` (5)

`AddCon`, `AddCon.Quotient`, `AddCon.instNSMulQuotientNat`, `AddCon.instZSMul`, `AddCon.toSetoid`

### `AddMonoidHom` (5)

`AddMonoidHom`, `AddMonoidHom.comp`, `AddMonoidHom.id`, `AddMonoidHom.instFunLike`, `AddMonoidHom.toZeroHom`

### `AddSubgroupClass` (5)

`AddSubgroupClass`, `AddSubgroupClass.instZSMul`, `AddSubgroupClass.sub`, `AddSubgroupClass.toAddCommGroup`, `AddSubgroupClass.toAddGroup`

### `Algebra` (5)

`Algebra`, `Algebra.algebraMap`, `Algebra.id`, `Algebra.toModule`, `Algebra.toSMul`

### `ConditionallyCompleteLattice` (5)

`ConditionallyCompleteLattice`, `ConditionallyCompleteLattice.toConditionallyCompletePartialOrder`, `ConditionallyCompleteLattice.toInfSet`, `ConditionallyCompleteLattice.toLattice`, `ConditionallyCompleteLattice.toSupSet`

### `Eq` (5)

`Eq`, `Eq.casesOn`, `Eq.mpr`, `Eq.ndrec`, `Eq.ndrecOn`

### `HurwitzZeta` (5)

`HurwitzZeta.completedHurwitzZetaEven`, `HurwitzZeta.cosKernel`, `HurwitzZeta.evenKernel`, `HurwitzZeta.hurwitzEvenFEPair`, `HurwitzZeta.hurwitzZetaEven`

### `InnerProductSpace` (5)

`InnerProductSpace`, `InnerProductSpace.complexToReal`, `InnerProductSpace.rclikeToReal`, `InnerProductSpace.toInner`, `InnerProductSpace.toNormedSpace`

### `MonoidWithZeroHom` (5)

`MonoidWithZeroHom`, `MonoidWithZeroHom.comp`, `MonoidWithZeroHom.funLike`, `MonoidWithZeroHom.ofClass`, `MonoidWithZeroHom.toZeroHom`

### `NonUnitalNonAssocSemiring` (5)

`NonUnitalNonAssocSemiring`, `NonUnitalNonAssocSemiring.toAddCommMonoid`, `NonUnitalNonAssocSemiring.toDistrib`, `NonUnitalNonAssocSemiring.toMul`, `NonUnitalNonAssocSemiring.toMulZeroClass`

### `NonUnitalSeminormedRing` (5)

`NonUnitalSeminormedRing`, `NonUnitalSeminormedRing.toNonUnitalRing`, `NonUnitalSeminormedRing.toNorm`, `NonUnitalSeminormedRing.toPseudoMetricSpace`, `NonUnitalSeminormedRing.toSeminormedAddCommGroup`

### `NormedAddGroup` (5)

`NormedAddGroup`, `NormedAddGroup.dist_eq._autoParam`, `NormedAddGroup.toAddGroup`, `NormedAddGroup.toMetricSpace`, `NormedAddGroup.toNorm`

### `NormedRing` (5)

`NormedRing`, `NormedRing.toMetricSpace`, `NormedRing.toNorm`, `NormedRing.toRing`, `NormedRing.toSeminormedRing`

### `Order` (5)

`Order.Frame`, `Order.Frame.toCompl`, `Order.Frame.toCompleteLattice`, `Order.Frame.toHImp`, `Order.Frame.toHeytingAlgebra`

### `OrderIso` (5)

`OrderIso`, `OrderIso.Set.univ`, `OrderIso.setCongr`, `OrderIso.symm`, `OrderIso.trans`

### `OrthonormalBasis` (5)

`OrthonormalBasis`, `OrthonormalBasis.instFunLike`, `OrthonormalBasis.reindex`, `OrthonormalBasis.repr`, `OrthonormalBasis.toBasis`

### `Preorder` (5)

`Preorder`, `Preorder.lt_iff_le_not_ge._autoParam`, `Preorder.toLE`, `Preorder.toLT`, `Preorder.topology`

### `RingEquiv` (5)

`RingEquiv`, `RingEquiv.toAddEquiv`, `RingEquiv.toEquiv`, `RingEquiv.toMulEquiv`, `RingEquiv.toRingHom`

### `SemilatticeInf` (5)

`SemilatticeInf`, `SemilatticeInf.inf`, `SemilatticeInf.ofIsGLB`, `SemilatticeInf.toMin`, `SemilatticeInf.toPartialOrder`

### `SemilatticeSup` (5)

`SemilatticeSup`, `SemilatticeSup.ofIsLUB`, `SemilatticeSup.sup`, `SemilatticeSup.toMax`, `SemilatticeSup.toPartialOrder`

### `SeminormedRing` (5)

`SeminormedRing`, `SeminormedRing.toNonUnitalSeminormedRing`, `SeminormedRing.toNorm`, `SeminormedRing.toPseudoMetricSpace`, `SeminormedRing.toRing`

### `SetRel` (5)

`SetRel`, `SetRel.comp`, `SetRel.comp.match_1`, `SetRel.id`, `SetRel.id.match_1`

### `SummationFilter` (5)

`SummationFilter`, `SummationFilter.HasSupport`, `SummationFilter.filter`, `SummationFilter.support`, `SummationFilter.unconditional`

### `WithBot` (5)

`WithBot`, `WithBot.LE`, `WithBot.LT`, `WithBot.bot`, `WithBot.some`

### `definition` (5)

`definition._@.Mathlib.Algebra.BigOperators.Finprod.2417567597._hygCtx._hyg.8`, `definition._@.Mathlib.Analysis.InnerProductSpace.PiL2.2921777918._hygCtx._hyg.2`, `definition._@.Mathlib.LinearAlgebra.Dimension.Basic.3070247278._hygCtx._hyg.2`, `definition._@.Mathlib.Topology.Algebra.InfiniteSum.Defs.1210274395._hygCtx._hyg.22`, `definition._@.Mathlib.Topology.Defs.Filter.2998874748._hygCtx._hyg.2`

### `wrapped` (5)

`wrapped._@.Mathlib.Algebra.BigOperators.Finprod.2417567597._hygCtx._hyg.8`, `wrapped._@.Mathlib.Analysis.InnerProductSpace.PiL2.2921777918._hygCtx._hyg.2`, `wrapped._@.Mathlib.LinearAlgebra.Dimension.Basic.3070247278._hygCtx._hyg.2`, `wrapped._@.Mathlib.Topology.Algebra.InfiniteSum.Defs.1210274395._hygCtx._hyg.21`, `wrapped._@.Mathlib.Topology.Defs.Filter.2998874748._hygCtx._hyg.2`

### `AddCommGroup` (4)

`AddCommGroup`, `AddCommGroup.toAddCommMonoid`, `AddCommGroup.toAddGroup`, `AddCommGroup.toDivisionAddCommMonoid`

### `AddCommMonoid` (4)

`AddCommMonoid`, `AddCommMonoid.toAddCommSemigroup`, `AddCommMonoid.toAddMonoid`, `AddCommMonoid.toNatModule`

### `AddGroupNorm` (4)

`AddGroupNorm`, `AddGroupNorm.toAddGroupSeminorm`, `AddGroupNorm.toNormedAddCommGroup`, `AddGroupNorm.toNormedAddGroup`

### `AddGroupSeminorm` (4)

`AddGroupSeminorm`, `AddGroupSeminorm.funLike`, `AddGroupSeminorm.toFun`, `AddGroupSeminorm.toSeminormedAddGroup`

### `BitVec` (4)

`BitVec`, `BitVec.ofNat`, `BitVec.toFin`, `BitVec.toNat`

### `CommGroupWithZero` (4)

`CommGroupWithZero`, `CommGroupWithZero.toDiv`, `CommGroupWithZero.toInv`, `CommGroupWithZero.toZPow`

### `CommRing` (4)

`CommRing`, `CommRing.toCommSemiring`, `CommRing.toNonUnitalCommRing`, `CommRing.toRing`

### `CommSemiring` (4)

`CommSemiring`, `CommSemiring.toCommMonoid`, `CommSemiring.toNonUnitalCommSemiring`, `CommSemiring.toSemiring`

### `ConditionallyCompletePartialOrder` (4)

`ConditionallyCompletePartialOrder`, `ConditionallyCompletePartialOrder.toConditionallyCompletePartialOrderInf`, `ConditionallyCompletePartialOrder.toConditionallyCompletePartialOrderSup`, `ConditionallyCompletePartialOrder.toInfSet`

### `DistribMulAction` (4)

`DistribMulAction`, `DistribMulAction.compHom`, `DistribMulAction.toDistribSMul`, `DistribMulAction.toMulAction`

### `ENat` (4)

`ENat`, `ENat.instNatCast`, `ENat.toNat`, `ENat.toNatHom`

### `GeneralizedHeytingAlgebra` (4)

`GeneralizedHeytingAlgebra`, `GeneralizedHeytingAlgebra.toHImp`, `GeneralizedHeytingAlgebra.toLattice`, `GeneralizedHeytingAlgebra.toOrderTop`

### `MonoidHom` (4)

`MonoidHom`, `MonoidHom.id`, `MonoidHom.instFunLike`, `MonoidHom.toOneHom`

### `MonoidWithZero` (4)

`MonoidWithZero`, `MonoidWithZero.toMonoid`, `MonoidWithZero.toMulZeroOneClass`, `MonoidWithZero.toZero`

### `MulActionWithZero` (4)

`MulActionWithZero`, `MulActionWithZero.compHom`, `MulActionWithZero.toMulAction`, `MulActionWithZero.toSMulWithZero`

### `MulHom` (4)

`MulHom`, `MulHom.comp`, `MulHom.funLike`, `MulHom.toFun`

### `MulZeroOneClass` (4)

`MulZeroOneClass`, `MulZeroOneClass.toMulOneClass`, `MulZeroOneClass.toMulZeroClass`, `MulZeroOneClass.toZero`

### `NSMul` (4)

`NSMul`, `NSMul.nsmul`, `NSMul.ofSMul`, `NSMul.toSMul`

### `NonUnitalNonAssocRing` (4)

`NonUnitalNonAssocRing`, `NonUnitalNonAssocRing.toAddCommGroup`, `NonUnitalNonAssocRing.toMul`, `NonUnitalNonAssocRing.toNonUnitalNonAssocSemiring`

### `NonUnitalRingHom` (4)

`NonUnitalRingHom`, `NonUnitalRingHom.comp`, `NonUnitalRingHom.toAddMonoidHom`, `NonUnitalRingHom.toMulHom`

### `NormedAlgebra` (4)

`NormedAlgebra`, `NormedAlgebra.id`, `NormedAlgebra.toAlgebra`, `NormedAlgebra.toNormedSpace`

### `NormedSpace` (4)

`NormedSpace`, `NormedSpace.complexToReal`, `NormedSpace.restrictScalars`, `NormedSpace.toModule`

### `One` (4)

`One`, `One.ofOfNat1`, `One.one`, `One.toOfNat1`

### `PSigma` (4)

`PSigma`, `PSigma.casesOn`, `PSigma.fst`, `PSigma.snd`

### `PartialOrder` (4)

`PartialOrder`, `PartialOrder.lift`, `PartialOrder.ofSetLike`, `PartialOrder.toPreorder`

### `Prop` (4)

`Prop.instBoundedOrder`, `Prop.instDistribLattice`, `Prop.le`, `Prop.partialOrder`

### `Sum` (4)

`Sum`, `Sum.casesOn`, `Sum.elim`, `Sum.map`

### `UInt32` (4)

`UInt32`, `UInt32.isValidChar`, `UInt32.toBitVec`, `UInt32.toNat`

### `ZSMul` (4)

`ZSMul`, `ZSMul.ofSMul`, `ZSMul.toSMul`, `ZSMul.zsmul`

### `Zero` (4)

`Zero`, `Zero.ofOfNat0`, `Zero.toOfNat0`, `Zero.zero`

### `instAddMonoidWithOneENat` (4)

`instAddMonoidWithOneENat`, `instAddMonoidWithOneENat._aux_10`, `instAddMonoidWithOneENat._aux_2`, `instAddMonoidWithOneENat._aux_6`

### `Add` (3)

`Add`, `Add.add`, `Add.toVAddAddOpposite`

### `AddCommMonoidWithOne` (3)

`AddCommMonoidWithOne`, `AddCommMonoidWithOne.toAddCommMonoid`, `AddCommMonoidWithOne.toAddMonoidWithOne`

### `AddCommSemigroup` (3)

`AddCommSemigroup`, `AddCommSemigroup.toAddCommMagma`, `AddCommSemigroup.toAddSemigroup`

### `AddEquiv` (3)

`AddEquiv`, `AddEquiv.toAddMonoidHom`, `AddEquiv.toEquiv`

### `AddGroup` (3)

`AddGroup`, `AddGroup.toSubNegMonoid`, `AddGroup.toSubtractionMonoid`

### `AddMemClass` (3)

`AddMemClass`, `AddMemClass.add`, `AddMemClass.toAddSemigroup`

### `AddSubmonoidClass` (3)

`AddSubmonoidClass`, `AddSubmonoidClass.instNSMul`, `AddSubmonoidClass.toAddMonoid`

### `AddZero` (3)

`AddZero`, `AddZero.toAdd`, `AddZero.toZero`

### `BoundedOrder` (3)

`BoundedOrder`, `BoundedOrder.toOrderBot`, `BoundedOrder.toOrderTop`

### `ChainCompletePartialOrder` (3)

`ChainCompletePartialOrder`, `ChainCompletePartialOrder.instOfCompleteLattice`, `ChainCompletePartialOrder.toPartialOrder`

### `CommMonoidWithZero` (3)

`CommMonoidWithZero`, `CommMonoidWithZero.toCommMonoid`, `CommMonoidWithZero.toZero`

### `CommSemigroup` (3)

`CommSemigroup`, `CommSemigroup.toCommMagma`, `CommSemigroup.toSemigroup`

### `CompleteSemilatticeInf` (3)

`CompleteSemilatticeInf`, `CompleteSemilatticeInf.toInfSet`, `CompleteSemilatticeInf.toPartialOrder`

### `CompleteSemilatticeSup` (3)

`CompleteSemilatticeSup`, `CompleteSemilatticeSup.toPartialOrder`, `CompleteSemilatticeSup.toSupSet`

### `ConditionallyCompleteLinearOrderBot` (3)

`ConditionallyCompleteLinearOrderBot`, `ConditionallyCompleteLinearOrderBot.toConditionallyCompleteLinearOrder`, `ConditionallyCompleteLinearOrderBot.toOrderBot`

### `ConditionallyCompletePartialOrderSup` (3)

`ConditionallyCompletePartialOrderSup`, `ConditionallyCompletePartialOrderSup.toPartialOrder`, `ConditionallyCompletePartialOrderSup.toSupSet`

### `Decidable` (3)

`Decidable`, `Decidable.casesOn`, `Decidable.decide`

### `Distrib` (3)

`Distrib`, `Distrib.toAdd`, `Distrib.toMul`

### `DistribSMul` (3)

`DistribSMul`, `DistribSMul.compFun`, `DistribSMul.toSMulZeroClass`

### `DivInvOneMonoid` (3)

`DivInvOneMonoid`, `DivInvOneMonoid.toDivInvMonoid`, `DivInvOneMonoid.toInvOneClass`

### `DivisionMonoid` (3)

`DivisionMonoid`, `DivisionMonoid.toDivInvMonoid`, `DivisionMonoid.toDivInvOneMonoid`

### `EquivLike` (3)

`EquivLike`, `EquivLike.coe`, `EquivLike.toFunLike`

### `Exists` (3)

`Exists`, `Exists.casesOn`, `Exists.choose`

### `HeytingAlgebra` (3)

`HeytingAlgebra`, `HeytingAlgebra.toGeneralizedHeytingAlgebra`, `HeytingAlgebra.toOrderBot`

### `Inner` (3)

`Inner`, `Inner.inner`, `Inner.rclikeToReal`

### `LE` (3)

`LE`, `LE.le`, `LE.ofSetLike`

### `MetricSpace` (3)

`MetricSpace`, `MetricSpace.ofT0PseudoMetricSpace`, `MetricSpace.toPseudoMetricSpace`

### `MulAction` (3)

`MulAction`, `MulAction.compHom`, `MulAction.toSemigroupAction`

### `MulActionHom` (3)

`MulActionHom`, `MulActionHom.id`, `MulActionHom.toFun`

### `MulEquiv` (3)

`MulEquiv`, `MulEquiv.toEquiv`, `MulEquiv.toMonoidHom`

### `MulOne` (3)

`MulOne`, `MulOne.toMul`, `MulOne.toOne`

### `MulZeroClass` (3)

`MulZeroClass`, `MulZeroClass.toMul`, `MulZeroClass.toZero`

### `NNNorm` (3)

`NNNorm`, `NNNorm.nnnorm`, `NNNorm.toENorm`

### `NPow` (3)

`NPow`, `NPow.npow`, `NPow.toPow`

### `NegZeroClass` (3)

`NegZeroClass`, `NegZeroClass.toNeg`, `NegZeroClass.toZero`

### `NonUnitalCommRing` (3)

`NonUnitalCommRing`, `NonUnitalCommRing.toNonUnitalNonAssocCommRing`, `NonUnitalCommRing.toNonUnitalRing`

### `NonUnitalCommSemiring` (3)

`NonUnitalCommSemiring`, `NonUnitalCommSemiring.toCommSemigroup`, `NonUnitalCommSemiring.toNonUnitalSemiring`

### `NormedCommRing` (3)

`NormedCommRing`, `NormedCommRing.toNormedRing`, `NormedCommRing.toSeminormedCommRing`

### `OrderRingHom` (3)

`OrderRingHom`, `OrderRingHom.instFunLike`, `OrderRingHom.toRingHom`

### `RelEmbedding` (3)

`RelEmbedding`, `RelEmbedding.instFunLike`, `RelEmbedding.toEmbedding`

### `SMul` (3)

`SMul`, `SMul.comp.smul`, `SMul.smul`

### `SMulWithZero` (3)

`SMulWithZero`, `SMulWithZero.compHom`, `SMulWithZero.toSMulZeroClass`

### `SMulZeroClass` (3)

`SMulZeroClass`, `SMulZeroClass.compFun`, `SMulZeroClass.toSMul`

### `SeminormedCommRing` (3)

`SeminormedCommRing`, `SeminormedCommRing.toNonUnitalSeminormedCommRing`, `SeminormedCommRing.toSeminormedRing`

### `SetLike` (3)

`SetLike`, `SetLike.coe`, `SetLike.instMembership`

### `StarRing` (3)

`StarRing`, `StarRing.toStarAddMonoid`, `StarRing.toStarMul`

### `StrictMono` (3)

`StrictMono`, `StrictMono.orderIso`, `StrictMono.orderIsoOfSurjective`

### `SubNegZeroMonoid` (3)

`SubNegZeroMonoid`, `SubNegZeroMonoid.toNegZeroClass`, `SubNegZeroMonoid.toSubNegMonoid`

### `SubtractionMonoid` (3)

`SubtractionMonoid`, `SubtractionMonoid.toSubNegMonoid`, `SubtractionMonoid.toSubNegZeroMonoid`

### `ZPow` (3)

`ZPow`, `ZPow.toPow`, `ZPow.zpow`

### `ZeroHom` (3)

`ZeroHom`, `ZeroHom.funLike`, `ZeroHom.toFun`

### `instCommSemiringENat` (3)

`instCommSemiringENat`, `instCommSemiringENat._aux_2`, `instCommSemiringENat._aux_7`

### `instDecidableEqRat` (3)

`instDecidableEqRat`, `instDecidableEqRat.decEq`, `instDecidableEqRat.decEq.match_1`

### `npowRec` (3)

`npowRec`, `npowRec._f`, `npowRec.match_1`

### `AddCancelCommMonoid` (2)

`AddCancelCommMonoid`, `AddCancelCommMonoid.toAddCommMonoid`

### `AddCommMagma` (2)

`AddCommMagma`, `AddCommMagma.toAdd`

### `AddHom` (2)

`AddHom`, `AddHom.toFun`

### `AddSemigroup` (2)

`AddSemigroup`, `AddSemigroup.toAdd`

### `AddSemigroupAction` (2)

`AddSemigroupAction`, `AddSemigroupAction.toVAdd`

### `AddSubsemigroup` (2)

`AddSubsemigroup`, `AddSubsemigroup.carrier`

### `AddZeroClass` (2)

`AddZeroClass`, `AddZeroClass.toAddZero`

### `And` (2)

`And`, `And.casesOn`

### `Archimedean` (2)

`Archimedean`, `Archimedean.floorRing`

### `BEq` (2)

`BEq`, `BEq.beq`

### `BiheytingAlgebra` (2)

`BiheytingAlgebra`, `BiheytingAlgebra.toHNot`

### `Bot` (2)

`Bot`, `Bot.bot`

### `Char` (2)

`Char`, `Char.val`

### `CommMagma` (2)

`CommMagma`, `CommMagma.toMul`

### `CommMonoid` (2)

`CommMonoid`, `CommMonoid.toMonoid`

### `Compl` (2)

`Compl`, `Compl.compl`

### `CompleteAtomicBooleanAlgebra` (2)

`CompleteAtomicBooleanAlgebra`, `CompleteAtomicBooleanAlgebra.toCompleteBooleanAlgebra`

### `CompleteDistribLattice` (2)

`CompleteDistribLattice`, `CompleteDistribLattice.toFrame`

### `ConditionallyCompletePartialOrderInf` (2)

`ConditionallyCompletePartialOrderInf`, `ConditionallyCompletePartialOrderInf.toInfSet`

### `ContinuousENorm` (2)

`ContinuousENorm`, `ContinuousENorm.toENorm`

### `DFunLike` (2)

`DFunLike`, `DFunLike.coe`

### `DenselyNormedField` (2)

`DenselyNormedField`, `DenselyNormedField.toNormedField`

### `Dist` (2)

`Dist`, `Dist.dist`

### `DistribLattice` (2)

`DistribLattice`, `DistribLattice.toLattice`

### `DistribMulActionHom` (2)

`DistribMulActionHom`, `DistribMulActionHom.id`

### `Div` (2)

`Div`, `Div.div`

### `Dvd` (2)

`Dvd`, `Dvd.dvd`

### `EDist` (2)

`EDist`, `EDist.edist`

### `ENorm` (2)

`ENorm`, `ENorm.enorm`

### `EmptyCollection` (2)

`EmptyCollection`, `EmptyCollection.emptyCollection`

### `EuclideanSpace` (2)

`EuclideanSpace`, `EuclideanSpace.single`

### `False` (2)

`False`, `False.elim`

### `FloorSemiring` (2)

`FloorSemiring`, `FloorSemiring.floor`

### `GaloisConnection` (2)

`GaloisConnection`, `GaloisConnection.liftOrderTop`

### `HAdd` (2)

`HAdd`, `HAdd.hAdd`

### `HDiv` (2)

`HDiv`, `HDiv.hDiv`

### `HImp` (2)

`HImp`, `HImp.himp`

### `HMod` (2)

`HMod`, `HMod.hMod`

### `HMul` (2)

`HMul`, `HMul.hMul`

### `HNot` (2)

`HNot`, `HNot.hnot`

### `HPow` (2)

`HPow`, `HPow.hPow`

### `HSMul` (2)

`HSMul`, `HSMul.hSMul`

### `HSub` (2)

`HSub`, `HSub.hSub`

### `HVAdd` (2)

`HVAdd`, `HVAdd.hVAdd`

### `HasEquiv` (2)

`HasEquiv`, `HasEquiv.Equiv`

### `HasQuotient` (2)

`HasQuotient`, `HasQuotient.Quotient`

### `InfSet` (2)

`InfSet`, `InfSet.sInf`

### `Inhabited` (2)

`Inhabited`, `Inhabited.default`

### `Insert` (2)

`Insert`, `Insert.insert`

### `IntCast` (2)

`IntCast`, `IntCast.intCast`

### `Inter` (2)

`Inter`, `Inter.inter`

### `Inv` (2)

`Inv`, `Inv.inv`

### `InvOneClass` (2)

`InvOneClass`, `InvOneClass.toInv`

### `InvolutiveStar` (2)

`InvolutiveStar`, `InvolutiveStar.toStar`

### `IsDenseInducing` (2)

`IsDenseInducing`, `IsDenseInducing.extend`

### `LT` (2)

`LT`, `LT.lt`

### `Max` (2)

`Max`, `Max.max`

### `Membership` (2)

`Membership`, `Membership.mem`

### `Min` (2)

`Min`, `Min.min`

### `Mod` (2)

`Mod`, `Mod.mod`

### `MonoidHomClass` (2)

`MonoidHomClass`, `MonoidHomClass.toMonoidHom`

### `Mul` (2)

`Mul`, `Mul.mul`

### `MulHomClass` (2)

`MulHomClass`, `MulHomClass.toMulHom`

### `MulOneClass` (2)

`MulOneClass`, `MulOneClass.toMulOne`

### `NNRatCast` (2)

`NNRatCast`, `NNRatCast.nnratCast`

### `NatCast` (2)

`NatCast`, `NatCast.natCast`

### `NatPow` (2)

`NatPow`, `NatPow.pow`

### `Neg` (2)

`Neg`, `Neg.neg`

### `NegMemClass` (2)

`NegMemClass`, `NegMemClass.neg`

### `NonUnitalNonAssocCommRing` (2)

`NonUnitalNonAssocCommRing`, `NonUnitalNonAssocCommRing.toNonUnitalNonAssocRing`

### `NonUnitalRing` (2)

`NonUnitalRing`, `NonUnitalRing.toNonUnitalNonAssocRing`

### `NonUnitalSeminormedCommRing` (2)

`NonUnitalSeminormedCommRing`, `NonUnitalSeminormedCommRing.toNonUnitalSeminormedRing`

### `NonUnitalSemiring` (2)

`NonUnitalSemiring`, `NonUnitalSemiring.toNonUnitalNonAssocSemiring`

### `Nonempty` (2)

`Nonempty`, `Nonempty.some`

### `NonemptyChain` (2)

`NonemptyChain`, `NonemptyChain.carrier`

### `Norm` (2)

`Norm`, `Norm.norm`

### `OfNat` (2)

`OfNat`, `OfNat.ofNat`

### `OneHom` (2)

`OneHom`, `OneHom.toFun`

### `OneHomClass` (2)

`OneHomClass`, `OneHomClass.toOneHom`

### `Ord` (2)

`Ord`, `Ord.compare`

### `OrderBot` (2)

`OrderBot`, `OrderBot.toBot`

### `OrderTop` (2)

`OrderTop`, `OrderTop.toTop`

### `PLift` (2)

`PLift`, `PLift.down`

### `Pow` (2)

`Pow`, `Pow.pow`

### `PreOpposite` (2)

`PreOpposite`, `PreOpposite.unop'`

### `Pure` (2)

`Pure`, `Pure.pure`

### `RatCast` (2)

`RatCast`, `RatCast.ratCast`

### `SDiff` (2)

`SDiff`, `SDiff.sdiff`

### `SProd` (2)

`SProd`, `SProd.sprod`

### `Semigroup` (2)

`Semigroup`, `Semigroup.toMul`

### `SemigroupAction` (2)

`SemigroupAction`, `SemigroupAction.toSMul`

### `Setoid` (2)

`Setoid`, `Setoid.r`

### `Singleton` (2)

`Singleton`, `Singleton.singleton`

### `Star` (2)

`Star`, `Star.star`

### `StarAddMonoid` (2)

`StarAddMonoid`, `StarAddMonoid.toInvolutiveStar`

### `StarMul` (2)

`StarMul`, `StarMul.toInvolutiveStar`

### `StrictMonoOn` (2)

`StrictMonoOn`, `StrictMonoOn.orderIso`

### `Sub` (2)

`Sub`, `Sub.sub`

### `SubtractionCommMonoid` (2)

`SubtractionCommMonoid`, `SubtractionCommMonoid.toSubtractionMonoid`

### `SupSet` (2)

`SupSet`, `SupSet.sSup`

### `Top` (2)

`Top`, `Top.top`

### `UInt8` (2)

`UInt8`, `UInt8.ofNat`

### `ULift` (2)

`ULift`, `ULift.down`

### `Union` (2)

`Union`, `Union.union`

### `Unit` (2)

`Unit`, `Unit.unit`

### `VAdd` (2)

`VAdd`, `VAdd.vadd`

### `WeakPseudoEMetricSpace` (2)

`WeakPseudoEMetricSpace`, `WeakPseudoEMetricSpace.toEDist`

### `WellFoundedLT` (2)

`WellFoundedLT`, `WellFoundedLT.conditionallyCompleteLinearOrderBot`

### `ZeroHomClass` (2)

`ZeroHomClass`, `ZeroHomClass.toZeroHom`

### `ZeroMemClass` (2)

`ZeroMemClass`, `ZeroMemClass.zero`

### `cond` (2)

`cond`, `cond.match_1`

### `decidableEqOfDecidableLE` (2)

`decidableEqOfDecidableLE`, `decidableEqOfDecidableLE.match_1`

### `instAddENat` (2)

`instAddENat`, `instAddENat._aux_1`

### `instDecidableAnd` (2)

`instDecidableAnd`, `instDecidableAnd.match_1`

### `instLEENat` (2)

`instLEENat`, `instLEENat._aux_1`

### `instLTENat` (2)

`instLTENat`, `instLTENat._aux_1`

### `instTopENat` (2)

`instTopENat`, `instTopENat._aux_1`

### `nsmulRec` (2)

`nsmulRec`, `nsmulRec._f`

### `zpowRec` (2)

`zpowRec`, `zpowRec.match_1`

### `Acc` (1)

`Acc`

### `AddCircle` (1)

`AddCircle`

### `AddLeftMono` (1)

`AddLeftMono`

### `BddAbove` (1)

`BddAbove`

### `BddBelow` (1)

`BddBelow`

### `BorelSpace` (1)

`BorelSpace`

### `Cauchy` (1)

`Cauchy`

### `ClusterPt` (1)

`ClusterPt`

### `CompleteSpace` (1)

`CompleteSpace`

### `Continuous` (1)

`Continuous`

### `ContinuousAdd` (1)

`ContinuousAdd`

### `ContinuousConstSMul` (1)

`ContinuousConstSMul`

### `ContinuousNeg` (1)

`ContinuousNeg`

### `Countable` (1)

`Countable`

### `Covariant` (1)

`Covariant`

### `CovariantClass` (1)

`CovariantClass`

### `DFinsupp` (1)

`DFinsupp.instEquivLikeLinearEquiv`

### `DecidableEq` (1)

`DecidableEq`

### `DecidableLE` (1)

`DecidableLE`

### `DecidableLT` (1)

`DecidableLT`

### `DecidablePred` (1)

`DecidablePred`

### `DecidableRel` (1)

`DecidableRel`

### `Dense` (1)

`Dense`

### `DenseRange` (1)

`DenseRange`

### `DirectedOn` (1)

`DirectedOn`

### `Disjoint` (1)

`Disjoint`

### `Equivalence` (1)

`Equivalence`

### `Fact` (1)

`Fact`

### `Finite` (1)

`Finite`

### `FiniteDimensional` (1)

`FiniteDimensional`

### `FunLike` (1)

`FunLike`

### `GE` (1)

`GE.ge`

### `GT` (1)

`GT.gt`

### `GeneralizedCoheytingAlgebra` (1)

`GeneralizedCoheytingAlgebra`

### `HEq` (1)

`HEq`

### `HasSum` (1)

`HasSum`

### `Iff` (1)

`Iff`

### `Inseparable` (1)

`Inseparable`

### `InvImage` (1)

`InvImage`

### `IsAbsoluteValue` (1)

`IsAbsoluteValue`

### `IsAddLeftRegular` (1)

`IsAddLeftRegular`

### `IsBoundedSMul` (1)

`IsBoundedSMul`

### `IsCauSeq` (1)

`IsCauSeq`

### `IsChain` (1)

`IsChain`

### `IsClosed` (1)

`IsClosed`

### `IsCompact` (1)

`IsCompact`

### `IsGLB` (1)

`IsGLB`

### `IsGreatest` (1)

`IsGreatest`

### `IsLUB` (1)

`IsLUB`

### `IsLeast` (1)

`IsLeast`

### `IsLeftCancelAdd` (1)

`IsLeftCancelAdd`

### `IsOpen` (1)

`IsOpen`

### `IsOrderedAddMonoid` (1)

`IsOrderedAddMonoid`

### `IsOrderedCancelAddMonoid` (1)

`IsOrderedCancelAddMonoid`

### `IsOrderedRing` (1)

`IsOrderedRing`

### `IsScalarTower` (1)

`IsScalarTower`

### `IsStrictOrderedRing` (1)

`IsStrictOrderedRing`

### `IsTopologicalAddGroup` (1)

`IsTopologicalAddGroup`

### `IsUniformAddGroup` (1)

`IsUniformAddGroup`

### `IsUniformInducing` (1)

`IsUniformInducing`

### `IsWellFounded` (1)

`IsWellFounded`

### `LeftCommutative` (1)

`LeftCommutative`

### `LinearIndepOn` (1)

`LinearIndepOn`

### `LinearIndependent` (1)

`LinearIndependent`

### `MeasurableSet` (1)

`MeasurableSet`

### `Metric` (1)

`Metric.eball`

### `MonoidWithZeroHomClass` (1)

`MonoidWithZeroHomClass`

### `Monotone` (1)

`Monotone`

### `MulAut` (1)

`MulAut`

### `MulPosMono` (1)

`MulPosMono`

### `MulPosStrictMono` (1)

`MulPosStrictMono`

### `Ne` (1)

`Ne`

### `Nontrivial` (1)

`Nontrivial`

### `Not` (1)

`Not`

### `Or` (1)

`Or`

### `Ordering` (1)

`Ordering`

### `PProd` (1)

`PProd`

### `PUnit` (1)

`PUnit`

### `Pairwise` (1)

`Pairwise`

### `PosMulMono` (1)

`PosMulMono`

### `PosMulStrictMono` (1)

`PosMulStrictMono`

### `R1Space` (1)

`R1Space`

### `Relator` (1)

`Relator.LiftFun`

### `RiemannHypothesis` (1)

`RiemannHypothesis`

### `RingAut` (1)

`RingAut`

### `RingHomCompTriple` (1)

`RingHomCompTriple`

### `RingHomInvPair` (1)

`RingHomInvPair`

### `SMulCommClass` (1)

`SMulCommClass`

### `SemigroupWithZero` (1)

`SemigroupWithZero`

### `Specializes` (1)

`Specializes`

### `Std` (1)

`Std.Total`

### `Subsingleton` (1)

`Subsingleton`

### `Substring` (1)

`Substring.Raw`

### `Summable` (1)

`Summable`

### `T0Space` (1)

`T0Space`

### `Topology` (1)

`Topology.IsInducing`

### `True` (1)

`True`

### `UniformContinuous` (1)

`UniformContinuous`

### `UnitAddCircle` (1)

`UnitAddCircle`

### `ZeroLEOneClass` (1)

`ZeroLEOneClass`

### `abs` (1)

`abs`

### `absurd` (1)

`absurd`

### `autoParam` (1)

`autoParam`

### `borel` (1)

`borel`

### `closure` (1)

`closure`

### `compareOfLessAndEq` (1)

`compareOfLessAndEq`

### `conditionallyCompleteLatticeOfLatticeOfsInf` (1)

`conditionallyCompleteLatticeOfLatticeOfsInf`

### `conditionallyCompleteLatticeOfsInf` (1)

`conditionallyCompleteLatticeOfsInf`

### `decEq` (1)

`decEq`

### `decidableLTOfDecidableLE` (1)

`decidableLTOfDecidableLE`

### `decidable_of_decidable_of_iff` (1)

`decidable_of_decidable_of_iff`

### `decidable_of_iff` (1)

`decidable_of_iff`

### `decidable_of_iff'` (1)

`decidable_of_iff'`

### `dite` (1)

`dite`

### `essSup` (1)

`essSup`

### `finCongr` (1)

`finCongr`

### `finsum` (1)

`finsum`

### `iInf` (1)

`iInf`

### `iSup` (1)

`iSup`

### `id` (1)

`id`

### `inferInstance` (1)

`inferInstance`

### `instAddNat` (1)

`instAddNat`

### `instBEqOfDecidableEq` (1)

`instBEqOfDecidableEq`

### `instCompleteSemilatticeInfOrderDualOfCompleteSemilatticeSup` (1)

`instCompleteSemilatticeInfOrderDualOfCompleteSemilatticeSup`

### `instCompleteSemilatticeSupOrderDualOfCompleteSemilatticeInf` (1)

`instCompleteSemilatticeSupOrderDualOfCompleteSemilatticeInf`

### `instDecidableEqBool` (1)

`instDecidableEqBool`

### `instDecidableEqList` (1)

`instDecidableEqList.match_1`

### `instDecidableEqNat` (1)

`instDecidableEqNat`

### `instDecidableEqProd` (1)

`instDecidableEqProd.match_3`

### `instDecidableNot` (1)

`instDecidableNot`

### `instDecidableOr` (1)

`instDecidableOr`

### `instDistribLatticeOfLinearOrder` (1)

`instDistribLatticeOfLinearOrder`

### `instDistribOfSemiring` (1)

`instDistribOfSemiring`

### `instFunLikeOrderIso` (1)

`instFunLikeOrderIso`

### `instHAdd` (1)

`instHAdd`

### `instHDiv` (1)

`instHDiv`

### `instHMod` (1)

`instHMod`

### `instHMul` (1)

`instHMul`

### `instHPow` (1)

`instHPow`

### `instHSMul` (1)

`instHSMul`

### `instHSub` (1)

`instHSub`

### `instHVAdd` (1)

`instHVAdd`

### `instHasEquivOfSetoid` (1)

`instHasEquivOfSetoid`

### `instInfSetUniformSpace` (1)

`instInfSetUniformSpace`

### `instInnerProductSpaceRealComplex` (1)

`instInnerProductSpaceRealComplex`

### `instLENat` (1)

`instLENat`

### `instLTNat` (1)

`instLTNat`

### `instLatticeInt` (1)

`instLatticeInt`

### `instMinNat` (1)

`instMinNat`

### `instMinUniformSpace` (1)

`instMinUniformSpace`

### `instMulActionNatOfAddMonoid` (1)

`instMulActionNatOfAddMonoid`

### `instMulNat` (1)

`instMulNat`

### `instMulZeroClassOfSemiring` (1)

`instMulZeroClassOfSemiring`

### `instMulZeroOneClassOfSemiring` (1)

`instMulZeroOneClassOfSemiring`

### `instNatCastInt` (1)

`instNatCastInt`

### `instNatPowNat` (1)

`instNatPowNat`

### `instOfNat` (1)

`instOfNat`

### `instOfNatAtLeastTwo` (1)

`instOfNatAtLeastTwo`

### `instOfNatNat` (1)

`instOfNatNat`

### `instOrdInt` (1)

`instOrdInt`

### `instOrdNat` (1)

`instOrdNat`

### `instPowNat` (1)

`instPowNat`

### `instPreorderENat` (1)

`instPreorderENat`

### `instRatCastRat` (1)

`instRatCastRat`

### `instSMulOfMul` (1)

`instSMulOfMul`

### `instSetLikeNonemptyChain` (1)

`instSetLikeNonemptyChain`

### `instStarRingReal` (1)

`instStarRingReal`

### `instSubNat` (1)

`instSubNat`

### `instTopologicalSpaceProd` (1)

`instTopologicalSpaceProd`

### `instTopologicalSpaceSubtype` (1)

`instTopologicalSpaceSubtype`

### `instUniformSpaceProd` (1)

`instUniformSpaceProd`

### `instUniformSpaceSubtype` (1)

`instUniformSpaceSubtype`

### `instZeroAddMonoidHom` (1)

`instZeroAddMonoidHom`

### `interior` (1)

`interior`

### `ite` (1)

`ite`

### `jacobiTheta₂` (1)

`jacobiTheta₂`

### `jacobiTheta₂_term` (1)

`jacobiTheta₂_term`

### `lowerBounds` (1)

`lowerBounds`

### `maxOfLe` (1)

`maxOfLe`

### `measureSpaceOfInnerProductSpace` (1)

`measureSpaceOfInnerProductSpace`

### `mellin` (1)

`mellin`

### `minOfLe` (1)

`minOfLe`

### `namedPattern` (1)

`namedPattern`

### `nhds` (1)

`nhds`

### `nhdsWithin` (1)

`nhdsWithin`

### `optParam` (1)

`optParam`

### `outParam` (1)

`outParam`

### `parallelepiped` (1)

`parallelepiped`

### `rfl` (1)

`rfl`

### `riemannZeta` (1)

`riemannZeta`

### `semiOutParam` (1)

`semiOutParam`

### `starAddEquiv` (1)

`starAddEquiv`

### `starMulAut` (1)

`starMulAut`

### `starMulOfComm` (1)

`starMulOfComm`

### `starRingAut` (1)

`starRingAut`

### `starRingEnd` (1)

`starRingEnd`

### `starRingOfComm` (1)

`starRingOfComm`

### `stdOrthonormalBasis` (1)

`stdOrthonormalBasis`

### `trueSetoid` (1)

`trueSetoid`

### `tsum` (1)

`tsum`

### `uniformSpaceOfEDist` (1)

`uniformSpaceOfEDist`

### `uniformity` (1)

`uniformity`

### `upperBounds` (1)

`upperBounds`

### `zsmulRec` (1)

`zsmulRec`
