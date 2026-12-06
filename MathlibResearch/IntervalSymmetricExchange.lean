module

public import MathlibResearch.Extremal
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace MathlibResearch.SquareBlocks

/-- Swap the two independent sets on one side of a separating cut.
The total loss counts each deleted coordinate only once. -/
public theorem overlapping_capacity_of_separating_cut
    (l n r : ℕ) (A B S : Finset ℤ) (side : ℤ → Prop) [DecidablePred side]
    (hA : ∀ x ∈ A, 0 ≤ x ∧ x < (l : ℤ) + n + r)
    (hB : ∀ x ∈ B, (l : ℤ) ≤ x ∧ x < (l : ℤ) + n)
    (hAi : AvoidsSquares (A : Set ℤ)) (hBi : AvoidsSquares (B : Set ℤ))
    (hS : Disjoint (A ∩ B) S)
    (hleft : ∀ x ∈ A \ S, x < (l : ℤ) → ¬ side x)
    (hright : ∀ x ∈ A \ S, (l : ℤ) + n ≤ x → side x)
    (hsep : ∀ x ∈ (A ∪ B) \ S, ∀ y ∈ (A ∪ B) \ S, ∀ k : ℤ,
      x - y = k ^ 2 → (side x ↔ side y)) :
    A.card + B.card ≤ D (l + n) + D (n + r) + S.card := by
  let lowA := (A \ S).filter (fun x ↦ ¬ side x)
  let highA := (A \ S).filter side
  let lowB := (B \ S).filter (fun x ↦ ¬ side x)
  let highB := (B \ S).filter side
  let left := lowA ∪ highB
  let right := lowB ∪ highA
  have valid (U V : Finset ℤ)
      (hU : U ⊆ (A ∪ B) \ S) (hV : V ⊆ (A ∪ B) \ S)
      (hiU : AvoidsSquares (U : Set ℤ)) (hiV : AvoidsSquares (V : Set ℤ)) :
      AvoidsSquares
        ((U.filter (fun x ↦ ¬ side x) ∪ V.filter side : Finset ℤ) : Set ℤ) := by
    intro x y hx hy k he
    have splitMem (z : ℤ)
        (hz : z ∈ U.filter (fun x ↦ ¬ side x) ∪ V.filter side) :
        (z ∈ U ∧ ¬ side z) ∨ (z ∈ V ∧ side z) := by
      simpa only [Finset.mem_union, Finset.mem_filter] using hz
    rcases splitMem x hx with ⟨hxu, hxs⟩ | ⟨hxv, hxs⟩ <;>
      rcases splitMem y hy with ⟨hyu, hys⟩ | ⟨hyv, hys⟩
    · exact hiU hxu hyu k he
    · exact (hxs ((hsep x (hU hxu) y (hV hyv) k he).mpr hys)).elim
    · exact (hys ((hsep x (hV hxv) y (hU hyu) k he).mp hxs)).elim
    · exact hiV hxv hyv k he
  have hAs : A \ S ⊆ (A ∪ B) \ S := by
    intro x hx
    simpa only [Finset.mem_sdiff, Finset.mem_union] using
      And.intro (Or.inl (Finset.mem_sdiff.mp hx).1 : x ∈ A ∨ x ∈ B)
        (Finset.mem_sdiff.mp hx).2
  have hBs : B \ S ⊆ (A ∪ B) \ S := by
    intro x hx
    simpa only [Finset.mem_sdiff, Finset.mem_union] using
      And.intro (Or.inr (Finset.mem_sdiff.mp hx).1 : x ∈ A ∨ x ∈ B)
        (Finset.mem_sdiff.mp hx).2
  have hAsi : AvoidsSquares ((A \ S : Finset ℤ) : Set ℤ) := by
    intro x y hx hy k he
    exact hAi (Finset.mem_sdiff.mp hx).1 (Finset.mem_sdiff.mp hy).1 k he
  have hBsi : AvoidsSquares ((B \ S : Finset ℤ) : Set ℤ) := by
    intro x y hx hy k he
    exact hBi (Finset.mem_sdiff.mp hx).1 (Finset.mem_sdiff.mp hy).1 k he
  have hleftD : left.card ≤ D (l + n) := by
    apply card_le_D _ (valid _ _ hAs hBs hAsi hBsi)
    intro x hx
    rcases Finset.mem_union.mp hx with hx | hx
    · obtain ⟨hm, hns⟩ := Finset.mem_filter.mp hx
      have hb := hA x (Finset.mem_sdiff.mp hm).1
      have hl := lt_of_not_ge (fun h ↦ hns (hright x hm h))
      exact ⟨hb.1, by simpa using hl⟩
    · have hb := hB x (Finset.mem_sdiff.mp (Finset.mem_filter.mp hx).1).1
      exact ⟨by omega, by simpa using hb.2⟩
  let shift : ℤ ↪ ℤ := ⟨fun x ↦ x - l, by
    intro x y h
    dsimp at h
    omega⟩
  have hrightD : right.card ≤ D (n + r) := by
    rw [← Finset.card_map (f := shift) (s := right)]
    apply card_le_D
    · intro x hx
      obtain ⟨y, hy, rfl⟩ := Finset.mem_map.mp hx
      change 0 ≤ y - l ∧ y - l < ((n + r : ℕ) : ℤ)
      rcases Finset.mem_union.mp hy with hy | hy
      · have hb := hB y (Finset.mem_sdiff.mp (Finset.mem_filter.mp hy).1).1
        omega
      · obtain ⟨hm, hs⟩ := Finset.mem_filter.mp hy
        have hb := hA y (Finset.mem_sdiff.mp hm).1
        have hh : (l : ℤ) ≤ y := le_of_not_gt (fun h ↦ hleft y hm h hs)
        omega
    · have hv : AvoidsSquares (right : Set ℤ) := valid _ _ hBs hAs hBsi hAsi
      intro x y hx hy k hd
      obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨b, hb, rfl⟩ := Finset.mem_map.mp hy
      change (a - l) - (b - l) = k ^ 2 at hd
      have he := hv ha hb k (by omega)
      simp [he]
  have hleftCard : left.card = lowA.card + highB.card :=
    Finset.card_union_of_disjoint (by
      apply Finset.disjoint_left.mpr
      intro x hx hy
      exact (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2)
  have hrightCard : right.card = lowB.card + highA.card :=
    Finset.card_union_of_disjoint (by
      apply Finset.disjoint_left.mpr
      intro x hx hy
      exact (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2)
  have hpartA : highA.card + lowA.card = (A \ S).card :=
    Finset.card_filter_add_card_filter_not side
  have hpartB : highB.card + lowB.card = (B \ S).card :=
    Finset.card_filter_add_card_filter_not side
  have hsizeS : (A ∩ S).card + (B ∩ S).card ≤ S.card := by
    have hd : Disjoint (A ∩ S) (B ∩ S) := Finset.disjoint_left.mpr (by
      intro x hx hy
      exact Finset.disjoint_left.mp hS
        (Finset.mem_inter.mpr ⟨(Finset.mem_inter.mp hx).1, (Finset.mem_inter.mp hy).1⟩)
        (Finset.mem_inter.mp hx).2)
    rw [← Finset.card_union_of_disjoint hd]
    exact Finset.card_le_card (by
      intro x hx
      rcases Finset.mem_union.mp hx with hx | hx <;> exact (Finset.mem_inter.mp hx).2)
  have hAcard := Finset.card_sdiff_add_card_inter A S
  have hBcard := Finset.card_sdiff_add_card_inter B S
  omega

#print axioms overlapping_capacity_of_separating_cut

/-- Four ranks associated with a common middle and two incoming wings.
The overlap gain is nonnegative and at most the gain of the full interval. -/
public theorem finrank_two_wing_defect
    {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (core left right : Submodule K V) :
    let s := core ⊔ left
    let t := core ⊔ right
    let defect := Module.finrank K s + Module.finrank K t -
      (Module.finrank K (s ⊔ t : Submodule K V) + Module.finrank K core)
    defect = Module.finrank K (s ⊓ t : Submodule K V) - Module.finrank K core ∧
      defect ≤ Module.finrank K (s ⊔ t : Submodule K V) - Module.finrank K core := by
  dsimp
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq (core ⊔ left) (core ⊔ right)
  have hmono := Submodule.finrank_mono
    (show (core ⊔ left) ⊓ (core ⊔ right) ≤ (core ⊔ left) ⊔ (core ⊔ right) from
      inf_le_left.trans le_sup_left)
  omega

/-- If the middle expands and both new wings use the same row space,
their successive overlap gains can be charged to the total rank increase. -/
public theorem sum_finrank_wing_defects_le
    {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (core left right : ℕ → Submodule K V) (m : ℕ)
    (hchain : ∀ i < m, core (i + 1) = (core i ⊔ left i) ⊔ (core i ⊔ right i)) :
    (∑ i ∈ Finset.range m,
      (Module.finrank K ((core i ⊔ left i) ⊓ (core i ⊔ right i) : Submodule K V) -
        Module.finrank K (core i))) + Module.finrank K (core 0) ≤
      Module.finrank K (core m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ]
    have hpartial := ih (fun i hi ↦ hchain i (hi.trans (Nat.lt_succ_self m)))
    have hstep := hchain m (Nat.lt_succ_self m)
    have hcore := Submodule.finrank_mono
      (show core m ≤ core (m + 1) by
        rw [hstep]
        exact le_sup_left.trans le_sup_left)
    have hoverlap := Submodule.finrank_mono
      (show (core m ⊔ left m) ⊓ (core m ⊔ right m) ≤ core (m + 1) by
        rw [hstep]
        exact inf_le_left.trans le_sup_left)
    omega

#print axioms finrank_two_wing_defect
#print axioms sum_finrank_wing_defects_le

end MathlibResearch.SquareBlocks
