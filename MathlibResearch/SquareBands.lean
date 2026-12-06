module

public import MathlibResearch.Extremal
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Two integers in the same one of the three block colours cannot be at
a distance between w and 2w, endpoints included. -/
private theorem different_band_colours {x y w : ℤ} (hw : 0 < w)
    (hl : w ≤ x - y) (hu : x - y ≤ 2 * w) : (x / w) % 3 ≠ (y / w) % 3 := by
  have hx := Int.emod_add_mul_ediv x w
  have hy := Int.emod_add_mul_ediv y w
  have hx₀ := Int.emod_nonneg x hw.ne'
  have hy₀ := Int.emod_nonneg y hw.ne'
  have hx₁ := Int.emod_lt_of_pos x hw
  have hy₁ := Int.emod_lt_of_pos y hw
  have hlo : y / w < x / w := by
    by_contra! hn
    linarith only [hx, hy, hx₁, hy₀, hl, mul_le_mul_of_nonneg_left hn hw.le]
  have hhi : x / w < y / w + 3 := by
    by_contra! hn
    have hh := mul_le_mul_of_nonneg_left hn hw.le
    linarith only [hx, hy, hx₀, hy₁, hu, hh,
      show w * (y / w + 3) = w * (y / w) + 3 * w by ring]
  omega

/-- If every actual nonzero square difference of A falls in one of h windows
[w,2w], A is at most 3^h times the square-difference-free maximum. The
windows may depend on A, and may overlap. -/
public theorem card_le_of_square_bands {N : ℕ} (windows : List ℤ)
    (hpos : ∀ w ∈ windows, 0 < w) (A : Finset ℤ)
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (hcover : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → ∀ k : ℤ, x - y = k ^ 2 →
      ∃ w ∈ windows, w ≤ x - y ∧ x - y ≤ 2 * w) :
    A.card ≤ 3 ^ windows.length * D N := by
  induction windows generalizing A with
  | nil =>
    simp only [List.length_nil, pow_zero, one_mul]
    apply card_le_D hA
    intro x y hx hy k hk
    by_contra hn
    simpa using hcover x hx y hy hn k hk
  | cons w windows ih =>
    classical
    let f (x : ℤ) := (x / w) % 3
    let cols := Finset.Ico (0 : ℤ) 3
    have hf (x : ℤ) : f x ∈ cols := Finset.mem_Ico.mpr
      ⟨Int.emod_nonneg _ (by decide), Int.emod_lt_of_pos _ (by decide)⟩
    have hw := hpos w (by simp)
    have hc (c : ℤ) : (A.filter (fun x ↦ f x = c)).card ≤ 3 ^ windows.length * D N := by
      apply ih (fun d hd ↦ hpos d (List.mem_cons_of_mem _ hd)) _
        (fun z hz ↦ hA (Finset.mem_filter.mp hz).1)
      intro x hx y hy hn k hk
      obtain ⟨ax, fx⟩ := Finset.mem_filter.mp hx
      obtain ⟨ay, fy⟩ := Finset.mem_filter.mp hy
      obtain ⟨v, hv, hlow, hhigh⟩ := hcover _ ax _ ay hn k hk
      rcases List.mem_cons.mp hv with rfl | hv
      · exact (different_band_colours hw hlow hhigh (fx.trans fy.symm)).elim
      · exact ⟨v, hv, hlow, hhigh⟩
    calc
      A.card = ∑ c ∈ cols, (A.filter (fun x ↦ f x = c)).card :=
        Finset.card_eq_sum_card_fiberwise (fun x _ ↦ hf x)
      _ ≤ ∑ _c ∈ cols, 3 ^ windows.length * D N := Finset.sum_le_sum (fun c _ ↦ hc c)
      _ = 3 ^ (w :: windows).length * D N := by
        simp only [Finset.sum_const, cols, Int.card_Ico, List.length_cons, pow_succ]
        change 3 * (3 ^ windows.length * D N) = 3 ^ windows.length * 3 * D N
        ac_rfl

end MathlibResearch.SquareBlocks
