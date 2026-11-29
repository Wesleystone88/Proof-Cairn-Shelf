/-
  The Odd Ladder
  ==============
  Natural numbers built from nothing, then 27 small facts that climb to one
  bigger fact. No Mathlib: only Lean itself.

  The top of the ladder says that two towers meet:

      (1 + 3 + 5 + ... + the n-th odd number) + n  =  2 x (0 + 1 + 2 + ... + n)

  Every proof is a handful of easy moves, one move per line:
    * `rfl`        : both sides compute to the same thing, so it is true.
    * `rw [fact]`  : swap the left side of a known fact for its right side.
                     After each swap Lean checks whether both sides now match.
    * `induction`  : prove it for zero, then show that if it holds for k it
                     holds for the next number. That covers every number.
-/

namespace Ladder

/-- A number is either zero, or the next number after another number. -/
inductive N where
  | zero : N
  | succ : N → N

open N

/-! ## Rung 0: the definitions -/

/-- Adding: `m + zero = m`, and `m + succ n = succ (m + n)`. -/
noncomputable def add (m n : N) : N :=
  N.rec (motive := fun _ => N) m (fun (_ : N) (r : N) => succ r) n

noncomputable instance : Add N := ⟨add⟩

/-- Multiplying: `m * zero = zero`, and `m * succ n = m * n + m`. -/
noncomputable def mul (m n : N) : N :=
  N.rec (motive := fun _ => N) zero (fun (_ : N) (r : N) => r + m) n

noncomputable instance : Mul N := ⟨mul⟩

/-- The sum of the first n odd numbers, 1 + 3 + 5 + ...
    The odd number that comes after k of them is `succ (k + k)`, that is 2k + 1. -/
noncomputable def oddSum (n : N) : N :=
  N.rec (motive := fun _ => N) zero (fun (k : N) (r : N) => r + succ (k + k)) n

/-- The sum 0 + 1 + 2 + ... + n. -/
noncomputable def triSum (n : N) : N :=
  N.rec (motive := fun _ => N) zero (fun (k : N) (r : N) => r + succ k) n

/-! ## Rung 1: facts that are true just by computing -/

/-- Adding zero changes nothing. -/
theorem add_zero (m : N) : m + zero = m := by
  rfl

/-- Adding the next number is the next number of the sum. -/
theorem add_succ (m n : N) : m + succ n = succ (m + n) := by
  rfl

/-- Anything times zero is zero. -/
theorem mul_zero (m : N) : m * zero = zero := by
  rfl

/-- Times the next number: one more copy of m. -/
theorem mul_succ (m n : N) : m * succ n = m * n + m := by
  rfl

/-- No odd numbers add up to zero. -/
theorem oddSum_zero : oddSum zero = zero := by
  rfl

/-- One more odd number: add 2k + 1. -/
theorem oddSum_succ (k : N) : oddSum (succ k) = oddSum k + succ (k + k) := by
  rfl

/-- The sum up to zero is zero. -/
theorem triSum_zero : triSum zero = zero := by
  rfl

/-- One step further: add the next number. -/
theorem triSum_succ (k : N) : triSum (succ k) = triSum k + succ k := by
  rfl

/-- The next number is the number plus one. -/
theorem succ_eq_add_one (n : N) : succ n = n + succ zero := by
  rfl

/-! ## Rung 2: facts about adding -/

/-- Zero plus anything is that thing (this one needs induction). -/
theorem zero_add (n : N) : zero + n = n := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [add_succ]
    rw [ih]

/-- Moving "next" from the left number to the outside. -/
theorem succ_add (m n : N) : succ m + n = succ (m + n) := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [add_succ]
    rw [ih]
    rw [add_succ]

/-- Brackets in a sum don't matter. -/
theorem add_assoc (a b c : N) : a + b + c = a + (b + c) := by
  induction c with
  | zero =>
    rfl
  | succ k ih =>
    rw [add_succ]
    rw [add_succ]
    rw [add_succ]
    rw [ih]

/-- Order in a sum doesn't matter. -/
theorem add_comm (a b : N) : a + b = b + a := by
  induction b with
  | zero =>
    rw [add_zero]
    rw [zero_add]
  | succ k ih =>
    rw [add_succ]
    rw [succ_add]
    rw [ih]

