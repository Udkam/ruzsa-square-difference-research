module

public import Mathlib.Algebra.Order.Ring.Abs
public import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- If the same pair becomes a square edge at two quotient multipliers,
the two roots factor a fixed multiple of the low-coordinate difference. -/
public theorem shared_compression_root_factorization {M d e c t r s : ℤ}
    (hr : e + M*c^2*d = r^2) (hs : e + M*t^2*d = s^2) :
    (t*r - c*s)*(t*r + c*s) = (t^2 - c^2)*e := by
  linear_combination -t^2*hr + c^2*hs

/-- For a nonzero low-coordinate difference the larger factor is bounded
by the absolute norm. This excludes joint square edges at large height. -/
public theorem shared_compression_root_bound {M d e c t r s : ℤ}
    (hr : e + M*c^2*d = r^2) (hs : e + M*t^2*d = s^2)
    (hpos : 0 < t*r + c*s) (hne : (t^2 - c^2)*e ≠ 0) :
    t*r + c*s ≤ |(t^2 - c^2)*e| := by
  have hfactor := shared_compression_root_factorization hr hs
  have hdiff : t*r - c*s ≠ 0 := by
    intro h
    rw [h, zero_mul] at hfactor
    exact hne hfactor.symm
  have hOne : 1 ≤ |t*r - c*s| := by
    have h := abs_pos.mpr hdiff
    omega
  calc
    t*r + c*s = 1*(t*r + c*s) := by simp
    _ ≤ |t*r - c*s| * (t*r + c*s) := mul_le_mul_of_nonneg_right hOne hpos.le
    _ = |(t^2 - c^2)*e| := by rw [← hfactor, abs_mul, abs_of_pos hpos]

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.shared_compression_root_factorization
#print axioms MathlibResearch.SquareBlocks.shared_compression_root_bound
