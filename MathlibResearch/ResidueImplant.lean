module

public import MathlibResearch.MaskedTransfer
import MathlibResearch.GrowthExponent

namespace MathlibResearch.SquareBlocks

/-- Residues at a positive or negative modular square displacement from r, including r. -/
@[expose] public def signedSquareNeighbours {J : ℕ} [NeZero J] (r : ZMod J) : Finset (ZMod J) :=
  (Finset.univ.image (fun z : ZMod J ↦ r+z^2)) ∪
    (Finset.univ.image (fun z : ZMod J ↦ r-z^2))

/-- Translate by the canonical representative of h, retaining just the permitted residues. -/
@[expose] public def screenedTranslate {J : ℕ} [NeZero J] (T : Finset ℤ)
    (bad : Finset (ZMod J)) (h : ZMod J) : Finset ℤ :=
  (T.filter (fun x : ℤ ↦ (x : ZMod J)+h ∉ bad)).map (Equiv.addRight (h.val : ℤ)).toEmbedding

public theorem mem_screenedTranslate {J : ℕ} [NeZero J] {T : Finset ℤ} {bad : Finset (ZMod J)}
    {h : ZMod J} {y : ℤ} : y ∈ screenedTranslate T bad h ↔
      y-(h.val : ℤ) ∈ T ∧ (y : ZMod J) ∉ bad := by
  simp [screenedTranslate, Finset.mem_map_equiv, sub_eq_add_neg]

/-- A full set of J shifts preserves at least the average number of points for one shift. -/
public theorem exists_screenedTranslate_card {J : ℕ} [NeZero J] (T : Finset ℤ)
    (bad : Finset (ZMod J)) : ∃ h : ZMod J,
      (J-bad.card)*T.card ≤ J*(screenedTranslate T bad h).card := by
  let C := fun _ : ℤ ↦ badᶜ
  obtain ⟨h, hh⟩ := exists_mask_phase ({0} : Finset ℤ) T C
  have he : maskedPairs ({0} : Finset ℤ) T C h =
      ({0} : Finset ℤ) ×ˢ (T.filter (fun x : ℤ ↦ (x : ZMod J)+h ∉ bad)) := by
    ext p
    simp only [maskedPairs, Finset.mem_filter, Finset.mem_product, C, Finset.mem_compl, and_assoc]
  refine ⟨h,?_⟩
  rw [he] at hh
  simpa [C, screenedTranslate, Finset.card_compl, mul_comm T.card] using hh

/-- All cross pairs between S and the screened translate are separated modulo J.
The two sets are disjoint because zero is a square. -/
public theorem screenedTranslate_implant_safe {J : ℕ} [NeZero J] {S T : Finset ℤ}
    {r : ZMod J} (hres : ∀ s ∈ S, (s : ZMod J) = r)
    (hS : AvoidsSquares (S : Set ℤ)) (hT : AvoidsSquares (T : Set ℤ))
    {bad : Finset (ZMod J)} (hbad : signedSquareNeighbours r ⊆ bad) (h : ZMod J) :
    AvoidsSquares ((S ∪ screenedTranslate T bad h : Finset ℤ) : Set ℤ) ∧
      Disjoint S (screenedTranslate T bad h) := by
  have plus (z : ZMod J) : r+z^2 ∈ bad := hbad
    (Finset.mem_union_left _ (Finset.mem_image.mpr ⟨z,Finset.mem_univ _,rfl⟩))
  have minus (z : ZMod J) : r-z^2 ∈ bad := hbad
    (Finset.mem_union_right _ (Finset.mem_image.mpr ⟨z,Finset.mem_univ _,rfl⟩))
  constructor
  · intro x y hx hy k he
    rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
    · exact hS hx hy k he
    · apply False.elim ((mem_screenedTranslate.mp hy).2 ?_)
      rw [show y = x-k^2 by omega, Int.cast_sub, Int.cast_pow, hres _ hx]
      exact minus _
    · apply False.elim ((mem_screenedTranslate.mp hx).2 ?_)
      rw [show x = y+k^2 by omega, Int.cast_add, Int.cast_pow, hres _ hy]
      exact plus _
    · have he' := hT (mem_screenedTranslate.mp hx).1 (mem_screenedTranslate.mp hy).1 k
        (show (x-(h.val : ℤ))-(y-h.val)=k^2 by omega)
      omega
  · apply Finset.disjoint_left.mpr
    intro x hx hy
    apply (mem_screenedTranslate.mp hy).2
    simpa [hres x hx] using plus 0

