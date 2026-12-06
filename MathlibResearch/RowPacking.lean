module

public import MathlibResearch.SquareBlocks
public import Mathlib.Combinatorics.Pigeonhole
public import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MathlibResearch.SquareBlocks

/-- Count target-minus-source differences. Some translate supplies an entire
piece of the requested size, with distinct output positions. -/
public theorem exists_shifted_piece (C R H : Finset ℤ) (q : ℕ) (hH : H.Nonempty)
    (hdiff : ∀ x ∈ C, ∀ y ∈ R, y - x ∈ H)
    (hq : H.card * q ≤ C.card * R.card) :
    ∃ s ∈ H, ∃ B ⊆ R, B.card = q ∧ ∀ y ∈ B, y - s ∈ C := by
  let f (p : ℤ × ℤ) := p.2 - p.1
  have hf : ∀ p ∈ C ×ˢ R, f p ∈ H := by
    intro p hp
    obtain ⟨hx, hy⟩ := Finset.mem_product.mp hp
    exact hdiff _ hx _ hy
  obtain ⟨s, hs, hc⟩ := Finset.exists_le_card_fiber_of_mul_le_card_of_maps_to hf hH
    (by simpa using hq)
  let pairs := (C ×ˢ R).filter (fun p ↦ f p = s)
  have inj : Set.InjOn Prod.snd (pairs : Set (ℤ × ℤ)) := by
    rintro ⟨x, y⟩ ha ⟨x', y'⟩ hb he
    have h₁ : y - x = s := (Finset.mem_filter.mp ha).2
    have h₂ : y' - x' = s := (Finset.mem_filter.mp hb).2
    change y = y' at he
    exact Prod.ext (by dsimp; omega) he
  have hcount : q ≤ (pairs.image Prod.snd).card := by
    rwa [Finset.card_image_of_injOn inj]
  obtain ⟨B, hB, hcard⟩ := Finset.exists_subset_card_eq hcount
  have hit (y : ℤ) (hy : y ∈ B) : y ∈ R ∧ y - s ∈ C := by
    obtain ⟨⟨x,z⟩, hp, rfl⟩ := Finset.mem_image.mp (hB hy)
    obtain ⟨hprod, he⟩ := Finset.mem_filter.mp hp
    obtain ⟨hx,hz⟩ := Finset.mem_product.mp hprod
    change z - x = s at he
    change z ∈ R ∧ z - s ∈ C
    exact ⟨hz, (show z - s = x by omega) ▸ hx⟩
  exact ⟨s, hs, B, fun y hy ↦ (hit y hy).1, hcard, fun y hy ↦ (hit y hy).2⟩

/-- Over any nonempty set of shifts, the least collision count is at most
the product of the two set sizes divided by the number of shifts. -/
public theorem exists_translate_collision_le (S E T : Finset ℤ) (hT : T.Nonempty) :
    ∃ t ∈ T, T.card * (S.filter fun x ↦ x + t ∈ E).card ≤ S.card * E.card := by
  let total := S.card * E.card
  let n := total / T.card
  let difference (z : ℤ × ℤ) := z.2 - z.1
  have hpos : 0 < T.card := Finset.card_pos.mpr hT
  have hn : total < T.card * (n + 1) := by
    simpa [n, Nat.mul_comm] using
      (Nat.div_lt_iff_lt_mul hpos).mp (Nat.lt_succ_self (total / T.card))
  obtain ⟨t, ht, hcount⟩ := Finset.exists_card_fiber_lt_of_card_lt_mul
    (f := difference) (s := S ×ˢ E) (t := T) (n := n + 1) (by simpa [total] using hn)
  have hmap : (S.filter fun x ↦ x + t ∈ E).card ≤
      ((S ×ˢ E).filter fun z ↦ difference z = t).card := by
    apply Finset.card_le_card_of_injOn (fun x : ℤ ↦ (x, x + t))
    · intro x hx
      obtain ⟨hxS, hxE⟩ := Finset.mem_filter.mp hx
      exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hxS, hxE⟩, by simp [difference]⟩
    · intro x _ y _ he
      exact congrArg Prod.fst he
  refine ⟨t, ht, ?_⟩
  calc
    T.card * (S.filter fun x ↦ x + t ∈ E).card ≤ T.card * n :=
      Nat.mul_le_mul_left _ (by omega)
    _ ≤ S.card * E.card := by
      simpa [n, total, Nat.mul_comm] using Nat.div_mul_le_self total T.card

