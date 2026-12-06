module

public import MathlibResearch.ProgressionCover

namespace MathlibResearch.SquareBlocks

/-- Interior points with a square edge to the proposed exterior set on their right. -/
public noncomputable def exteriorNeighbours (A B : Finset ℤ) : Finset ℤ := by
  classical
  exact A.filter (fun x ↦ ∃ y ∈ B, ∃ r : ℤ, y - x = r ^ 2)

private theorem join_card_le {L H : ℕ} {A B : Finset ℤ}
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 (L : ℤ))
    (hB : (B : Set ℤ) ⊆ Set.Ico (L : ℤ) ((L : ℤ) + H))
    (aFree : AvoidsSquares (A : Set ℤ)) (bFree : AvoidsSquares (B : Set ℤ)) :
    A.card + B.card ≤ D (L + H) + (exteriorNeighbours A B).card := by
  classical
  let R := A \ exteriorNeighbours A B
  have rA : R ⊆ A := Finset.sdiff_subset
  have disj : Disjoint R B := Finset.disjoint_left.mpr fun x hx hy ↦
    (not_lt_of_ge (hB hy).1) (hA (rA hx)).2
  have safe : AvoidsSquares ((R ∪ B : Finset ℤ) : Set ℤ) := by
    intro x y hx hy r eq
    rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
    · exact aFree (rA hx) (rA hy) r eq
    · have hxy := (hA (rA hx)).2.trans_le (hB hy).1
      nlinarith [sq_nonneg r]
    · exfalso
      exact (Finset.mem_sdiff.mp hy).2 (Finset.mem_filter.mpr ⟨rA hy, x, hx, r, eq⟩)
    · exact bFree hx hy r eq
  have inside : ((R ∪ B : Finset ℤ) : Set ℤ) ⊆ Set.Ico 0 ((L + H : ℕ) : ℤ) := by
    intro x hx
    simp only [Nat.cast_add]
    rcases Finset.mem_union.mp hx with hx | hx
    · have h := hA (rA hx)
      exact ⟨h.1, h.2.trans_le (by omega)⟩
    · have h := hB hx
      exact ⟨(by exact_mod_cast Nat.zero_le L : (0 : ℤ) ≤ L).trans h.1, h.2⟩
  have bound := card_le_D inside safe
  rw [Finset.card_union_of_disjoint disj] at bound
  have hsub : exteriorNeighbours A B ⊆ A := Finset.filter_subset _ _
  have hr : R.card = A.card - (exteriorNeighbours A B).card :=
    Finset.card_sdiff_of_subset hsub
  have := Finset.card_le_card hsub
  omega

/-- Exact threshold for extending an interval. The interior candidate may fall
short of the target by at most the exterior capacity. Costs are actual square
neighbours, and the resulting union is an independent set of the full interval. -/
public theorem extension_threshold_iff (L H s : ℕ) :
    s ≤ D (L + H) ↔ ∃ A B : Finset ℤ,
      (A : Set ℤ) ⊆ Set.Ico 0 (L : ℤ) ∧
      (B : Set ℤ) ⊆ Set.Ico (L : ℤ) ((L : ℤ) + H) ∧
      AvoidsSquares (A : Set ℤ) ∧ AvoidsSquares (B : Set ℤ) ∧
      s ≤ A.card + D H ∧ s + (exteriorNeighbours A B).card ≤ A.card + B.card := by
  classical
  constructor
  · intro hs
    obtain ⟨E, hE, free, hcard⟩ := exists_extremizer (L + H)
    let A := E.filter (fun x ↦ x < (L : ℤ))
    let B := E.filter (fun x ↦ ¬ x < (L : ℤ))
    have aE : A ⊆ E := Finset.filter_subset _ _
    have bE : B ⊆ E := Finset.filter_subset _ _
    have aInt : (A : Set ℤ) ⊆ Set.Ico 0 (L : ℤ) :=
      fun _ hx ↦ ⟨(hE (aE hx)).1, (Finset.mem_filter.mp hx).2⟩
    have bInt : (B : Set ℤ) ⊆ Set.Ico (L : ℤ) ((L : ℤ) + H) :=
      fun _ hx ↦ ⟨le_of_not_gt (Finset.mem_filter.mp hx).2, by
        simpa only [Nat.cast_add] using (hE (bE hx)).2⟩
    have bFree : AvoidsSquares (B : Set ℤ) := fun _ _ hx hy ↦ free (bE hx) (bE hy)
    have bBound : B.card ≤ D H := by
      apply card_subset_squareProgression_le_D (a := (L : ℤ)) (q := 1) (len := H)
        (by decide) le_rfl _ bFree
      intro x hx
      obtain ⟨hl, hr⟩ := bInt hx
      exact Finset.mem_image.mpr ⟨x - L, Finset.mem_Ico.mpr ⟨by omega, by omega⟩, by ring⟩
    have noNeighbours : exteriorNeighbours A B = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro x hx
      obtain ⟨ha, y, hb, r, eq⟩ := Finset.mem_filter.mp hx
      have same := free (bE hb) (aE ha) r eq
      exact (ne_of_lt ((aInt ha).2.trans_le (bInt hb).1)) same.symm
    have total : A.card + B.card = E.card := Finset.card_filter_add_card_filter_not ..
    refine ⟨A, B, aInt, bInt, fun _ _ hx hy ↦ free (aE hx) (aE hy), bFree, by omega, ?_⟩
    simpa only [noNeighbours, Finset.card_empty, Nat.add_zero, total, hcard] using hs
  · rintro ⟨A, B, hA, hB, aFree, bFree, _, h⟩
    have := join_card_le hA hB aFree bFree
    omega

#print axioms extension_threshold_iff

/-- A competitor with too few old deletions cannot cross a region boundary
where every proposed new point has enough actual square guards. -/
public theorem stays_in_region_of_square_guards {A B : Finset ℤ} {region : Set ℤ}
    {d : ℕ} (bFree : AvoidsSquares (B : Set ℤ)) (budget : (A \ B).card < d)
    (guards : ∀ x ∈ B, x ∉ region → ∃ G : Finset ℤ,
      G ⊆ A ∧ d ≤ G.card ∧ ∀ y ∈ G,
        ∃ r : ℤ, r ≠ 0 ∧ (x - y = r ^ 2 ∨ y - x = r ^ 2)) :
    (B : Set ℤ) ⊆ region := by
  classical
  intro x hx
  by_contra hxout
  obtain ⟨G, hGA, hcard, hguards⟩ := guards x hx hxout
  have hsub : G ⊆ A \ B := by
    intro y hy
    apply Finset.mem_sdiff.mpr
    refine ⟨hGA hy, ?_⟩
    intro hyB
    obtain ⟨r, hr, h | h⟩ := hguards y hy
    · have he := bFree hx hyB r h
      exact pow_ne_zero 2 hr (by simpa [he] using h.symm)
    · have he := bFree hyB hx r h
      exact pow_ne_zero 2 hr (by simpa [he] using h.symm)
  exact (not_le_of_gt budget) (hcard.trans (Finset.card_le_card hsub))

#print axioms stays_in_region_of_square_guards

end MathlibResearch.SquareBlocks
