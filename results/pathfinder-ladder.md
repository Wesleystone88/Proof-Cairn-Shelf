# Path finder on the Odd Ladder and the stage-4 fixtures

Made by `python -I tests/check_pathfinder.py <ladder folder> --write`.

| | |
|---|---|
| Answer key | `questions/pathfinder-ladder.json` sha256 `5eb71b2f1ea17d11b1a23a6f0bea8358a4d2cbd3cc8ab4fb9eacdc2514043ec5` |
| Ladder index | fingerprint `ad5b05a059cb18b1f34386a995227ea7e9d45d7cb5ca9550512fc52a994d780d`, 58031 declarations |
| `Ladder.odd_meets_gauss` needs | 39 declarations in all, Lean's core included |
| **Result** | **every check passed** |

| Check | Result | Detail |
|---|---|---|
| needed and not-needed Ladder theorems equal the key | **PASS** | 15 needed, 11 not needed |
| route lengths equal the key's hops | **PASS** | maximum 4; wrong: none |
| every hop of every route is in Lean's uses lists | **PASS** | 43 hops checked; not listed: none |
| nothing used is missing from the export | **PASS** | 0 |
| fixture euclid: equals a walk of the export's text | **PASS** | 210 tops, 926 routes; wrong: none |
| fixture two_plus_three: equals a walk of the export's text | **PASS** | 25 tops, 21 routes; wrong: none |
| fixture synthetic seed 7: equals a walk of the export's text | **PASS** | 154 tops, 188 routes; wrong: none |
| fixture synthetic seed 11: equals a walk of the export's text | **PASS** | 152 tops, 238 routes; wrong: none |
| fixture synthetic seed 23: equals a walk of the export's text | **PASS** | 218 tops, 291 routes; wrong: none |

## Two routes (each name is used by the next)

- `Ladder.add_right_comm` -> `Ladder.succ_mul` -> `Ladder.gauss` -> `Ladder.odd_meets_gauss`
- `Ladder.add_zero` -> `Ladder.add_comm` -> `Ladder.add_left_comm` -> `Ladder.gauss` -> `Ladder.odd_meets_gauss`

## Not needed by the top

`Ladder.add_mul`, `Ladder.mul_add`, `Ladder.mul_assoc`, `Ladder.mul_comm`, `Ladder.mul_one`, `Ladder.mul_zero`, `Ladder.oddSum_zero`, `Ladder.one_mul`, `Ladder.succ_eq_add_one`, `Ladder.triSum_zero`, `Ladder.zero_mul`
