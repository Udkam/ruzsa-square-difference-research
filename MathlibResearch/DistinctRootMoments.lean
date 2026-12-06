module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.Mul
import Mathlib.Tactic.Linarith

namespace MathlibResearch.DistinctRootMoments

open scoped BigOperators

/-- The sum of products over ordered lists of distinct labels. -/
public def distinctMoment {ι : Type*} [DecidableEq ι] (w : ι → ℝ) :
    ℕ → Finset ι → ℝ
  | 0, _ => 1
  | n + 1, s => ∑ i ∈ s, w i * distinctMoment w n (s.erase i)

public theorem distinctMoment_nonneg {ι : Type*} [DecidableEq ι]
    {w : ι → ℝ} {n : ℕ} {s : Finset ι} (hw : ∀ i ∈ s, 0 ≤ w i) :
    0 ≤ distinctMoment w n s := by
  induction n generalizing s with
  | zero => simp [distinctMoment]
  | succ n ih =>
      rw [distinctMoment]
      exact Finset.sum_nonneg fun i hi =>
        mul_nonneg (hw i hi) (ih fun j hj => hw j (Finset.mem_of_mem_erase hj))

/-- At order `n`, at most `n - 1` previously used labels can reduce the
available weight. -/
public theorem pow_le_distinctMoment {ι : Type*} [DecidableEq ι]
    {w : ι → ℝ} {K t : ℝ} {n : ℕ} {s : Finset ι}
    (ht : 0 ≤ t) (hK : 0 ≤ K) (hw : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ K)
    (hbudget : t + ((n - 1 : ℕ) : ℝ) * K ≤ ∑ i ∈ s, w i) :
    t ^ n ≤ distinctMoment w n s := by
  induction n generalizing s with
  | zero => simp [distinctMoment]
  | succ n ih =>
      cases n with
      | zero =>
          simpa [distinctMoment] using hbudget
      | succ n =>
          have hsum : t ≤ ∑ i ∈ s, w i := by
            exact (le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg _) hK)).trans hbudget
          rw [distinctMoment, pow_succ' t]
          calc
            t * t ^ (n + 1) ≤ (∑ i ∈ s, w i) * t ^ (n + 1) :=
              mul_le_mul_of_nonneg_right hsum (pow_nonneg ht _)
            _ = ∑ i ∈ s, w i * t ^ (n + 1) := Finset.sum_mul ..
            _ ≤ ∑ i ∈ s, w i * distinctMoment w (n + 1) (s.erase i) := by
              apply Finset.sum_le_sum
              intro i hi
              apply mul_le_mul_of_nonneg_left _ (hw i hi).1
              apply ih (s := s.erase i) (fun j hj => hw j (Finset.mem_of_mem_erase hj))
              have herase := Finset.sum_erase_add _ (f := w) hi
              simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one, add_mul, one_mul] at hbudget ⊢
              linarith [(hw i hi).2]

/-- Averaging over anchors preserves the lower bound for the distinct-label
moment. The averaging weights can be any finite probability distribution. -/
public theorem mean_pow_le_mean_distinctMoment {ι α : Type*} [DecidableEq ι]
    {w : α → ι → ℝ} {p : α → ℝ} {K : ℝ} {n : ℕ}
    {s : Finset ι} {a : Finset α} (hn : n ≠ 0) (hK : 0 ≤ K)
    (hp : ∀ x ∈ a, 0 ≤ p x) (hprob : ∑ x ∈ a, p x = 1)
    (hw : ∀ x ∈ a, ∀ i ∈ s, 0 ≤ w x i ∧ w x i ≤ K)
    (z : α → ℝ) (hz : ∀ x ∈ a, z x = max 0 ((∑ i ∈ s, w x i) - ((n - 1 : ℕ) : ℝ) * K)) :
    (∑ x ∈ a, p x * z x) ^ n ≤ ∑ x ∈ a, p x * distinctMoment (w x) n s := by
  have hz_nonneg (x : α) (hx : x ∈ a) : 0 ≤ z x := by
    rw [hz x hx]
    exact le_max_left _ _
  calc
    _ ≤ ∑ x ∈ a, p x * z x ^ n := by
      exact (convexOn_pow n).map_sum_le hp hprob hz_nonneg
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro x hx
      apply mul_le_mul_of_nonneg_left _ (hp x hx)
      rw [hz x hx]
      by_cases hx_budget : 0 ≤ (∑ i ∈ s, w x i) - ((n - 1 : ℕ) : ℝ) * K
      · rw [max_eq_right hx_budget]
        exact pow_le_distinctMoment hx_budget hK (hw x hx) (by linarith)
      · rw [max_eq_left (le_of_not_ge hx_budget), zero_pow hn]
        exact distinctMoment_nonneg fun i hi => (hw x hx i hi).1

#print axioms pow_le_distinctMoment
#print axioms mean_pow_le_mean_distinctMoment

end MathlibResearch.DistinctRootMoments
