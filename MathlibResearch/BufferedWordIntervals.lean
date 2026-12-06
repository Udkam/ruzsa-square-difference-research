module

public import MathlibResearch.SquareBlocks
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- Integer words can use a bounded digit set that extends beyond the radix. -/
@[expose] public def bufferedWords (P : ℤ) (A : Set ℤ) : ℕ → Set ℤ
  | 0 => {0}
  | n + 1 => blocks P A (bufferedWords P A n)

/-- Digits bounded by twice the ordinary maximum give a doubled interval bound. -/
public theorem bufferedWords_bounds {P : ℤ} {A : Set ℤ}
    (hP : 2 ≤ P) (hA : ∀ a ∈ A, 0 ≤ a ∧ a ≤ 2 * (P - 1))
    {n : ℕ} {x : ℤ} (hx : x ∈ bufferedWords P A n) :
    0 ≤ x ∧ x ≤ 2 * (P ^ n - 1) := by
  induction n generalizing x with
  | zero =>
    have hx₀ : x = 0 := hx
    simp [hx₀]
  | succ n ih =>
    obtain ⟨a, ha, u, hu, rfl⟩ := hx
    obtain ⟨ha₀, ha₁⟩ := hA a ha
    obtain ⟨hu₀, hu₁⟩ := ih hu
    have hP₀ : 0 ≤ P := by omega
    refine ⟨add_nonneg ha₀ (mul_nonneg hP₀ hu₀), ?_⟩
    have hmul := mul_le_mul_of_nonneg_left hu₁ hP₀
    rw [pow_succ']
    linarith only [ha₁, hmul]

/-- Complete one-digit difference residues lift through any number of buffered digits. -/
public theorem bufferedWords_cover_mod {P : ℤ} {A : Set ℤ}
    (hcover : ∀ t : ℤ, ∃ b ∈ A, ∃ c ∈ A, ∃ s : ℤ, b - c = t + P * s)
    (n : ℕ) (t : ℤ) :
    ∃ x ∈ bufferedWords P A n, ∃ y ∈ bufferedWords P A n,
      ∃ s : ℤ, x - y = t + P ^ n * s := by
  induction n generalizing t with
  | zero => exact ⟨0, by simp [bufferedWords], 0, by simp [bufferedWords], -t, by simp⟩
  | succ n ih =>
    obtain ⟨b, hb, c, hc, k, hk⟩ := hcover t
    obtain ⟨u, hu, v, hv, s, hs⟩ := ih (-k)
    refine ⟨b + P * u, ⟨b, hb, u, hu, rfl⟩, c + P * v, ⟨c, hc, v, hv, rfl⟩, s, ?_⟩
    rw [pow_succ']
    linear_combination hk + P * hs

/-- Appending a high digit is valid independently of whether the lower digits have carries. -/
public theorem bufferedWords_append_high {P : ℤ} {A : Set ℤ} {a x : ℤ} {n : ℕ}
    (ha : a ∈ A) (hx : x ∈ bufferedWords P A n) :
    x + a * P ^ n ∈ bufferedWords P A (n + 1) := by
  induction n generalizing x with
  | zero =>
    have hx₀ : x = 0 := hx
    exact ⟨a, ha, 0, by simp [bufferedWords], by simp [hx₀]⟩
  | succ n ih =>
    obtain ⟨b, hb, u, hu, rfl⟩ := hx
    exact ⟨b, hb, _, ih hu, by rw [pow_succ]; ring⟩

/-- Four consecutive high-digit differences suffice to lift any residue to an ordinary
interval when the original digits fit in a doubled radix. -/
public theorem bufferedWords_interval_of_four_differences {P : ℤ} {A : Set ℤ}
    (hP : 2 ≤ P) (hA : ∀ a ∈ A, 0 ≤ a ∧ a ≤ 2 * (P - 1))
    (hcover : ∀ t : ℤ, ∃ b ∈ A, ∃ c ∈ A, ∃ s : ℤ, b - c = t + P * s)
    {n : ℕ} {c t : ℤ}
    (hfour : ∀ d : ℤ, c - 1 ≤ d → d ≤ c + 2 → ∃ a ∈ A, ∃ b ∈ A, a - b = d)
    (ht₀ : c * P ^ n ≤ t) (ht₁ : t < (c + 1) * P ^ n) :
    ∃ x ∈ bufferedWords P A (n + 1), ∃ y ∈ bufferedWords P A (n + 1), x - y = t := by
  have hu₀ : 0 ≤ t - c * P ^ n := sub_nonneg.mpr ht₀
  have hu₁ : t - c * P ^ n < P ^ n := by
    rw [add_mul, one_mul] at ht₁
    omega
  obtain ⟨x, hx, y, hy, k, hk⟩ := bufferedWords_cover_mod hcover n (t - c * P ^ n)
  obtain ⟨hx₀, hx₁⟩ := bufferedWords_bounds hP hA hx
  obtain ⟨hy₀, hy₁⟩ := bufferedWords_bounds hP hA hy
  have hp : 0 ≤ P ^ n := pow_nonneg (by omega) n
  have hk₀ : -2 ≤ k := by
    by_contra! h
    nlinarith only [mul_nonneg hp (show 0 ≤ -3 - k by omega), hk, hx₀, hy₁, hu₁]
  have hk₁ : k ≤ 1 := by
    by_contra! h
    nlinarith only [mul_nonneg hp (show 0 ≤ k - 2 by omega), hk, hx₁, hy₀, hu₀]
  obtain ⟨a, ha, b, hb, hd⟩ := hfour (c - k) (by omega) (by omega)
  exact ⟨_, bufferedWords_append_high ha hx, _, bufferedWords_append_high hb hy,
    by linear_combination hk + P ^ n * hd⟩

end MathlibResearch.SquareBlocks
