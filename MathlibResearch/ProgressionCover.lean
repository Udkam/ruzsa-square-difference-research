module

public import MathlibResearch.SquareStepFibres
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MathlibResearch.SquareBlocks

/-- A translated square-step progression with exactly `len` terms when `q ≠ 0`. -/
@[expose] public def squareProgression (a q : ℤ) (len : ℕ) : Finset ℤ :=
  (Finset.Ico (0 : ℤ) len).image (fun j ↦ a + q ^ 2 * j)

/-- Any square-difference-free subset of a square-step progression of length at most
`L` has at most `D L` points. -/
public theorem card_subset_squareProgression_le_D {A : Finset ℤ} {a q : ℤ} {len L : ℕ}
    (hq : q ≠ 0) (hlen : len ≤ L) (hA : A ⊆ squareProgression a q len)
    (hs : AvoidsSquares (A : Set ℤ)) : A.card ≤ D L := by
  let f (j : ℤ) := a + q ^ 2 * j
  let indices := (Finset.Ico (0 : ℤ) len).filter (fun j ↦ f j ∈ A)
  have himage : indices.image f = A := by
    ext x
    constructor
    · intro hx
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hx
      exact (Finset.mem_filter.mp hj).2
    · intro hx
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp (hA hx)
      exact Finset.mem_image.mpr ⟨j, Finset.mem_filter.mpr ⟨hj, hx⟩, rfl⟩
  have hinterval : (indices : Set ℤ) ⊆ Set.Ico 0 (len : ℤ) :=
    fun _ hj ↦ Finset.mem_Ico.mp (Finset.mem_filter.mp hj).1
  have hpreimage : (indices : Set ℤ) ⊆ f ⁻¹' (A : Set ℤ) :=
    fun _ hj ↦ (Finset.mem_filter.mp hj).2
  have hav : AvoidsSquares (indices : Set ℤ) :=
    fun _ _ hx hy ↦ avoidsSquares_squareStep_preimage hs hq a (hpreimage hx) (hpreimage hy)
  rw [← himage]
  exact Finset.card_image_le.trans ((card_le_D hinterval hav).trans (D_monotone hlen))

/-- The intersection of a square-difference-free set with one square-step progression. -/
public theorem card_inter_squareProgression_le_D {A : Finset ℤ} {a q : ℤ} {len L : ℕ}
    (hq : q ≠ 0) (hlen : len ≤ L) (hs : AvoidsSquares (A : Set ℤ)) :
    (A ∩ squareProgression a q len).card ≤ D L :=
  card_subset_squareProgression_le_D hq hlen Finset.inter_subset_right
    (fun _ _ hx hy ↦ hs (Finset.mem_inter.mp hx).1 (Finset.mem_inter.mp hy).1)

/-- Each table and progression index may have its own translation, square step and length.
The table need not be finite. Only the captured set in each progression is counted. -/
public theorem card_captured_squareProgression_union_le {ι κ : Type*}
    (tables : Finset ι) (progressions : Finset κ) (A : ι → Set ℤ)
    (a q : ι → κ → ℤ) (len : ι → κ → ℕ) (L : ℕ) (captured : ι → κ → Finset ℤ)
    (hA : ∀ i ∈ tables, AvoidsSquares (A i))
    (hq : ∀ i ∈ tables, ∀ j ∈ progressions, q i j ≠ 0)
    (hlen : ∀ i ∈ tables, ∀ j ∈ progressions, len i j ≤ L)
    (hcap : ∀ i ∈ tables, ∀ j ∈ progressions, (captured i j : Set ℤ) ⊆ A i)
    (hrow : ∀ i ∈ tables, ∀ j ∈ progressions,
      captured i j ⊆ squareProgression (a i j) (q i j) (len i j)) :
    (tables.biUnion (fun i ↦ progressions.biUnion (captured i))).card ≤
      tables.card * progressions.card * D L := by
  rw [Nat.mul_assoc]
  apply Finset.card_biUnion_le_card_mul
  intro i hi
  apply Finset.card_biUnion_le_card_mul
  intro j hj
  exact card_subset_squareProgression_le_D (hq i hi j hj) (hlen i hi j hj) (hrow i hi j hj)
    (fun _ _ hx hy ↦ hA i hi (hcap i hi j hj hx) (hcap i hi j hj hy))

/-- The same bound for any chosen subset of the captured union. -/
public theorem card_subset_captured_squareProgression_union_le {ι κ : Type*}
    (tables : Finset ι) (progressions : Finset κ) (A : ι → Set ℤ)
    (a q : ι → κ → ℤ) (len : ι → κ → ℕ) (L : ℕ) (captured : ι → κ → Finset ℤ)
    (hA : ∀ i ∈ tables, AvoidsSquares (A i))
    (hq : ∀ i ∈ tables, ∀ j ∈ progressions, q i j ≠ 0)
    (hlen : ∀ i ∈ tables, ∀ j ∈ progressions, len i j ≤ L)
    (hcap : ∀ i ∈ tables, ∀ j ∈ progressions, (captured i j : Set ℤ) ⊆ A i)
    (hrow : ∀ i ∈ tables, ∀ j ∈ progressions,
      captured i j ⊆ squareProgression (a i j) (q i j) (len i j))
    {S : Finset ℤ} (hS : S ⊆ tables.biUnion (fun i ↦ progressions.biUnion (captured i))) :
    S.card ≤ tables.card * progressions.card * D L :=
  (Finset.card_le_card hS).trans
    (card_captured_squareProgression_union_le tables progressions A a q len L captured
      hA hq hlen hcap hrow)

end MathlibResearch.SquareBlocks
