module

public import MathlibResearch.SquareBlocks
public import Mathlib.Algebra.Squarefree.Basic
public import Mathlib.Data.Nat.Squarefree
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- At a squarefree modulus, all multiples of the modulus in the first
square-length block are mutually separated for square differences. -/
public theorem squarefree_multiple_digits_separated {P : ℕ} (hP : 0 < P)
    (hsq : Squarefree P) :
    SeparatedMod ((P : ℤ) ^ 2) {z | ∃ u : ℤ, 0 ≤ u ∧ u < P ∧ z = P * u} := by
  rintro _ _ ⟨u, hu, huP, rfl⟩ ⟨v, hv, hvP, rfl⟩ k ⟨a, ha⟩
  have hdiv : (P : ℤ) ∣ k ^ 2 := ⟨u - v + P * a, by linear_combination ha⟩
  have hnatPow : P ∣ k.natAbs ^ 2 := by
    simpa using Int.natAbs_dvd_natAbs.mpr hdiv
  have hnatRoot := (hsq.dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp hnatPow
  have hk : (P : ℤ) ∣ k := Int.natAbs_dvd_natAbs.mp (by simpa using hnatRoot)
  obtain ⟨s, rfl⟩ := hk
  have hcancel : (P : ℤ) * (u - v) = P * (P * (s ^ 2 - a)) := by
    linear_combination -ha
  have hmul := mul_left_cancel₀ (by exact_mod_cast hP.ne' : (P : ℤ) ≠ 0) hcancel
  have hnat : P ∣ (u - v).natAbs := by
    simpa using Int.natAbs_dvd_natAbs.mpr (show (P : ℤ) ∣ u - v from ⟨_, hmul⟩)
  have hlt : (u - v).natAbs < P := by omega
  have heq : u = v := by
    have hz := Nat.eq_zero_of_dvd_of_lt hnat hlt
    omega
  rw [heq]

/-- Attaching the complete multiple-digit alphabet preserves square avoidance. -/
public theorem avoidsSquares_squarefree_multiple_lift {P : ℕ} (hP : 2 ≤ P)
    (hsq : Squarefree P) {A : Set ℤ} (hA : AvoidsSquares A) :
    AvoidsSquares (blocks ((P : ℤ) ^ 2) {z | ∃ u : ℤ, 0 ≤ u ∧ u < P ∧ z = P * u} A) :=
  blocks_avoid_of_separated (by exact_mod_cast hP)
    (squarefree_multiple_digits_separated (by omega) hsq) hA

/-- In a bipartite cover argument the uncovered rectangle has at least
the size obtained by charging the whole deletion to the smaller side. -/
public theorem uncovered_product_lower_bound {s t x y : ℤ}
    (hst : s ≤ t) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    t * (s - (x + y)) ≤ (s - x) * (t - y) := by
  have h : (s - x) * (t - y) = t * (s - (x + y)) + y * (t - s + x) := by
    ring
  rw [h]
  exact le_add_of_nonneg_right (mul_nonneg hy (add_nonneg (sub_nonneg.mpr hst) hx))

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.avoidsSquares_squarefree_multiple_lift
