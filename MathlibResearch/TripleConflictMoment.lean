module

public import MathlibResearch.GlobalMomentMask
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MathlibResearch.TripleConflictMoment

open scoped BigOperators

/-- The total occupancy times a square is a sum of squares after applying
the Boolean relations. Only the displayed squares have to pass the moment test. -/
public theorem total_weighted_square_nonneg {R ι : Type*} [CommRing R]
    (L : R →+ ℝ) (sites : Finset ι) (x : ι → R) (h : R)
    (hbit : ∀ i ∈ sites, x i ^ 2 = x i)
    (hpos : ∀ i ∈ sites, 0 ≤ L ((h * x i) ^ 2)) :
    0 ≤ L (h ^ 2 * ∑ i ∈ sites, x i) := by
  rw [Finset.mul_sum, map_sum]
  exact Finset.sum_nonneg (fun i hi =>
    GlobalMomentMask.localize_idempotent (hbit i hi) (hpos i hi))

/-- For mean occupancy `s`, variance and occupancy-weighted variance suffice
to lower-bound the third falling factorial moment. -/
public theorem third_factorial_moment_lower {s m₂ m₃ : ℝ} (hs : 3 ≤ 2 * s)
    (hvar : 0 ≤ m₂ - s ^ 2) (hweighted : 0 ≤ m₃ - 2 * s * m₂ + s ^ 3) :
    s * (s - 1) * (s - 2) ≤ m₃ - 3 * m₂ + 2 * s := by
  have hslack : 0 ≤ (2 * s - 3) * (m₂ - s ^ 2) := mul_nonneg (sub_nonneg.mpr hs) hvar
  nlinarith only [hweighted, hslack]

end MathlibResearch.TripleConflictMoment
