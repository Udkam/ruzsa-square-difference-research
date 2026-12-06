module

public import Mathlib.Data.Finset.Prod
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MathlibResearch.DeletedGuardPairBudget

open Finset
open scoped BigOperators

/-- Count the ordered pairs of different guards through the vertices they protect,
then through the pairs themselves. The two vertex types need not be the same. -/
public theorem card_mul_le_offDiag_mul_of_codegree {α β : Type*} [DecidableEq α]
    (B : Finset β) (R : Finset α) (adj : α → β → Prop) [DecidableRel adj]
    {degreePairs codegree : ℕ}
    (hdegree : ∀ y ∈ B, degreePairs ≤ (R.filter (fun x ↦ adj x y)).offDiag.card)
    (hcodegree : ∀ p ∈ R.offDiag,
      (B.filter (fun y ↦ adj p.1 y ∧ adj p.2 y)).card ≤ codegree) :
    B.card * degreePairs ≤ R.offDiag.card * codegree := by
  have hfilter (y : β) : (R.filter (fun x ↦ adj x y)).offDiag =
      R.offDiag.filter (fun p ↦ adj p.1 y ∧ adj p.2 y) := by
    ext p
    simp [and_assoc, and_left_comm, and_comm]
  calc
    B.card * degreePairs = ∑ _y ∈ B, degreePairs := by simp
    _ ≤ ∑ y ∈ B, (R.filter (fun x ↦ adj x y)).offDiag.card := sum_le_sum hdegree
    _ = ∑ y ∈ B, ∑ p ∈ R.offDiag, if adj p.1 y ∧ adj p.2 y then 1 else 0 := by
      apply sum_congr rfl
      intro y _
      rw [hfilter, card_eq_sum_ones, sum_filter]
    _ = ∑ p ∈ R.offDiag, ∑ y ∈ B, if adj p.1 y ∧ adj p.2 y then 1 else 0 := by
      rw [sum_comm]
    _ = ∑ p ∈ R.offDiag, (B.filter (fun y ↦ adj p.1 y ∧ adj p.2 y)).card := by
      apply sum_congr rfl
      intro p _
      rw [card_eq_sum_ones, sum_filter]
    _ ≤ ∑ _p ∈ R.offDiag, codegree := sum_le_sum hcodegree
    _ = R.offDiag.card * codegree := by simp

end MathlibResearch.DeletedGuardPairBudget
