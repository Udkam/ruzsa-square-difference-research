module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The contribution of one possible mark to the entropy derivative. -/
public theorem marked_occupancy_divergence_nonneg {a b : ℝ}
    (ha : 0 < a) (hb : 0 < b) :
    0 ≤ a * Real.log (a / b) + b - a := by
  have hlog := Real.log_le_sub_one_of_pos (div_pos hb ha)
  have h := mul_le_mul_of_nonneg_left hlog ha.le
  have hprod : a * (b / a) = b := by
    rw [← mul_div_assoc, mul_comm a b, mul_div_cancel_right₀ _ ha.ne']
  rw [mul_sub, hprod, mul_one, Real.log_div hb.ne' ha.ne'] at h
  rw [Real.log_div ha.ne' hb.ne']
  linarith only [h]

/-- A truncated likelihood ratio controls the square of its log. -/
public theorem log_sq_le_likelihood_and_truncation {q : ℝ} (hq : 1 ≤ q) :
    Real.log q ^ 2 ≤ (q - 1) * (1 - q⁻¹) := by
  have hqpos : 0 < q := lt_of_lt_of_le zero_lt_one hq
  have hlog : 0 ≤ Real.log q := Real.log_nonneg hq
  let t := Real.log q / 2
  have ht : 0 ≤ t := div_nonneg hlog (by norm_num)
  have htlog : t + t = Real.log q := by dsimp [t]; ring
  have hsinh := Real.self_le_sinh_iff.mpr ht
  rw [Real.sinh_eq] at hsinh
  have hle : Real.log q ≤ Real.exp t - Real.exp (-t) := by
    linarith only [htlog, hsinh]
  have hsq : Real.log q ^ 2 ≤ (Real.exp t - Real.exp (-t)) ^ 2 := by
    have hdist := sub_nonneg.mpr hle
    have hsum : 0 ≤ Real.exp t - Real.exp (-t) + Real.log q := by
      linarith only [hlog, hle]
    nlinarith only [mul_nonneg hdist hsum]
  have hexp : Real.exp t ^ 2 = q := by
    rw [pow_two, ← Real.exp_add, htlog, Real.exp_log hqpos]
  have hinv : (Real.exp t)⁻¹ ^ 2 = q⁻¹ := by rw [inv_pow, hexp]
  have hone : Real.exp t * (Real.exp t)⁻¹ = 1 :=
    mul_inv_cancel₀ (Real.exp_pos t).ne'
  calc
    Real.log q ^ 2 ≤ (Real.exp t - Real.exp (-t)) ^ 2 := hsq
    _ = Real.exp t ^ 2 - 2 * (Real.exp t * (Real.exp t)⁻¹) +
          (Real.exp t)⁻¹ ^ 2 := by rw [Real.exp_neg]; ring
    _ = (q - 1) * (1 - q⁻¹) := by
      rw [hexp, hinv, hone]
      nlinarith only [mul_inv_cancel₀ hqpos.ne']

#print axioms marked_occupancy_divergence_nonneg
#print axioms log_sq_le_likelihood_and_truncation

end MathlibResearch.SquareBlocks
