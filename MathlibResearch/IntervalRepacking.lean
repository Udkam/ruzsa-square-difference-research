module

public import Mathlib.Data.Finset.Max
import Mathlib.Tactic.NormNum

namespace MathlibResearch.SquareBlocks

/-- Round the midpoint of two integer schedules down at each vertex. -/
@[expose] public def middleStart {ι : Type*} (left right : ι → ℤ) (i : ι) : ℤ :=
  (left i + right i) / 2

/-- An interval can extend to the earliest following start, or to the horizon
when there is no following interval. -/
@[expose] public def followingEnd {ι : Type*} (horizon : ℤ) (start : ι → ℤ)
    (following : Finset ι) : ℤ :=
  (insert horizon (following.image start)).min' (Finset.insert_nonempty ..)

/-- Two feasible schedules with common integer widths yield a schedule that is
still feasible after midpoint rounding and has at least the original widths. -/
public theorem midpoint_repack {ι : Type*} (following : ι → Finset ι)
    (left right width : ι → ℤ) (horizon : ℤ)
    (hl : ∀ i, 0 ≤ left i ∧ left i + width i ≤ horizon)
    (hr : ∀ i, 0 ≤ right i ∧ right i + width i ≤ horizon)
    (hlEdge : ∀ i, ∀ j ∈ following i, left i + width i ≤ left j)
    (hrEdge : ∀ i, ∀ j ∈ following i, right i + width i ≤ right j) (i : ι) :
    let s := middleStart left right
    let e := followingEnd horizon s (following i)
    0 ≤ s i ∧ s i + width i ≤ e ∧ e ≤ horizon ∧ ∀ j ∈ following i, e ≤ s j := by
  dsimp only
  have hc := hl i
  have hd := hr i
  refine ⟨by unfold middleStart; omega, ?_, ?_, ?_⟩
  · apply Finset.le_min'
    intro t ht
    rcases Finset.mem_insert.mp ht with rfl | ht
    · unfold middleStart
      omega
    · obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp ht
      have h₁ := hlEdge i j hj
      have h₂ := hrEdge i j hj
      unfold middleStart
      omega
  · exact Finset.min'_le _ _ (Finset.mem_insert_self ..)
  · intro j hj
    exact Finset.min'_le _ _ (Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hj))

/-- In units of 10⁻¹⁴ the nine certified contributions exceed the stated
exponent by 5700 units. The component moment inequalities are checked separately. -/
public theorem repackedInterval_budget :
    (18191896832526 + 8576959202372 + 10720430726427 + 8913666459110 +
      4214263883401 + 236548889983 + 2649832380152 + 6811505925836 +
      15492478891693 : ℕ) = 75807583185800 + 5700 := by decide

/-- The nine budgets after antichain reweighting, in units of 10⁻¹⁴. -/
public theorem antichain_budget :
    (18191896830310 + 8576959199895 + 10720430724008 + 8913666456642 +
      4214263880806 + 236548887280 + 2649832384117 + 6811505939475 +
      15492478890215 : ℕ) = 75807583186500 + 6248 := by decide

end MathlibResearch.SquareBlocks
