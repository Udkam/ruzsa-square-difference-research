module

public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Prod
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- An occupied set and its designated repair split its soft weight exactly. -/
public theorem cover_split_weight {V : Type*} [DecidableEq V]
    {occupied removed : Finset V} (hsub : removed ⊆ occupied) (z factor : ℝ) :
    z ^ occupied.card * factor ^ removed.card =
      z ^ (occupied \ removed).card * (z * factor) ^ removed.card := by
  rw [← Finset.card_sdiff_add_card_eq_card hsub, pow_add, mul_pow, mul_assoc]

/-- Compare the soft sum to the product of hard retained choices and removed choices.
The size of each selected repair is its penalty exponent. -/
public theorem cover_weight_sum_le {V : Type*} [DecidableEq V]
    (inputs hard deletions : Finset (Finset V)) (remove : Finset V → Finset V)
    (hsub : ∀ A ∈ inputs, remove A ⊆ A)
    (hkeep : ∀ A ∈ inputs, A \ remove A ∈ hard)
    (hremove : ∀ A ∈ inputs, remove A ∈ deletions)
    {z factor : ℝ} (hz : 0 ≤ z) (hfactor : 0 ≤ factor) :
    (∑ A ∈ inputs, z ^ A.card * factor ^ (remove A).card) ≤
      (∑ I ∈ hard, z ^ I.card) * ∑ R ∈ deletions, (z * factor) ^ R.card := by
  let encode (A : Finset V) := (A \ remove A, remove A)
  let weight (p : Finset V × Finset V) := z ^ p.1.card * (z * factor) ^ p.2.card
  have hinj : Set.InjOn encode ↑inputs := by
    intro A hA B hB he
    have hunion := congrArg (fun p : Finset V × Finset V => p.1 ∪ p.2) he
    dsimp [encode] at hunion
    simpa only [Finset.sdiff_union_of_subset (hsub A hA),
      Finset.sdiff_union_of_subset (hsub B hB)] using hunion
  have hsubset : inputs.image encode ⊆ hard ×ˢ deletions := by
    intro p hp
    obtain ⟨A, hA, rfl⟩ := Finset.mem_image.mp hp
    exact Finset.mem_product.mpr ⟨hkeep A hA, hremove A hA⟩
  calc
    (∑ A ∈ inputs, z ^ A.card * factor ^ (remove A).card) =
        ∑ A ∈ inputs, weight (encode A) := by
          exact Finset.sum_congr rfl fun A hA => cover_split_weight (hsub A hA) z factor
    _ = ∑ p ∈ inputs.image encode, weight p := (Finset.sum_image hinj).symm
    _ ≤ ∑ p ∈ hard ×ˢ deletions, weight p :=
      Finset.sum_le_sum_of_subset_of_nonneg hsubset fun p _ _ =>
        mul_nonneg (pow_nonneg hz _) (pow_nonneg (mul_nonneg hz hfactor) _)
    _ = (∑ I ∈ hard, z ^ I.card) * ∑ R ∈ deletions, (z * factor) ^ R.card := by
      simp only [Finset.sum_product, weight, ← Finset.mul_sum, ← Finset.sum_mul]

/-- Removing the chosen endpoint of each occupied conflict is reversible with the set of
deleted vertices. Each distinct deletion can be paid for by a distinct conflict. -/
public theorem oriented_conflict_repair {V E : Type*} [DecidableEq V]
    (occupied : Finset V) (conflicts : Finset E) (tail : E → V)
    (htail : ∀ e ∈ conflicts, tail e ∈ occupied)
    {z factor : ℝ} (hz : 0 ≤ z) (hfactor : 0 ≤ factor) (hfactorOne : factor ≤ 1) :
    let deleted := conflicts.image tail
    let kept := occupied \ deleted
    kept ∪ deleted = occupied ∧
      (∀ e ∈ conflicts, tail e ∉ kept) ∧
      deleted.card ≤ conflicts.card ∧
      z ^ occupied.card * factor ^ conflicts.card ≤
        z ^ kept.card * (z * factor) ^ deleted.card := by
  dsimp only
  have hsub : conflicts.image tail ⊆ occupied := by
    intro v hv
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hv
    exact htail e he
  have hcard : (conflicts.image tail).card ≤ conflicts.card :=
    Finset.card_image_le
  refine ⟨Finset.sdiff_union_of_subset hsub, ?_, hcard, ?_⟩
  · intro e he hk
    exact (Finset.mem_sdiff.mp hk).2 (Finset.mem_image_of_mem tail he)
  · calc
      z ^ occupied.card * factor ^ conflicts.card ≤
          z ^ occupied.card * factor ^ (conflicts.image tail).card :=
        mul_le_mul_of_nonneg_left
          (pow_le_pow_of_le_one hfactor hfactorOne hcard) (pow_nonneg hz _)
      _ = z ^ (occupied \ conflicts.image tail).card *
          (z * factor) ^ (conflicts.image tail).card := cover_split_weight hsub z factor

#print axioms oriented_conflict_repair
#print axioms cover_weight_sum_le

end MathlibResearch.SquareBlocks
