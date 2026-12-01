/-
ModuleOf: which module did every constant come from?

    lean --run ModuleOf.lean MODULE [MODULE ...] > modules.tsv

(In a Lake project: `lake env lean --run ModuleOf.lean MODULE ...`.)

Loads the compiled files of the given modules and everything they import, and
prints one line per constant: its name, a tab, the module that defines it. Lines
are sorted by name. Nothing is elaborated or checked.

Names are written part by part, joined with ".", with no «» quoting, which is how
the shelf's tools print the names in an export.

Written for Lean 4.33.1. Part of Proof-Cairn-Shelf (Apache-2.0).
-/
import Lean

open Lean

def plain : Name → String
  | .anonymous => ""
  | .str .anonymous s => s
  | .str p s => plain p ++ "." ++ s
  | .num .anonymous n => toString n
  | .num p n => plain p ++ "." ++ toString n

def main (args : List String) : IO UInt32 := do
  if args.isEmpty then
    IO.eprintln "usage: lean --run ModuleOf.lean MODULE [MODULE ...]"
    return 2
  initSearchPath (← findSysroot)
  let imports : Array Import := (args.map fun a => ({ module := a.toName } : Import)).toArray
  let env ← importModules imports {} 0
  let modules := env.header.moduleNames
  let mut rows : Array (String × String) := #[]
  for (name, _) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name
      | IO.eprintln s!"no module for {plain name}"
        return 1
    let row := (plain name, plain modules[idx.toNat]!)
    if row.1.any (fun c => c == '\t' || c == '\n' || c == '\r') then
      IO.eprintln s!"a name holds a tab or a line break: {repr row.1}"
      return 1
    rows := rows.push row
  let sorted := rows.qsort fun a b => a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)
  let out ← IO.getStdout
  for (name, module) in sorted do
    out.write s!"{name}\t{module}\n".toUTF8
  out.flush
  IO.eprintln s!"{sorted.size} constants from {modules.size} modules"
  return 0
