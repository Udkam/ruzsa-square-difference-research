module

public import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MathlibResearch.OrderedPointRepair

/-- If all target-row cut options cost at least c, the number of
incoming conflict pairs pays for the triangular prefix preceding c. -/
public theorem triangular_cut_budget {n c : ℕ} (hcn : c ≤ n) (degree : ℕ → ℕ)
    (hcut : ∀ i < c, c ≤ i + degree i) :
    c * (c + 1) ≤ 2 * ∑ i ∈ Finset.range n, degree i := by
  have hsubset : ∑ i ∈ Finset.range c, degree i ≤ ∑ i ∈ Finset.range n, degree i :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr hcn)
      (fun i _ _ ↦ Nat.zero_le (degree i))
  have hsum : c * c ≤ (∑ i ∈ Finset.range c, i) + ∑ i ∈ Finset.range c, degree i := by
    rw [← Finset.sum_add_distrib]
    simpa using (Finset.sum_le_sum (s := Finset.range c)
      (f := fun _ ↦ c) (g := fun i ↦ i + degree i)
      (fun i hi ↦ hcut i (Finset.mem_range.mp hi)))
  have htwice := Nat.mul_le_mul_left 2 hsum
  rw [mul_add, mul_comm 2 (∑ i ∈ Finset.range c, i), Finset.sum_range_id_mul_two] at htwice
  have hcore : c * (c + 1) ≤ 2 * ∑ i ∈ Finset.range c, degree i := by
    cases c with
    | zero => simp
    | succ j =>
      simp only [Nat.succ_sub_one] at htwice
      nlinarith only [htwice]
  exact hcore.trans (Nat.mul_le_mul_left 2 hsubset)

end MathlibResearch.OrderedPointRepair

#print axioms MathlibResearch.OrderedPointRepair.triangular_cut_budget
