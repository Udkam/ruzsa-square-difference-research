module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Finset.Prod
import Mathlib.Data.Int.GCD
import Mathlib.Data.Int.Interval
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Pasting high digits into a ranked low alphabet

Increasing the rank separates intervals of high digits by their full width.
A square modular difference in the low alphabet therefore forces the
corresponding integer difference to have the wrong sign.
-/

namespace MathlibResearch.SquareBlocks

/-- The first coordinate supplies the low digit and the rank of the high interval. -/
@[expose] public def rankedCode (P M : ℤ) (h : ℤ → ℤ) (p : ℤ × ℤ) : ℤ :=
  p.1 + P * (p.2 + M * h p.1)

@[expose] public def rankedBlocks (P M : ℤ) (h : ℤ → ℤ) (B U : Finset ℤ) : Finset ℤ :=
  (B ×ˢ U).image (rankedCode P M h)

private theorem low_digit {P M : ℤ} (h : ℤ → ℤ) {x : ℤ} (hx : x ∈ Set.Ico 0 P) (u : ℤ) :
    rankedCode P M h (x, u) % P = x := by
  change (x + P * (u + M * h x)) % P = x
  rw [Int.add_mul_emod_self_left, Int.emod_eq_of_lt hx.1 hx.2]

/-- Every low and high digit pair gives a distinct codeword. -/
public theorem rankedBlocks_card {P : ℤ} (hP : 0 < P) (M : ℤ) (h : ℤ → ℤ)
    (B U : Finset ℤ) (hB : (B : Set ℤ) ⊆ Set.Ico 0 P) :
    (rankedBlocks P M h B U).card = B.card * U.card := by
  unfold rankedBlocks
  rw [Finset.card_image_of_injOn, Finset.card_product]
  rintro ⟨x, u⟩ hx ⟨y, v⟩ hy he
  have hxy := congrArg (fun z : ℤ => z % P) he
  change rankedCode P M h (x, u) % P = rankedCode P M h (y, v) % P at hxy
  rw [low_digit h (hB (Finset.mem_product.mp hx).1),
      low_digit h (hB (Finset.mem_product.mp hy).1)] at hxy
  change x = y at hxy
  subst y
  change x + P * (u + M * h x) = x + P * (v + M * h x) at he
  have huv := mul_left_cancel₀ hP.ne' (add_left_cancel he)
  exact Prod.ext rfl (add_right_cancel huv)

/-- A modular square difference between distinct digits must lower the rank when
moving from the subtrahend to the minuend. -/
@[expose] public def RanksSquareDifferences (P : ℤ) (h : ℤ → ℤ) (B : Finset ℤ) : Prop :=
  ∀ x ∈ B, ∀ y ∈ B, x ≠ y → ∀ k : ℤ, P ∣ k ^ 2 - (x - y) → h x < h y

/-- Equal rank forbids modular square differences in either direction. -/
public theorem separatedMod_rank_layer {P rank : ℤ} {h : ℤ → ℤ} {B : Finset ℤ}
    (hrank : RanksSquareDifferences P h B) :
    SeparatedMod P (B.filter fun x ↦ h x = rank : Finset ℤ) := by
  intro x y hx hy k hd
  obtain ⟨hxB, hxr⟩ := Finset.mem_filter.mp hx
  obtain ⟨hyB, hyr⟩ := Finset.mem_filter.mp hy
  by_contra hne
  exact (lt_irrefl rank) (by simpa only [hxr, hyr] using hrank x hxB y hyB hne k hd)

/-- Fixing one rank retains a modularly separated alphabet at the
pigeonhole size guaranteed by the rank budget. -/
public theorem exists_separated_rank_layer_of_mul_le_card {P H : ℤ} {m : ℕ}
    {h : ℤ → ℤ} {B : Finset ℤ} (hH : 0 < H) (hrank : RanksSquareDifferences P h B)
    (hfit : ∀ x ∈ B, h x ∈ Set.Ico 0 H) (hcard : H.toNat * m ≤ B.card) :
    ∃ rank ∈ Set.Ico 0 H, m ≤ (B.filter fun x ↦ h x = rank).card ∧
      SeparatedMod P (B.filter fun x ↦ h x = rank : Finset ℤ) := by
  let ranks := Finset.Ico (0 : ℤ) H
  have hmap (x : ℤ) (hx : x ∈ B) : h x ∈ ranks := Finset.mem_Ico.mpr (hfit x hx)
  have hne : ranks.Nonempty := ⟨0, Finset.mem_Ico.mpr ⟨le_rfl, hH⟩⟩
  have hsize : ranks.card * m ≤ B.card := by
    simpa [ranks, Int.card_Ico] using hcard
  obtain ⟨rank, hr, hlarge⟩ := Finset.exists_le_card_fiber_of_mul_le_card_of_maps_to hmap hne hsize
  exact ⟨rank, Finset.mem_Ico.mp hr, hlarge, separatedMod_rank_layer hrank⟩

