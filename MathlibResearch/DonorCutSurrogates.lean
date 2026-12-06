module

public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Lattice.Lemmas

namespace MathlibResearch

/-- In the cut coordinates the left set records deletions and the right set
records retained points. A normalized supermodular lower bound on the gain
must charge a blocker touched by both sides twice. -/
public theorem lower_cut_gain_le_separate_blocker_charges
    {α β γ : Type*} [DecidableEq α] [DecidableEq β] [DecidableEq γ]
    (gain : Finset α × Finset β → ℤ)
    {availableLeft retainedLeft : Finset α} {retainedRight : Finset β}
    (leftBlockers rightBlockers : Finset γ) (slack : ℤ)
    (supermodular : ∀ left₁ left₂ right₁ right₂,
      gain (left₁, right₁) + gain (left₂, right₂) ≤
        gain (left₁ ∩ left₂, right₁ ∩ right₂) + gain (left₁ ∪ left₂, right₁ ∪ right₂))
    (emptyLower : -slack ≤ gain (availableLeft, ∅))
    (leftUpper : gain (availableLeft \ retainedLeft, ∅) ≤
      (retainedLeft.card : ℤ) - leftBlockers.card)
    (rightUpper : gain (availableLeft, retainedRight) ≤
      (retainedRight.card : ℤ) - rightBlockers.card) :
    gain (availableLeft \ retainedLeft, retainedRight) ≤
      (retainedLeft.card : ℤ) + retainedRight.card -
        (leftBlockers ∪ rightBlockers).card - (leftBlockers ∩ rightBlockers).card + slack := by
  have keepSubset : availableLeft \ retainedLeft ⊆ availableLeft := Finset.sdiff_subset
  have meetLeft : (availableLeft \ retainedLeft) ∩ availableLeft =
      availableLeft \ retainedLeft := inf_eq_left.mpr keepSubset
  have joinLeft : (availableLeft \ retainedLeft) ∪ availableLeft = availableLeft :=
    sup_eq_right.mpr keepSubset
  have cutInequality := supermodular (availableLeft \ retainedLeft) availableLeft retainedRight ∅
  rw [meetLeft, joinLeft, Finset.inter_empty, Finset.union_empty] at cutInequality
  have blockerCount :
      ((leftBlockers ∪ rightBlockers).card : ℤ) + (leftBlockers ∩ rightBlockers).card =
        (leftBlockers.card : ℤ) + rightBlockers.card := by
    exact_mod_cast Finset.card_union_add_card_inter leftBlockers rightBlockers
  omega

end MathlibResearch
