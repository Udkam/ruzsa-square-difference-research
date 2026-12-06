module

public import Mathlib.Data.Int.Basic
public import Mathlib.Data.Nat.Basic
public import MathlibResearch.SquareBlocks
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch

/-- An affine product with square step at least the low width never
identifies two labels within the bounded low coordinate. -/
public theorem affine_square_step_inj {q width a b a' b' : ℕ}
    (hs : width ≤ q ^ 2) (ha : a < width) (ha' : a' < width)
    (heq : a + q ^ 2 * b = a' + q ^ 2 * b') :
    a = a' ∧ b = b' := by
  have separated {s t : ℕ} (hlt : s < t) : q ^ 2 * s + width ≤ q ^ 2 * t := by
    have h := Nat.mul_le_mul_left (q ^ 2) (show s + 1 ≤ t by omega)
    rw [Nat.mul_add, Nat.mul_one] at h
    omega
  have hb : b = b' := by
    rcases lt_trichotomy b b' with h | h | h
    · have hsep := separated h
      omega
    · exact h
    · have hsep := separated h
      omega
  subst b'
  exact ⟨by omega, rfl⟩

/-- A value in the affine range of a positive gap determines one coefficient
in the given interval exactly when its offset is divisible by the gap. -/
public theorem affine_coefficient_existsUnique {gap value offset lower upper : ℤ}
    (hgap : 0 < gap) :
    (gap ∣ value - offset) ∧ lower * gap + offset ≤ value ∧
        value ≤ upper * gap + offset ↔
      ∃! coefficient : ℤ, (lower ≤ coefficient ∧ coefficient ≤ upper) ∧
        value = coefficient * gap + offset := by
  constructor
  · rintro ⟨⟨coefficient, hdiv⟩, hlow, hhigh⟩
    have heq : value = coefficient * gap + offset := by
      rw [mul_comm gap coefficient] at hdiv
      omega
    refine ⟨coefficient, ⟨⟨?_, ?_⟩, heq⟩, ?_⟩
    · exact le_of_mul_le_mul_right (by linarith) hgap
    · exact le_of_mul_le_mul_right (by linarith) hgap
    · intro other hother
      exact mul_right_cancel₀ hgap.ne' (by linarith [hother.2])
  · rintro ⟨coefficient, ⟨⟨hlow, hhigh⟩, heq⟩, _⟩
    refine ⟨⟨coefficient, ?_⟩, ?_, ?_⟩
    · rw [mul_comm gap coefficient]
      omega
    · have := mul_le_mul_of_nonneg_right hlow hgap.le
      linarith
    · have := mul_le_mul_of_nonneg_right hhigh hgap.le
      linarith

/-- Three roots for the same affine edge give a cubic divisibility identity
after eliminating the shared high gap. -/
public theorem repeated_affine_edge_gap_factor {gap i j root a b : ℤ}
    (hfirst : (root + a) ^ 2 - root ^ 2 = i * gap)
    (hsecond : (root + a + b) ^ 2 - (root + a) ^ 2 = j * gap) :
    gap * (j * a - i * b) = a * b * (a + b) := by
  calc
    gap * (j * a - i * b) = a * (j * gap) - b * (i * gap) := by ring
    _ = a * b * (a + b) := by rw [← hsecond, ← hfirst]; ring

/-- If two consecutive representatives of a root class both give square
quotients, the offset factors into the two square-root gaps. -/
public theorem consecutive_affine_square_quotient_factor {m r d u v : ℤ}
    (hm : m ≠ 0) (hfirst : r ^ 2 = m * u ^ 2 + d)
    (hsecond : (r + m) ^ 2 = m * v ^ 2 + d) :
    4 * d = ((v - u) ^ 2 - m) * ((v + u) ^ 2 - m) := by
  have hsub : m * (v ^ 2 - u ^ 2) = m * (2 * r + m) := by
    linear_combination hfirst - hsecond
  have hdiff := mul_left_cancel₀ hm hsub
  have hroot : v ^ 2 - u ^ 2 - m = 2 * r := by omega
  calc
    4 * d = 4 * r ^ 2 - 4 * m * u ^ 2 := by linear_combination -4 * hfirst
    _ = (v ^ 2 - u ^ 2 - m) ^ 2 - 4 * m * u ^ 2 := by rw [hroot]; ring
    _ = ((v - u) ^ 2 - m) * ((v + u) ^ 2 - m) := by ring

/-- Consecutive sufficiently long roots cannot both give square quotients
unless the coefficient is square and the offset is zero. -/
public theorem consecutive_long_square_quotients {m r d u v : ℤ}
    (hm : 0 < m) (hr : m ≤ r) (hdlo : -m < d) (hdhi : d < m)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hfirst : r ^ 2 = m * u ^ 2 + d)
    (hsecond : (r + m) ^ 2 = m * v ^ 2 + d) :
    d = 0 ∧ m = (v - u) ^ 2 := by
  have hleft : m ≤ u ^ 2 := by
    by_contra! hsmall
    have hcap : u ^ 2 ≤ m - 1 := by omega
    have hmul := mul_le_mul_of_nonneg_left hcap hm.le
    nlinarith [mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ r + m by omega)]
  have hright : 4 * m ≤ v ^ 2 := by
    by_contra! hsmall
    have hcap : v ^ 2 ≤ 4 * m - 1 := by omega
    have hmul := mul_le_mul_of_nonneg_left hcap hm.le
    nlinarith [mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ r + 3 * m by omega)]
  have hsum : 4 * m ≤ (v + u) ^ 2 - m := by
    nlinarith [mul_nonneg hu hv]
  have hfactor := consecutive_affine_square_quotient_factor hm.ne' hfirst hsecond
  have hzero : (v - u) ^ 2 - m = 0 := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hneg | hpos
    · have hmul := mul_le_mul_of_nonneg_right (show (v - u) ^ 2 - m ≤ -1 by omega)
        (show 0 ≤ (v + u) ^ 2 - m by omega)
      nlinarith
    · have hmul := mul_le_mul_of_nonneg_right (show 1 ≤ (v - u) ^ 2 - m by omega)
        (show 0 ≤ (v + u) ^ 2 - m by omega)
      nlinarith
  rw [hzero, zero_mul] at hfactor
  exact ⟨by omega, by omega⟩

