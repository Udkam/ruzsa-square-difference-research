module

public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The scalar divergence accumulated by one mark after normalizing by its rate. -/
@[expose] public noncomputable def markCost (x : ℝ) : ℝ := Real.exp x - 1 - x

public theorem mark_cost_nonneg (x : ℝ) : 0 ≤ markCost x := by
  unfold markCost
  linarith only [Real.add_one_le_exp x]

/-- The effect of a nonnegative direct deletion in addition to an indirect change. -/
public theorem mark_cost_direct_cut (v d : ℝ) :
    markCost (v - d) = markCost v + d - (1 - Real.exp (-d)) * Real.exp v := by
  unfold markCost
  have he : Real.exp (v - d) = Real.exp v * Real.exp (-d) := by
    rw [show v - d = v + -d by ring, Real.exp_add]
  rw [he]
  ring

private theorem hasDerivAt_exp_neg (x : ℝ) :
    HasDerivAt (fun u : ℝ => Real.exp (-u)) (-Real.exp (-x)) x := by
  simpa [Function.comp_def] using
    (Real.hasDerivAt_exp (-x)).comp x (hasDerivAt_id x).neg

private theorem hasDerivAt_markCost_neg (x : ℝ) :
    HasDerivAt (fun u : ℝ => markCost (-u)) (1 - Real.exp (-x)) x := by
  unfold markCost
  convert ((hasDerivAt_exp_neg x).sub_const 1).sub (hasDerivAt_id x).neg using 1
  · rfl
  · ring

private theorem mark_cost_neg_le_half_sq {d : ℝ} (hd : 0 ≤ d) :
    markCost (-d) ≤ d ^ 2 / 2 := by
  let f := fun x : ℝ => x ^ 2 / 2 - markCost (-x)
  have hder (x : ℝ) : HasDerivAt f (markCost (-x)) x := by
    dsimp [f, markCost]
    convert (((hasDerivAt_id x).pow 2).div_const 2).sub
      (hasDerivAt_markCost_neg x) using 1
    · rfl
    · simp only [id]
      ring
  have hm := monotone_of_hasDerivAt_nonneg hder fun x => mark_cost_nonneg (-x)
  have hl := hm hd
  simpa [f, markCost, sub_nonneg] using hl

private theorem exp_neg_drop_sq_le_mark_cost {d : ℝ} (hd : 0 ≤ d) :
    (1 - Real.exp (-d)) ^ 2 ≤ 2 * markCost (-d) := by
  let f := fun x : ℝ => 2 * markCost (-x) - (1 - Real.exp (-x)) ^ 2
  have hder (x : ℝ) : HasDerivAt f (2 * (1 - Real.exp (-x)) ^ 2) x := by
    dsimp [f]
    convert ((hasDerivAt_markCost_neg x).const_mul 2).sub
      (((hasDerivAt_const x (1 : ℝ)).sub (hasDerivAt_exp_neg x)).pow 2)
      using 1
    simp only [Pi.sub_apply]
    ring
  have hm := monotone_of_hasDerivAt_nonneg hder fun x =>
    mul_nonneg (by norm_num) (sq_nonneg (1 - Real.exp (-x)))
  have hl := hm hd
  simpa [f, markCost, sub_nonneg] using hl

/-- Direct deletion costs at most a square in addition to twice the indirect divergence. -/
public theorem mark_cost_direct_sq_budget {v d : ℝ} (hd : 0 ≤ d) :
    markCost (v - d) ≤ 2 * markCost v + d ^ 2 := by
  by_cases hv : 0 ≤ v
  · by_cases hvd : d ≤ v
    · have he := Real.add_one_le_exp d
      have he' : d ≤ Real.exp d - 1 := by linarith only [he]
      have hf := Real.one_le_exp_iff.mpr (sub_nonneg.mpr hvd)
      have hm := mul_le_mul_of_nonneg_left he' (Real.exp_pos (v - d)).le
      have hn := mul_le_mul_of_nonneg_right hf hd
      rw [one_mul] at hn
      rw [mul_sub, mul_one, ← Real.exp_add, sub_add_cancel] at hm
      have hw := mark_cost_nonneg v
      unfold markCost at *
      linarith only [hm, hn, hw, sq_nonneg d]
    · have hw : 0 ≤ d - v := by linarith only [hvd]
      have hmark := mark_cost_neg_le_half_sq hw
      rw [neg_sub] at hmark
      have hsq : (d - v) ^ 2 ≤ d ^ 2 := by
        have hh := mul_nonneg hv (show 0 ≤ d + (d - v) by linarith only [hw, hd])
        nlinarith only [hh]
      linarith only [hmark, hsq, mark_cost_nonneg v, sq_nonneg d]
  · have hvn : 0 ≤ -v := by linarith only [hv]
    have hsv := exp_neg_drop_sq_le_mark_cost hvn
    rw [neg_neg] at hsv
    have hsd := exp_neg_drop_sq_le_mark_cost hd
    have hcross : (1 - Real.exp v) * (1 - Real.exp (-d)) ≤
        markCost v + markCost (-d) := by
      nlinarith only [hsv, hsd, sq_nonneg ((1 - Real.exp v) - (1 - Real.exp (-d)))]
    have hc := mark_cost_direct_cut v d
    have heq : d - (1 - Real.exp (-d)) * Real.exp v =
        markCost (-d) + (1 - Real.exp v) * (1 - Real.exp (-d)) := by
      unfold markCost
      ring
    rw [add_sub_assoc, heq] at hc
    linarith only [hc, hcross, mark_cost_neg_le_half_sq hd]

#print axioms mark_cost_direct_cut
#print axioms mark_cost_direct_sq_budget

end MathlibResearch.SquareBlocks
