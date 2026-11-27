import Mathlib

theorem subtract_example (a b c : ℝ) (h0 : (a + b) = c)  : a = (c + (-1 * b)) := by
  have h1 : ((a + b) + (-1 * b)) = (c + (-1 * b)) := by linear_combination h0
  have h2 : a = (c + (-1 * b)) := by linear_combination h1
  exact h2

theorem cancel_example (a x y : ℝ) (h0 : (a * x) = (a * y)) (hnz0 : a ≠ 0) : x = y := by
  have h1 : x = y := by
    apply mul_left_cancel₀ hnz0
    linear_combination h0
  exact h1

#print axioms subtract_example
#print axioms cancel_example
