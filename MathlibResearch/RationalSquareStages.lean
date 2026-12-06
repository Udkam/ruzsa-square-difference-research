module

public import Mathlib.Algebra.Order.Ring.Abs
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Int.GCD
public import Mathlib.Data.Rat.Cast.Order
import Mathlib.NumberTheory.Pell
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.RationalSquareStages

/-- Coprime slope and denominator force the admissible inputs into one residue class. -/
public theorem dvd_sub_of_stage_dvd {d u v x y : ℤ} (hcop : Int.gcd d v = 1)
    (hx : d ∣ v * x - u) (hy : d ∣ v * y - u) : d ∣ x - y := by
  have hsub : (v * x - u) - (v * y - u) = v * (x - y) := by ring
  exact Int.dvd_of_dvd_mul_right_of_gcd_one (hsub ▸ dvd_sub hx hy) hcop

/-- Once one admissible input is known, all admissible inputs form its arithmetic progression. -/
public theorem stage_dvd_iff_exists {d u v x y : ℤ} (hcop : Int.gcd d v = 1)
    (hx : d ∣ v * x - u) : (d ∣ v * y - u) ↔ ∃ j : ℤ, y = x + d * j := by
  constructor
  · intro hy
    obtain ⟨j, hj⟩ := dvd_sub_of_stage_dvd hcop hy hx
    exact ⟨j, by omega⟩
  · rintro ⟨j, rfl⟩
    rw [show v * (x + d * j) - u = (v * x - u) + d * (v * j) by ring]
    exact dvd_add hx (dvd_mul_right d (v * j))

/-- Normalization sends the progression of admissible inputs to a progression of step `v`. -/
public theorem normalized_stage_progression {d u v x j : ℤ} (hd : d ≠ 0) :
    (v * (x + d * j) - u) / d = (v * x - u) / d + v * j := by
  rw [show v * (x + d * j) - u = (v * x - u) + d * (v * j) by ring,
    Int.add_mul_ediv_left _ _ hd]

/-- A Pell solution expresses the parameter as the difference of two integer squares
scaled by a positive rational square. -/
public theorem pell_rational_square_factor {d x y : ℤ} (hy : 0 < y)
    (h : x ^ 2 - d * y ^ 2 = 1) :
    ((x : ℚ) ^ 2 - 1) * (1 / (y : ℚ)) ^ 2 = (d : ℚ) := by
  have hyq : (y : ℚ) ≠ 0 := by exact_mod_cast hy.ne'
  have hq : (x : ℚ) ^ 2 - (d : ℚ) * (y : ℚ) ^ 2 = 1 := by exact_mod_cast h
  rw [show (x : ℚ) ^ 2 - 1 = (d : ℚ) * (y : ℚ) ^ 2 by linarith only [hq]]
  field_simp

/-- Subtracting a sufficiently small positive square from a large square lands strictly
between the two neighboring squares. -/
public theorem not_isSquare_sq_sub_sq {r s : ℤ} (hs : 0 < s) (hr : s ^ 2 < r) :
    ¬ IsSquare (r ^ 2 - s ^ 2) := by
  have hs2 : 0 < s ^ 2 := sq_pos_of_ne_zero hs.ne'
  have hr₀ : 0 ≤ r - 1 := by omega
  have hlo : (r - 1) ^ 2 < r ^ 2 - s ^ 2 := by nlinarith
  have hhi : r ^ 2 - s ^ 2 < r ^ 2 := sub_lt_self _ hs2
  rintro ⟨t, ht⟩
  have he : r ^ 2 - s ^ 2 = |t| ^ 2 := by
    rw [sq_abs]
    simpa only [pow_two] using ht
  rw [he] at hlo hhi
  have htlo := (sq_lt_sq₀ hr₀ (abs_nonneg t)).mp hlo
  have hthi := (sq_lt_sq₀ (abs_nonneg t) (by omega : 0 ≤ r)).mp hhi
  omega

