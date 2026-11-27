/-!
# Euclid: above every number there is a prime

A translator sample for Proof-Cairn-Shelf. Plain Lean 4 (no Mathlib), so every
step down to the kernel is in this file or in Lean's own core.
-/

namespace Sample

/-- `fact n` is n! = 1 · 2 · … · n (and `fact 0 = 1`). -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- `p` is prime: it is at least 2, and its only divisors are 1 and `p` itself. -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

/-- n! is never zero. -/
theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos n) ih

/-- Every number from 1 to n divides n!. -/
theorem dvd_fact {k n : Nat} (hk : 0 < k) (hkn : k ≤ n) : k ∣ fact n := by
  induction n with
  | zero => exact absurd hkn (Nat.not_le_of_gt hk)
  | succ n ih =>
    show k ∣ (n + 1) * fact n
    rcases Nat.lt_or_ge k (n + 1) with h | h
    · exact Nat.dvd_trans (ih (Nat.le_of_lt_succ h)) (Nat.dvd_mul_left (fact n) (n + 1))
    · have : k = n + 1 := Nat.le_antisymm hkn h
      rw [this]
      exact Nat.dvd_mul_right (n + 1) (fact n)

/-- Every number that is at least 2 has a prime divisor. -/
theorem exists_prime_dvd (m : Nat) (hm : 2 ≤ m) : ∃ p, IsPrime p ∧ p ∣ m := by
  induction m using Nat.strongRecOn with
  | ind m ih =>
    by_cases h : ∀ d, d ∣ m → d = 1 ∨ d = m
    · exact ⟨m, ⟨hm, h⟩, Nat.dvd_refl m⟩
    · obtain ⟨d, hd⟩ := Classical.not_forall.mp h
      have hdm : d ∣ m := Classical.byContradiction fun hn => hd fun h' => absurd h' hn
      have hne : ¬(d = 1 ∨ d = m) := fun h' => hd fun _ => h'
      have hd0 : d ≠ 0 := by
        intro h0
        rw [h0] at hdm
        have : m = 0 := Nat.eq_zero_of_zero_dvd hdm
        rw [this] at hm
        exact absurd hm (by decide)
      have hdle : d ≤ m := Nat.le_of_dvd (Nat.lt_of_lt_of_le (by decide) hm) hdm
      have hdlt : d < m := Nat.lt_of_le_of_ne hdle (fun h' => hne (Or.inr h'))
      have hd2 : 2 ≤ d := by
        rcases d with _ | _ | d
        · exact absurd rfl hd0
        · exact absurd (Or.inl rfl) hne
        · exact Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le d))
      obtain ⟨p, hp, hpd⟩ := ih d hdlt hd2
      exact ⟨p, hp, Nat.dvd_trans hpd hdm⟩

/-- **Euclid.** Above every number there is a prime. -/
theorem exists_prime_above (n : Nat) : ∃ p, n < p ∧ IsPrime p := by
  have h2 : 2 ≤ fact n + 1 := Nat.succ_le_succ (fact_pos n)
  obtain ⟨p, hp, hpd⟩ := exists_prime_dvd (fact n + 1) h2
  refine ⟨p, Nat.lt_of_not_le fun hle => ?_, hp⟩
  have hp0 : 0 < p := Nat.lt_of_lt_of_le (by decide) hp.1
  have h1 : p ∣ fact n := dvd_fact hp0 hle
  have h1' : p ∣ 1 := (Nat.dvd_add_right h1).mp hpd
  have : p ≤ 1 := Nat.le_of_dvd Nat.zero_lt_one h1'
  exact absurd (Nat.le_trans hp.1 this) (by decide)

/-- The same fact, said the other way round: there is no largest prime. -/
theorem no_largest_prime : ¬ ∃ N, ∀ p, IsPrime p → p ≤ N := by
  intro ⟨N, hN⟩
  obtain ⟨p, hlt, hp⟩ := exists_prime_above N
  exact absurd (hN p hp) (Nat.not_le_of_gt hlt)

/-- The two wordings say exactly the same thing (checked both ways by the kernel). -/
theorem two_wordings_agree :
    (∀ n, ∃ p, n < p ∧ IsPrime p) ↔ ¬ ∃ N, ∀ p, IsPrime p → p ≤ N := by
  constructor
  · intro _
    exact no_largest_prime
  · intro h n
    apply Classical.byContradiction
    intro hno
    apply h
    refine ⟨n, fun p hp => Nat.le_of_not_lt fun hlt => hno ⟨p, hlt, hp⟩⟩

/-! ## Worked examples, each checked by the kernel -/

/-- n = 3: 3! + 1 = 7, and 7 is prime. -/
theorem example_three : fact 3 + 1 = 7 := rfl

theorem seven_is_prime : IsPrime 7 := by
  refine ⟨by decide, fun d hd => ?_⟩
  have hle : d ≤ 7 := Nat.le_of_dvd (by decide) hd
  have key : ∀ d, d < 8 → d ∣ 7 → d = 1 ∨ d = 7 := by decide
  exact key d (Nat.lt_succ_of_le hle) hd

/-- n = 4: 4! + 1 = 25 = 5 · 5. It is NOT prime, but its prime factor 5 is above 4. -/
theorem example_four : fact 4 + 1 = 25 := rfl

theorem twenty_five_not_prime : ¬ IsPrime 25 := by
  intro ⟨_, h⟩
  have := h 5 (by decide)
  revert this
  decide

theorem five_is_prime : IsPrime 5 := by
  refine ⟨by decide, fun d hd => ?_⟩
  have hle : d ≤ 5 := Nat.le_of_dvd (by decide) hd
  have key : ∀ d, d < 6 → d ∣ 5 → d = 1 ∨ d = 5 := by decide
  exact key d (Nat.lt_succ_of_le hle) hd

end Sample
