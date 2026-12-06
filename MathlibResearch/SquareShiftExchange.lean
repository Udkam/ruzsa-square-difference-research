module

public import MathlibResearch.ProgressionCover
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Push

namespace MathlibResearch.SquareBlocks

/-- Contact includes equality, so disjointness and square avoidance can be
checked with the same relation when two layers are combined. -/
public def SquareContact (x y : ℤ) : Prop :=
  ∃ k : ℤ, x - y = k ^ 2 ∨ y - x = k ^ 2

private theorem contact_symm {x y : ℤ} (h : SquareContact x y) : SquareContact y x := by
  obtain ⟨k, h⟩ := h
  exact ⟨k, h.symm⟩

private theorem contact_self (x : ℤ) : SquareContact x x := ⟨0, Or.inl (by simp)⟩

private def shifted (A : Finset ℤ) (t : ℤ) : Finset ℤ :=
  A.image (fun a ↦ a + t)

private theorem shift_card (A : Finset ℤ) (t : ℤ) : (shifted A t).card = A.card :=
  Finset.card_image_of_injective _ (fun _ _ h ↦ add_right_cancel h)

private theorem shift_free {A : Finset ℤ} (h : AvoidsSquares (A : Set ℤ)) (t : ℤ) :
    AvoidsSquares ((shifted A t : Finset ℤ) : Set ℤ) := by
  intro x y hx hy k he
  obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
  rw [h ha hb k (by linear_combination he)]

private theorem merge_layers {A B : Finset ℤ}
    (ha : AvoidsSquares (A : Set ℤ)) (hb : AvoidsSquares (B : Set ℤ))
    (hcross : ∀ x ∈ A, ∀ y ∈ B, ¬ SquareContact x y) :
    AvoidsSquares ((A ∪ B : Finset ℤ) : Set ℤ) ∧ (A ∪ B).card = A.card + B.card := by
  constructor
  · intro x y hx hy k he
    rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
    · exact ha hx hy k he
    · exact (hcross x hx y hy ⟨k, Or.inl he⟩).elim
    · exact (hcross y hy x hx ⟨k, Or.inr he⟩).elim
    · exact hb hx hy k he
  · apply Finset.card_union_of_disjoint
    exact Finset.disjoint_left.mpr fun x hx hy ↦ hcross x hx x hy (contact_self x)

/-- If a legal set keeps a center, any independent leaves disjoint and
square-incompatible with the rest can replace that center in one exchange. -/
public theorem replace_center_with_private_leaves {A leaves : Finset ℤ} {center : ℤ}
    (hc : center ∈ A)
    (hA : AvoidsSquares (A : Set ℤ))
    (hL : AvoidsSquares (leaves : Set ℤ))
    (hcross : ∀ x ∈ A.erase center, ∀ y ∈ leaves, ¬ SquareContact x y) :
    AvoidsSquares (((A.erase center) ∪ leaves : Finset ℤ) : Set ℤ) ∧
      ((A.erase center) ∪ leaves).card + 1 = A.card + leaves.card := by
  have herase : AvoidsSquares ((A.erase center : Finset ℤ) : Set ℤ) := by
    intro x y hx hy k h
    exact hA (Finset.mem_of_mem_erase hx) (Finset.mem_of_mem_erase hy) k h
  obtain ⟨hfree, hcard⟩ := merge_layers herase hL hcross
  have hbase := Finset.card_erase_of_mem hc
  have hpos : 0 < A.card := Finset.card_pos.mpr ⟨center, hc⟩
  exact ⟨hfree, by omega⟩

/-- Labels outside B whose middle copy meets one of the two outer copies of B. -/
public noncomputable def phaseBoundary (A B : Finset ℤ) (t : ℤ) : Finset ℤ := by
  classical
  exact (A \ B).filter (fun a ↦ ∃ b ∈ B, SquareContact (a + t) b ∨
    SquareContact (a + t) (b + 2 * t))

