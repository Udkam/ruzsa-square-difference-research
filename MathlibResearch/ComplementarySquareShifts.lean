module

public import MathlibResearch.Extremal
public import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.ComplementarySquareShifts

open SquareBlocks

/-- When two phases add to a fixed total, the sum of the signed gaps
is independent of the intermediate point. -/
public theorem gap_sum_of_complementary_phases (a b c h total : ℤ) :
    (b + h - a) + (c + (total - h) - b) = c + total - a := by
  ring

/-- A positive square total excludes zero combined gap between true labels. -/
public theorem complementary_square_gap_ne_zero {A : Set ℤ} {a c p : ℤ}
    (hA : AvoidsSquares A) (ha : a ∈ A) (hc : c ∈ A) (hp : p ≠ 0) :
    c + p ^ 2 - a ≠ 0 := by
  intro he
  have hgap : a - c = p ^ 2 := by linarith
  have hs := hA ha hc p hgap
  apply pow_ne_zero 2 hp
  linarith

/-- A fixed first gap specifies the intermediate point in a square-step window. -/
public theorem fixed_gap_phase_count {A : Set ℤ} {a g h₀ p : ℤ} {U : ℕ}
    (J : Finset ℤ) (hp : p ≠ 0) (hA : AvoidsSquares A)
    (hJ : (J : Set ℤ) ⊆ Set.Ico 0 (U : ℤ))
    (hit : ∀ j ∈ J, ∃ b ∈ A, b + (h₀ + p ^ 2 * j) - a = g) :
    J.card ≤ D U := by
  apply square_shift_hit_indices_le_D (x := a + g - h₀) J hp hA hJ
  intro j hj
  obtain ⟨b, hb, hgap⟩ := hit j hj
  have he : a + g - h₀ - p ^ 2 * j = b := by linarith
  simpa only [he] using hb

/-- A power of four has no decomposition into two nonzero integer squares. -/
public theorem sum_sq_eq_four_pow {m : ℕ} {a b : ℤ}
    (h : a ^ 2 + b ^ 2 = (4 : ℤ) ^ m) : a = 0 ∨ b = 0 := by
  induction m generalizing a b with
  | zero =>
      by_contra! hz
      have ha : 0 < a ^ 2 := sq_pos_of_ne_zero hz.1
      have hb : 0 < b ^ 2 := sq_pos_of_ne_zero hz.2
      rw [pow_zero] at h
      omega
  | succ m ih =>
      have hrem := congrArg (fun z : ℤ ↦ z % 4) h
      change (a ^ 2 + b ^ 2) % 4 = (4 : ℤ) ^ (m + 1) % 4 at hrem
      have hr : (4 : ℤ) ^ (m + 1) % 4 = 0 := by
        rw [pow_succ (4 : ℤ) m]
        simp
      rw [Int.add_emod, Int.sq_emod_four, Int.sq_emod_four, hr] at hrem
      have ha : 2 ∣ a := Int.dvd_iff_emod_eq_zero.mpr (by omega)
      have hb : 2 ∣ b := Int.dvd_iff_emod_eq_zero.mpr (by omega)
      obtain ⟨a', ha'⟩ := ha
      obtain ⟨b', hb'⟩ := hb
      have he : a' ^ 2 + b' ^ 2 = (4 : ℤ) ^ m := by
        rw [ha', hb', pow_succ (4 : ℤ) m] at h
        nlinarith
      rcases ih he with hzero | hzero
      · exact Or.inl (by simp [ha', hzero])
      · exact Or.inr (by simp [hb', hzero])

private theorem square_emod_nine (a : ℤ) :
    a ^ 2 % 9 = 0 ∨ a ^ 2 % 9 = 1 ∨ a ^ 2 % 9 = 4 ∨ a ^ 2 % 9 = 7 := by
  have h : a % 9 = 0 ∨ a % 9 = 1 ∨ a % 9 = 2 ∨ a % 9 = 3 ∨ a % 9 = 4 ∨
      a % 9 = 5 ∨ a % 9 = 6 ∨ a % 9 = 7 ∨ a % 9 = 8 := by omega
  simp only [pow_two, Int.mul_emod a a 9]
  rcases h with h | h | h | h | h | h | h | h | h <;> rw [h] <;> decide

/-- The same progression of phases excludes two-step returns even when
the two phases are chosen independently. Zero gaps are included. -/
public theorem dense_phase_no_signed_square_return {h k a b r s : ℤ}
    (hh : h % 36 = 3) (hk : k % 36 = 3) (hpos : 0 < h + k)
    (ha : a = r ^ 2 ∨ a = -(r ^ 2))
    (hb : b = s ^ 2 ∨ b = -(s ^ 2)) :
    a + b ≠ h + k := by
  intro he
  have htwo : (h + k) % 4 = 2 := by omega
  have hsix : (h + k) % 9 = 6 := by omega
  have pa := square_emod_nine r
  have pb := square_emod_nine s
  have qa := Int.sq_emod_four r
  have qb := Int.sq_emod_four s
  rcases ha with ha | ha <;> rcases hb with hb | hb
  · rw [← he, ha, hb, Int.add_emod] at hsix
    omega
  · rw [← he, ha, hb, ← sub_eq_add_neg, Int.sub_emod] at htwo
    omega
  · rw [← he, ha, hb, add_comm, ← sub_eq_add_neg, Int.sub_emod] at htwo
    omega
  · rw [← he, ha, hb] at hpos
    exact (not_lt_of_ge (add_nonpos (neg_nonpos.mpr (sq_nonneg _))
      (neg_nonpos.mpr (sq_nonneg _)))) hpos

#print axioms gap_sum_of_complementary_phases
#print axioms complementary_square_gap_ne_zero
#print axioms fixed_gap_phase_count
#print axioms sum_sq_eq_four_pow
#print axioms dense_phase_no_signed_square_return

end MathlibResearch.ComplementarySquareShifts
