module

public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace MathlibResearch.SquareBlocks

/-- Completing both wings with the same color gives a nonnegative
four-term difference. Undoing the completion costs at most twice the
one-color insertion budget in the two-sided estimate. -/
public theorem four_pressure_defect_of_completion
    {core left right full corePlus leftPlus rightPlus b : ℝ}
    (hpos : 0 ≤ full + corePlus - leftPlus - rightPlus)
    (hl : full ≤ leftPlus) (hr : full ≤ rightPlus)
    (hc0 : 0 ≤ corePlus - core) (hc : corePlus - core ≤ b)
    (hwing0 : 0 ≤ (leftPlus - left) + (rightPlus - right))
    (hwing : (leftPlus - left) + (rightPlus - right) ≤ b) :
    |full + core - left - right| ≤ core - full + 2 * b ∧
      -(full + core - left - right) ≤ b := by
  have htop : full + corePlus - leftPlus - rightPlus ≤ corePlus - full := by
    linarith only [hl, hr]
  have hup : full + core - left - right ≤ core - full + 2 * b := by
    linarith only [htop, hc0, hc, hwing]
  have hneg : -(full + core - left - right) ≤ b := by
    linarith only [hpos, hc, hwing0]
  have hbig : b ≤ core - full + 2 * b := by
    linarith only [htop, hpos, hc]
  exact ⟨abs_le.mpr ⟨by linarith only [hneg, hbig], hup⟩, hneg⟩

/-- Weighted differences of a nonnegative potential telescope with a
one-sided bound when the weights decrease. -/
public theorem antitone_weighted_pressure_budget (w q : ℕ → ℝ)
    (hw : Antitone w) (hq : ∀ j, 0 ≤ q j) (n : ℕ) :
    (∑ j ∈ Finset.range n, w j * (q j - q (j + 1))) +
      w n * q n ≤ w 0 * q 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have hstep : w (n + 1) * q (n + 1) ≤ w n * q (n + 1) :=
      mul_le_mul_of_nonneg_right (hw (Nat.le_succ n)) (hq (n + 1))
    calc
      _ ≤ (∑ j ∈ Finset.range n, w j * (q j - q (j + 1))) +
            w n * (q n - q (n + 1)) + w n * q (n + 1) :=
        add_le_add_right hstep _
      _ = (∑ j ∈ Finset.range n, w j * (q j - q (j + 1))) + w n * q n := by
        rw [mul_sub]
        linarith only
      _ ≤ _ := ih

#print axioms four_pressure_defect_of_completion
#print axioms antitone_weighted_pressure_budget

end MathlibResearch.SquareBlocks
