module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareDifference

/-- A translate of a unit-square multiple of a square-separated residue set
modulo q² only admits integer square differences whose roots are multiples of q. -/
public theorem dvd_root_of_affine_square_mask (q : ℕ) (A : Set (ZMod (q ^ 2)))
    (hA : ∀ a ∈ A, ∀ b ∈ A, ∀ z, a - b = z ^ 2 → a = b)
    (u : (ZMod (q ^ 2))ˣ) (t : ZMod (q ^ 2))
    {x y h : ℤ} {a b : ZMod (q ^ 2)} (ha : a ∈ A) (hb : b ∈ A)
    (hx : (x : ZMod (q ^ 2)) = (u : ZMod (q ^ 2)) ^ 2 * a + t)
    (hy : (y : ZMod (q ^ 2)) = (u : ZMod (q ^ 2)) ^ 2 * b + t)
    (hxy : x - y = h ^ 2) : (q : ℤ) ∣ h := by
  have hdiff : (x : ZMod (q ^ 2)) - (y : ZMod (q ^ 2)) =
      (h : ZMod (q ^ 2)) ^ 2 := by
    simpa using congrArg (fun z : ℤ => (z : ZMod (q ^ 2))) hxy
  have hu : (u : ZMod (q ^ 2)) ^ 2 * (a - b) = (h : ZMod (q ^ 2)) ^ 2 := by
    rw [hx, hy] at hdiff
    linear_combination hdiff
  have hab : a = b := by
    apply hA a ha b hb ((↑u⁻¹ : ZMod (q ^ 2)) * (h : ZMod (q ^ 2)))
    calc
      a - b = ((↑u⁻¹ : ZMod (q ^ 2)) * ↑u) ^ 2 * (a - b) := by simp
      _ = (↑u⁻¹ : ZMod (q ^ 2)) ^ 2 * ((u : ZMod (q ^ 2)) ^ 2 * (a - b)) := by ring
      _ = ((↑u⁻¹ : ZMod (q ^ 2)) * (h : ZMod (q ^ 2))) ^ 2 := by rw [hu, mul_pow]
  have hzero : ((h ^ 2 : ℤ) : ZMod (q ^ 2)) = 0 := by
    simpa [hab] using hu.symm
  apply (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
  simpa using (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hzero

end MathlibResearch.SquareDifference
