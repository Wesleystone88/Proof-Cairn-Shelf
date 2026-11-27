-- Counting numbers built from nothing: a start, and "one more".
inductive N where
  | zero : N
  | succ : N → N

open N

-- Adding, one step at a time:  a + 0 = a,   a + (one more than b) = one more than (a + b)
def add : N → N → N
  | a, zero   => a
  | a, succ b => succ (add a b)

def two   : N := succ (succ zero)
def three : N := succ (succ (succ zero))
def five  : N := succ (succ (succ (succ (succ zero))))

-- The proof is one word: "rfl" = "both sides are the same thing once you work them out".
theorem two_plus_three : add two three = five := rfl

-- Lean's real numbers: same idea, but the checker has built-in fast arithmetic for them.
theorem real_two_plus_three : 2 + 3 = 5 := rfl

-- And a wrong one, to show the checker says no (kept as a comment so the file still builds):
-- theorem wrong : add two three = two := rfl
