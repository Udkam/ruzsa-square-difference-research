module

public import MathlibResearch.SquareBlocks
public import Mathlib.Algebra.Group.Even
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- Keep the residue modulo `P` while multiplying the quotient contribution by four. -/
@[expose] public def padFour (P x : ℤ) : ℤ := x % P + 4 * P * (x / P)

/-- Evaluation on a low digit and a signed high digit. -/
public theorem padFour_of_digits {P l h : ℤ} (hP : 0 < P) (hl₀ : 0 ≤ l) (hlP : l < P) :
    padFour P (l + P * h) = l + 4 * P * h := by
  rw [padFour, Int.add_mul_emod_self_left, Int.add_mul_ediv_left l h hP.ne',
    Int.emod_eq_of_lt hl₀ hlP, Int.ediv_eq_zero_of_lt hl₀ hlP, zero_add]

/-- Adding `h * P + s` with no carry or borrow changes the padded value
by exactly `4 * h * P + s`. Both parts of the increment may be signed. -/
public theorem padFour_add_noCarry {P x h s : ℤ}
    (hP : 0 < P) (hlo : 0 ≤ x % P + s) (hhi : x % P + s < P) :
    padFour P (x + (h * P + s)) = padFour P x + (4 * h * P + s) := by
  have he : x + (h * P + s) = (x % P + s) + P * (x / P + h) := by
    linear_combination -(Int.emod_add_mul_ediv x P)
  rw [he, padFour_of_digits hP hlo hhi, padFour]
  ring

/-- The directed difference formula for a carry-free or borrow-free pair. -/
public theorem padFour_sub_noCarry {P x y h s : ℤ} (hP : 0 < P)
    (hd : y - x = h * P + s) (hlo : 0 ≤ x % P + s) (hhi : x % P + s < P) :
    padFour P y - padFour P x = 4 * h * P + s := by
  have hy : y = x + (h * P + s) := by omega
  rw [hy, padFour_add_noCarry hP hlo hhi]
  ring

/-- An individual term of a progression is carried to the corresponding term
of a progression with step `4 * h * P + s` whenever its low digit stays in range. -/
public theorem padFour_progression_noCarry {P a h s j : ℤ} (hP : 0 < P)
    (hlo : 0 ≤ a % P + j * s) (hhi : a % P + j * s < P) :
    padFour P (a + j * (h * P + s)) = padFour P a + j * (4 * h * P + s) := by
  rw [show a + j * (h * P + s) = a + (j * h * P + j * s) by ring,
    padFour_add_noCarry hP hlo hhi]
  ring

private theorem padFour_delta_quotient (P x d : ℤ) :
    padFour P (x + d) - padFour P x = d + 3 * P * ((x + d) / P - x / P) := by
  unfold padFour
  linear_combination (Int.emod_add_mul_ediv (x + d) P) - (Int.emod_add_mul_ediv x P)

/-- Phase zero attains the value associated with the floor quotient. -/
public theorem padFour_delta_zero (P d : ℤ) :
    padFour P (0 + d) - padFour P 0 = d + 3 * P * (d / P) := by
  rw [padFour_delta_quotient, zero_add, Int.zero_ediv, sub_zero]

/-- The last phase attains the value associated with the ceiling quotient. -/
public theorem padFour_delta_last {P : ℤ} (hP : 0 < P) (d : ℤ) :
    padFour P (P - 1 + d) - padFour P (P - 1) = d + 3 * P * ((d + P - 1) / P) := by
  rw [padFour_delta_quotient, Int.ediv_eq_zero_of_lt (by omega : 0 ≤ P - 1)
    (by omega : P - 1 < P), sub_zero, show P - 1 + d = d + P - 1 by ring]

/-- A fixed difference has only the floor and ceiling quotient outcomes under padding. -/
public theorem padFour_delta_eq_floor_or_ceil {P x d : ℤ} (hP : 0 < P) :
    padFour P (x + d) - padFour P x = d + 3 * P * (d / P) ∨
    padFour P (x + d) - padFour P x = d + 3 * P * ((d + P - 1) / P) := by
  by_cases hcarry : P ≤ x % P + d % P
  · right
    have hdmod : 0 < d % P := by
      have hxmod := Int.emod_lt_of_pos x hP
      omega
    have hlast₀ : 0 ≤ P - 1 := by omega
    have hlastP : P - 1 < P := by omega
    have hceil : (d + P - 1) / P = d / P + 1 := by
      rw [show d + P - 1 = P - 1 + d by ring,
        Int.add_ediv_of_pos hP, Int.ediv_eq_zero_of_lt hlast₀ hlastP,
        Int.emod_eq_of_lt hlast₀ hlastP, ite_eq_left (by omega : P ≤ P - 1 + d % P), zero_add]
    rw [padFour_delta_quotient, Int.add_ediv_of_pos hP, ite_eq_left hcarry, hceil]
    ring
  · left
    rw [padFour_delta_quotient, Int.add_ediv_of_pos hP, ite_eq_right hcarry]
    ring

