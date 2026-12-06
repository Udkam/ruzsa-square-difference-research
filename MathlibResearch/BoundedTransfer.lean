module

public import MathlibResearch.Extremal
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Only positive nonsquare high differences smaller than M can occur.
The low digits may coincide, so this condition works for nonsquare P too. -/
@[expose] public def SafeAtWidth (P M : ℤ) (B : Set ℤ) : Prop :=
  AvoidsSquares B ∧ ∀ t : ℤ, 0 < t → t < M → (∀ s : ℤ, t ≠ s ^ 2) →
    ∀ x ∈ B, ∀ y ∈ B, ∀ k : ℤ, P * t + (x - y) ≠ k ^ 2

/-- Testing the singleton {0} and the admissible pairs {0,t} suffices for
every high alphabet in [0,M). This version allows any positive radix P. -/
public theorem bounded_transfer_iff {P M : ℤ} (hP : 0 < P) (hM : 0 < M)
    {B : Set ℤ} (hB : B ⊆ Set.Ico 0 P) :
    (∀ U : Set ℤ, U ⊆ Set.Ico 0 M → AvoidsSquares U → AvoidsSquares (blocks P B U)) ↔
    SafeAtWidth P M B := by
  constructor
  · intro hall
    constructor
    · intro x y hx hy k hk
      have ha : AvoidsSquares ({0} : Set ℤ) := by
        intro a b has hbs _ _
        simpa using (Set.mem_singleton_iff.mp has).trans (Set.mem_singleton_iff.mp hbs).symm
      have hi : ({0} : Set ℤ) ⊆ Set.Ico 0 M := Set.singleton_subset_iff.mpr ⟨le_rfl, hM⟩
      apply hall {0} hi ha (x := x) (y := y) _ _ k hk
      · exact ⟨x, hx, 0, by simp, by simp⟩
      · exact ⟨y, hy, 0, by simp, by simp⟩
    · intro t ht hlt hn x hx y hy k hk
      have hi : ({0,t} : Set ℤ) ⊆ Set.Ico 0 M := by
        intro z hz
        rcases (by simpa using hz : z = 0 ∨ z = t) with rfl | rfl
        · exact ⟨le_rfl, hM⟩
        · exact ⟨ht.le, hlt⟩
      have hxt : x + P * t ∈ blocks P B {0,t} := ⟨x, hx, t, by simp, rfl⟩
      have hyz : y ∈ blocks P B {0,t} := ⟨y, hy, 0, by simp, by simp⟩
      have heq := hall {0,t} hi (pair_avoids ht hn) hxt hyz k (by linarith only [hk])
      have hp : P ≤ P * t := by nlinarith only [mul_nonneg hP.le (show 0 ≤ t-1 by omega)]
      linarith only [heq, hp, (hB hx).1, (hB hy).2]
  · rintro ⟨hlow, hcross⟩ U hi hu _ _ ⟨x, hx, u, hU, rfl⟩ ⟨y, hy, v, hV, rfl⟩ k hk
    rcases lt_trichotomy u v with huv | rfl | hvu
    · have hstep := mul_le_mul_of_nonneg_left (show u + 1 ≤ v by omega) hP.le
      exfalso
      linarith only [hk, hstep, (hB hx).2, (hB hy).1, sq_nonneg k]
    · have hxy := hlow hx hy k (by linear_combination hk)
      rw [hxy]
    · have hn (s : ℤ) : u - v ≠ s ^ 2 := fun h ↦ hvu.ne' (hu hU hV s h)
      exfalso
      exact hcross (u-v) (by omega) (by linarith only [(hi hU).2, (hi hV).1])
        hn x hx y hy k (by linear_combination hk)

/-- A width-specific low certificate amplifies the actual interval extremum
at that width, with exactly P*M slots in the output interval. -/
public theorem bounded_transfer_growth {P M : ℕ} (hP : 0 < P) (hM : 0 < M)
    {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 (P : ℤ))
    (hs : SafeAtWidth P M (B : Set ℤ)) : B.card * D M ≤ D (P * M) := by
  obtain ⟨U, hi, hu, hc⟩ := exists_extremizer M
  let h : ℤ → ℤ := fun _ => 0
  have hp' : (0 : ℤ) < P := by exact_mod_cast hP
  have hm' : (0 : ℤ) < M := by exact_mod_cast hM
  have ha := (bounded_transfer_iff hp' hm' hB).mpr hs U hi hu
  have hsub : (rankedBlocks P M h B U : Set ℤ) ⊆ blocks P (B : Set ℤ) (U : Set ℤ) := by
    intro z hz
    obtain ⟨⟨x, u⟩, hxu, rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨hx, hu⟩ := Finset.mem_product.mp hxu
    exact ⟨x, hx, u, hu, by simp [rankedCode, h]⟩
  have hr : ∀ x ∈ B, h x ∈ Set.Ico 0 (1 : ℤ) := fun _ _ => ⟨le_rfl, by decide⟩
  have hrange := rankedBlocks_subset hp' hm' hB hi hr
  rw [← hc, ← rankedBlocks_card hp' _ h B U hB]
  apply card_le_D (by simpa using hrange)
  intro x y hx hy
  exact ha (hsub hx) (hsub hy)

end MathlibResearch.SquareBlocks
