module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MathlibResearch.PeriodicRootBudget

open Finset
open scoped BigOperators

/-- If a convex mixture makes each tested coefficient nonnegative, the
total budget must pay for the minimum coverage of all tests. A component
missing a test has coefficient at most the negative of its loss. -/
public theorem coverage_cost_le {ι κ : Type*} (components : Finset ι) (menu : Finset κ)
    (weight : ι → ℝ) (loss cost : κ → ℝ) (coefficient : ι → κ → ℝ)
    (covers : ι → κ → Prop) [DecidableRel covers] (budget : ℝ)
    (hweight : ∀ i ∈ components, 0 ≤ weight i)
    (hnorm : ∑ i ∈ components, weight i = 1)
    (hloss : ∀ p ∈ menu, 0 ≤ loss p)
    (hcost : ∀ p ∈ menu, 0 ≤ cost p)
    (hbound : ∀ i ∈ components, ∀ p ∈ menu,
      coefficient i p ≤ (if covers i p then 1 else -loss p))
    (hprotect : ∀ p ∈ menu, 0 ≤ ∑ i ∈ components, weight i * coefficient i p)
    (hbudget : ∀ i ∈ components, ∑ p ∈ menu.filter (covers i), cost p ≤ budget) :
    ∑ p ∈ menu, cost p * (loss p / (1 + loss p)) ≤ budget := by
  let coverage (p : κ) : ℝ := ∑ i ∈ components, if covers i p then weight i else 0
  have hmin (p : κ) (hp : p ∈ menu) : loss p / (1 + loss p) ≤ coverage p := by
    have hterm (i : ι) :
        weight i * (if covers i p then 1 else -loss p) =
          (1 + loss p) * (if covers i p then weight i else 0) - loss p * weight i := by
      by_cases hi : covers i p
      · simp [hi, add_mul]
      · simp [hi, mul_comm]
    have hupper : (∑ i ∈ components, weight i * coefficient i p) ≤
        ∑ i ∈ components, weight i * (if covers i p then 1 else -loss p) :=
      sum_le_sum fun i hi ↦ mul_le_mul_of_nonneg_left (hbound i hi p hp) (hweight i hi)
    simp_rw [hterm] at hupper
    rw [sum_sub_distrib, ← mul_sum, ← mul_sum, hnorm, mul_one] at hupper
    have hpos : 0 < 1 + loss p := by linarith [hloss p hp]
    apply (div_le_iff₀ hpos).mpr
    calc
      loss p ≤ (1 + loss p) * coverage p := by linarith [hprotect p hp]
      _ = coverage p * (1 + loss p) := mul_comm ..
  calc
    _ ≤ ∑ p ∈ menu, cost p * coverage p :=
      sum_le_sum fun p hp ↦ mul_le_mul_of_nonneg_left (hmin p hp) (hcost p hp)
    _ = ∑ i ∈ components, weight i * (∑ p ∈ menu.filter (covers i), cost p) := by
      unfold coverage
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro i hi
      rw [sum_filter]
      apply sum_congr rfl
      intro p hp
      by_cases h : covers i p <;> simp [h, mul_comm]
    _ ≤ ∑ i ∈ components, weight i * budget :=
      sum_le_sum fun i hi ↦ mul_le_mul_of_nonneg_left (hbudget i hi) (hweight i hi)
    _ = budget := by rw [← sum_mul, hnorm, one_mul]

end MathlibResearch.PeriodicRootBudget

#print axioms MathlibResearch.PeriodicRootBudget.coverage_cost_le