/-- A uniform closed-neighborhood bound controls the exact number of
available target sites at every stage of a row packing. -/
public theorem available_card (F T : Finset ℤ) (N : ℤ → Finset ℤ) (d : ℕ)
    (hN : ∀ x ∈ T, (N x).card ≤ d) :
    F.card ≤ (F \ T.biUnion N).card + T.card * d := by
  have hu := Finset.card_biUnion_le_card_mul T N d hN
  have hi := Finset.card_le_card (Finset.inter_subset_right (s₁ := F) (s₂ := T.biUnion N))
  have he := Finset.card_sdiff_add_card_inter F (T.biUnion N)
  omega

/-- Join one shifted piece to all previously selected outputs, checking
both signs of a cross-row square difference and excluding duplicates. -/
public theorem append_shifted_piece (C T B : Finset ℤ) (s : ℤ)
    (hC : AvoidsSquares (C : Set ℤ)) (hT : AvoidsSquares (T : Set ℤ))
    (hB : ∀ y ∈ B, y - s ∈ C)
    (hsep : ∀ x ∈ T, ∀ y ∈ B, ∀ k : ℤ, x-y ≠ k^2 ∧ y-x ≠ k^2) :
    (T ∪ B).card = T.card + B.card ∧ AvoidsSquares ((T ∪ B : Finset ℤ) : Set ℤ) := by
  have hdis : Disjoint T B := Finset.disjoint_left.mpr (fun {x} hx hy ↦
    (hsep x hx x hy 0).1 (by simp))
  refine ⟨Finset.card_union_of_disjoint hdis, ?_⟩
  intro x y hx hy k he
  rcases Finset.mem_union.mp hx with hxt | hxb <;>
    rcases Finset.mem_union.mp hy with hyt | hyb
  · exact hT hxt hyt k he
  · exact ((hsep _ hxt _ hyb k).1 he).elim
  · exact ((hsep _ hyt _ hxb k).2 he).elim
  · have h := hC (hB _ hxb) (hB _ hyb) k (by omega)
    omega