/-- A center just above `r²` admits three consecutive roots, each with a
signed square residual, while the neighboring roots lie outside the window. -/
public theorem three_signed_square_residuals {a b k r h w root d : ℤ}
    (hr : r = a ^ 2 + b ^ 2) (hk : k ^ 2 = 2 * (a ^ 2 - b ^ 2) + 1)
    (hh : h = r ^ 2 + k ^ 2) (hrpos : 2 ≤ r) (hkmin : 4 ≤ k ^ 2)
    (hw : w ≤ 4 * r + 4 - k ^ 2) (hnonneg : 0 ≤ root)
    (hdlo : -w < d) (hdhi : d < w) (hroot : h + d = root ^ 2) :
    d = -((2 * a) ^ 2) ∨ d = -(k ^ 2) ∨ d = (2 * b) ^ 2 := by
  have lower : r - 1 ≤ root := by
    by_contra! hsmall
    have hcap : root ≤ r - 2 := by omega
    have hsq : root ^ 2 ≤ (r - 2) ^ 2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hcap) (show 0 ≤ r - 2 + root by omega)]
    nlinarith
  have upper : root ≤ r + 1 := by
    by_contra! hlarge
    have hcap : r + 2 ≤ root := by omega
    have hsq : (r + 2) ^ 2 ≤ root ^ 2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hcap) (show 0 ≤ root + (r + 2) by omega)]
    nlinarith
  have roots : root = r - 1 ∨ root = r ∨ root = r + 1 := by omega
  rcases roots with hleft | hmiddle | hright
  · left
    rw [hleft] at hroot
    nlinarith
  · right; left
    rw [hmiddle] at hroot
    nlinarith
  · right; right
    rw [hright] at hroot
    nlinarith

/-- Rounding two rational row starts changes their numerator gap by less
than one denominator. Integer row shifts contribute their exact difference. -/
public theorem rational_row_rounding_error {num den i j si sj : ℤ} (hden : 0 < den) :
    let error := den * (num * j / den + sj - (num * i / den + si)) - num * (j - i);
    (-den) < error - den * (sj - si) ∧ error - den * (sj - si) < den := by
  dsimp
  have hi : num * i % den + den * (num * i / den) = num * i :=
    Int.emod_add_mul_ediv (num * i) den
  have hj : num * j % den + den * (num * j / den) = num * j :=
    Int.emod_add_mul_ediv (num * j) den
  have heq : den * (num * j / den + sj - (num * i / den + si)) - num * (j - i) -
      den * (sj - si) = num * i % den - num * j % den := by
    linear_combination hj - hi
  rw [heq]
  have hilow := Int.emod_nonneg (num * i) hden.ne'
  have hjlow := Int.emod_nonneg (num * j) hden.ne'
  have hihigh := Int.emod_lt_of_pos (num * i) hden
  have hjhigh := Int.emod_lt_of_pos (num * j) hden
  omega

/-- An even root and an odd square step produce a low difference of
residue two when the high difference is two modulo four. -/
public theorem even_root_odd_step_diagonal_mod_four (u v w : ℤ) :
    ((2 * u) ^ 2 - (4 * w + 2) * (2 * v + 1) ^ 2) % 4 = 2 := by
  have hform :
      (2 * u) ^ 2 - (4 * w + 2) * (2 * v + 1) ^ 2 =
        4 * (u ^ 2 - (4 * w + 2) * (v ^ 2 + v) - w - 1) + 2 := by ring
  rw [hform]
  omega

/-- The prescribed low and high pairs really give a square at the
diagonal in the integer image. -/
public theorem affine_square_step_diagonal {a b q h delta root : ℤ}
    (hdelta : delta = root ^ 2 - h * q ^ 2) :
    (a + delta + q ^ 2 * (b + h)) - (a + q ^ 2 * b) = root ^ 2 := by
  rw [hdelta]
  ring

/-- Modular separation survives adding one square-radix digit. This is the
least-differing-digit argument for the labels in an affine menu. -/
public theorem separated_mod_square_digit_extension {q modulus : ℤ}
    {low high : Set ℤ} (hq : q ≠ 0)
    (hLow : SquareBlocks.SeparatedMod (q ^ 2) low)
    (hHigh : SquareBlocks.SeparatedMod modulus high) :
    SquareBlocks.SeparatedMod (q ^ 2 * modulus) (SquareBlocks.blocks (q ^ 2) low high) := by
  rintro _ _ ⟨a, ha, x, hx, rfl⟩ ⟨b, hb, y, hy, rfl⟩ k ⟨z, hz⟩
  have hlo : q ^ 2 ∣ k ^ 2 - (a - b) :=
    ⟨modulus * z + (x - y), by linear_combination hz⟩
  have hab := hLow ha hb k hlo
  subst b
  have hdiv : q ^ 2 ∣ k ^ 2 := by simpa using hlo
  obtain ⟨s, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hdiv
  have hprod : q ^ 2 * (s ^ 2 - (x - y)) = q ^ 2 * (modulus * z) := by
    linear_combination hz
  have heq := mul_left_cancel₀ (pow_ne_zero 2 hq) hprod
  rw [hHigh hx hy s ⟨z, heq⟩]

end MathlibResearch
