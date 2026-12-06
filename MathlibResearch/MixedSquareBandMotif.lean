module

public import Mathlib.Data.ZMod.Basic
import MathlibResearch.ExteriorSquareBands
import Mathlib.Tactic.NormNum

namespace MathlibResearch.SquareBlocks

/-- The nonconsecutive gaps of the four-point motif remain nonsquare after
a multiple of 49 is added, provided the scale is a unit modulo seven. -/
public theorem mixed_band_motif_nonedge
    (k t r : ℤ) (hk : (k : ZMod 7) ≠ 0) :
    r ^ 2 ≠ 5 * k ^ 2 + 49 * t ∧ r ^ 2 ≠ 6 * k ^ 2 + 49 * t := by
  have table : ∀ a b : ZMod 7, a ≠ 0 → b ^ 2 ≠ 5 * a ^ 2 ∧ b ^ 2 ≠ 6 * a ^ 2 := by
    decide
  obtain ⟨hfive, hsix⟩ := table (k : ZMod 7) (r : ZMod 7) hk
  have h49 : (49 : ZMod 7) = 0 := by decide
  constructor
  · intro h
    have hm := congrArg (fun x : ℤ ↦ (x : ZMod 7)) h
    push_cast at hm
    exact hfive (by simpa [h49] using hm)
  · intro h
    have hm := congrArg (fun x : ℤ ↦ (x : ZMod 7)) h
    push_cast at hm
    exact hsix (by simpa [h49] using hm)

/-- A perturbation shorter than the backward square gap cannot create
a second square around the prescribed positive root. -/
public theorem square_perturbation_eq_zero_of_short
    {k r e : ℤ} (hk : 0 < k) (he : |e| < 2 * k - 1)
    (hsq : r ^ 2 = k ^ 2 + e) : e = 0 := by
  have hr : 0 ≤ |r| := abs_nonneg _
  have habs : |r| ^ 2 = r ^ 2 := sq_abs r
  obtain h | h | h := lt_trichotomy |r| k
  · have hgap : 2 * k - 1 ≤ k ^ 2 - |r| ^ 2 := by
      nlinarith only [mul_nonneg (show 0 ≤ k - |r| - 1 by omega)
        (show 0 ≤ k + |r| - 1 by omega)]
    linarith only [abs_lt.mp he |>.1, habs, hgap, hsq]
  · rw [h] at habs
    linarith only [habs, hsq]
  · have hgap := square_band_gap hk.le (le_refl k) h
    linarith only [abs_lt.mp he |>.2, habs, hgap, hsq]

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.mixed_band_motif_nonedge
#print axioms MathlibResearch.SquareBlocks.square_perturbation_eq_zero_of_short
