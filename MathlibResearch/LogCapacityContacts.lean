module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.LogCapacityContacts

/-- A supporting tilt at the center transfers its curvature to the
midpoint defect. -/
public theorem midpoint_defect_ge_of_tilted_contact
    {f ψ : ℝ → ℝ} {β x h : ℝ}
    (left : f (x - h) - β * (x - h) - ψ (x - h) ≤ f x - β * x - ψ x)
    (right : f (x + h) - β * (x + h) - ψ (x + h) ≤ f x - β * x - ψ x) :
    2 * ψ x - ψ (x - h) - ψ (x + h) ≤ 2 * f x - f (x - h) - f (x + h) := by
  linarith

/-- The same midpoint comparison after raising the capacity ratios to
clear a rational tilt. The linear powers of two cancel exactly. -/
public theorem integer_midpoint_of_tilted_contact
    {a b c xl xc xr l v r : ℕ}
    (htime : xl + xr = xc + xc)
    (left : a * 2 ^ (xc + v) ≤ b * 2 ^ (xl + l))
    (right : c * 2 ^ (xc + v) ≤ b * 2 ^ (xr + r)) :
    a * c * 2 ^ (v + v) ≤ b * b * 2 ^ (l + r) := by
  have hp : 0 < (2 : ℕ) ^ (xc + xc) := Nat.pow_pos (by decide)
  apply Nat.le_of_mul_le_mul_right _ hp
  calc
    _ = (a * 2 ^ (xc + v)) * (c * 2 ^ (xc + v)) := by
      simp only [pow_add]
      ring
    _ ≤ (b * 2 ^ (xl + l)) * (b * 2 ^ (xr + r)) := Nat.mul_le_mul left right
    _ = b * b * 2 ^ (l + r) * 2 ^ (xc + xc) := by
      rw [← htime]
      simp only [pow_add]
      ring

#print axioms midpoint_defect_ge_of_tilted_contact
#print axioms integer_midpoint_of_tilted_contact

end MathlibResearch.LogCapacityContacts
