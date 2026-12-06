module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.Ring.Abs

namespace MathlibResearch

open Finset
open scoped BigOperators

/-- A shifted terminal coefficient cannot be cancelled by bounded
window offsets whose total absolute coefficient is known. -/
public theorem shifted_offset_sum_pos {Index : Type*} (sites : Finset Index)
    (weight offset : Index → ℤ) {span shift : ℤ}
    (hoffset : ∀ i ∈ sites, 0 ≤ offset i ∧ offset i ≤ span)
    (hshift : (∑ i ∈ sites, |weight i|) * span < shift) :
    0 < shift + ∑ i ∈ sites, weight i * offset i := by
  have hterm (i : Index) (hi : i ∈ sites) :
      -(|weight i| * span) ≤ weight i * offset i := by
    obtain ⟨hnonneg, hle⟩ := hoffset i hi
    calc
      -(|weight i| * span) ≤ -(|weight i| * offset i) :=
        neg_le_neg (mul_le_mul_of_nonneg_left hle (abs_nonneg _))
      _ = (-|weight i|) * offset i := by rw [neg_mul]
      _ ≤ weight i * offset i :=
        mul_le_mul_of_nonneg_right (neg_abs_le _) hnonneg
  have hsum := Finset.sum_le_sum hterm
  rw [Finset.sum_neg_distrib, ← Finset.sum_mul] at hsum
  omega

end MathlibResearch
