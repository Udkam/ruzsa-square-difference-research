module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Algebra.BigOperators.Group.Finset.Defs
public import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- Mass compatible with a first label must fit in both prescribed label marginals. -/
public theorem compatible_mass_le_affinity {I : Type*} (labels : Finset I)
    (p q mass : I → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (hm : ∀ i, 0 ≤ mass i) (hmp : ∀ i, mass i ≤ p i) (hmq : ∀ i, mass i ≤ q i) :
    (∑ i ∈ labels, mass i) ≤ ∑ i ∈ labels, Real.sqrt (p i * q i) := by
  refine Finset.sum_le_sum fun i _ => ?_
  apply (Real.le_sqrt (hm i) (mul_nonneg (hp i) (hq i))).2
  simpa only [pow_two] using mul_le_mul (hmp i) (hmq i) (hm i) (hp i)

/-- The affinity of the prescribed label marginals multiplies on independent labels. -/
public theorem label_affinity_product {I J : Type*} (left : Finset I) (right : Finset J)
    (p q : I → ℝ) (r s : J → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) :
    (∑ ij ∈ left ×ˢ right, Real.sqrt ((p ij.1 * r ij.2) * (q ij.1 * s ij.2))) =
      (∑ i ∈ left, Real.sqrt (p i * q i)) * ∑ j ∈ right, Real.sqrt (r j * s j) := by
  have hterm (i : I) (j : J) :
      Real.sqrt ((p i * r j) * (q i * s j)) =
        Real.sqrt (p i * q i) * Real.sqrt (r j * s j) := by
    rw [show p i * r j * (q i * s j) = (p i * q i) * (r j * s j) by ring,
      Real.sqrt_mul (mul_nonneg (hp i) (hq i))]
  simp only [Finset.sum_product, hterm, ← Finset.mul_sum, ← Finset.sum_mul]

#print axioms compatible_mass_le_affinity
#print axioms label_affinity_product

end MathlibResearch.SquareBlocks
