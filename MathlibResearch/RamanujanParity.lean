module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.RamanujanParity

open Finset
open scoped BigOperators

/-- The prime-power divisor term in the normalized Ramanujan sum. -/
public def divisorTerm (p d j : ℕ) : ℤ :=
  (if p ^ (2 * (j + 1)) ∣ d then (p : ℤ) ^ (j + 1) else 0) -
    (if p ^ (2 * j + 1) ∣ d then (p : ℤ) ^ j else 0)

/-- Telescoping leaves only even valuation shells and the final
congruence class. -/
public theorem sum_divisorTerm (p d e : ℕ) :
    1 + (∑ j ∈ range e, divisorTerm p d j) =
      (∑ j ∈ range e, if p ^ (2 * j) ∣ d ∧ ¬ p ^ (2 * j + 1) ∣ d
        then (p : ℤ) ^ j else 0) +
      (if p ^ (2 * e) ∣ d then (p : ℤ) ^ e else 0) := by
  induction e with
  | zero =>
    simp
  | succ e ih =>
    rw [sum_range_succ, sum_range_succ, ← add_assoc, ih]
    have himp : p ^ (2 * e + 1) ∣ d → p ^ (2 * e) ∣ d := by
      intro h
      rw [pow_succ] at h
      exact (dvd_mul_right _ _).trans h
    have hs :
        (if p ^ (2 * e) ∣ d then (p : ℤ) ^ e else 0) -
          (if p ^ (2 * e + 1) ∣ d then (p : ℤ) ^ e else 0) =
        (if p ^ (2 * e) ∣ d ∧ ¬ p ^ (2 * e + 1) ∣ d then (p : ℤ) ^ e else 0) := by
      by_cases h : p ^ (2 * e + 1) ∣ d
      · simp [h, himp h]
      · simp [h]
    simp only [divisorTerm]
    linear_combination hs

end MathlibResearch.RamanujanParity

#print axioms MathlibResearch.RamanujanParity.sum_divisorTerm
