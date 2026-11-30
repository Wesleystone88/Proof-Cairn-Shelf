# Spine of `Ladder.odd_meets_gauss`

Made by `tools/spine.py`. Index `ad5b05a059cb18b1...`.

**Stone 1a of FRAMEWORK.md Addendum 6, run 2026-11-30: the check held.** Run with
`--brute-force --tree`: for **all 40 nodes, the top included**, deleting the node and walking
again loses exactly its region, and the reached set equals `path_find.py`'s. Tree and
brute force take their edges from the same reading of the index, so this checks the tree, not
the edges.

| | |
|---|---|
| Declarations reached, not counting the top | 39 |
| Children of the top in the spine | 27 |
| Their regions add up to | 39 |
| Depth of the spine | 2 |
| Names used but not defined in the export | none |

A declaration's **region** is itself and everything only it leads to. Shares are of the declarations reached, not counting the top.

## Children of the top

| Region | Share | Spine depth | Kind | Name |
|---|---|---|---|---|
| 4 | 10.26% | 1 | thm | `Ladder.add_comm` |
| 3 | 7.69% | 1 | thm | `Ladder.gauss` |
| 3 | 7.69% | 1 | thm | `Ladder.oddSum_eq_square` |
| 2 | 5.13% | 1 | def | `Ladder.instAddN` |
| 2 | 5.13% | 1 | def | `Ladder.instMulN` |
| 2 | 5.13% | 1 | thm | `Ladder.succ_mul` |
| 2 | 5.13% | 1 | def | `instHAdd` |
| 2 | 5.13% | 1 | def | `instHMul` |
| 1 | 2.56% | 1 | inductive | `Add` |
| 1 | 2.56% | 1 | inductive | `Eq` |
| 1 | 2.56% | 1 | def | `Eq.mpr` |
| 1 | 2.56% | 1 | thm | `Eq.symm` |
| 1 | 2.56% | 1 | inductive | `HAdd` |
| 1 | 2.56% | 1 | def | `HAdd.hAdd` |
| 1 | 2.56% | 1 | inductive | `HMul` |
| 1 | 2.56% | 1 | def | `HMul.hMul` |
| 1 | 2.56% | 1 | inductive | `Ladder.N` |
| 1 | 2.56% | 1 | thm | `Ladder.add_assoc` |
| 1 | 2.56% | 1 | thm | `Ladder.add_succ` |
| 1 | 2.56% | 1 | thm | `Ladder.mul_succ` |
| 1 | 2.56% | 1 | def | `Ladder.oddSum` |
| 1 | 2.56% | 1 | def | `Ladder.triSum` |
| 1 | 2.56% | 1 | inductive | `Mul` |
| 1 | 2.56% | 1 | thm | `congrArg` |
| 1 | 2.56% | 1 | def | `id` |
| 1 | 2.56% | 1 | def | `outParam` |
| 1 | 2.56% | 1 | def | `rfl` |

## Largest regions

| Region | Share | Spine depth | Kind | Name |
|---|---|---|---|---|
| 4 | 10.26% | 1 | thm | `Ladder.add_comm` |
| 3 | 7.69% | 1 | thm | `Ladder.gauss` |
| 3 | 7.69% | 1 | thm | `Ladder.oddSum_eq_square` |
| 2 | 5.13% | 1 | def | `Ladder.instAddN` |
| 2 | 5.13% | 1 | def | `Ladder.instMulN` |
| 2 | 5.13% | 1 | thm | `Ladder.succ_mul` |
| 2 | 5.13% | 1 | def | `instHAdd` |
| 2 | 5.13% | 1 | def | `instHMul` |
| 1 | 2.56% | 1 | inductive | `Add` |
| 1 | 2.56% | 2 | def | `Add.add` |
| 1 | 2.56% | 1 | inductive | `Eq` |
| 1 | 2.56% | 1 | def | `Eq.mpr` |
| 1 | 2.56% | 1 | thm | `Eq.symm` |
| 1 | 2.56% | 1 | inductive | `HAdd` |
| 1 | 2.56% | 1 | def | `HAdd.hAdd` |
| 1 | 2.56% | 1 | inductive | `HMul` |
| 1 | 2.56% | 1 | def | `HMul.hMul` |
| 1 | 2.56% | 1 | inductive | `Ladder.N` |
| 1 | 2.56% | 2 | def | `Ladder.add` |
| 1 | 2.56% | 1 | thm | `Ladder.add_assoc` |

Folded: helper names grouped with their parents. A group's region is the union of its members' regions, so folded sizes do not add up.

## Children of the top, folded

