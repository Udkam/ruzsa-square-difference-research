module

public import MathlibResearch.Extremal
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.ExactComponentMixing

open SquareBlocks

/-- Two exact maximizers have the same cardinality on any piece with no
square edge across its boundary in their union. -/
public theorem card_inter_eq_of_separated_maximizers {N : ℕ} (A B P : Finset ℤ)
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hB : (B : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (hiA : AvoidsSquares (A : Set ℤ)) (hiB : AvoidsSquares (B : Set ℤ))
    (hcA : A.card = D N) (hcB : B.card = D N)
    (hsep : ∀ x ∈ A ∪ B, ∀ y ∈ A ∪ B, ∀ k : ℤ,
      x - y = k ^ 2 → (x ∈ P ↔ y ∈ P)) :
    (A ∩ P).card = (B ∩ P).card := by
  have splice_le (U V : Finset ℤ) (hU : U ⊆ A ∪ B) (hV : V ⊆ A ∪ B)
      (hrU : (U : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hrV : (V : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
      (hiU : AvoidsSquares (U : Set ℤ)) (hiV : AvoidsSquares (V : Set ℤ)) :
      (U \ P).card + (V ∩ P).card ≤ D N := by
    rw [← Finset.card_union_of_disjoint (by
      refine Finset.disjoint_left.mpr fun x hx hy => ?_
      exact (Finset.mem_sdiff.mp hx).2 (Finset.mem_inter.mp hy).2)]
    apply card_le_D
    · intro x hx
      rcases Finset.mem_union.mp hx with hx | hx
      · exact hrU (Finset.mem_sdiff.mp hx).1
      · exact hrV (Finset.mem_inter.mp hx).1
    · intro x y hx hy k he
      rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
      · exact hiU (Finset.mem_sdiff.mp hx).1 (Finset.mem_sdiff.mp hy).1 k he
      · obtain ⟨hxU, hxP⟩ := Finset.mem_sdiff.mp hx
        obtain ⟨hyV, hyP⟩ := Finset.mem_inter.mp hy
        exact (hxP ((hsep x (hU hxU) y (hV hyV) k he).mpr hyP)).elim
      · obtain ⟨hxV, hxP⟩ := Finset.mem_inter.mp hx
        obtain ⟨hyU, hyP⟩ := Finset.mem_sdiff.mp hy
        exact (hyP ((hsep x (hV hxV) y (hU hyU) k he).mp hxP)).elim
      · exact hiV (Finset.mem_inter.mp hx).1 (Finset.mem_inter.mp hy).1 k he
  have hsubA : A ⊆ A ∪ B := Finset.subset_union_left
  have hsubB : B ⊆ A ∪ B := Finset.subset_union_right
  have hAB := splice_le A B hsubA hsubB hA hB hiA hiB
  have hBA := splice_le B A hsubB hsubA hB hA hiB hiA
  have hpartA := Finset.card_sdiff_add_card_inter A P
  have hpartB := Finset.card_sdiff_add_card_inter B P
  omega

/-- Changing a bounded occupancy vector changes its collision sum by at
most twice the cap times the moved mass. -/
public theorem abs_collision_sub_le {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    {M d : ℝ} (hM : 0 ≤ M)
    (ha : ∀ x ∈ s, 0 ≤ a x ∧ a x ≤ M) (hb : ∀ x ∈ s, 0 ≤ b x ∧ b x ≤ M)
    (hab : ∑ x ∈ s, max 0 (a x - b x) ≤ d)
    (hba : ∑ x ∈ s, max 0 (b x - a x) ≤ d) :
    |(∑ x ∈ s, (a x) ^ 2) - ∑ x ∈ s, (b x) ^ 2| ≤ 2 * M * d := by
  have oneWay (u v : ι → ℝ) (hu : ∀ x ∈ s, 0 ≤ u x ∧ u x ≤ M)
      (hv : ∀ x ∈ s, 0 ≤ v x ∧ v x ≤ M)
      (huv : ∑ x ∈ s, max 0 (u x - v x) ≤ d) :
      (∑ x ∈ s, (u x) ^ 2) - ∑ x ∈ s, (v x) ^ 2 ≤ 2 * M * d := by
    rw [← Finset.sum_sub_distrib]
    calc
      _ ≤ ∑ x ∈ s, (2 * M) * max 0 (u x - v x) := by
        apply Finset.sum_le_sum
        intro x hx
        obtain ⟨hu0, huM⟩ := hu x hx
        obtain ⟨hv0, hvM⟩ := hv x hx
        rw [show (u x) ^ 2 - (v x) ^ 2 = (u x - v x) * (u x + v x) by ring]
        calc
          _ ≤ max 0 (u x - v x) * (u x + v x) :=
            mul_le_mul_of_nonneg_right (le_max_right _ _) (add_nonneg hu0 hv0)
          _ = (u x + v x) * max 0 (u x - v x) := mul_comm _ _
          _ ≤ (2 * M) * max 0 (u x - v x) :=
            mul_le_mul_of_nonneg_right (by linarith) (le_max_left _ _)
      _ = (2 * M) * ∑ x ∈ s, max 0 (u x - v x) := (Finset.mul_sum ..).symm
      _ ≤ _ := mul_le_mul_of_nonneg_left huv (by positivity)
  refine abs_le.mpr ⟨?_, oneWay a b ha hb hab⟩
  linarith [oneWay b a hb ha hba]

#print axioms card_inter_eq_of_separated_maximizers
#print axioms abs_collision_sub_le

end MathlibResearch.ExactComponentMixing