/-- Every positive nonsquare parameter has positive Pell solutions with first
coordinate exceeding any given integer bound. -/
public theorem exists_large_positive_pell_solution {d : ℤ} (hd : 0 < d)
    (hdns : ¬ IsSquare d) (bound : ℤ) :
    ∃ x y : ℤ, bound < x ∧ 0 < x ∧ 0 < y ∧ x ^ 2 - d * y ^ 2 = 1 := by
  obtain ⟨a, hax, hay⟩ := Pell.Solution₁.exists_pos_of_not_isSquare hd hdns
  have ha : 0 < a.x := zero_lt_one.trans hax
  have hgrowth (n : ℕ) : (n : ℤ) + 1 ≤ (a ^ n).x := by
    induction n with
    | zero => simp
    | succ n ih =>
      have hx : 0 < (a ^ n).x := Pell.Solution₁.x_pow_pos ha n
      have hy : 0 ≤ (a ^ n).y := by
        cases n with
        | zero => simp
        | succ k => exact (Pell.Solution₁.y_pow_succ_pos ha hay k).le
      have hmul : (a ^ n).x + 1 ≤ (a ^ n).x * a.x := by
        have hm := mul_le_mul_of_nonneg_left (show 2 ≤ a.x by omega) hx.le
        linarith only [hm, show 1 ≤ (a ^ n).x by omega]
      have hdy : 0 ≤ d * ((a ^ n).y * a.y) := mul_nonneg hd.le (mul_nonneg hy hay.le)
      rw [pow_succ, Pell.Solution₁.x_mul]
      push_cast
      omega
  let b := a ^ bound.toNat.succ
  have hb : (bound.toNat.succ : ℤ) + 1 ≤ b.x := hgrowth _
  exact ⟨b.x, b.y, by omega, Pell.Solution₁.x_pow_pos ha _,
    Pell.Solution₁.y_pow_succ_pos ha hay _, b.prop⟩

/-- A Pell witness for a new rational stage can be chosen above the squares of
all previously selected positive roots, preserving their pairwise nonsquare differences. -/
public theorem exists_pell_square_seed_extension {d : ℤ} (hd : 0 < d) (hdns : ¬ IsSquare d)
    (S : Finset ℤ) (hS : ∀ s ∈ S, 0 < s) (bound : ℤ) :
    ∃ x y : ℤ, bound < x ∧ 0 < x ∧ 0 < y ∧ x ^ 2 - d * y ^ 2 = 1 ∧
      ((x : ℚ) ^ 2 - 1) * (1 / (y : ℚ)) ^ 2 = (d : ℚ) ∧
      ∀ s ∈ S, s ^ 2 < x ∧ ¬ IsSquare (x ^ 2 - s ^ 2) := by
  let bounds := insert bound (S.image fun s => s ^ 2)
  have hm : bound ∈ bounds := by simp [bounds]
  let B := bounds.max' ⟨bound, hm⟩
  obtain ⟨x, y, hx, hx₀, hy, hxy⟩ := exists_large_positive_pell_solution hd hdns B
  refine ⟨x, y, (Finset.le_max' bounds bound hm).trans_lt hx, hx₀, hy, hxy,
    pell_rational_square_factor hy hxy, ?_⟩
  intro s hs
  have hb : s ^ 2 ∈ bounds := Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hs)
  have hlt : s ^ 2 < x := (Finset.le_max' bounds _ hb).trans_lt hx
  exact ⟨hlt, not_isSquare_sq_sub_sq (hS s hs) hlt⟩

/-- Three stages of the logarithmic recurrence give an explicit bound with penalty `p`. -/
public theorem three_stage_log_bound {m p x₀ x₁ x₂ x₃ : ℝ}
    (h₀ : x₀ ≤ m / 8)
    (h₁ : x₁ ≤ 3 * (m / 4) / 5 + 2 * x₀ / 5 + p)
    (h₂ : x₂ ≤ 3 * (m / 2) / 5 + 2 * x₁ / 5 + p)
    (h₃ : x₃ ≤ 3 * m / 5 + 2 * x₂ / 5 + p) :
    x₃ ≤ 94 * m / 125 + 39 * p / 25 := by
  linarith only [h₀, h₁, h₂, h₃]

/-- Bounding the penalty by `m / 260` yields the final coefficient `379 / 500`. -/
public theorem three_stage_log_bound_of_small_penalty {m p x₀ x₁ x₂ x₃ : ℝ}
    (h₀ : x₀ ≤ m / 8)
    (h₁ : x₁ ≤ 3 * (m / 4) / 5 + 2 * x₀ / 5 + p)
    (h₂ : x₂ ≤ 3 * (m / 2) / 5 + 2 * x₁ / 5 + p)
    (h₃ : x₃ ≤ 3 * m / 5 + 2 * x₂ / 5 + p) (hp : p ≤ m / 260) :
    x₃ ≤ 379 * m / 500 := by
  linarith only [three_stage_log_bound h₀ h₁ h₂ h₃, hp]

end MathlibResearch.RationalSquareStages
