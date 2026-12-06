module

public import Mathlib.Algebra.Ring.Rat
public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MathlibResearch.RationalNormRows

/-- The binary quadratic form evaluated with rational coordinates. -/
@[expose] public def RationalNorm (h d : ℚ) : Prop :=
  ∃ a b : ℚ, a ^ 2 - h * b ^ 2 = d

/-- A square edge in the high-row direction is a norm equation with its signed low gap. -/
public theorem forward_square_iff (x y b c q r : ℤ) :
    (y + q ^ 2 * c) - (x + q ^ 2 * b) = r ^ 2 ↔
      r ^ 2 - (c - b) * q ^ 2 = y - x := by
  constructor <;> intro h <;> linarith only [h]

/-- A common residue cancels when shrinking both low coordinates by a square. -/
public theorem square_edge_of_scaled_norm {h x y L q r t b : ℤ}
    (hr : r ^ 2 - h * q ^ 2 = L ^ 2 * (y - x)) :
    ((t + L ^ 2 * y) + q ^ 2 * (b + h)) -
      ((t + L ^ 2 * x) + q ^ 2 * b) = r ^ 2 := by
  linear_combination -hr

/-- A fixed clearing factor can always be replaced by any multiple. -/
public theorem multiply_clearing_factor {h d L r q : ℤ}
    (he : r ^ 2 - h * q ^ 2 = L ^ 2 * d) (k : ℤ) :
    (k * r) ^ 2 - h * (k * q) ^ 2 = (k * L) ^ 2 * d := by
  linear_combination k ^ 2 * he

/-- Allowing a point-dependent positive clearing factor is exactly rational representability. -/
public theorem rationalNorm_iff_scaled_integer (h d : ℤ) :
    RationalNorm h d ↔ ∃ L : ℕ, 0 < L ∧ ∃ r q : ℤ,
      r ^ 2 - h * q ^ 2 = (L : ℤ) ^ 2 * d := by
  constructor
  · rintro ⟨a, b, hab⟩
    have ha : (a.num : ℚ) = a * a.den :=
      (div_eq_iff (by exact_mod_cast a.den_ne_zero)).mp a.num_div_den
    have hb : (b.num : ℚ) = b * b.den :=
      (div_eq_iff (by exact_mod_cast b.den_ne_zero)).mp b.num_div_den
    refine ⟨a.den * b.den, Nat.mul_pos a.den_pos b.den_pos,
      a.num * b.den, b.num * a.den, ?_⟩
    have he : ((a.num : ℚ) * b.den) ^ 2 - (h : ℚ) * ((b.num : ℚ) * a.den) ^ 2 =
        ((a.den : ℚ) * b.den) ^ 2 * (d : ℚ) := by
      rw [ha, hb, ← hab]
      ring
    exact_mod_cast he
  · rintro ⟨L, hL, r, q, he⟩
    refine ⟨(r : ℚ) / L, (q : ℚ) / L, ?_⟩
    have hn : (L : ℚ) ≠ 0 := by exact_mod_cast hL.ne'
    have he' : (r : ℚ) ^ 2 - (h : ℚ) * (q : ℚ) ^ 2 = (L : ℚ) ^ 2 * (d : ℚ) := by
      exact_mod_cast he
    field_simp [hn]
    linarith only [he']

public theorem negative_one_is_rational_norm_34 : RationalNorm 34 (-1) := by
  refine ⟨3 / 5, 1 / 5, ?_⟩
  norm_num

private theorem checked_mod_three :
    ∀ r q : ZMod 3, r ^ 2 - 2 * q ^ 2 = 0 → r = 0 ∧ q = 0 := by
  decide +kernel

/-- Reduction modulo three forces both coordinates to vanish. -/
public theorem three_dvd_both_of_three_dvd_norm_two {r q : ℤ}
    (he : (3 : ℤ) ∣ r ^ 2 - 2 * q ^ 2) : 3 ∣ r ∧ 3 ∣ q := by
  have hz : ((r ^ 2 - 2 * q ^ 2 : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr he
  push_cast at hz
  have hboth := checked_mod_three _ _ hz
  exact ⟨(ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hboth.1,
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hboth.2⟩

private theorem checked_mod_nine :
    ∀ r q : ZMod 9, r ^ 2 - 2 * q ^ 2 ≠ -3 := by
  decide +kernel

public theorem negative_three_not_integer_norm_two (r q : ℤ) :
    r ^ 2 - 2 * q ^ 2 ≠ -3 := by
  intro he
  apply checked_mod_nine (r : ZMod 9) (q : ZMod 9)
  simpa using congrArg (Int.castRingHom (ZMod 9)) he

private theorem negative_three_not_scaled (L : ℕ) (hL : 0 < L) (r q : ℤ) :
    r ^ 2 - 2 * q ^ 2 ≠ (L : ℤ) ^ 2 * (-3) := by
  induction L using Nat.strong_induction_on generalizing r q with
  | ind L ih =>
    intro he
    have hd : (3 : ℤ) ∣ r ^ 2 - 2 * q ^ 2 :=
      ⟨-(L : ℤ) ^ 2, by linarith only [he]⟩
    obtain ⟨⟨a, rfl⟩, ⟨b, rfl⟩⟩ := three_dvd_both_of_three_dvd_norm_two hd
    have hL2 : (3 : ℤ) ∣ (L : ℤ) ^ 2 :=
      ⟨-(a ^ 2 - 2 * b ^ 2), by linarith only [he]⟩
    have hz : (((L : ℤ) : ZMod 3)) ^ 2 = 0 := by
      simpa only [Int.cast_pow] using (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hL2
    have hzero : ∀ u : ZMod 3, u ^ 2 = 0 → u = 0 := by decide +kernel
    have hdL : (3 : ℤ) ∣ (L : ℤ) :=
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp (hzero _ hz)
    have hdL' : 3 ∣ L := by exact_mod_cast hdL
    obtain ⟨k, rfl⟩ := hdL'
    apply ih k (by omega) (by omega) a b
    push_cast at he
    linarith only [he]

/-- The mod-three obstruction persists after every nonzero square scaling. -/
public theorem negative_three_not_rational_norm_two : ¬ RationalNorm 2 (-3) := by
  intro h
  obtain ⟨L, hL, r, q, he⟩ := (rationalNorm_iff_scaled_integer 2 (-3)).mp (by simpa using h)
  exact negative_three_not_scaled L hL r q he

#print axioms forward_square_iff
#print axioms square_edge_of_scaled_norm
#print axioms multiply_clearing_factor
#print axioms rationalNorm_iff_scaled_integer
#print axioms negative_one_is_rational_norm_34
#print axioms three_dvd_both_of_three_dvd_norm_two
#print axioms negative_three_not_integer_norm_two
#print axioms negative_three_not_rational_norm_two

end MathlibResearch.RationalNormRows
