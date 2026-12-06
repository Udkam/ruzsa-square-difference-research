module

public import Mathlib.Combinatorics.Hall.Basic
public import MathlibResearch.WeightedExteriorHall

namespace MathlibResearch

open Finset

/-- If each third point sees at least mK distinct anchor pairs and each pair
occurs at at most K points, all third points can reserve m globally distinct
pairs at once. -/
public theorem allocate_distinct_anchor_pairs {Third Pair : Type*}
    [Fintype Third] [DecidableEq Pair] (near : Third → Finset Pair) {m K : ℕ}
    (hm : 0 < m) (hK : 0 < K) (hsize : ∀ x, m * K ≤ (near x).card)
    (hcount : ∀ p, (univ.filter fun x ↦ p ∈ near x).card ≤ K) :
    ∃ f : Third × Fin m → Pair, Function.Injective f ∧ ∀ x j, f (x, j) ∈ near x := by
  classical
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK
  have hweight (left : Finset Third) : m * left.card ≤ (left.biUnion near).card := by
    have hleft (x : Third) (_ : x ∈ left) :
        (m : ℝ) ≤ ∑ p ∈ near x, (1 : ℝ) / K := by
      simp only [sum_const, nsmul_eq_mul, mul_one_div]
      exact (le_div_iff₀ hKr).2 (by exact_mod_cast hsize x)
    have hright (p : Pair) (_ : p ∈ left.biUnion near) :
        ((left.filter (fun x ↦ p ∈ near x)).card : ℝ) * (1 / (K : ℝ)) ≤ 1 := by
      rw [mul_one_div]
      have hsub : left.filter (fun x ↦ p ∈ near x) ⊆
          univ.filter (fun x ↦ p ∈ near x) := by
        intro x hx
        exact mem_filter.mpr ⟨mem_univ x, (mem_filter.mp hx).2⟩
      have hc := (card_le_card hsub).trans (hcount p)
      exact (div_le_iff₀ hKr).2 (by simpa using (show
        ((left.filter (fun x ↦ p ∈ near x)).card : ℝ) ≤ K by exact_mod_cast hc))
    have hh := SquareBlocks.weighted_hall_deficit_le_cut left near (fun _ ↦ 1 / (K : ℝ))
      (left.biUnion near) (by exact_mod_cast (show 1 ≤ m by omega)) hleft hright
    have hh' : (m : ℝ) * (left.card : ℝ) ≤ ((left.biUnion near).card : ℝ) := by
      simpa using hh
    exact_mod_cast hh'
  have hh := (all_card_le_biUnion_card_iff_exists_injective
    (fun z : Third × Fin m ↦ near z.1)).mp (fun slots ↦ by
      let left := slots.image Prod.fst
      have hminor : slots ⊆ left ×ˢ (univ : Finset (Fin m)) := by
        intro z hz
        exact mem_product.mpr ⟨mem_image_of_mem Prod.fst hz, mem_univ _⟩
      have hcard : slots.card ≤ left.card * m := by
        simpa only [card_product, card_univ, Fintype.card_fin] using card_le_card hminor
      have hunion : left.biUnion near = slots.biUnion (fun z ↦ near z.1) := by
        ext p
        constructor
        · intro hp
          obtain ⟨x, hx, hp⟩ := mem_biUnion.mp hp
          obtain ⟨z, hz, rfl⟩ := mem_image.mp hx
          exact mem_biUnion.mpr ⟨z, hz, hp⟩
        · intro hp
          obtain ⟨z, hz, hp⟩ := mem_biUnion.mp hp
          exact mem_biUnion.mpr ⟨z.1, mem_image_of_mem Prod.fst hz, hp⟩
      rw [← hunion]
      exact hcard.trans (by simpa only [Nat.mul_comm] using hweight left))
  obtain ⟨f, hinj, hf⟩ := hh
  exact ⟨f, hinj, fun x j ↦ hf (x, j)⟩

end MathlibResearch
