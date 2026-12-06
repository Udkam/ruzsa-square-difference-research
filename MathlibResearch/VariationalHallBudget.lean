module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace MathlibResearch.VariationalHallBudget

/-- An admissible replacement decreases the reward by at least its
signed loss in cardinality times the price of a point. -/
public theorem replacement_reward_le {α : Type*} [DecidableEq α]
    (A inserted removed : Finset α) (hremoved : removed ⊆ A)
    (hdisjoint : Disjoint inserted (A \ removed)) (weight : α → ℝ) (price : ℝ)
    (hopt : price * ((inserted ∪ (A \ removed)).card : ℝ) +
        (∑ a ∈ inserted ∪ (A \ removed), weight a) ≤
      price * (A.card : ℝ) + ∑ a ∈ A, weight a) :
    (∑ a ∈ inserted, weight a) - ∑ a ∈ removed, weight a ≤
      price * ((removed.card : ℝ) - inserted.card) := by
  have hsize : (((A \ removed).card : ℕ) : ℝ) = (A.card : ℝ) - removed.card := by
    rw [Finset.card_sdiff_of_subset hremoved, Nat.cast_sub (Finset.card_le_card hremoved)]
  have hsum : (∑ a ∈ A \ removed, weight a) + (∑ a ∈ removed, weight a) =
      ∑ a ∈ A, weight a := Finset.sum_sdiff hremoved
  rw [Finset.card_union_of_disjoint hdisjoint, Nat.cast_add, hsize,
    Finset.sum_union hdisjoint, mul_add, mul_sub] at hopt
  linarith only [hopt, hsum]

/-- In the matched part of a cut, each unpaired right label adds at
most one unit of reward; the unpaired left rewards can be dropped. -/
public theorem partial_matching_transport_le {α β : Type*} [DecidableEq α] [DecidableEq β]
    (W P : Finset α) (N M : Finset β) (hP : P ⊆ W) (hM : M ⊆ N)
    (hmatch : P.card = M.card) (left : α → ℝ) (right : β → ℝ) (price : ℝ)
    (hl : ∀ a ∈ W, 0 ≤ left a) (hr : ∀ b ∈ N, right b ≤ 1)
    (hcut : (∑ a ∈ W, left a) - ∑ b ∈ N, right b ≤
      price * ((N.card : ℝ) - W.card)) :
    (∑ a ∈ P, left a) - ∑ b ∈ M, right b ≤
      (price + 1) * ((N.card : ℝ) - W.card) + ((W.card : ℝ) - P.card) := by
  have hleft : (∑ a ∈ P, left a) ≤ ∑ a ∈ W, left a :=
    Finset.sum_le_sum_of_subset_of_nonneg hP (fun a ha _ ↦ hl a ha)
  have hrem : (∑ b ∈ N \ M, right b) ≤ ((N \ M).card : ℝ) := by
    simpa using (Finset.sum_le_sum (s := N \ M) (f := right) (g := fun _ ↦ (1 : ℝ))
      (fun b hb ↦ hr b (Finset.mem_sdiff.mp hb).1))
  have hsum : (∑ b ∈ N \ M, right b) + (∑ b ∈ M, right b) =
      ∑ b ∈ N, right b := Finset.sum_sdiff hM
  rw [Finset.card_sdiff_of_subset hM, Nat.cast_sub (Finset.card_le_card hM), ← hmatch] at hrem
  rw [add_mul, one_mul]
  linarith only [hleft, hrem, hsum, hcut]

end MathlibResearch.VariationalHallBudget

#print axioms MathlibResearch.VariationalHallBudget.replacement_reward_le
#print axioms MathlibResearch.VariationalHallBudget.partial_matching_transport_le
