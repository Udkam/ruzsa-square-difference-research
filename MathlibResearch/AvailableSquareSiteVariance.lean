module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- At two compatible sites, the four hard-core weights cancel in the
product of the two signed occupation discrepancies. -/
public theorem compatible_site_discrepancies_cancel
    (z w00 w10 w01 w11 : ℝ)
    (h10 : w10 = z * w00) (h01 : w01 = z * w00)
    (h11 : w11 = z ^ 2 * w00) :
    z ^ 2 * w00 - z * w10 - z * w01 + w11 = 0 := by
  rw [h10, h01, h11]
  ring

/-- A nonnegative symmetric kernel is bounded above, as a quadratic form,
by the diagonal matrix of its row sums. The weights can have either sign. -/
public theorem nonnegative_symmetric_kernel_le_row_diagonal
    {ι : Type*} [Fintype ι] (weight : ι → ℝ) (kernel : ι → ι → ℝ)
    (h_nonneg : ∀ i j, 0 ≤ kernel i j) (h_symm : ∀ i j, kernel i j = kernel j i) :
    (∑ i, ∑ j, weight i * weight j * kernel i j) ≤
      ∑ i, weight i ^ 2 * (∑ j, kernel i j) := by
  have h_pointwise (i j : ι) :
      2 * (weight i * weight j * kernel i j) ≤
        weight i ^ 2 * kernel i j + weight j ^ 2 * kernel i j := by
    nlinarith only [mul_nonneg (sq_nonneg (weight i - weight j)) (h_nonneg i j)]
  have h_swap :
      (∑ i, ∑ j, weight j ^ 2 * kernel i j) =
        ∑ i, weight i ^ 2 * (∑ j, kernel i j) := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [h_symm j i]
  have h_keep :
      (∑ i, ∑ j, weight i ^ 2 * kernel i j) =
        ∑ i, weight i ^ 2 * (∑ j, kernel i j) := by
    simp only [Finset.mul_sum]
  have h_total : 2 * (∑ i, ∑ j, weight i * weight j * kernel i j) ≤
      2 * (∑ i, weight i ^ 2 * (∑ j, kernel i j)) := calc
    _ = ∑ i, ∑ j, 2 * (weight i * weight j * kernel i j) := by
      simp only [Finset.mul_sum]
    _ ≤ ∑ i, ∑ j, (weight i ^ 2 * kernel i j + weight j ^ 2 * kernel i j) :=
      Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h_pointwise i j
    _ = _ := by
      simp_rw [Finset.sum_add_distrib]
      rw [h_keep, h_swap]
      ring
  linarith only [h_total]

#print axioms compatible_site_discrepancies_cancel
#print axioms nonnegative_symmetric_kernel_le_row_diagonal

end MathlibResearch.SquareBlocks