/-- The implanted set contains the whole prescribed residue-class set inside [0,M+J).
Its new points are one screened translate of T and attain the mean retention bound. -/
public theorem exists_residue_implant {J M : ℕ} [NeZero J] {S T : Finset ℤ} {r : ZMod J}
    (hres : ∀ s ∈ S, (s : ZMod J) = r)
    (hS : AvoidsSquares (S : Set ℤ)) (hT : AvoidsSquares (T : Set ℤ))
    (hiS : (S : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J)) (hiT : (T : Set ℤ) ⊆ Set.Ico 0 (M : ℤ)) :
    ∃ h : ZMod J, ∃ A : Finset ℤ, A = S ∪ screenedTranslate T (signedSquareNeighbours r) h ∧
      S ⊆ A ∧ (A : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J) ∧ AvoidsSquares (A : Set ℤ) ∧
      J*S.card + (J-(signedSquareNeighbours r).card)*T.card ≤ J*A.card := by
  let bad := signedSquareNeighbours r
  obtain ⟨h,hh⟩ := exists_screenedTranslate_card T bad
  obtain ⟨hsafe,hdis⟩ := screenedTranslate_implant_safe hres hS hT (Finset.Subset.refl bad) h
  refine ⟨h, S ∪ screenedTranslate T bad h,rfl,Finset.subset_union_left,?_,hsafe,?_⟩
  · intro x hx
    rcases Finset.mem_union.mp hx with hx | hx
    · exact hiS hx
    · obtain ⟨hx₀,hxM⟩ := hiT (mem_screenedTranslate.mp hx).1
      have hhJ := h.val_lt
      constructor <;> omega
  · rw [Finset.card_union_of_disjoint hdis, Nat.mul_add]
    exact Nat.add_le_add_left hh _

/-- An extremizer of the shorter interval supplies the movable half of the implant. -/
public theorem exists_residue_implant_extremizer {J M : ℕ} [NeZero J] {S : Finset ℤ} {r : ZMod J}
    (hres : ∀ s ∈ S, (s : ZMod J) = r) (hS : AvoidsSquares (S : Set ℤ))
    (hiS : (S : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J)) :
    ∃ A : Finset ℤ, S ⊆ A ∧ (A : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J) ∧
      AvoidsSquares (A : Set ℤ) ∧
      J*S.card + (J-(signedSquareNeighbours r).card)*D M ≤ J*A.card := by
  obtain ⟨T,hiT,hT,hcard⟩ := exists_extremizer M
  obtain ⟨_,A,_,hsub,hi,hs,hh⟩ := exists_residue_implant hres hS hT hiS hiT
  exact ⟨A,hsub,hi,hs,hcard ▸ hh⟩

/-- A finite loss bound measured against D(M+J), including the cost of the interval ends. -/
public theorem exists_residue_implant_deficit {J M : ℕ} [NeZero J] {S : Finset ℤ} {r : ZMod J}
    (hres : ∀ s ∈ S, (s : ZMod J) = r) (hS : AvoidsSquares (S : Set ℤ))
    (hiS : (S : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J)) :
    ∃ A : Finset ℤ, S ⊆ A ∧ (A : Set ℤ) ⊆ Set.Ico 0 ((M : ℤ)+J) ∧
      AvoidsSquares (A : Set ℤ) ∧
      J * D (M+J) ≤ J * A.card + (signedSquareNeighbours r).card * D (M+J) + J^2 := by
  obtain ⟨A,hsub,hi,hs,hcount⟩ := exists_residue_implant_extremizer hres hS hiS
  refine ⟨A,hsub,hi,hs,?_⟩
  let b := (signedSquareNeighbours r).card
  have hb : b ≤ J := by simpa [b, ZMod.card] using Finset.card_le_univ (signedSquareNeighbours r)
  have hb' := Nat.sub_add_cancel hb
  have h₁ := Nat.mul_le_mul_left J ((D_add_le M J).trans (Nat.add_le_add_left (D_le_length J) _))
  have h₂ := Nat.mul_le_mul_left b (D_monotone (Nat.le_add_right M J))
  change J*S.card + (J-b)*D M ≤ J*A.card at hcount
  change J*D (M+J) ≤ J*A.card+b*D (M+J)+J^2
  nlinarith [congrArg (fun x ↦ x * D M) hb']

end MathlibResearch.SquareBlocks
