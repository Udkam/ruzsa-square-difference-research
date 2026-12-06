module

public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Rat

namespace MathlibResearch.SquarePathSeparatorWeight

open scoped BigOperators

/-- If each path meets the separator and every separator vertex carries bounded
path weight, the combined weight is at most the vertex budget times the bound. -/
public theorem totalWeight_le_card_mul_load {Path Vertex : Type*} [DecidableEq Vertex]
    (paths : Finset Path) (separator : Finset Vertex) (vertices : Path → Finset Vertex)
    (weight : Path → ℚ) (load : ℚ)
    (hnonneg : ∀ p ∈ paths, 0 ≤ weight p)
    (hcover : ∀ p ∈ paths, ∃ v ∈ separator, v ∈ vertices p)
    (hload : ∀ v ∈ separator, (∑ p ∈ paths, if v ∈ vertices p then weight p else 0) ≤ load) :
    (∑ p ∈ paths, weight p) ≤ (separator.card : ℚ) * load := by
  calc
    (∑ p ∈ paths, weight p) ≤
        ∑ p ∈ paths, ∑ v ∈ separator, if v ∈ vertices p then weight p else 0 := by
      apply Finset.sum_le_sum
      intro p hp
      obtain ⟨v, hv, hvp⟩ := hcover p hp
      have hterm :
          (if v ∈ vertices p then weight p else 0) ≤
            ∑ u ∈ separator, if u ∈ vertices p then weight p else 0 :=
        Finset.single_le_sum (f := fun u ↦ if u ∈ vertices p then weight p else 0) (fun u _ ↦ by
          split
          · exact hnonneg p hp
          · exact le_rfl) hv
      simpa only [ite_eq_left hvp] using hterm
    _ = ∑ v ∈ separator, ∑ p ∈ paths, if v ∈ vertices p then weight p else 0 := by
      rw [Finset.sum_comm]
    _ ≤ ∑ _v ∈ separator, load := Finset.sum_le_sum hload
    _ = (separator.card : ℚ) * load := by simp

end MathlibResearch.SquarePathSeparatorWeight
