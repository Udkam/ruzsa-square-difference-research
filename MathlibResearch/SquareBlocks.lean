module

public import Mathlib.Data.Set.Insert
public import Mathlib.Data.Int.ModEq
public import Mathlib.Order.Interval.Set.Defs
import Mathlib.Data.Int.GCD
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- Integer sets avoiding nonzero square differences, in either order. -/
@[expose] public def AvoidsSquares (A : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ A → y ∈ A → ∀ k : ℤ, x - y = k ^ 2 → x = y

/-- Every square difference of two digits modulo Q has identical endpoints. -/
@[expose] public def SeparatedMod (Q : ℤ) (B : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ B → y ∈ B → ∀ k : ℤ, Q ∣ k ^ 2 - (x - y) → x = y

/-- Numbers with a low digit in B and a high part in A. -/
@[expose] public def blocks (Q : ℤ) (B A : Set ℤ) : Set ℤ :=
  {z | ∃ b ∈ B, ∃ a ∈ A, z = b + Q * a}

/-- Modular separation makes a low alphabet safe for every high alphabet. -/
public theorem blocks_avoid_of_separated {q : ℤ} (hq : 2 ≤ q) {B A : Set ℤ}
    (hB : SeparatedMod (q ^ 2) B) (hA : AvoidsSquares A) :
    AvoidsSquares (blocks (q ^ 2) B A) := by
  rintro _ _ ⟨b, hb, a, ha, rfl⟩ ⟨d, hd, c, hc, rfl⟩ k he
  have hbd := hB hb hd k ⟨a - c, by linarith only [he, show
    q ^ 2 * (a - c) = q ^ 2 * a - q ^ 2 * c by ring]⟩
  subst d
  have hdiv : q ^ 2 ∣ k ^ 2 := ⟨a - c, by linear_combination -he⟩
  obtain ⟨s, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hdiv
  have hf : q ^ 2 * (a - c) = q ^ 2 * s ^ 2 := by linear_combination he
  have hs := mul_left_cancel₀ (pow_ne_zero 2 (by omega : q ≠ 0)) hf
  rw [hA ha hc s hs]

private theorem root_in_upper_half {q d k : ℤ} (hq : 2 ≤ q)
    (hd₁ : -(q ^ 2) < d) (hd₂ : d < q ^ 2) (hd₀ : d ≠ 0)
    (hk : q ^ 2 ∣ k ^ 2 - d) :
    ∃ r : ℤ, q ^ 2 < 2 * r ∧ r < q ^ 2 ∧ q ^ 2 ∣ r ^ 2 - d := by
  let Q := q ^ 2
  have hQ : 0 < Q := sq_pos_of_pos (by omega)
  let u := k % Q
  have hu₀ : 0 ≤ u := Int.emod_nonneg _ hQ.ne'
  have hu₁ : u < Q := Int.emod_lt_of_pos _ hQ
  have hku : k ≡ u [ZMOD Q] := (Int.mod_modEq _ _).symm
  have hkd : d ≡ k ^ 2 [ZMOD Q] := Int.modEq_iff_dvd.mpr hk
  have hud : d ≡ u ^ 2 [ZMOD Q] := hkd.trans (hku.pow 2)
  have hzero (h : Q ∣ u ^ 2) : False := by
    have h' : d ≡ 0 [ZMOD Q] := hud.trans (Int.modEq_zero_iff_dvd.mpr h)
    have hz := Int.modEq_zero_iff_dvd.mp h'
    change -Q < d at hd₁
    change d < Q at hd₂
    obtain ⟨v, hv⟩ := hz
    rcases lt_trichotomy v 0 with hv' | rfl | hv'
    · nlinarith [mul_nonneg hQ.le (show 0 ≤ -v - 1 by omega)]
    · simp_all
    · nlinarith [mul_nonneg hQ.le (show 0 ≤ v - 1 by omega)]
  have hu : 0 < u := by
    by_contra! h
    have : u = 0 := by omega
    exact hzero (by simp [this])
  have hmid : 2 * u ≠ Q := by
    intro he
    change 2 * u = q ^ 2 at he
    let v := q / 2
    have hpar : q = 2 * v ∨ q = 2 * v + 1 := by dsimp [v]; omega
    rcases hpar with h | h
    · have huq : u = q * v := by rw [h] at he ⊢; nlinarith only [he]
      exact hzero ⟨v ^ 2, by change u ^ 2 = q ^ 2 * v ^ 2; rw [huq]; ring⟩
    · rw [h] at he
      have : 2 * u = 2 * (2 * v ^ 2 + 2 * v) + 1 := by linarith only [he, show
        (2 * v + 1) ^ 2 = 2 * (2 * v ^ 2 + 2 * v) + 1 by ring]
      omega
  by_cases hh : Q < 2 * u
  · exact ⟨u, hh, hu₁, Int.modEq_iff_dvd.mp hud⟩
  · refine ⟨Q - u, by omega, by omega, ?_⟩
    obtain ⟨w, hw⟩ := Int.modEq_iff_dvd.mp hud
    exact ⟨Q - 2 * u + w, by linear_combination hw⟩

/-- Every forbidden modular difference of magnitude less than q² has a
nonsquare high-digit witness strictly between zero and q². -/
public theorem bounded_collision {q d k : ℤ} (hq : 2 ≤ q)
    (hd₁ : -(q ^ 2) < d) (hd₂ : d < q ^ 2) (hd₀ : d ≠ 0)
    (hk : q ^ 2 ∣ k ^ 2 - d) :
    ∃ t r : ℤ, 0 < t ∧ t < q ^ 2 ∧ (∀ s : ℤ, t ≠ s ^ 2) ∧
      q ^ 2 * t + d = r ^ 2 := by
  obtain ⟨r, hr₁, hr₂, t, ht⟩ := root_in_upper_half hq hd₁ hd₂ hd₀ hk
  let Q := q ^ 2
  change r ^ 2 - d = Q * t at ht
  change Q < 2 * r at hr₁
  change r < Q at hr₂
  change -Q < d at hd₁
  change d < Q at hd₂
  have hQ : 4 ≤ Q := by dsimp [Q]; nlinarith
  have hr : 1 ≤ r := by omega
  have hpos : 0 < Q * t := by nlinarith [sq_nonneg (r - 1)]
  have ht₀ : 0 < t := pos_of_mul_pos_right hpos (by omega)
  have hmax : r ^ 2 ≤ (Q - 1) ^ 2 :=
    (sq_le_sq₀ (by omega) (by omega)).mpr (by omega)
  have ht₁ : t < Q := by
    by_contra! h
    nlinarith [mul_nonneg (show 0 ≤ Q by omega) (sub_nonneg.mpr h)]
  refine ⟨t, r, ht₀, ht₁, ?_, by linarith only [ht]⟩
  intro s hs
  have he : r ^ 2 - d = |q * s| ^ 2 := by
    rw [sq_abs, ht, hs]; dsimp [Q]; ring
  rcases lt_trichotomy |q * s| r with h | h | h
  · have hle : |q * s| ^ 2 ≤ (r - 1) ^ 2 :=
      (sq_le_sq₀ (abs_nonneg _) (by omega)).mpr (by omega)
    nlinarith
  · rw [h] at he; omega
  · have hle : (r + 1) ^ 2 ≤ |q * s| ^ 2 :=
      (sq_le_sq₀ (by omega) (abs_nonneg _)).mpr (by omega)
    nlinarith

public theorem pair_avoids {t : ℤ} (ht : 0 < t) (hn : ∀ s : ℤ, t ≠ s ^ 2) :
    AvoidsSquares ({0, t} : Set ℤ) := by
  intro x y hx hy k hk
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
  · rfl
  · nlinarith [sq_nonneg k]
  · exact (hn k (by simpa using hk)).elim
  · rfl

/-- Universal concatenation reduces to testing the nonsquare two-point
high alphabets {0,t} in a single block. -/
public theorem blocks_criterion {q : ℤ} (hq : 2 ≤ q) {B : Set ℤ}
    (hB : B ⊆ Set.Ico 0 (q ^ 2)) :
    SeparatedMod (q ^ 2) B ↔
      ∀ t : ℤ, 0 < t → t < q ^ 2 → (∀ s : ℤ, t ≠ s ^ 2) →
        AvoidsSquares (blocks (q ^ 2) B {0, t}) := by
  refine ⟨fun h t ht _ hn ↦ blocks_avoid_of_separated hq h (pair_avoids ht hn), ?_⟩
  intro hall x y hx hy k hk
  by_contra hne
  obtain ⟨hx₀, hx₁⟩ := hB hx
  obtain ⟨hy₀, hy₁⟩ := hB hy
  obtain ⟨t, r, ht, hlt, hn, he⟩ :=
    bounded_collision hq (by omega) (by omega) (sub_ne_zero.mpr hne) hk
  have hxt : x + q ^ 2 * t ∈ blocks (q ^ 2) B {0, t} := ⟨x, hx, t, by simp, rfl⟩
  have hy' : y ∈ blocks (q ^ 2) B {0, t} := ⟨y, hy, 0, by simp, by ring⟩
  have heq := hall t ht hlt hn hxt hy' r (by linarith only [he])
  have hstep : q ^ 2 ≤ q ^ 2 * t := by
    nlinarith [mul_nonneg (sq_nonneg q) (show 0 ≤ t - 1 by omega)]
  omega

public theorem universal_blocks_iff {q : ℤ} (hq : 2 ≤ q) {B : Set ℤ}
    (hB : B ⊆ Set.Ico 0 (q ^ 2)) :
    (∀ A : Set ℤ, AvoidsSquares A → AvoidsSquares (blocks (q ^ 2) B A)) ↔
      SeparatedMod (q ^ 2) B := by
  exact ⟨fun h ↦ (blocks_criterion hq hB).mpr
    (fun t ht _ hn ↦ h {0, t} (pair_avoids ht hn)),
    fun h _ ha ↦ blocks_avoid_of_separated hq h ha⟩

end MathlibResearch.SquareBlocks
