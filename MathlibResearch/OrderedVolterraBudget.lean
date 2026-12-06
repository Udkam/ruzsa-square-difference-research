module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith

namespace MathlibResearch.OrderedVolterraBudget

/-- The eigenvalue at the alternating binary frequency has the ratio used
in the next two-digit stage. -/
public theorem binary_alternating_ratio :
    2 - Real.sqrt 2 = Real.sqrt 2 * (Real.sqrt 2 - 1) := by
  nlinarith only [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

/-- The outer eighth-root eigenvalue lies exactly on the sector boundary
with tangent \(1+\sqrt{2}\). -/
public theorem binary_octant_boundary :
    Real.sqrt 2 / 2 = (1 + Real.sqrt 2) * (1 - Real.sqrt 2 / 2) := by
  nlinarith only [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

open Filter in
/-- A uniform bound on every compositional depth gives the exact
one-level renewal budget. -/
public theorem le_one_of_uniform_pow_le (weight bound : ℝ)
    (h : ∀ depth : ℕ, weight^depth ≤ bound) : weight ≤ 1 := by
  by_contra! hone
  have hp : Tendsto (fun depth : ℕ ↦ weight^depth) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt hone
  obtain ⟨depth, hdepth⟩ := (hp.eventually (eventually_ge_atTop (bound + 1))).exists
  linarith only [h depth, hdepth]

end MathlibResearch.OrderedVolterraBudget

#print axioms MathlibResearch.OrderedVolterraBudget.binary_alternating_ratio
#print axioms MathlibResearch.OrderedVolterraBudget.binary_octant_boundary
#print axioms MathlibResearch.OrderedVolterraBudget.le_one_of_uniform_pow_le
