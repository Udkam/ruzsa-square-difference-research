module

public import MathlibResearch.SquareStepFibres
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Lattice.Fold

namespace MathlibResearch.SquareBlocks

/-- A bound on the number of selected indices in each true square-step window. -/
@[expose] public def WindowCapped (C : ℕ → ℕ) (A : Set ℤ) : Prop :=
  ∀ (u q : ℤ) (L : ℕ) (T : Finset ℤ), q ≠ 0 →
    (T : Set ℤ) ⊆ Set.Ico 0 (L : ℤ) → (∀ t ∈ T, u + q ^ 2 * t ∈ A) → T.card ≤ C L

public theorem WindowCapped.mono {C : ℕ → ℕ} {A B : Set ℤ}
    (hAB : A ⊆ B) (hB : WindowCapped C B) : WindowCapped C A := by
  intro u q L T hq hT hh
  exact hB u q L T hq hT fun t ht ↦ hAB (hh t ht)

/-- Every pullback converts the next square step into the product of the two roots. -/
public theorem WindowCapped.squareStep_preimage {C : ℕ → ℕ} {A : Set ℤ}
    (hA : WindowCapped C A) (u : ℤ) {q : ℤ} (hq : q ≠ 0) :
    WindowCapped C ((fun t : ℤ ↦ u + q ^ 2 * t) ⁻¹' A) := by
  intro v r L T hr hT hh
  apply hA (u + q ^ 2 * v) (q * r) L T (mul_ne_zero hq hr) hT
  intro t ht
  have he : u + q ^ 2 * v + (q * r) ^ 2 * t = u + q ^ 2 * (v + r ^ 2 * t) := by ring
  rw [he]
  exact hh t ht

public theorem windowCapped_of_min_D_le {C : ℕ → ℕ} {A : Finset ℤ} {N : ℕ}
    (hN : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hA : AvoidsSquares (A : Set ℤ))
    (hC : ∀ L, min (D L) (D N) ≤ C L) : WindowCapped C (A : Set ℤ) := by
  intro u q L T hq hT hh
  apply le_trans _ (hC L)
  refine le_min (card_le_D hT ?_) ?_
  · exact fun _ _ hx hy ↦ avoidsSquares_squareStep_preimage hA hq u (hh _ hx) (hh _ hy)
  · let e : ℤ ↪ ℤ := ⟨fun t ↦ u + q ^ 2 * t, by
      intro x y hxy
      exact mul_left_cancel₀ (pow_ne_zero 2 hq) (add_left_cancel hxy)⟩
    have hm : T.map e ⊆ A := by
      intro x hx
      obtain ⟨t, ht, rfl⟩ := Finset.mem_map.mp hx
      exact hh t ht
    calc
      T.card = (T.map e).card := (Finset.card_map e).symm
      _ ≤ A.card := Finset.card_le_card hm
      _ ≤ D N := card_le_D hN hA

private noncomputable def cappedCandidates (C : ℕ → ℕ) (N : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (Finset.Ico (0 : ℤ) N).powerset.filter
    (fun A ↦ AvoidsSquares (A : Set ℤ) ∧ WindowCapped C (A : Set ℤ))

private theorem mem_cappedCandidates {C : ℕ → ℕ} {N : ℕ} {A : Finset ℤ} :
    A ∈ cappedCandidates C N ↔ (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧
      AvoidsSquares (A : Set ℤ) ∧ WindowCapped C (A : Set ℤ) := by
  classical
  simp only [cappedCandidates, Finset.mem_filter, Finset.mem_powerset]
  exact and_congr_left fun _ ↦ ⟨fun h _ hx ↦ Finset.mem_Ico.mp (h hx),
    fun h _ hx ↦ Finset.mem_Ico.mpr (h hx)⟩

/-- Maximum cardinality among actual independent sets satisfying a square-window cap. -/
public noncomputable def cappedD (C : ℕ → ℕ) (N : ℕ) : ℕ :=
  (cappedCandidates C N).sup Finset.card

public theorem card_le_cappedD {C : ℕ → ℕ} {N : ℕ} {A : Finset ℤ}
    (hN : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (A : Set ℤ))
    (hc : WindowCapped C (A : Set ℤ)) : A.card ≤ cappedD C N :=
  Finset.le_sup (f := Finset.card) (mem_cappedCandidates.mpr ⟨hN, hs, hc⟩)

public theorem cappedD_le_D (C : ℕ → ℕ) (N : ℕ) : cappedD C N ≤ D N := by
  apply Finset.sup_le
  intro A hA
  obtain ⟨hN, hs, _⟩ := mem_cappedCandidates.mp hA
  exact card_le_D hN hs

public theorem cappedD_le_cap (C : ℕ → ℕ) (N : ℕ) : cappedD C N ≤ C N := by
  apply Finset.sup_le
  intro A hA
  obtain ⟨hN, _, hc⟩ := mem_cappedCandidates.mp hA
  apply hc 0 1 N A one_ne_zero hN
  intro t ht
  simpa using ht

/-- Replacing the cap by the attained capacity preserves every admissible set. -/
public theorem WindowCapped.cappedD {C : ℕ → ℕ} {A : Set ℤ}
    (hc : WindowCapped C A) (hs : AvoidsSquares A) : WindowCapped (cappedD C) A := by
  intro u q L T hq hT hh
  apply card_le_cappedD hT
  · exact fun _ _ hx hy ↦ avoidsSquares_squareStep_preimage hs hq u (hh _ hx) (hh _ hy)
  · exact WindowCapped.mono (fun t ht ↦ hh t ht) (hc.squareStep_preimage u hq)

public theorem cappedD_idempotent (C : ℕ → ℕ) (N : ℕ) : cappedD (cappedD C) N = cappedD C N := by
  have hc : cappedCandidates (cappedD C) N = cappedCandidates C N := by
    ext A
    simp only [mem_cappedCandidates]
    constructor
    · rintro ⟨hN, hs, hA⟩
      refine ⟨hN, hs, ?_⟩
      intro u q L T hq hT hh
      exact (hA u q L T hq hT hh).trans (cappedD_le_cap C L)
    · rintro ⟨hN, hs, hA⟩
      exact ⟨hN, hs, hA.cappedD hs⟩
  simp only [cappedD, hc]

/-- A cap dominating every smaller capacity on a prefix preserves that prefix exactly. -/
public theorem cappedD_eq_D_of_prefix_caps {C : ℕ → ℕ} {N M : ℕ} (hNM : N ≤ M)
    (hC : ∀ L, D (min L M) ≤ C L) : cappedD C N = D N := by
  apply le_antisymm (cappedD_le_D C N)
  obtain ⟨A, hN, hs, hcard⟩ := exists_extremizer N
  have hc : WindowCapped C (A : Set ℤ) := by
    apply windowCapped_of_min_D_le hN hs
    intro L
    rcases le_total L N with hLN | hNL
    · rw [min_eq_left (D_monotone hLN)]
      simpa [min_eq_left (hLN.trans hNM)] using hC L
    · rw [min_eq_right (D_monotone hNL)]
      exact (D_monotone (le_min hNL hNM)).trans (hC L)
  rw [← hcard]
  exact Finset.le_sup (f := Finset.card) (mem_cappedCandidates.mpr ⟨hN, hs, hc⟩)

#print axioms WindowCapped.squareStep_preimage
#print axioms cappedD_idempotent
#print axioms cappedD_eq_D_of_prefix_caps

end MathlibResearch.SquareBlocks
