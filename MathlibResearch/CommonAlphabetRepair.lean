module

public import MathlibResearch.Extremal
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Distinct positive differences between high rows. -/
@[expose] public def positiveRowDifferences (V : Finset ℤ) : Finset ℤ :=
  ((V ×ˢ V).image (fun uv ↦ uv.1 - uv.2)).filter (0 < ·)

public theorem mem_positiveRowDifferences {V : Finset ℤ} {t : ℤ} :
    t ∈ positiveRowDifferences V ↔ ∃ u ∈ V, ∃ v ∈ V, v < u ∧ t = u-v := by
  constructor
  · intro h
    obtain ⟨h₁, h₂⟩ := Finset.mem_filter.mp h
    obtain ⟨⟨u,v⟩, huv, rfl⟩ := Finset.mem_image.mp h₁
    obtain ⟨hu,hv⟩ := Finset.mem_product.mp huv
    exact ⟨u, hu, v, hv, sub_pos.mp h₂, rfl⟩
  · rintro ⟨u,hu,v,hv,hvu,rfl⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_image.mpr ⟨(u,v), Finset.mem_product.mpr ⟨hu,hv⟩, rfl⟩,
      sub_pos.mpr hvu⟩

/-- The bad triples (t,a,b) count a distinct high difference only once and
include equal low digits. There is no multiplicity for the square root. -/
public noncomputable def crossCollisionTriples (P : ℤ) (A V : Finset ℤ) : Finset (ℤ × ℤ × ℤ) := by
  classical
  exact (positiveRowDifferences V ×ˢ (A ×ˢ A)).filter
    (fun e ↦ ∃ r : ℤ, P*e.1 + (e.2.1-e.2.2) = r^2)

public theorem mem_crossCollisionTriples {P t a b : ℤ} {A V : Finset ℤ} :
    (t,a,b) ∈ crossCollisionTriples P A V ↔
      t ∈ positiveRowDifferences V ∧ a ∈ A ∧ b ∈ A ∧ ∃ r : ℤ, P*t+(a-b)=r^2 := by
  classical
  simp [crossCollisionTriples, and_assoc]

/-- Ordinary (unranked) copies of a common low alphabet. -/
@[expose] public def commonCopies (P : ℤ) (A V : Finset ℤ) : Finset ℤ :=
  (A ×ˢ V).image (fun au ↦ au.1+P*au.2)

public theorem mem_commonCopies {P x : ℤ} {A V : Finset ℤ} :
    x ∈ commonCopies P A V ↔ ∃ a ∈ A, ∃ u ∈ V, x=a+P*u := by
  constructor
  · intro hx
    obtain ⟨⟨a,u⟩, h, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨ha,hu⟩ := Finset.mem_product.mp h
    exact ⟨a,ha,u,hu,rfl⟩
  · rintro ⟨a,ha,u,hu,rfl⟩
    exact Finset.mem_image.mpr ⟨(a,u), Finset.mem_product.mpr ⟨ha,hu⟩,rfl⟩

public theorem commonCopies_card {P : ℤ} (hP : 0 < P) {A : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 P) (V : Finset ℤ) :
    (commonCopies P A V).card = A.card * V.card := by
  have hcode : rankedCode P 0 (fun _ ↦ 0) = fun au : ℤ × ℤ ↦ au.1+P*au.2 := by
    funext au
    simp [rankedCode]
  simpa [commonCopies, rankedBlocks, hcode] using
    rankedBlocks_card hP 0 (fun _ ↦ 0) A V hi

private theorem code_lt_of_row_lt {P a b u v : ℤ} (hP : 0 < P)
    (ha : a ∈ Set.Ico 0 P) (hb : b ∈ Set.Ico 0 P) (huv : u < v) :
    a+P*u < b+P*v := by
  have hh := mul_le_mul_of_nonneg_left (show u+1 ≤ v by omega) hP.le
  linarith only [hh, ha.2, hb.1]

/-- With the low alphabet already square-difference-free, every remaining
violation is exactly a triple from a positive difference of two rows. -/
public theorem commonCopies_avoid_iff {P : ℤ} (hP : 0 < P) {A V : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 P) (hs : AvoidsSquares (A : Set ℤ)) :
    AvoidsSquares (commonCopies P A V : Set ℤ) ↔ crossCollisionTriples P A V = ∅ := by
  constructor
  · intro h
    apply Finset.eq_empty_iff_forall_notMem.mpr
    rintro ⟨t,a,b⟩ he
    obtain ⟨ht,ha,hb,r,hr⟩ := mem_crossCollisionTriples.mp he
    obtain ⟨u,hu,v,hv,hvu,rfl⟩ := mem_positiveRowDifferences.mp ht
    have hax := (mem_commonCopies (P := P)).mpr ⟨a,ha,u,hu,rfl⟩
    have hby := (mem_commonCopies (P := P)).mpr ⟨b,hb,v,hv,rfl⟩
    have heq := h hax hby r (by linear_combination hr)
    exact (code_lt_of_row_lt hP (hi hb) (hi ha) hvu).ne' heq
  · intro h x y hx hy r hr
    obtain ⟨a,ha,u,hu,rfl⟩ := mem_commonCopies.mp hx
    obtain ⟨b,hb,v,hv,rfl⟩ := mem_commonCopies.mp hy
    rcases lt_trichotomy u v with huv | rfl | hvu
    · have hl := code_lt_of_row_lt hP (hi ha) (hi hb) huv
      linarith only [hl, hr, sq_nonneg r]
    · have he := hs ha hb r (by linear_combination hr)
      rw [he]
    · have ht := mem_positiveRowDifferences.mpr ⟨u,hu,v,hv,hvu,rfl⟩
      have he := (mem_crossCollisionTriples (P := P)).mpr ⟨ht,ha,hb,r,by linear_combination hr⟩
      rw [h] at he
      exact (Finset.notMem_empty _ he).elim

