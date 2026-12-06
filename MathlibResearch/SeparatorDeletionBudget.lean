module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Order.Interval.Finset.Nat

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- A mark found in a descendant either appears at the root or first appears
between a parent and one of its children. Indices are in parent-before-child order. -/
private theorem mark_at_root_or_bag {α : Type*} [DecidableEq α]
    (marks : ℕ → Finset α) (parent : ℕ → ℕ)
    (hparent : ∀ j, 0 < j → parent j < j) (x : α) (j : ℕ) :
    x ∈ marks j → x ∈ marks 0 ∨
      ∃ i ≤ j, 0 < i ∧ x ∈ marks i \ marks (parent i) := by
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hx
    by_cases hj : j = 0
    · exact Or.inl (hj ▸ hx)
    have hpos : 0 < j := Nat.pos_of_ne_zero hj
    by_cases hp : x ∈ marks (parent j)
    · obtain hr | ⟨i, hi, hiPos, hmark⟩ := ih (parent j) (hparent j hpos) hp
      · exact Or.inl hr
      · exact Or.inr ⟨i, hi.trans (hparent j hpos).le, hiPos, hmark⟩
    · exact Or.inr ⟨j, le_rfl, hpos, Finset.mem_sdiff.mpr ⟨hx, hp⟩⟩

/-- In a finite tree of deletion choices, repeated marks at a parent and child
contribute no extra charge to the union. -/
public theorem separator_deletion_budget {α : Type*} [DecidableEq α]
    (marks : ℕ → Finset α) (parent : ℕ → ℕ)
    (hparent : ∀ j, 0 < j → parent j < j) (k : ℕ) :
    ((Finset.range (k + 1)).biUnion marks).card ≤
      (marks 0).card + ∑ i ∈ Finset.Icc 1 k, (marks i \ marks (parent i)).card := by
  have hsubset :
      (Finset.range (k + 1)).biUnion marks ⊆
        marks 0 ∪ (Finset.Icc 1 k).biUnion (fun i => marks i \ marks (parent i)) := by
    intro x hx
    obtain ⟨j, hj, hmark⟩ := Finset.mem_biUnion.mp hx
    have hjle : j ≤ k := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
    apply Finset.mem_union.mpr
    obtain hr | ⟨i, hi, hipos, hnew⟩ := mark_at_root_or_bag marks parent hparent x j hmark
    · exact Or.inl hr
    · exact Or.inr (Finset.mem_biUnion.mpr
        ⟨i, Finset.mem_Icc.mpr ⟨hipos, hi.trans hjle⟩, hnew⟩)
  exact (Finset.card_le_card hsubset).trans
    ((Finset.card_union_le _ _).trans (Nat.add_le_add_left Finset.card_biUnion_le _))

#print axioms separator_deletion_budget

end MathlibResearch.SquareBlocks
