module

public import MathlibResearch.GrowthExponent
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Interval

namespace MathlibResearch.SquareBlocks

/-- The occupied offsets in the length-ℓ window starting at t. -/
@[expose] public def windowWord (ℓ : ℕ) (A : Finset ℤ) (t : ℤ) : Finset ℤ :=
  (Finset.Ico (0 : ℤ) ℓ).filter (fun s ↦ t+s ∈ A)

/-- Starts in A of complete windows in [0,N) reading exactly the word S.
For a word containing zero, every occurrence has its start in A. -/
@[expose] public def anchoredWindowStarts (N ℓ : ℕ) (A S : Finset ℤ) : Finset ℤ :=
  (A.filter (fun t : ℤ ↦ 0 ≤ t ∧ t+ℓ ≤ N)).filter (fun t ↦ windowWord ℓ A t = S)

/-- Even overlapping windows of different words must have different starts. -/
public theorem sum_anchoredWindowStarts_le (N ℓ : ℕ) (A : Finset ℤ) (F : Finset (Finset ℤ)) :
    ∑ S ∈ F, (anchoredWindowStarts N ℓ A S).card ≤ A.card := by
  unfold anchoredWindowStarts
  rw [Finset.sum_card_fiberwise_eq_card_filter]
  apply (Finset.card_filter_le ..).trans
  exact Finset.card_filter_le ..

/-- If every subset of V containing zero occurs h times, then the occupied
starts must accommodate all 2^(|V|-1) distinct words. -/
public theorem anchored_subsets_count {N ℓ h : ℕ} {A V : Finset ℤ} (hV : (0 : ℤ) ∈ V)
    (hh : ∀ S : Finset ℤ, 0 ∈ S → S ⊆ V → h ≤ (anchoredWindowStarts N ℓ A S).card) :
    2^(V.card-1)*h ≤ A.card := by
  let F := Finset.Icc ({0} : Finset ℤ) V
  have hF : F.card = 2^(V.card-1) := by
    simpa [F] using Finset.card_Icc_finset (Finset.singleton_subset_iff.mpr hV)
  have hsum : 2^(V.card-1)*h = ∑ _S ∈ F, h := by simp [hF]
  rw [hsum]
  refine (Finset.sum_le_sum (fun S hS ↦ ?_)).trans (sum_anchoredWindowStarts_le N ℓ A F)
  obtain ⟨ha,hb⟩ := Finset.mem_Icc.mp hS
  exact hh S (Finset.singleton_subset_iff.mp ha) hb

/-- An extremizer of a nonempty interval can be translated to start at zero. -/
public theorem exists_anchored_extremizer {ℓ : ℕ} (hℓ : 0 < ℓ) :
    ∃ V : Finset ℤ, 0 ∈ V ∧ (V : Set ℤ) ⊆ Set.Ico 0 (ℓ : ℤ) ∧
      AvoidsSquares (V : Set ℤ) ∧ V.card = D ℓ := by
  obtain ⟨B,hb,hs,hcard⟩ := exists_extremizer ℓ
  have hne : B.Nonempty := Finset.card_pos.mp (hcard.symm ▸ one_le_D hℓ)
  let z := B.min' hne
  have hz : z ∈ B := B.min'_mem hne
  let f : ℤ ↪ ℤ := ⟨fun b ↦ b-z, by intro x y e; dsimp at e; omega⟩
  refine ⟨B.map f, Finset.mem_map.mpr ⟨z,hz,sub_self z⟩, ?_, ?_, by simpa using hcard⟩
  · intro _ hx
    obtain ⟨b,hm,rfl⟩ := Finset.mem_map.mp hx
    have hz' : z ≤ b := B.min'_le b hm
    have h₁ := (hb hz).1
    have h₂ := (hb hm).2
    change 0 ≤ b-z ∧ b-z < ℓ
    omega
  · intro _ _ hx hy k he
    obtain ⟨b,hm,rfl⟩ := Finset.mem_map.mp hx
    obtain ⟨c,hn,rfl⟩ := Finset.mem_map.mp hy
    change (b-z)-(c-z) = k^2 at he
    rw [hs hm hn k (by omega)]

/-- The number of anchored words from an extremizer for D(ℓ) bounds their
simultaneous occurrence count in every square-difference-free interval set. -/
public theorem simultaneous_window_count_bound {N ℓ h : ℕ} (hℓ : 0 < ℓ) {A : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (ha : AvoidsSquares (A : Set ℤ))
    (hh : ∀ S : Finset ℤ, 0 ∈ S → (S : Set ℤ) ⊆ Set.Ico 0 (ℓ : ℤ) →
      AvoidsSquares (S : Set ℤ) → h ≤ (anchoredWindowStarts N ℓ A S).card) :
    2^(D ℓ-1)*h ≤ D N := by
  obtain ⟨V,h0,hv,hs,hcard⟩ := exists_anchored_extremizer hℓ
  rw [← hcard]
  refine (anchored_subsets_count h0 (fun S hz hsub ↦ hh S hz ?_ ?_)).trans (card_le_D hi ha)
  · exact fun _ hx ↦ hv (hsub hx)
  · exact fun _ _ hx hy ↦ hs (hsub hx) (hsub hy)

end MathlibResearch.SquareBlocks
