# Cutting smaller theorems from inside the RH export

2026-11-30, as pre-registered in [rh-inner-cut-prereg.md](rh-inner-cut-prereg.md) (commit `bcb2cf0`, pushed before the run). Driver: `tools/rh_inner_cut.py`; full record in `rh-inner-cut.json`. Run 16:13 to 16:40.

**nanoda accepts all three cuts.** It is one checker; Lean's own kernel has not been run on these files. This checks that each cut is enough to re-check its own theorem. It says nothing about `riemannHypothesis`.

## Expectations

| Expectation | |
|---|---|
| Each cut keeps well under half of the export | **HELD** |
| Its axioms are a subset of `propext`, `Classical.choice`, `Quot.sound` | **HELD** |
| nanoda accepts it | **HELD** |

## What was kept

Whole export: 1,468,418 declaration lines, 1,065,214,335 expressions, 61,570,595,788 bytes.

| Top | Declarations | Expressions | File | Axioms in the cut |
|---|---|---|---|---|
| `Nat.exists_infinite_primes` | 2,762 (0.188%) | 187,662 (0.018%) | 10,850,645 bytes (0.018%) | `Classical.choice`, `Quot.sound`, `propext` |
| `irrational_sqrt_two` | 10,412 (0.709%) | 742,545 (0.070%) | 43,313,887 bytes (0.070%) | `Classical.choice`, `Quot.sound`, `propext` |
| `Complex.exp_pi_mul_I` | 15,119 (1.030%) | 1,152,711 (0.108%) | 66,927,402 bytes (0.109%) | `Classical.choice`, `Quot.sound`, `propext` |

All three keep the four `Quot` constants. All 26 built-in names the closure rules ask for are in this export and in every cut.

## Checks

| Check | `Nat.exists_infinite_primes` | `irrational_sqrt_two` | `Complex.exp_pi_mul_I` |
|---|---|---|---|
| (a) both builders index it, every file identical | PASS | PASS | PASS |
| (b) nanoda accepts it, strict | PASS (3,099 constants) | PASS (11,283 constants) | PASS (16,252 constants) |
| (c) same portable hash as the original, every kept declaration | PASS (2,762) | PASS (10,412) | PASS (15,119) |
| (d) cutting the cut again gives the same bytes | PASS | PASS | PASS |
| extra: holds everything `path_find.py` says the top needs | PASS (2,754) | PASS (10,405) | PASS (15,113) |

| Cut | SHA-256 |
|---|---|
| `Nat.exists_infinite_primes` | `98f720624dd4bb2b75b0e5aab43a7845ebe27b8bf46cc3772ca27ee15ccc0855` |
| `irrational_sqrt_two` | `8959b0046a6f06c8f924b457c4ebd8b78319867f1ee70981674556ade25bc579` |
| `Complex.exp_pi_mul_I` | `37efdbc8e61cd5ea07fe958c75a8f736af0bc995cc71ab465735a74fe6addc05` |

The files are under `D:\rh-inner-cuts\`.

## The kernel check

`nanoda_bin` 0.4.17 from the Lean 4.36.0 toolchain, as set up in [ladder-cut.md](ladder-cut.md): `propext`, `Classical.choice`, `Quot.sound` permitted, any other axiom in the file an error, Nat and String extensions on, 4 threads. The number of constants it reports checking equals the number in each cut. Each run also printed one "pretty printer error: Unable to print axioms", as on the ladder; it is not a type error.

No new doctored-file controls were run here. The controls that show this nanoda rejects bad input are in [ladder-cut.md](ladder-cut.md).

## Cost

| Top | Mark | Check the marks | Write the cut | Peak memory | nanoda |
|---|---|---|---|---|---|
| `Nat.exists_infinite_primes` | 54 s | 38 s | 403 s | 10.5 GB | 0.3 s |
| `irrational_sqrt_two` | 55 s | 38 s | 404 s | 10.6 GB | 1.3 s |
| `Complex.exp_pi_mul_I` | 55 s | 37 s | 403 s | 10.7 GB | 2.0 s |

Check (c) hashed the kept declarations of all three cuts in the original in one pass of 20 s. `cut_export.py` was used unchanged: its memory goes mostly on the list of dropped ids, so it needs about 11 GB however small the cut.

## A route inside each cut

From `path_find_readable.py` (`--via --fold`), on each cut's own index: the route to the farthest declaration the top needs (first in the alphabet). Read downwards; each name is used by the next.

### `Nat.exists_infinite_primes`: how it comes to need `_private.Init.Prelude.0.isValidChar_UInt32.match_1_1`

```text
_private.Init.Prelude.0.isValidChar_UInt32.match_1_1
  -> _private.Init.Prelude.0.isValidChar_UInt32   [via proof]
  -> Char.ofNatAux   [via proof]
  -> Char.ofNat   [via proof]
  -> Nat.digitChar   [via proof]
  -> Nat.toDigitsCore   [via proof]
  -> Nat.toDigits   [via proof]
  -> Nat.repr   [via proof]
  -> instToStringNat   [via proof]
  -> mkPanicMessageWithDecl   [via proof]
  -> panicWithPosWithDecl   [via proof]
  -> List.get!Internal   [via proof]
  -> List.instGetElem?NatLtLength   [via proof]
  -> Lean.Omega.IntList.get_cons_zero   [via proof]
  -> Lean.Omega.LinearCombo.coordinate_eval_0   [via proof]
  -> Nat.prime_def_lt'   [via proof]
  -> Nat.minFac_prime   [via proof]
  -> Nat.exists_infinite_primes   [via proof]
