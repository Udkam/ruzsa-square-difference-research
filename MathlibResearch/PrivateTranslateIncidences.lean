module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MathlibResearch

open Finset
open scoped BigOperators

/-- Charge incidences at multiply represented points against ordered pairs
of distinct representations. Points with zero or one label cost nothing. -/
public theorem nonprivate_incidence_le_ordered_pairs {Point : Type*}
    (sites : Finset Point) (multiplicity : Point → ℕ) :
    (∑ x ∈ sites, if 2 ≤ multiplicity x then multiplicity x else 0) ≤
      ∑ x ∈ sites, multiplicity x * (multiplicity x - 1) := by
  apply sum_le_sum
  intro x _
  by_cases h : 2 ≤ multiplicity x
  · simp only [h, ↓reduceIte]
    have hpos : 1 ≤ multiplicity x - 1 := by omega
    calc
      multiplicity x = multiplicity x * 1 := (Nat.mul_one _).symm
      _ ≤ multiplicity x * (multiplicity x - 1) := Nat.mul_le_mul_left _ hpos
  · simp [h]

end MathlibResearch
