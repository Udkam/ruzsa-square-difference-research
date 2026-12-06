module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Group.Even
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev

namespace MathlibResearch.MixedModulusConflict

/-- For coprime smooth and rough parts, the square tests combine exactly. -/
public theorem isSquare_intCast_mul_iff {m n : ℕ} (hmn : m.Coprime n) (z : ℤ) :
    IsSquare (z : ZMod (m * n)) ↔ IsSquare (z : ZMod m) ∧ IsSquare (z : ZMod n) := by
  let e := ZMod.chineseRemainder hmn
  have hz : e (z : ZMod (m * n)) = ((z : ZMod m), (z : ZMod n)) := by
    rw [map_intCast]
    rfl
  constructor
  · rintro ⟨r, hr⟩
    have hpair : ((z : ZMod m), (z : ZMod n)) = e r * e r := by
      rw [← hz, hr, map_mul]
    exact ⟨⟨(e r).1, congrArg Prod.fst hpair⟩, ⟨(e r).2, congrArg Prod.snd hpair⟩⟩
  · rintro ⟨⟨u, hu⟩, ⟨v, hv⟩⟩
    refine ⟨e.symm (u, v), e.injective ?_⟩
    rw [hz, map_mul, e.apply_symm_apply]
    exact Prod.ext hu hv

/-- Expanding the product of tests shared by each pair lets the chosen
subfamily of tests be summed before the pairs. -/
public theorem sum_shared_test_products {α β ι : Type*} [DecidableEq ι]
    (X : Finset α) (Y : Finset β) (tests : Finset ι)
    (left : α → Finset ι) (right : β → Finset ι)
    (hleft : ∀ x ∈ X, left x ⊆ tests)
    (ordered : α → β → Prop) [DecidableRel ordered]
    (kernel : α → β → ι → ℤ) :
    (∑ x ∈ X, ∑ y ∈ Y with ordered x y, ∏ i ∈ left x ∩ right y, (1 + kernel x y i)) =
    ∑ sub ∈ tests.powerset, ∑ x ∈ X with sub ⊆ left x,
      ∑ y ∈ Y with ordered x y ∧ sub ⊆ right y, ∏ i ∈ sub, kernel x y i := by
  let term := fun x y sub ↦
    if ordered x y ∧ sub ⊆ left x ∧ sub ⊆ right y then ∏ i ∈ sub, kernel x y i else 0
  calc
    _ = ∑ x ∈ X, ∑ y ∈ Y, ∑ sub ∈ tests.powerset, term x y sub := by
      apply Finset.sum_congr rfl
      intro x hx
      rw [Finset.sum_filter]
      apply Finset.sum_congr rfl
      intro y _
      by_cases hxy : ordered x y
      · have hp : (left x ∩ right y).powerset =
            tests.powerset.filter (fun sub ↦ sub ⊆ left x ∧ sub ⊆ right y) := by
          ext sub
          simp only [Finset.mem_powerset, Finset.mem_filter, Finset.subset_inter_iff]
          exact ⟨fun h ↦ ⟨h.1.trans (hleft x hx), h⟩, fun h ↦ h.2⟩
        rw [ite_eq_left hxy, Finset.prod_one_add, hp, Finset.sum_filter]
        simp only [term, hxy, true_and]
      · simp [term, hxy]
    _ = ∑ sub ∈ tests.powerset, ∑ x ∈ X, ∑ y ∈ Y, term x y sub := by
      calc
        _ = ∑ x ∈ X, ∑ sub ∈ tests.powerset, ∑ y ∈ Y, term x y sub :=
          Finset.sum_congr rfl fun _ _ ↦ Finset.sum_comm
        _ = _ := Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro sub _
      rw [Finset.sum_filter]
      apply Finset.sum_congr rfl
      intro x _
      by_cases hx : sub ⊆ left x
      · simp [term, hx, Finset.sum_filter]
      · simp [term, hx]

