module

public import Mathlib.Analysis.Convex.SpecificFunctions.Pow
public import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- Ordered child intervals use a common total length. Concavity bounds their total
power potential by the value at equal lengths. -/
public theorem ordered_child_power_sum {ι : Type*} (children : Finset ι)
    (hne : children.Nonempty) (width : ι → ℝ) (hwidth : ∀ i ∈ children, 0 ≤ width i)
    {exponent : ℝ} (hexp : 0 ≤ exponent) (hexpOne : exponent ≤ 1) :
    (∑ i ∈ children, width i ^ exponent) ≤
      (children.card : ℝ) * ((∑ i ∈ children, width i) / children.card) ^ exponent := by
  have hk : (0 : ℝ) < children.card := by exact_mod_cast Finset.card_pos.mpr hne
  have hsum : ∑ _i ∈ children, (children.card : ℝ)⁻¹ = 1 := by
    simp only [Finset.sum_const, nsmul_eq_mul]
    exact mul_inv_cancel₀ hk.ne'
  have h := (Real.concaveOn_rpow hexp hexpOne).le_map_sum (t := children)
    (w := fun _ => (children.card : ℝ)⁻¹) (p := width)
    (fun _ _ => inv_nonneg.mpr hk.le) hsum (fun i hi => hwidth i hi)
  simp only [smul_eq_mul] at h
  rw [← Finset.mul_sum, ← Finset.mul_sum, inv_mul_eq_div, inv_mul_eq_div] at h
  simpa only [mul_comm] using (div_le_iff₀ hk).mp h

/-- A finite level of children costs at most their parents if each parent covers
the full sum of its own children. -/
public theorem frontier_budget_step {I J : Type*} [DecidableEq I]
    (parents : Finset I) (children : Finset J) (parent : J → I)
    (weight : I → ℝ) (nextWeight : J → ℝ)
    (hparent : ∀ j ∈ children, parent j ∈ parents)
    (hlocal : ∀ i ∈ parents,
      (∑ j ∈ children.filter (fun j => parent j = i), nextWeight j) ≤ weight i) :
    (∑ j ∈ children, nextWeight j) ≤ ∑ i ∈ parents, weight i := by
  rw [← Finset.sum_fiberwise_of_maps_to hparent nextWeight]
  exact Finset.sum_le_sum hlocal

#print axioms ordered_child_power_sum
#print axioms frontier_budget_step

end MathlibResearch.SquareBlocks