| Region (union) | Share | Members | Name |
|---|---|---|---|
| 4 | 10.26% | 1 | `Ladder.add_comm` |
| 3 | 7.69% | 1 | `Ladder.gauss` |
| 3 | 7.69% | 1 | `Ladder.oddSum_eq_square` |
| 2 | 5.13% | 1 | `Ladder.instAddN` |
| 2 | 5.13% | 1 | `Ladder.instMulN` |
| 2 | 5.13% | 1 | `Ladder.succ_mul` |
| 2 | 5.13% | 1 | `instHAdd` |
| 2 | 5.13% | 1 | `instHMul` |
| 1 | 2.56% | 1 | `Add` |
| 1 | 2.56% | 1 | `Eq` |
| 1 | 2.56% | 1 | `Eq.mpr` |
| 1 | 2.56% | 1 | `Eq.symm` |
| 1 | 2.56% | 1 | `HAdd` |
| 1 | 2.56% | 1 | `HAdd.hAdd` |
| 1 | 2.56% | 1 | `HMul` |
| 1 | 2.56% | 1 | `HMul.hMul` |
| 1 | 2.56% | 1 | `Ladder.N` |
| 1 | 2.56% | 1 | `Ladder.add_assoc` |
| 1 | 2.56% | 1 | `Ladder.add_succ` |
| 1 | 2.56% | 1 | `Ladder.mul_succ` |
| 1 | 2.56% | 1 | `Ladder.oddSum` |
| 1 | 2.56% | 1 | `Ladder.triSum` |
| 1 | 2.56% | 1 | `Mul` |
| 1 | 2.56% | 1 | `congrArg` |
| 1 | 2.56% | 1 | `id` |
| 1 | 2.56% | 1 | `outParam` |
| 1 | 2.56% | 1 | `rfl` |

## Largest regions, folded

| Region (union) | Share | Members | Name |
|---|---|---|---|
| 4 | 10.26% | 1 | `Ladder.add_comm` |
| 3 | 7.69% | 1 | `Ladder.gauss` |
| 3 | 7.69% | 1 | `Ladder.oddSum_eq_square` |
| 2 | 5.13% | 1 | `Ladder.instAddN` |
| 2 | 5.13% | 1 | `Ladder.instMulN` |
| 2 | 5.13% | 1 | `Ladder.succ_mul` |
| 2 | 5.13% | 1 | `instHAdd` |
| 2 | 5.13% | 1 | `instHMul` |
| 1 | 2.56% | 1 | `Add` |
| 1 | 2.56% | 1 | `Add.add` |
| 1 | 2.56% | 1 | `Eq` |
| 1 | 2.56% | 1 | `Eq.mpr` |
| 1 | 2.56% | 1 | `Eq.symm` |
| 1 | 2.56% | 1 | `HAdd` |
| 1 | 2.56% | 1 | `HAdd.hAdd` |
| 1 | 2.56% | 1 | `HMul` |
| 1 | 2.56% | 1 | `HMul.hMul` |
| 1 | 2.56% | 1 | `Ladder.N` |
| 1 | 2.56% | 1 | `Ladder.add` |
| 1 | 2.56% | 1 | `Ladder.add_assoc` |

## The spine, drawn

Indented under the declaration it hangs from; the number is its region's size.

- `Ladder.odd_meets_gauss` (40)
  - `Ladder.add_comm` (4)
    - `Ladder.add_zero` (1)
    - `Ladder.succ_add` (1)
    - `Ladder.zero_add` (1)
  - `Ladder.gauss` (3)
    - `Ladder.add_left_comm` (1)
    - `Ladder.triSum_succ` (1)
  - `Ladder.oddSum_eq_square` (3)
    - `Ladder.oddSum_succ` (1)
    - `Ladder.square_succ` (1)
  - `Ladder.instAddN` (2)
    - `Ladder.add` (1)
  - `Ladder.instMulN` (2)
    - `Ladder.mul` (1)
  - `Ladder.succ_mul` (2)
    - `Ladder.add_right_comm` (1)
  - `instHAdd` (2)
    - `Add.add` (1)
  - `instHMul` (2)
    - `Mul.mul` (1)
  - `Add` (1)
  - `Eq` (1)
  - `Eq.mpr` (1)
  - `Eq.symm` (1)
  - `HAdd` (1)
  - `HAdd.hAdd` (1)
  - `HMul` (1)
  - `HMul.hMul` (1)
  - `Ladder.N` (1)
  - `Ladder.add_assoc` (1)
  - `Ladder.add_succ` (1)
  - `Ladder.mul_succ` (1)
  - `Ladder.oddSum` (1)
  - `Ladder.triSum` (1)
  - `Mul` (1)
  - `congrArg` (1)
  - `id` (1)
  - `outParam` (1)
  - `rfl` (1)
