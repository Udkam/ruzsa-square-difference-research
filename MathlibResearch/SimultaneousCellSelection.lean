module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.SimultaneousCellSelection

/-- A large product sum with bounded marginal sums yields one cell that
carries a specified positive fraction of each marginal. -/
public theorem exists_large_on_both_sides {ι : Type*} (cells : Finset ι)
    (left right : ι → ℝ) {A B total : ℝ}
    (hA : 0 < A) (hB : 0 < B) (hTotal : 0 < total)
    (hl : ∀ i ∈ cells, 0 ≤ left i) (hr : ∀ i ∈ cells, 0 ≤ right i)
    (hleft : (∑ i ∈ cells, left i) ≤ A) (hright : (∑ i ∈ cells, right i) ≤ B)
    (hprod : total ≤ ∑ i ∈ cells, left i * right i) :
    ∃ i ∈ cells, total ≤ 4 * B * left i ∧ total ≤ 4 * A * right i := by
  by_contra! hnone
  have hpoint (i) (hi : i ∈ cells) :
      4 * A * B * (left i * right i) ≤ total * (A * right i + B * left i) := by
    by_cases h : total ≤ 4 * B * left i
    · calc
        _ = (4 * A * right i) * (B * left i) := by ring
        _ ≤ total * (B * left i) :=
          mul_le_mul_of_nonneg_right (hnone i hi h).le (mul_nonneg hB.le (hl i hi))
        _ ≤ _ := mul_le_mul_of_nonneg_left
          (le_add_of_nonneg_left (mul_nonneg hA.le (hr i hi))) hTotal.le
    · calc
        _ = (4 * B * left i) * (A * right i) := by ring
        _ ≤ total * (A * right i) :=
          mul_le_mul_of_nonneg_right (le_of_lt (lt_of_not_ge h)) (mul_nonneg hA.le (hr i hi))
        _ ≤ _ := mul_le_mul_of_nonneg_left
          (le_add_of_nonneg_right (mul_nonneg hB.le (hl i hi))) hTotal.le
  have hlarge : 4 * A * B * total ≤ 2 * A * B * total := calc
    _ ≤ 4 * A * B * ∑ i ∈ cells, left i * right i :=
      mul_le_mul_of_nonneg_left hprod (mul_nonneg (mul_nonneg (by norm_num) hA.le) hB.le)
    _ = ∑ i ∈ cells, 4 * A * B * (left i * right i) := Finset.mul_sum _ _ _
    _ ≤ ∑ i ∈ cells, total * (A * right i + B * left i) := Finset.sum_le_sum hpoint
    _ = total * (A * (∑ i ∈ cells, right i) + B * ∑ i ∈ cells, left i) := by
      rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    _ ≤ total * (A * B + B * A) := mul_le_mul_of_nonneg_left
      (add_le_add (mul_le_mul_of_nonneg_left hright hA.le)
        (mul_le_mul_of_nonneg_left hleft hB.le)) hTotal.le
    _ = _ := by ring
  have hpositive : 0 < A * B * total := mul_pos (mul_pos hA hB) hTotal
  nlinarith only [hlarge, hpositive]

end MathlibResearch.SimultaneousCellSelection

#print axioms MathlibResearch.SimultaneousCellSelection.exists_large_on_both_sides
