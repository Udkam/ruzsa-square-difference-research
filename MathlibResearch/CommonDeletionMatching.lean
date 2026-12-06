module

public import MathlibResearch.CommonAlphabetRepair

namespace MathlibResearch.SquareBlocks

/-- Different pairs share no low endpoint, even across the two coordinates.
A pair with equal endpoints is allowed and charges that single endpoint. -/
@[expose] public def LowEndpointMatching (M : Finset (ℤ × ℤ)) (A : Finset ℤ) : Prop :=
  M ⊆ A ×ˢ A ∧ (M : Set (ℤ × ℤ)).Pairwise fun e f ↦
    Disjoint ({e.1, e.2} : Finset ℤ) {f.1, f.2}

private theorem abs_square_impossible {S : Set ℤ} (hs : AvoidsSquares S)
    {x y r : ℤ} (hx : x ∈ S) (hy : y ∈ S) (hr : r ≠ 0) (he : |x-y| = r^2) : False := by
  have hxy : x = y := by
    by_cases h : 0 ≤ x-y
    · exact hs hx hy r (by rwa [abs_of_nonneg h] at he)
    · exact (hs hy hx r (by rwa [abs_of_neg (lt_of_not_ge h), neg_sub] at he)).symm
  exact (pow_ne_zero 2 hr) (by simpa [hxy] using he.symm)

/-- Each matching edge may use its own pair of translations. If the copies of
the retained alphabet avoid nonzero square differences, distinct edges force
distinct deleted low entries. Setting the radix to one gives arbitrary actual
integer translations. The bound also holds without assuming that A' ⊆ A. -/
public theorem common_deletion_matching_bound {P : ℤ} {A A' U : Finset ℤ}
    {M : Finset (ℤ × ℤ)} (hM : LowEndpointMatching M A)
    (hw : ∀ e ∈ M, ∃ u ∈ U, ∃ v ∈ U, ∃ r : ℤ,
      r ≠ 0 ∧ |(e.1+P*u)-(e.2+P*v)| = r^2)
    (hs : AvoidsSquares (commonCopies P A' U : Set ℤ)) :
    M.card ≤ (A \ A').card := by
  classical
  let pick (e : ℤ × ℤ) := if e.1 ∈ A' then e.2 else e.1
  have endpoint (e : ℤ × ℤ) : pick e ∈ ({e.1, e.2} : Finset ℤ) := by
    by_cases h : e.1 ∈ A' <;> simp [pick, h]
  apply Finset.card_le_card_of_injOn pick
  · intro e he
    obtain ⟨ha, hb⟩ := Finset.mem_product.mp (hM.1 he)
    by_cases ha' : e.1 ∈ A'
    · have hb' : e.2 ∉ A' := by
        intro hb'
        obtain ⟨u, hu, v, hv, r, hr, heq⟩ := hw e he
        exact abs_square_impossible hs
          (mem_commonCopies.mpr ⟨e.1, ha', u, hu, rfl⟩)
          (mem_commonCopies.mpr ⟨e.2, hb', v, hv, rfl⟩) hr heq
      simpa [pick, ha'] using Finset.mem_sdiff.mpr ⟨hb, hb'⟩
    · simpa [pick, ha'] using Finset.mem_sdiff.mpr ⟨ha, ha'⟩
  · intro e he f hf hef
    by_contra hne
    exact Finset.disjoint_left.mp (hM.2 he hf hne) (endpoint e) (hef ▸ endpoint f)

/-- A fixed signed translation gap can certify every edge.
This version gives the number of retained entries and forced deletions together. -/
public theorem common_deletion_matching_of_fixed_gap {A A' U : Finset ℤ}
    {M : Finset (ℤ × ℤ)} {u v : ℤ} (hu : u ∈ U) (hv : v ∈ U)
    (hsub : A' ⊆ A) (hM : LowEndpointMatching M A)
    (hw : ∀ e ∈ M, ∃ r : ℤ, r ≠ 0 ∧ |(u-v)+(e.1-e.2)| = r^2)
    (hs : AvoidsSquares (commonCopies 1 A' U : Set ℤ)) :
    M.card + A'.card ≤ A.card := by
  have h := common_deletion_matching_bound hM (P := 1) (A' := A') (U := U) (by
    intro e he
    obtain ⟨r, hr, heq⟩ := hw e he
    refine ⟨u, hu, v, hv, r, hr, ?_⟩
    simpa only [one_mul, sub_eq_add_neg, add_comm, add_left_comm, add_assoc,
      neg_add_rev] using heq) hs
  calc
    M.card + A'.card ≤ (A \ A').card + A'.card := Nat.add_le_add_right h _
    _ = A.card := Finset.card_sdiff_add_card_eq_card hsub

end MathlibResearch.SquareBlocks
