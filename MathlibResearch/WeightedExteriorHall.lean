module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- If each old label pays at most one unit and each exterior label receives
at least q units, then removing old labels creates a Hall deficit of at most
their cardinality divided by q. The estimate is for any tested left subset. -/
public theorem weighted_hall_deficit_le_cut
    {Y A : Type*} [DecidableEq A] (left : Finset Y) (neighbours : Y → Finset A)
    (weight : A → ℝ) (cut : Finset A) {q : ℝ} (hq : 1 ≤ q)
    (hleft : ∀ y ∈ left, q ≤ ∑ a ∈ neighbours y, weight a)
    (hright : ∀ a ∈ left.biUnion neighbours,
      ((left.filter (fun y ↦ a ∈ neighbours y)).card : ℝ) * weight a ≤ 1) :
    q * ((left.card : ℝ) - (((left.biUnion neighbours) \ cut).card : ℝ)) ≤
      (cut.card : ℝ) := by
  classical
  let old := left.biUnion neighbours
  have hsum (y : Y) (hy : y ∈ left) :
      ∑ a ∈ neighbours y, weight a =
        ∑ a ∈ old, if a ∈ neighbours y then weight a else 0 := by
    rw [← Finset.sum_filter]
    have heq : old.filter (fun a ↦ a ∈ neighbours y) = neighbours y := by
      ext a
      simp only [Finset.mem_filter]
      exact ⟨And.right, fun ha ↦ ⟨Finset.mem_biUnion.mpr ⟨y, hy, ha⟩, ha⟩⟩
    rw [heq]
  have load : q * (left.card : ℝ) ≤ (old.card : ℝ) := by
    calc
      _ = ∑ y ∈ left, q := by simp [mul_comm]
      _ ≤ ∑ y ∈ left, ∑ a ∈ neighbours y, weight a :=
        Finset.sum_le_sum hleft
      _ = ∑ y ∈ left, ∑ a ∈ old, if a ∈ neighbours y then weight a else 0 :=
        Finset.sum_congr rfl hsum
      _ = ∑ a ∈ old, ∑ y ∈ left, if a ∈ neighbours y then weight a else 0 :=
        Finset.sum_comm
      _ ≤ ∑ a ∈ old, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro a ha
        rw [← Finset.sum_filter]
        simpa only [Finset.sum_const, nsmul_eq_mul] using hright a ha
      _ = (old.card : ℝ) := by simp
  have cover : old ⊆ (old \ cut) ∪ cut := by
    intro a ha
    by_cases hc : a ∈ cut
    · exact Finset.mem_union_right _ hc
    · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨ha, hc⟩)
  have hcard : old.card ≤ (old \ cut).card + cut.card :=
    (Finset.card_le_card cover).trans (Finset.card_union_le (old \ cut) cut)
  have hcardR : (old.card : ℝ) ≤ ((old \ cut).card : ℝ) + (cut.card : ℝ) := by
    exact_mod_cast hcard
  have hfactor : ((old \ cut).card : ℝ) ≤ q * ((old \ cut).card : ℝ) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hq)
      (Nat.cast_nonneg (α := ℝ) (old \ cut).card)]
  change q * ((left.card : ℝ) - ((old \ cut).card : ℝ)) ≤ (cut.card : ℝ)
  linarith only [load, hcardR, hfactor]

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.weighted_hall_deficit_le_cut