/-- A separate minimum mass in each cell can be charged before combining
the quadratic costs of all cells. -/
public theorem threshold_cell_cost {ι : Type*} (cells : Finset ι)
    (mass threshold cost : ι → ℝ) {a : ℝ} (ha : 0 ≤ a)
    (ht : ∀ i ∈ cells, 0 ≤ threshold i) (hc : ∀ i ∈ cells, 0 ≤ cost i)
    (hheavy : ∀ i ∈ cells, threshold i ≤ mass i → a * (mass i) ^ 2 ≤ cost i) :
    a * (max ((∑ i ∈ cells, mass i) - ∑ i ∈ cells, threshold i) 0) ^ 2 ≤
      (cells.card : ℝ) * ∑ i ∈ cells, cost i := by
  let surplus := fun i ↦ max (mass i - threshold i) 0
  have hsurplus : max ((∑ i ∈ cells, mass i) - ∑ i ∈ cells, threshold i) 0 ≤
      ∑ i ∈ cells, surplus i := by
    apply max_le
    · rw [← Finset.sum_sub_distrib]
      exact Finset.sum_le_sum fun i _ ↦ le_max_left _ _
    · exact Finset.sum_nonneg fun i _ ↦ le_max_right _ _
  have hcost : ∀ i ∈ cells, a * (surplus i) ^ 2 ≤ cost i := by
    intro i hi
    by_cases h : threshold i ≤ mass i
    · have hle : surplus i ≤ mass i := by
        change max (mass i - threshold i) 0 ≤ mass i
        exact max_le (sub_le_self _ (ht i hi)) ((ht i hi).trans h)
      have hsquare := (sq_le_sq₀ (le_max_right _ _) ((ht i hi).trans h)).mpr hle
      exact (mul_le_mul_of_nonneg_left hsquare ha).trans (hheavy i hi h)
    · simpa [surplus, max_eq_right (sub_nonpos.mpr (le_of_not_ge h))] using hc i hi
  calc
    _ ≤ a * (∑ i ∈ cells, surplus i) ^ 2 :=
      mul_le_mul_of_nonneg_left
        ((sq_le_sq₀ (le_max_right _ _) (Finset.sum_nonneg fun i _ ↦ le_max_right _ _)).mpr hsurplus) ha
    _ ≤ a * ((cells.card : ℝ) * ∑ i ∈ cells, (surplus i) ^ 2) :=
      mul_le_mul_of_nonneg_left (sq_sum_le_card_mul_sum_sq (s := cells) (f := surplus)) ha
    _ = (cells.card : ℝ) * ∑ i ∈ cells, a * (surplus i) ^ 2 := by
      rw [← Finset.mul_sum, mul_left_comm]
    _ ≤ _ := mul_le_mul_of_nonneg_left (Finset.sum_le_sum hcost) (Nat.cast_nonneg _)

/-- A sparse fractional matching has squared mass bounded by the
support size times the sum of its endpoint capacity products. -/
public theorem sparse_edge_flow_square_le {ι : Type*} (edges : Finset ι)
    (flow left right : ι → ℝ) {n : ℕ} (hsupport : edges.card ≤ n)
    (hflow : ∀ e ∈ edges, 0 ≤ flow e)
    (hleft : ∀ e ∈ edges, flow e ≤ left e)
    (hright : ∀ e ∈ edges, flow e ≤ right e) :
    (∑ e ∈ edges, flow e) ^ 2 ≤ (n : ℝ) * ∑ e ∈ edges, left e * right e := by
  have hproduct : ∀ e ∈ edges, flow e ^ 2 ≤ left e * right e := by
    intro e he
    rw [pow_two]
    exact mul_le_mul (hleft e he) (hright e he) (hflow e he)
      ((hflow e he).trans (hleft e he))
  have hsum : 0 ≤ ∑ e ∈ edges, left e * right e :=
    Finset.sum_nonneg fun e he ↦ (sq_nonneg _).trans (hproduct e he)
  calc
    _ ≤ (edges.card : ℝ) * ∑ e ∈ edges, flow e ^ 2 :=
      sq_sum_le_card_mul_sum_sq (s := edges) (f := flow)
    _ ≤ (edges.card : ℝ) * ∑ e ∈ edges, left e * right e :=
      mul_le_mul_of_nonneg_left (Finset.sum_le_sum hproduct) (Nat.cast_nonneg _)
    _ ≤ _ := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hsupport) hsum

end MathlibResearch.MixedModulusConflict

#print axioms MathlibResearch.MixedModulusConflict.isSquare_intCast_mul_iff
#print axioms MathlibResearch.MixedModulusConflict.sum_shared_test_products
#print axioms MathlibResearch.MixedModulusConflict.threshold_cell_cost
#print axioms MathlibResearch.MixedModulusConflict.sparse_edge_flow_square_le
