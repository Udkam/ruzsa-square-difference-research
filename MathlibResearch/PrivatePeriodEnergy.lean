module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- A lower bound on total kernel energy forces many failing cross-window pairs
when the energies within rows and at repeated labels have separate upper bounds.
Each pair in the finset is unordered and its weight includes both orientations. -/
public theorem window_misses_of_energy_budget {ι : Type*} (misses : Finset ι)
    (pairEnergy : ι → ℝ) {weight mass rowBudget repeatedBudget : ℝ}
    (hweight : 0 < weight)
    (hpair : ∀ e ∈ misses, pairEnergy e ≤ 4 * weight)
    (henergy : weight ^ 2 * mass ^ 2 ≤
      rowBudget + repeatedBudget + ∑ e ∈ misses, pairEnergy e) :
    (weight ^ 2 * mass ^ 2 - rowBudget - repeatedBudget) / (4 * weight) ≤
      (misses.card : ℝ) := by
  have hsum : (∑ e ∈ misses, pairEnergy e) ≤ (misses.card : ℝ) * (4 * weight) := by
    calc
      _ ≤ ∑ _e ∈ misses, 4 * weight := Finset.sum_le_sum hpair
      _ = _ := by simp [nsmul_eq_mul]
  have hdenom : 0 < 4 * weight := mul_pos (by norm_num) hweight
  apply (div_le_iff₀ hdenom).2
  linarith only [henergy, hsum]

#print axioms window_misses_of_energy_budget

end MathlibResearch.SquareBlocks