/-- Pasting any square-difference-free high alphabet of width M above a ranked
low alphabet of width q² preserves square-difference-freeness. -/
public theorem rankedBlocks_avoid {q M : ℤ} (hq : 2 ≤ q) {h : ℤ → ℤ} {B U : Finset ℤ}
    (hB : (B : Set ℤ) ⊆ Set.Ico 0 (q ^ 2)) (hU : (U : Set ℤ) ⊆ Set.Ico 0 M)
    (hrank : RanksSquareDifferences (q ^ 2) h B) (havoid : AvoidsSquares (U : Set ℤ)) :
    AvoidsSquares (rankedBlocks (q ^ 2) M h B U : Set ℤ) := by
  unfold AvoidsSquares at havoid ⊢
  intro _ _ ha hb k he
  obtain ⟨⟨x, u⟩, hxu, rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨⟨y, v⟩, hyv, rfl⟩ := Finset.mem_image.mp hb
  obtain ⟨hx, hu⟩ := Finset.mem_product.mp hxu
  obtain ⟨hy, hv⟩ := Finset.mem_product.mp hyv
  change (x + q ^ 2 * (u + M * h x)) - (y + q ^ 2 * (v + M * h y)) = k ^ 2 at he
  have hP : 0 < q ^ 2 := sq_pos_of_pos (by omega)
  by_cases hxy : x = y
  · subst y
    have hdiv : q ^ 2 ∣ k ^ 2 := ⟨u - v, by linear_combination -he⟩
    obtain ⟨t, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hdiv
    have hcancel : q ^ 2 * (u - v) = q ^ 2 * t ^ 2 := by linear_combination he
    have huv : u = v := havoid hu hv t (mul_left_cancel₀ hP.ne' hcancel)
    rw [huv]
  · have hmod : q ^ 2 ∣ k ^ 2 - (x - y) :=
      ⟨(u + M * h x) - (v + M * h y), by linear_combination -he⟩
    have hdown := hrank x hx y hy hxy k hmod
    obtain ⟨hx₀, hx₁⟩ := hB hx
    obtain ⟨hy₀, hy₁⟩ := hB hy
    obtain ⟨hu₀, hu₁⟩ := hU hu
    obtain ⟨hv₀, hv₁⟩ := hU hv
    have hr : M * (h x + 1) ≤ M * h y :=
      mul_le_mul_of_nonneg_left (by omega) (by omega)
    have hh : u + M * h x + 1 ≤ v + M * h y := by linarith
    have hh' := mul_le_mul_of_nonneg_left hh hP.le
    exfalso
    linarith only [he, hh', hx₁, hy₀, sq_nonneg k]

/-- If the ranks lie in [0,H), the construction fits in an interval of width P*M*H. -/
public theorem rankedBlocks_subset {P M H : ℤ} (hP : 0 < P) (hM : 0 < M) {h : ℤ → ℤ}
    {B U : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 P)
    (hU : (U : Set ℤ) ⊆ Set.Ico 0 M) (hh : ∀ x ∈ B, h x ∈ Set.Ico 0 H) :
    (rankedBlocks P M h B U : Set ℤ) ⊆ Set.Ico 0 (P * M * H) := by
  intro z hz
  obtain ⟨⟨x, u⟩, hxu, rfl⟩ := Finset.mem_image.mp hz
  obtain ⟨hx, hu⟩ := Finset.mem_product.mp hxu
  obtain ⟨hx₀, hx₁⟩ := hB hx
  obtain ⟨hu₀, hu₁⟩ := hU hu
  obtain ⟨hh₀, hh₁⟩ := hh x hx
  change 0 ≤ x + P * (u + M * h x) ∧ x + P * (u + M * h x) < P * M * H
  constructor
  · positivity
  · have hhigh := mul_le_mul_of_nonneg_left (show h x + 1 ≤ H by omega) hM.le
    have hupp : u + M * h x + 1 ≤ M * H := by linarith
    have htotal := mul_le_mul_of_nonneg_left hupp hP.le
    linarith only [hx₁, htotal]

/-- A ranking works for every positive width and every admissible high
alphabet exactly when it reverses all directed modular square differences. -/
public theorem universal_rankedBlocks_iff {q : ℤ} (hq : 2 ≤ q)
    {h : ℤ → ℤ} {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 (q ^ 2)) :
    (∀ M : ℤ, 0 < M → ∀ U : Finset ℤ, (U : Set ℤ) ⊆ Set.Ico 0 M →
      AvoidsSquares (U : Set ℤ) → AvoidsSquares (rankedBlocks (q ^ 2) M h B U : Set ℤ)) ↔
    RanksSquareDifferences (q ^ 2) h B := by
  refine ⟨?_, fun hr _ _ _ hU ha ↦ rankedBlocks_avoid hq hB hU hr ha⟩
  intro hall x hx y hy hne k hk
  have hx' := hB hx
  have hy' := hB hy
  obtain ⟨hx₀, hx₁⟩ := hx'
  obtain ⟨hy₀, hy₁⟩ := hy'
  obtain ⟨t, r, ht, htP, hn, he⟩ :=
    bounded_collision hq (by omega) (by omega) (sub_ne_zero.mpr hne) hk
  -- The same two-point alphabet defeats every nondecreasing rank on this edge.
  let U : Finset ℤ := {0, t}
  have hpair : AvoidsSquares (U : Set ℤ) := by simpa [U] using pair_avoids ht hn
  have collision (M R : ℤ) (htM : t < M)
      (hsq : R ^ 2 = q ^ 2 * t + (x - y) + q ^ 2 * (h x - h y) * M) : False := by
    have hU : (U : Set ℤ) ⊆ Set.Ico 0 M := by
      intro z hz
      have hz' : z = 0 ∨ z = t := by simpa [U] using hz
      rcases hz' with rfl | rfl <;> constructor <;> omega
    have hxt : rankedCode (q ^ 2) M h (x, t) ∈ rankedBlocks (q ^ 2) M h B U :=
      Finset.mem_image.mpr ⟨(x, t), Finset.mk_mem_product hx (by simp [U]), rfl⟩
    have hyz : rankedCode (q ^ 2) M h (y, 0) ∈ rankedBlocks (q ^ 2) M h B U :=
      Finset.mem_image.mpr ⟨(y, 0), Finset.mk_mem_product hy (by simp [U]), rfl⟩
    have hs : rankedCode (q ^ 2) M h (x, t) - rankedCode (q ^ 2) M h (y, 0) = R ^ 2 := by
      unfold rankedCode
      dsimp
      linear_combination -hsq
    have heq := hall M (by omega) U hU hpair hxt hyz R hs
    have hr := congrArg (fun z : ℤ => z % (q ^ 2)) heq
    change rankedCode (q ^ 2) M h (x, t) % (q ^ 2) =
      rankedCode (q ^ 2) M h (y, 0) % (q ^ 2) at hr
    rw [low_digit h (hB hx), low_digit h (hB hy)] at hr
    exact hne hr
  by_contra! hdown
  by_cases hsame : h x = h y
  · exact collision (q ^ 2) r htP (by rw [hsame]; linarith only [he])
  · let c := h x - h y
    have hc : 1 ≤ c := by dsimp [c]; omega
    have hlarge := mul_le_mul_of_nonneg_left hc (sq_nonneg q)
    have hwidth : t < 2 * |r| + q ^ 2 * c := by linarith only [htP, hlarge, abs_nonneg r]
    apply collision (2 * |r| + q ^ 2 * c) (|r| + q ^ 2 * c) hwidth
    change (|r| + q ^ 2 * c) ^ 2 = q ^ 2 * t + (x - y) + q ^ 2 * c * (2 * |r| + q ^ 2 * c)
    have hroot : |r| ^ 2 = q ^ 2 * t + (x - y) := by rw [sq_abs]; linarith only [he]
    linear_combination hroot

end MathlibResearch.SquareBlocks