/-- Swap the first two of three numbers being added. -/
theorem add_left_comm (a b c : N) : a + (b + c) = b + (a + c) := by
  rw [← add_assoc]
  rw [add_comm a b]
  rw [add_assoc]

/-- Swap the last two of three numbers being added. -/
theorem add_right_comm (a b c : N) : a + b + c = a + c + b := by
  rw [add_assoc]
  rw [add_comm b c]
  rw [← add_assoc]

/-! ## Rung 3: facts about multiplying -/

/-- Zero times anything is zero. -/
theorem zero_mul (n : N) : zero * n = zero := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [mul_succ]
    rw [ih]
    rw [add_zero]

/-- The next number times n is one more copy of n. -/
theorem succ_mul (m n : N) : succ m * n = m * n + n := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [mul_succ]
    rw [ih]
    rw [mul_succ]
    rw [add_succ]
    rw [add_succ]
    rw [add_right_comm]

/-- Times one changes nothing. -/
theorem mul_one (m : N) : m * succ zero = m := by
  rw [mul_succ]
  rw [mul_zero]
  rw [zero_add]

/-- One times anything is that thing. -/
theorem one_mul (m : N) : succ zero * m = m := by
  rw [succ_mul]
  rw [zero_mul]
  rw [zero_add]

/-- Multiplying a sum: a x (b + c) = a x b + a x c. -/
theorem mul_add (a b c : N) : a * (b + c) = a * b + a * c := by
  induction c with
  | zero =>
    rfl
  | succ k ih =>
    rw [add_succ]
    rw [mul_succ]
    rw [ih]
    rw [mul_succ]
    rw [add_assoc]

/-- A sum times something: (a + b) x c = a x c + b x c. -/
theorem add_mul (a b c : N) : (a + b) * c = a * c + b * c := by
  induction c with
  | zero =>
    rfl
  | succ k ih =>
    rw [mul_succ]
    rw [ih]
    rw [mul_succ]
    rw [mul_succ]
    rw [add_assoc]
    rw [add_assoc]
    rw [add_left_comm (b * k) a b]

/-- Order in a product doesn't matter. -/
theorem mul_comm (a b : N) : a * b = b * a := by
  induction b with
  | zero =>
    rw [mul_zero]
    rw [zero_mul]
  | succ k ih =>
    rw [mul_succ]
    rw [succ_mul]
    rw [ih]

/-- Brackets in a product don't matter. -/
theorem mul_assoc (a b c : N) : a * b * c = a * (b * c) := by
  induction c with
  | zero =>
    rfl
  | succ k ih =>
    rw [mul_succ]
    rw [ih]
    rw [mul_succ]
    rw [mul_add]

/-! ## Rung 4: the two towers -/

/-- The next square is the old square plus the next odd number:
    (n + 1) x (n + 1) = n x n + (2n + 1). -/
theorem square_succ (n : N) : succ n * succ n = n * n + succ (n + n) := by
  rw [mul_succ]
  rw [succ_mul]
  rw [add_succ]
  rw [add_succ]
  rw [add_assoc]

/-- Tower one: 1 + 3 + 5 + ... (n odd numbers) = n x n. -/
theorem oddSum_eq_square (n : N) : oddSum n = n * n := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [oddSum_succ]
    rw [ih]
    rw [square_succ]

/-- Tower two (Gauss): twice 0 + 1 + ... + n is n x (n + 1). -/
theorem gauss (n : N) : triSum n + triSum n = n * succ n := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    rw [triSum_succ]
    rw [add_assoc]
    rw [add_left_comm (succ k) (triSum k) (succ k)]
    rw [← add_assoc]
    rw [ih]
    rw [mul_succ (succ k)]
    rw [succ_mul]
    rw [add_assoc]

/-- The top: the towers meet. The odd numbers plus n equal twice 0 + 1 + ... + n. -/
theorem odd_meets_gauss (n : N) : oddSum n + n = triSum n + triSum n := by
  rw [oddSum_eq_square]
  rw [gauss]
  rw [mul_succ]

end Ladder
