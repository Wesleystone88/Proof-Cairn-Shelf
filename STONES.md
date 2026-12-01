# Lay a stone

*Nobody carries the mountain. Everyone carries a stone.*

A cairn is the pile of stones hikers build to mark a trail. Each person who passes adds
one. The pile belongs to everyone, and every stone in it was carried by somebody.

Proof-Cairn-Shelf works the same way. Every piece of checked work is a **stone**: a record
in this repository, with a fingerprint and the name of the person who laid it. The shelf's
cairn is every stone together. And everyone who lays stones carries their own cairn too:
the stones with their name on them, which they can point anyone to.

## The ladder of stones

Start at the bottom. The first stone takes about 15 minutes, most of it installing Lean.

| Stone | What you do | Time | What you get | Open now? |
|---|---|---|---|---|
| 0. Watch | Watch the [ladder video](https://wesleystone88.github.io/Proof-Cairn-Shelf/ladder/odd-ladder.mp4), step through [the ladder](https://wesleystone88.github.io/Proof-Cairn-Shelf/ladder/), star the repo, share it | 1 minute | Counted in the stars, no list | Yes |
| 1. Match a fingerprint | Rebuild the Odd Ladder and post its fingerprint ([below](#your-first-stone-match-the-ladders-fingerprint)) | 15 minutes | Your name on the Checkers list | Yes |
| 2. Answer blind | Answer a blind-round question with your own tool, sealed before you see ours ([OUTSIDER.md](OUTSIDER.md)) | An afternoon | Your name on the receipt, which moves the answer up to Replicated | Yes |
| 3. Pin a claim | Find where a claim about a big proof lives (file, line, declaration) and run the path check on it | 1 to 2 hours | Your name on that pin | Not yet: the claims board is being built |
| 4. Build a second tool | Write your own index builder from the spec ([INDEX.md](INDEX.md)) | Days | Co-author on that stage's results | Yes |
| 5. Bring your compute | Check one piece of a giant proof on your own machine | Hours of machine time | Your name and machine on that piece's receipt | Not yet: proofs can't be split into pieces yet |

## Your first stone: match the ladder's fingerprint

You need Python 3 and Lean 4. No Mathlib and no `lake`.

1. Install Lean's version manager, elan: <https://github.com/leanprover/elan>.
2. Get this repository (**Code → Download ZIP**, or `git clone`) and open the
   `samples/ladder` folder in a terminal.
3. Our run used Lean 4.33.1. Install it with
   `elan toolchain install leanprover/lean4:v4.33.1`, then select it:
   - Windows PowerShell: `$env:ELAN_TOOLCHAIN='leanprover/lean4:v4.33.1'`
   - macOS or Linux: `export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1`
4. Run `python watch.py` (on Mac or Linux, use `python3`). It checks `Ladder.lean`, watches
   every move and writes `ladder-data.json`.
5. Run `python fingerprint.py`.
6. Open an issue titled **Stone 1: ladder fingerprint**. Paste what `fingerprint.py`
   printed, and say your operating system, the name or handle you want credited (or
   "no credit"), and whether AI helped you.

Our run (Lean 4.33.1 on Windows) printed:

```
Ladder.lean       unchanged
Lean              Lean (version 4.33.1, x86_64-w64-windows-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
Theorems          27
Moves             106
Using any axiom   0
Fingerprint       de446933fa100dcd48474d7439355d747a7af762bb2d04d772d8a33bcbf94a89
```

A match on another operating system is a stone. A run on a different Lean version is a
stone too, match or not, because it shows how far the fingerprint holds. A careful
mismatch counts as much as a match.

## A stone for someone with the RH build

An export of a proof does not say which file each declaration came from. Lean knows, but only
where the project is built. **We can't run this on RH ourselves:** we have the export and the
source, not the build, which needs Mathlib and a large machine.

If you have the RH project built (Lean 4.33.1), then from its folder, after `lake build Main`:

```
lake env lean --run /path/to/ModuleOf.lean Main > rh-modules.tsv
```

[`tools/lean/ModuleOf.lean`](tools/lean/ModuleOf.lean) is a short program: read it before you
run it. It only reads compiled files and prints one line per constant, the name and its module.
Use a Unix shell or `cmd`: Windows PowerShell's `>` re-encodes the text and changes the
fingerprint. We don't know how much memory or time it needs on a project this size.

Then open an issue titled **Stone: RH module list** with the file's SHA-256 and line count, the
source commit you built, your Lean version and operating system, and whether AI helped you. Don't
attach the file. It counts as a stone once a second person's run agrees with yours.

On the Odd Ladder it gave 66,051 lines, all checks passing:
[module-split-ladder.md](results/module-split-ladder.md).

## How credit works

1. **Credit comes after another person's check.** A stone counts once a second person has
   checked it and agrees. A second tool or a written test run by whoever made the thing is
   worth recording, and the shelf shows it as **checked by its maker**, but it is not a
   stone yet. (Changed on 30 November 2026; before that, a second tool or a written test
   was enough.)
2. **Mismatches are stones too.** Disagreeing with care is a contribution, not a failure.
3. **Say how AI helped.** Every stone says whether AI was used and how. This project is
   built with AI help, and says so.
4. **Nothing counts for volume alone.** No points for posts, comments or lines of code,
   and no way to pay for rank.
5. **You choose how you're named.** A real name, a handle, or no credit. Names go into
   permanent records (release notes, and citable releases once those start), so decide
   before your first stone lands.

Everyone who has laid a checked stone is listed in [CONTRIBUTORS.md](CONTRIBUTORS.md).