/-- Pack a prescribed quota from every row. The choices are simultaneous.
The common lower bound on unblocked sites pays for the entire list of quotas. -/
public theorem pack_shifted_rows {ι : Type*} [DecidableEq ι] (I : Finset ι)
    (C : ι → Finset ℤ) (q : ι → ℕ) (F H : Finset ℤ) (N : ℤ → Finset ℤ) (d : ℕ)
    (hH : H.Nonempty) (hN : ∀ x ∈ F, (N x).card ≤ d)
    (hblock : ∀ x ∈ F, ∀ y ∈ F, ∀ k : ℤ, x-y = k^2 ∨ y-x = k^2 → y ∈ N x)
    (hC : ∀ i ∈ I, AvoidsSquares (C i : Set ℤ))
    (hdiff : ∀ i ∈ I, ∀ x ∈ C i, ∀ y ∈ F, y-x ∈ H)
    (hq : ∀ i ∈ I, H.card * q i ≤ (C i).card * (F.card - (∑ j ∈ I, q j) * d)) :
    ∃ (s : ι → ℤ) (B : ι → Finset ℤ),
      (∀ i ∈ I, s i ∈ H ∧ B i ⊆ F ∧ (B i).card = q i ∧ ∀ y ∈ B i, y-s i ∈ C i) ∧
      (I.biUnion B).card = ∑ i ∈ I, q i ∧ AvoidsSquares ((I.biUnion B : Finset ℤ) : Set ℤ) := by
  classical
  suffices build : ∀ J : Finset ι, J ⊆ I → ∃ (s : ι → ℤ) (B : ι → Finset ℤ),
      (∀ i ∈ J, s i ∈ H ∧ B i ⊆ F ∧ (B i).card = q i ∧ ∀ y ∈ B i, y-s i ∈ C i) ∧
      (J.biUnion B).card = ∑ i ∈ J, q i ∧ AvoidsSquares ((J.biUnion B : Finset ℤ) : Set ℤ) from
    build I (fun _ h ↦ h)
  intro J
  induction J using Finset.induction_on with
  | empty =>
    exact fun _ ↦ ⟨fun _ ↦ 0, fun _ ↦ ∅, by simp, by simp, by simp [AvoidsSquares]⟩
  | @insert i J hi ih =>
    intro hsub
    have hiI := hsub (Finset.mem_insert_self i J)
    have hJI : J ⊆ I := fun _ hj ↦ hsub (Finset.mem_insert_of_mem hj)
    obtain ⟨s, B, hrows, hc, hsafe⟩ := ih hJI
    let T := J.biUnion B
    let R := F \ T.biUnion N
    have hTF : T ⊆ F := by
      intro x hx
      obtain ⟨j,hj,hxj⟩ := Finset.mem_biUnion.mp hx
      exact (hrows j hj).2.1 hxj
    have hRF : R ⊆ F := Finset.sdiff_subset
    have ha := available_card F T N d (fun x hx ↦ hN x (hTF hx))
    have ht : T.card ≤ ∑ j ∈ I, q j :=
      hc.le.trans (Finset.sum_le_sum_of_subset hJI)
    have hres : F.card - (∑ j ∈ I, q j) * d ≤ R.card := by
      have hm := Nat.mul_le_mul_right d ht
      change F.card ≤ R.card + T.card * d at ha
      omega
    obtain ⟨v, hv, P, hPR, hcard, hsource⟩ := exists_shifted_piece (C i) R H (q i) hH
      (fun x hx y hy ↦ hdiff i hiI x hx y (hRF hy))
      ((hq i hiI).trans (Nat.mul_le_mul_left _ hres))
    have hsep : ∀ x ∈ T, ∀ y ∈ P, ∀ k : ℤ, x-y ≠ k^2 ∧ y-x ≠ k^2 := by
      intro x hx y hy k
      have hmiss := (Finset.mem_sdiff.mp (hPR hy)).2
      have reject (he : x-y = k^2 ∨ y-x = k^2) : False :=
        hmiss (Finset.mem_biUnion.mpr ⟨x, hx, hblock x (hTF hx) y (hRF (hPR hy)) k he⟩)
      exact ⟨fun he ↦ reject (Or.inl he), fun he ↦ reject (Or.inr he)⟩
    obtain ⟨hsize, hnew⟩ := append_shifted_piece (C i) T P v (hC i hiI) hsafe hsource hsep
    let s' := Function.update s i v
    let B' := Function.update B i P
    have hsame : J.biUnion B' = T := by
      ext x
      simp only [T, Finset.mem_biUnion]
      exact exists_congr fun j ↦ and_congr_right fun hj ↦ by
        have hji : j ≠ i := fun e ↦ hi (e ▸ hj)
        simp [B', hji]
    have htotal : (insert i J).biUnion B' = T ∪ P := by
      rw [Finset.biUnion_insert, hsame]
      simp [B', Finset.union_comm]
    refine ⟨s', B', ?_, ?_, ?_⟩
    · intro j hj
      rcases Finset.mem_insert.mp hj with rfl | hj
      · simpa [s', B'] using And.intro hv (And.intro (hPR.trans hRF) (And.intro hcard hsource))
      · have hji : j ≠ i := fun e ↦ hi (e ▸ hj)
        simpa [s', B', hji] using hrows j hj
    · rw [htotal, hsize, hcard, Finset.sum_insert hi]
      change (J.biUnion B).card + q i = _
      rw [hc, Nat.add_comm]
    · rw [htotal]
      exact hnew

/-- Under a fixed placement of labelled pairs, changing the column seed
loses at most one output per removed input pair. The placement may identify
different pairs, and the retained outputs are a subset of the original ones. -/
public theorem card_trim_column_image {α β γ : Type*} [DecidableEq β] [DecidableEq γ]
    (A : Finset α) (B C : Finset β) (f : α × β → γ) (E : Finset γ)
    (hE : E ⊆ (A ×ˢ B).image f) :
    E.card ≤ (E ∩ (A ×ˢ C).image f).card + A.card * (B \ C).card := by
  classical
  have hsub : E \ (A ×ˢ C).image f ⊆ (A ×ˢ (B \ C)).image f := by
    intro z hz
    obtain ⟨hzE, hzC⟩ := Finset.mem_sdiff.mp hz
    obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp (hE hzE)
    obtain ⟨hx, hy⟩ := Finset.mem_product.mp hp
    have hmiss : p.2 ∉ C := fun hc ↦ hzC (Finset.mem_image.mpr
      ⟨p, Finset.mem_product.mpr ⟨hx, hc⟩, rfl⟩)
    exact Finset.mem_image.mpr ⟨p, Finset.mem_product.mpr
      ⟨hx, Finset.mem_sdiff.mpr ⟨hy, hmiss⟩⟩, rfl⟩
  have hm := (Finset.card_le_card hsub).trans Finset.card_image_le
  rw [Finset.card_product] at hm
  have he := Finset.card_sdiff_add_card_inter E ((A ×ˢ C).image f)
  omega

end MathlibResearch.SquareBlocks
