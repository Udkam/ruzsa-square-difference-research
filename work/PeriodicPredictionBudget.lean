module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.Pi

open scoped BigOperators

namespace PeriodicPredictionBudget

/-- A budget for each simultaneous selection implies a product moment bound.
The individual selection spaces may differ by coordinate. -/
public theorem product_incidence_bound
    {I X A : Type*} [Fintype I] [DecidableEq I] [DecidableEq A]
    (points : Finset X) (choices : I → Finset A)
    (weight : I → A → ℝ) (mass : X → ℝ) (good : I → A → X → Bool)
    (hw : ∀ i a, 0 ≤ weight i a)
    (capacity : ℝ)
    (hcap : ∀ f ∈ Fintype.piFinset choices,
      (∑ x ∈ points with ∀ i, good i (f i) x, mass x) ≤ capacity) :
    (∑ x ∈ points, mass x * ∏ i, ∑ a ∈ choices i, if good i a x then weight i a else 0) ≤
      capacity * ∏ i, ∑ a ∈ choices i, weight i a := by
  classical
  have hproduct (x : X) (f : I → A) :
      (∏ i, if good i (f i) x then weight i (f i) else 0) =
        if ∀ i, good i (f i) x then ∏ i, weight i (f i) else 0 := by
    by_cases h : ∀ i, good i (f i) x
    · simp [h]
    · obtain ⟨i, hi⟩ := not_forall.mp h
      rw [ite_eq_right h]
      exact Finset.prod_eq_zero (Finset.mem_univ i) (by simp [hi])
  calc
    _ = ∑ x ∈ points, ∑ f ∈ Fintype.piFinset choices,
          mass x * ∏ i, if good i (f i) x then weight i (f i) else 0 := by
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      rw [Finset.prod_univ_sum, Finset.mul_sum]
    _ = ∑ f ∈ Fintype.piFinset choices, ∑ x ∈ points,
          mass x * ∏ i, if good i (f i) x then weight i (f i) else 0 := Finset.sum_comm
    _ = ∑ f ∈ Fintype.piFinset choices,
          (∏ i, weight i (f i)) * ∑ x ∈ points with ∀ i, good i (f i) x, mass x := by
      refine Finset.sum_congr rfl fun f _ ↦ ?_
      rw [Finset.mul_sum, Finset.sum_filter]
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      rw [hproduct]
      by_cases hg : ∀ i, good i (f i) x <;> simp [hg, mul_comm]
    _ ≤ ∑ f ∈ Fintype.piFinset choices, (∏ i, weight i (f i)) * capacity := by
      exact Finset.sum_le_sum fun f hf ↦
        mul_le_mul_of_nonneg_left (hcap f hf) (Finset.prod_nonneg fun i _ ↦ hw i (f i))
    _ = _ := by
      rw [← Finset.sum_mul, ← Finset.prod_univ_sum, mul_comm]

end PeriodicPredictionBudget

#print axioms PeriodicPredictionBudget.product_incidence_bound