```

### `irrational_sqrt_two`: how it comes to need `Lean.Grind.AC.Seq.noConfusionType`

```text
Lean.Grind.AC.Seq.noConfusionType
  -> Lean.Grind.AC.Seq.noConfusion   [via statement]
  -> Lean.Grind.AC.Seq.var.noConfusion   [via proof]
  -> Lean.Grind.AC.Seq.var.inj   [via proof]
  -> Lean.Grind.AC.Seq.var.injEq   [via proof]
  -> Lean.Grind.AC.Seq.beq'_eq   [via proof]
  -> Lean.Grind.AC.norm_ac   [via proof]
  -> disjoint_assoc   [via proof]
  -> Filter.mem_inf_principal'   [via proof]
  -> Filter.mem_inf_principal   [via proof]
  -> Filter.HasBasis.inf_principal   [via proof]
  -> nhdsWithin_hasBasis   [via proof]
  -> nhdsWithin_basis_open   [via proof]
  -> mem_nhdsWithin   [via proof]
  -> isPreconnected_Icc_aux   [via proof]
  -> isPreconnected_Icc   [via proof]
  -> isPreconnected_uIcc   [via proof]
  -> Set.OrdConnected.isPreconnected   [via proof]
  -> ordered_connected_space   [via proof]
  -> Continuous.surjective   [via proof]
  -> NNReal.powOrderIso   [via proof]
  -> NNReal.sqrt   [via proof]
  -> Real.sqrt   [via proof]
  -> irrational_sqrt_two   [via statement]
```

### `Complex.exp_pi_mul_I`: how it comes to need `Nat.add_one_inj`

```text
Nat.add_one_inj
  -> List.length_filter_eq_length_iff   [via proof]
  -> List.countP_eq_length   [via proof]
  -> List.count_eq_length   [via proof]
  -> List.count_replicate_self   [via proof]
  -> List.replicate_sublist_iff   [via proof]
  -> List.nodup_iff_count_le_one   [via proof]
  -> List.nodup_iff_count_eq_one   [via proof]
  -> List.count_eq_one_of_mem   [via proof]
  -> List.Perm.dedup   [via proof]
  -> Multiset.dedup   [via proof]
  -> Multiset.toFinset   [via proof]
  -> Finset.image   [via proof]
  -> Set.fintypeImage   [via proof]
  -> Finite.Set.finite_image   [via proof]
  -> Set.Finite.image   [via proof]
  -> Set.Finite.isOpen_biInter   [via proof]
  -> Set.Finite.isClosed_biUnion   [via proof]
  -> Set.Finite.isClosed   [via proof]
  -> t1Space_TFAE   [via proof]
  -> t1Space_iff_disjoint_pure_nhds   [via proof]
  -> T2Space.t1Space   [via proof]
  -> isClosed_nonneg   [via proof]
  -> HasSolidNorm.orderClosedTopology   [via proof]
  -> Real.exists_cos_eq_zero   [via proof]
  -> Real.pi   [via proof]
  -> Complex.exp_pi_mul_I   [via statement]
```

These are dependencies of the proof as Lean stores it, not steps a mathematician would name. The first route runs through the code that formats an error message.

## Limits

- **One checker.** nanoda accepting a cut shows the cut is enough for nanoda to check what is in it. Lean's kernel, and other checkers, were not run.
- Checks (c) and the extra one use tools written by the same author as the cutter.
- Three small theorems, each about 1% of the export or less. A cut of `riemannHypothesis` itself was not made or checked here.
