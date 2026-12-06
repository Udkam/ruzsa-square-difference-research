module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.CyclicCellCollisions

/-- A cyclic weighted count requires a quadratic concentration of the
underlying cells. The right side retains each arm's actual fourth moment. -/
public theorem cyclic_count_pow_four_le {I J K : Type*}
    (s : Finset I) (t : Finset J) (u : Finset K)
    (n : I × J × K → ℝ) (a : I → J → ℝ) (b : J → K → ℝ) (c : K → I → ℝ) :
    (∑ z ∈ s ×ˢ (t ×ˢ u), n z * (a z.1 z.2.1 * b z.2.1 z.2.2 * c z.2.2 z.1)) ^ 4 ≤
      (∑ z ∈ s ×ˢ (t ×ˢ u), n z ^ 2) ^ 2 *
        (∑ ij ∈ s ×ˢ t, a ij.1 ij.2 ^ 4) *
        (∑ j ∈ t, ∑ k ∈ u, b j k ^ 4) *
        (∑ i ∈ s, ∑ k ∈ u, c k i ^ 4) := by
  let g (z : I × J × K) := a z.1 z.2.1 * b z.2.1 z.2.2 * c z.2.2 z.1
  let h (ij : I × J) := ∑ k ∈ u, (b ij.2 k ^ 2) * (c k ij.1 ^ 2)
  have hpow (x : ℝ) : (x ^ (2 : ℕ)) ^ (2 : ℕ) = x ^ (4 : ℕ) := by ring
  have hg :
      (∑ z ∈ s ×ˢ (t ×ˢ u), g z ^ 2) =
        ∑ ij ∈ s ×ˢ t, a ij.1 ij.2 ^ 2 * h ij := by
    simp only [Finset.sum_product, g, h, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    apply Finset.sum_congr rfl
    intro j hj
    apply Finset.sum_congr rfl
    intro k hk
    ring
  have hh :
      (∑ ij ∈ s ×ˢ t, h ij ^ 2) ≤
        (∑ j ∈ t, ∑ k ∈ u, b j k ^ 4) * (∑ i ∈ s, ∑ k ∈ u, c k i ^ 4) := by
    calc
      _ ≤ ∑ ij ∈ s ×ˢ t, (∑ k ∈ u, b ij.2 k ^ 4) * (∑ k ∈ u, c k ij.1 ^ 4) := by
        refine Finset.sum_le_sum fun ij hij => ?_
        have hb : (∑ k ∈ u, (b ij.2 k ^ 2) ^ 2) = ∑ k ∈ u, b ij.2 k ^ 4 :=
          Finset.sum_congr rfl fun _ _ => hpow _
        have hc : (∑ k ∈ u, (c k ij.1 ^ 2) ^ 2) = ∑ k ∈ u, c k ij.1 ^ 4 :=
          Finset.sum_congr rfl fun _ _ => hpow _
        have bound :=
          Finset.sum_mul_sq_le_sq_mul_sq u (fun k => b ij.2 k ^ 2) (fun k => c k ij.1 ^ 2)
        rw [hb, hc] at bound
        exact bound
      _ = _ := by
        rw [Finset.sum_product, Finset.mul_sum (s := s)]
        apply Finset.sum_congr rfl
        intro i hi
        rw [Finset.sum_mul (s := t)]
  have hmatrix :
      (∑ z ∈ s ×ˢ (t ×ˢ u), g z ^ 2) ^ 2 ≤
        (∑ ij ∈ s ×ˢ t, a ij.1 ij.2 ^ 4) *
          ((∑ j ∈ t, ∑ k ∈ u, b j k ^ 4) * (∑ i ∈ s, ∑ k ∈ u, c k i ^ 4)) := by
    rw [hg]
    calc
      _ ≤ (∑ ij ∈ s ×ˢ t, a ij.1 ij.2 ^ 4) * (∑ ij ∈ s ×ˢ t, h ij ^ 2) := by
        have ha : (∑ ij ∈ s ×ˢ t, (a ij.1 ij.2 ^ 2) ^ 2) =
            ∑ ij ∈ s ×ˢ t, a ij.1 ij.2 ^ 4 :=
          Finset.sum_congr rfl fun _ _ => hpow _
        have bound := Finset.sum_mul_sq_le_sq_mul_sq (s ×ˢ t) (fun ij => a ij.1 ij.2 ^ 2) h
        rw [ha] at bound
        exact bound
      _ ≤ _ := mul_le_mul_of_nonneg_left hh (Finset.sum_nonneg fun ij _ => by
        rw [← hpow]
        exact sq_nonneg _)
  have hcell := Finset.sum_mul_sq_le_sq_mul_sq (s ×ˢ (t ×ˢ u)) n g
  change (∑ z ∈ s ×ˢ (t ×ˢ u), n z * g z) ^ 4 ≤ _
  calc
    _ = ((∑ z ∈ s ×ˢ (t ×ˢ u), n z * g z) ^ 2) ^ 2 := by ring
    _ ≤ ((∑ z ∈ s ×ˢ (t ×ˢ u), n z ^ 2) * (∑ z ∈ s ×ˢ (t ×ˢ u), g z ^ 2)) ^ 2 :=
      pow_le_pow_left₀ (sq_nonneg _) hcell 2
    _ = (∑ z ∈ s ×ˢ (t ×ˢ u), n z ^ 2) ^ 2 *
          (∑ z ∈ s ×ˢ (t ×ˢ u), g z ^ 2) ^ 2 := by ring
    _ ≤ _ := (mul_le_mul_of_nonneg_left hmatrix
      (sq_nonneg (∑ z ∈ s ×ˢ (t ×ˢ u), n z ^ 2))).trans_eq (by ring)

#print axioms cyclic_count_pow_four_le

end MathlibResearch.CyclicCellCollisions