/-- Some phase yields a square exactly when one of the two explicit values is a square. -/
public theorem padFour_exists_square_iff {P d : ℤ} (hP : 0 < P) :
    (∃ x : ℤ, IsSquare (padFour P (x + d) - padFour P x)) ↔
      IsSquare (d + 3 * P * (d / P)) ∨ IsSquare (d + 3 * P * ((d + P - 1) / P)) := by
  constructor
  · rintro ⟨x, hx⟩
    rcases padFour_delta_eq_floor_or_ceil (x := x) (d := d) hP with h | h
    · exact Or.inl (h ▸ hx)
    · exact Or.inr (h ▸ hx)
  · rintro (h | h)
    · exact ⟨0, (padFour_delta_zero P d).symm ▸ h⟩
    · exact ⟨P - 1, (padFour_delta_last hP d).symm ▸ h⟩

public theorem padFour_emod {P : ℤ} (hP : 0 < P) (x : ℤ) :
    padFour P x % (4 * P) = x % P := by
  rw [padFour, Int.add_mul_emod_self_left]
  exact Int.emod_eq_of_lt (Int.emod_nonneg _ hP.ne') (by
    have hx := Int.emod_lt_of_pos x hP
    omega)

public theorem padFour_ediv {P : ℤ} (hP : 0 < P) (x : ℤ) :
    padFour P x / (4 * P) = x / P := by
  rw [padFour, Int.add_mul_ediv_left _ _ (by omega)]
  have hlo := Int.emod_nonneg x hP.ne'
  have hhi := Int.emod_lt_of_pos x hP
  rw [Int.ediv_eq_zero_of_lt hlo (by omega : x % P < 4 * P), zero_add]

/-- The input is uniquely recovered from the padded quotient and residue. -/
public theorem padFour_injective {P : ℤ} (hP : 0 < P) : Function.Injective (padFour P) := by
  intro x y h
  have hlo : x % P = y % P := by
    simpa only [padFour_emod hP] using congrArg (fun z : ℤ ↦ z % (4 * P)) h
  have hhi : x / P = y / P := by
    simpa only [padFour_ediv hP] using congrArg (fun z : ℤ ↦ z / (4 * P)) h
  calc
    x = x % P + P * (x / P) := (Int.emod_add_mul_ediv x P).symm
    _ = y := by rw [hlo, hhi, Int.emod_add_mul_ediv]

public theorem padFour_sub_of_sameLow {P x y : ℤ} (h : x % P = y % P) :
    padFour P x - padFour P y = 4 * (x - y) := by
  unfold padFour
  linear_combination 4 * (Int.emod_add_mul_ediv x P) - 4 * (Int.emod_add_mul_ediv y P) - 3 * h

public theorem padFour_sub_of_sameHigh {P x y : ℤ} (h : x / P = y / P) :
    padFour P x - padFour P y = x - y := by
  unfold padFour
  linear_combination (Int.emod_add_mul_ediv x P) - (Int.emod_add_mul_ediv y P) + 3 * P * h

/-- Padding preserves square avoidance if each pair shares a low or a high digit. -/
public theorem padFour_image_avoidsSquares_of_sameDigit {P : ℤ} {A : Set ℤ}
    (hs : AvoidsSquares A)
    (hdigits : ∀ x ∈ A, ∀ y ∈ A, x % P = y % P ∨ x / P = y / P) :
    AvoidsSquares (padFour P '' A) := by
  rintro _ _ ⟨x, hx, rfl⟩ ⟨y, hy, rfl⟩ r he
  apply congrArg (padFour P)
  rcases hdigits x hx y hy with hlo | hhi
  · rw [padFour_sub_of_sameLow hlo] at he
    have hr : (2 : ℤ) ∣ r := by
      rw [Int.dvd_iff_emod_eq_zero, ← Int.sq_emod_four, ← he]
      simp
    obtain ⟨z, rfl⟩ := hr
    have he' : (2 * z) ^ 2 = 4 * z ^ 2 := by ring
    rw [he'] at he
    exact hs hx hy z (by omega)
  · exact hs hx hy r ((padFour_sub_of_sameHigh hhi).symm.trans he)

/-- Padding preserves square avoidance on a common low residue. -/
public theorem padFour_image_avoidsSquares_of_fixedLow {P l : ℤ} {A : Set ℤ}
    (hs : AvoidsSquares A) (hl : ∀ x ∈ A, x % P = l) :
    AvoidsSquares (padFour P '' A) :=
  padFour_image_avoidsSquares_of_sameDigit hs
    (fun x hx y hy ↦ Or.inl ((hl x hx).trans (hl y hy).symm))

/-- Padding preserves square avoidance on a common high quotient. -/
public theorem padFour_image_avoidsSquares_of_fixedHigh {P h : ℤ} {A : Set ℤ}
    (hs : AvoidsSquares A) (hh : ∀ x ∈ A, x / P = h) :
    AvoidsSquares (padFour P '' A) :=
  padFour_image_avoidsSquares_of_sameDigit hs
    (fun x hx y hy ↦ Or.inr ((hh x hx).trans (hh y hy).symm))

end MathlibResearch.SquareBlocks