/-- A common low alphabet loses at most one low digit per collision triple.
Any prescribed subalphabet whose copies are already safe may be protected. -/
public theorem exists_common_alphabet_repair {P : ℤ} (hP : 0 < P)
    {A V S : Finset ℤ} (hi : (A : Set ℤ) ⊆ Set.Ico 0 P) (hs : AvoidsSquares (A : Set ℤ))
    (hS : S ⊆ A) (hprotected : AvoidsSquares (commonCopies P S V : Set ℤ)) :
    ∃ A' : Finset ℤ, S ⊆ A' ∧ A' ⊆ A ∧ A.card ≤ A'.card + (crossCollisionTriples P A V).card ∧
      AvoidsSquares (commonCopies P A' V : Set ℤ) ∧ (commonCopies P A' V).card = A'.card * V.card := by
  classical
  let Z := crossCollisionTriples P A V
  let pick (e : ℤ × ℤ × ℤ) := if e.2.1 ∈ S then e.2.2 else e.2.1
  let removed := Z.image pick
  let A' := A \ removed
  have hsub : A' ⊆ A := Finset.sdiff_subset
  have hclean := (commonCopies_avoid_iff hP (fun _ hx ↦ hi (hS hx))
    (fun _ _ hx hy ↦ hs (hS hx) (hS hy))).mp hprotected
  have hkeep : S ⊆ A' := by
    intro x hx
    apply Finset.mem_sdiff.mpr
    refine ⟨hS hx, ?_⟩
    intro hrm
    obtain ⟨⟨t,a,b⟩,hz,he⟩ := Finset.mem_image.mp hrm
    obtain ⟨ht,_,_,hr⟩ := mem_crossCollisionTriples.mp hz
    by_cases ha : a ∈ S
    · have hb : b=x := by simpa [pick, ha] using he
      have hbS : b ∈ S := hb ▸ hx
      have hzS := (mem_crossCollisionTriples (P := P)).mpr ⟨ht,ha,hbS,hr⟩
      rw [hclean] at hzS
      exact Finset.notMem_empty _ hzS
    · have hax : a=x := by simpa [pick, ha] using he
      exact ha (hax ▸ hx)
  have hnone : crossCollisionTriples P A' V = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    rintro ⟨t,a,b⟩ hz
    obtain ⟨ht,ha,hb,hr⟩ := mem_crossCollisionTriples.mp hz
    have hZ := (mem_crossCollisionTriples (P := P)).mpr ⟨ht,hsub ha,hsub hb,hr⟩
    have hpick : pick (t,a,b) ∈ removed := Finset.mem_image_of_mem pick hZ
    by_cases haS : a ∈ S
    · exact (Finset.mem_sdiff.mp hb).2 (by simpa [pick,haS] using hpick)
    · exact (Finset.mem_sdiff.mp ha).2 (by simpa [pick,haS] using hpick)
  refine ⟨A',hkeep,hsub,?_,?_,commonCopies_card hP (fun _ hx ↦ hi (hsub hx)) V⟩
  · calc
      A.card ≤ (A' ∪ removed).card := Finset.card_le_card (by
        intro x hx
        by_cases hm : x ∈ removed
        · exact Finset.mem_union_right _ hm
        · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hx,hm⟩))
      _ ≤ A'.card + removed.card := Finset.card_union_le _ _
      _ ≤ A'.card + Z.card := Nat.add_le_add_left Finset.card_image_le _
  · exact (commonCopies_avoid_iff hP (fun _ hx ↦ hi (hsub hx))
      (fun _ _ hx hy ↦ hs (hsub hx) (hsub hy))).mpr hnone

/-- The unprotected version uses the same trimmed alphabet in every row
and does not impose a square-difference condition on the high rows. -/
public theorem exists_common_alphabet_trim {P : ℤ} (hP : 0 < P)
    {A V : Finset ℤ} (hi : (A : Set ℤ) ⊆ Set.Ico 0 P) (hs : AvoidsSquares (A : Set ℤ)) :
    ∃ A' ⊆ A, A.card ≤ A'.card + (crossCollisionTriples P A V).card ∧
      AvoidsSquares (commonCopies P A' V : Set ℤ) ∧
      (commonCopies P A' V).card = A'.card * V.card := by
  have hsafe : AvoidsSquares (commonCopies P ∅ V : Set ℤ) := by
    intro _ _ hx
    simp [commonCopies] at hx
  obtain ⟨A', _, h₁, h₂, h₃, h₄⟩ :=
    exists_common_alphabet_repair hP hi hs (Finset.empty_subset A) hsafe
  exact ⟨A', h₁, h₂, h₃, h₄⟩

end MathlibResearch.SquareBlocks
