module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith

open scoped BigOperators

namespace MathlibResearch.OrderedPaleyBudget

/-- Nonnegative disjoint block energies control one level of skew cross terms. -/
public theorem skew_level_abs_sum_le {ι : Type*} (blocks : Finset ι)
    (left right skew : ι → ℝ) (delta energy : ℝ) (hdelta : 0 ≤ delta)
    (hleft : ∀ i ∈ blocks, 0 ≤ left i)
    (hright : ∀ i ∈ blocks, 0 ≤ right i)
    (hskew : ∀ i ∈ blocks, |skew i| ≤ delta * (Real.sqrt (left i) * Real.sqrt (right i)))
    (henergy : ∑ i ∈ blocks, (left i + right i) ≤ energy) :
    ∑ i ∈ blocks, |skew i| ≤ (delta / 2) * energy := by
  calc
    ∑ i ∈ blocks, |skew i| ≤ ∑ i ∈ blocks, (delta / 2) * (left i + right i) := by
      apply Finset.sum_le_sum
      intro i hi
      have hgeom : Real.sqrt (left i) * Real.sqrt (right i) ≤ (left i + right i) / 2 := by
        nlinarith [sq_nonneg (Real.sqrt (left i) - Real.sqrt (right i)),
          Real.sq_sqrt (hleft i hi), Real.sq_sqrt (hright i hi)]
      calc
        |skew i| ≤ delta * (Real.sqrt (left i) * Real.sqrt (right i)) := hskew i hi
        _ ≤ delta * ((left i + right i) / 2) := mul_le_mul_of_nonneg_left hgeom hdelta
        _ = (delta / 2) * (left i + right i) := by ring
    _ = (delta / 2) * ∑ i ∈ blocks, (left i + right i) := by rw [Finset.mul_sum]
    _ ≤ (delta / 2) * energy := mul_le_mul_of_nonneg_left henergy (by positivity)

/-- The sector bound can be absorbed after summing the ordered levels. -/
public theorem ordered_handle_sq_le (levels : ℕ)
    (delta handle energy diagonal forward : ℝ) (henergy : 0 ≤ energy)
    (hsector : (levels : ℝ) * delta ≤ 1/2)
    (hhandle : handle^2 ≤ energy)
    (hledger : energy ≤ diagonal + 2*forward + ((levels : ℝ) * delta)*energy) :
    handle^2 ≤ 2*diagonal + 4*forward := by
  have h := mul_le_mul_of_nonneg_right hsector henergy
  linarith only [hhandle, hledger, h]

/-- The next ternary level of the weighted overlap construction stays inside
both spectral half-spaces for the seven-label factor. -/
public theorem ternary_seven_overlap_step (tail : ℝ) (hlower : 1/3 ≤ tail)
    (hupper : tail ≤ 1) :
    let step := (2 / (Real.sqrt 21 - 1)) * (1 - tail)
    0 ≤ step ∧ tail + step ≤ 1 ∧ step ≤ 1/3 + 2*tail ∧
      (Real.sqrt 21 - 1)*step + 2*tail = 2 := by
  dsimp
  have hroot : (3 : ℝ) < Real.sqrt 21 :=
    (Real.lt_sqrt (by norm_num)).2 (by norm_num)
  have hden : 0 < Real.sqrt 21 - 1 := by linarith
  have hr0 : 0 ≤ 2 / (Real.sqrt 21 - 1) := div_nonneg (by norm_num) hden.le
  have hr1 : 2 / (Real.sqrt 21 - 1) ≤ 1 := by
    apply (div_le_iff₀ hden).2
    linarith
  have htail : 0 ≤ 1 - tail := by linarith
  have hstep := mul_le_mul_of_nonneg_right hr1 htail
  refine ⟨mul_nonneg hr0 htail, by linarith, by linarith, ?_⟩
  field_simp [hden.ne']
  ring

end MathlibResearch.OrderedPaleyBudget

#print axioms MathlibResearch.OrderedPaleyBudget.skew_level_abs_sum_le
#print axioms MathlibResearch.OrderedPaleyBudget.ordered_handle_sq_le
#print axioms MathlibResearch.OrderedPaleyBudget.ternary_seven_overlap_step