/-- If B can be doubled at displacement 2t, its external one-step boundary
pays for the gain except for the actual increase in interval capacity. -/
public theorem square_shift_boundary {N t : ℕ} {A B : Finset ℤ} (sub : B ⊆ A)
    (inside : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (free : AvoidsSquares (A : Set ℤ))
    (outer : ∀ x ∈ B, ∀ y ∈ B, ¬ SquareContact x (y + 2 * (t : ℤ))) :
    A.card + B.card ≤ D (N + 2 * t) + (phaseBoundary A B t).card := by
  classical
  let C := phaseBoundary A B t
  let R := (A \ B) \ C
  have csub : C ⊆ A \ B := Finset.filter_subset _ _
  have rsub : R ⊆ A := Finset.sdiff_subset.trans Finset.sdiff_subset
  have bf : AvoidsSquares (B : Set ℤ) := fun _ _ hx hy ↦ free (sub hx) (sub hy)
  have rf : AvoidsSquares (R : Set ℤ) := fun _ _ hx hy ↦ free (rsub hx) (rsub hy)
  obtain ⟨ends, ec⟩ := merge_layers bf (shift_free bf (2 * (t : ℤ))) (by
    intro x hx y hy
    obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
    exact outer x hx b hb)
  obtain ⟨allFree, ac⟩ := merge_layers (shift_free rf (t : ℤ)) ends (by
    intro x hx y hy hc
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    apply (Finset.mem_sdiff.mp ha).2
    apply Finset.mem_filter.mpr
    refine ⟨(Finset.mem_sdiff.mp ha).1, ?_⟩
    rcases Finset.mem_union.mp hy with hy | hy
    · exact ⟨y, hy, Or.inl hc⟩
    · obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
      exact ⟨b, hb, Or.inr hc⟩)
  have allInside : ((shifted R t ∪ (B ∪ shifted B (2 * (t : ℤ))) : Finset ℤ) : Set ℤ)
      ⊆ Set.Ico 0 ((N + 2 * t : ℕ) : ℤ) := by
    intro x hx
    push_cast
    rcases Finset.mem_union.mp hx with hx | hx
    · obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨h₁, h₂⟩ := inside (rsub ha)
      constructor <;> omega
    · rcases Finset.mem_union.mp hx with hx | hx
      · obtain ⟨h₁, h₂⟩ := inside (sub hx)
        constructor <;> omega
      · obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
        obtain ⟨h₁, h₂⟩ := inside (sub ha)
        constructor <;> omega
  have bound := card_le_D allInside allFree
  rw [ac, ec, shift_card, shift_card] at bound
  have hr : R.card = (A \ B).card - C.card := Finset.card_sdiff_of_subset csub
  have hb := Finset.card_sdiff_of_subset sub
  have hc := Finset.card_le_card csub
  have hb' := Finset.card_le_card sub
  change A.card + B.card ≤ D (N + 2 * t) + C.card
  omega

/-- A single fiber modulo five can always be doubled at distance 2q² if 5∤q. -/
public theorem mod_five_outer_copies {B : Finset ℤ} {q : ℕ} {r : ZMod 5}
    (hq : (q : ZMod 5) ≠ 0) (hr : ∀ a ∈ B, (a : ZMod 5) = r) :
    ∀ a ∈ B, ∀ b ∈ B, ¬ SquareContact a (b + 2 * (q : ℤ) ^ 2) := by
  have nonsquare : ∀ u v : ZMod 5, u ≠ 0 → v ^ 2 ≠ 2 * u ^ 2 ∧ v ^ 2 ≠ -(2 * u ^ 2) := by
    decide
  rintro a ha b hb ⟨k, hk | hk⟩
  · have eq := congrArg (fun z : ℤ ↦ (z : ZMod 5)) hk
    push_cast at eq
    rw [hr a ha, hr b hb] at eq
    exact (nonsquare (q : ZMod 5) (k : ZMod 5) hq).2 (by linear_combination -eq)
  · have eq := congrArg (fun z : ℤ ↦ (z : ZMod 5)) hk
    push_cast at eq
    rw [hr a ha, hr b hb] at eq
    exact (nonsquare (q : ZMod 5) (k : ZMod 5) hq).1 (by linear_combination -eq)

/-- Long outer displacement by twice an odd square is two modulo four. -/
public theorem mod_four_outer_copies {B : Finset ℤ} {q : ℕ} {r : ZMod 4}
    (hq : (q : ZMod 4) = 1 ∨ (q : ZMod 4) = 3) (hr : ∀ a ∈ B, (a : ZMod 4) = r) :
    ∀ a ∈ B, ∀ b ∈ B, ¬ SquareContact a (b + 2 * (q : ℤ) ^ 2) := by
  have nonsquare : ∀ u v : ZMod 4, (u = 1 ∨ u = 3) →
      v ^ 2 ≠ 2 * u ^ 2 ∧ v ^ 2 ≠ -(2 * u ^ 2) := by decide
  rintro a ha b hb ⟨k, hk | hk⟩
  · have eq := congrArg (fun z : ℤ ↦ (z : ZMod 4)) hk
    push_cast at eq
    rw [hr a ha, hr b hb] at eq
    exact (nonsquare (q : ZMod 4) (k : ZMod 4) hq).2 (by linear_combination -eq)
  · have eq := congrArg (fun z : ℤ ↦ (z : ZMod 4)) hk
    push_cast at eq
    rw [hr a ha, hr b hb] at eq
    exact (nonsquare (q : ZMod 4) (k : ZMod 4) hq).1 (by linear_combination -eq)

private theorem largest_residue (A : Finset ℤ) (p : ℕ) [NeZero p] :
    ∃ r : ZMod p, A.card ≤ p * (A.filter (fun a : ℤ ↦ (a : ZMod p) = r)).card := by
  classical
  let n (r : ZMod p) := (A.filter (fun a : ℤ ↦ (a : ZMod p) = r)).card
  obtain ⟨r, _, top⟩ := Finset.exists_max_image Finset.univ n Finset.univ_nonempty
  refine ⟨r, ?_⟩
  calc
    A.card = ∑ u : ZMod p, n u := by
      simpa [n] using (Finset.sum_card_fiberwise_eq_card_filter A Finset.univ
        (fun a : ℤ ↦ (a : ZMod p))).symm
    _ ≤ ∑ _u : ZMod p, n r := Finset.sum_le_sum top
    _ = p * n r := by simp

/-- On any true input one residue class modulo five has a large actual boundary,
up to the gain in capacity when the interval is enlarged. -/
public theorem mod_five_boundary_gain {N q : ℕ} {A : Finset ℤ}
    (inside : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (free : AvoidsSquares (A : Set ℤ))
    (hq : (q : ZMod 5) ≠ 0) :
    ∃ B ⊆ A, A.card ≤ 5 * B.card ∧
      A.card + B.card ≤ D (N + 2 * q ^ 2) + (phaseBoundary A B (q ^ 2 : ℕ)).card := by
  classical
  obtain ⟨r, hr⟩ := largest_residue A 5
  let B := A.filter (fun a : ℤ ↦ (a : ZMod 5) = r)
  have hB : B ⊆ A := Finset.filter_subset _ _
  refine ⟨B, hB, hr, square_shift_boundary hB inside free ?_⟩
  push_cast
  exact mod_five_outer_copies hq (fun _ ha ↦ (Finset.mem_filter.mp ha).2)

/-- The corresponding fiber takes at least a quarter of the labels for odd q. -/
public theorem mod_four_boundary_gain {N q : ℕ} {A : Finset ℤ}
    (inside : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (free : AvoidsSquares (A : Set ℤ))
    (hq : (q : ZMod 4) = 1 ∨ (q : ZMod 4) = 3) :
    ∃ B ⊆ A, A.card ≤ 4 * B.card ∧
      A.card + B.card ≤ D (N + 2 * q ^ 2) + (phaseBoundary A B (q ^ 2 : ℕ)).card := by
  classical
  obtain ⟨r, hr⟩ := largest_residue A 4
  let B := A.filter (fun a : ℤ ↦ (a : ZMod 4) = r)
  have hB : B ⊆ A := Finset.filter_subset _ _
  refine ⟨B, hB, hr, square_shift_boundary hB inside free ?_⟩
  push_cast
  exact mod_four_outer_copies hq (fun _ ha ↦ (Finset.mem_filter.mp ha).2)

#print axioms square_shift_boundary
#print axioms mod_four_boundary_gain
#print axioms mod_five_boundary_gain
#print axioms mod_five_outer_copies

end MathlibResearch.SquareBlocks
