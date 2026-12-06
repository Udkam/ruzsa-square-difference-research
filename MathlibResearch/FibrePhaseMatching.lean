module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.FibrePhaseMatching

/-- For two square roots in the same class, their sum divides the gap
after division by the square modulus. -/
public theorem root_sum_dvd_quotient_gap {p r s k : ℤ} (hp : p ≠ 0)
    (hclass : p ^ 2 ∣ r - s) (hgap : r ^ 2 - s ^ 2 = p ^ 2 * k) :
    r + s ∣ k := by
  obtain ⟨j, hj⟩ := hclass
  have he : p ^ 2 * k = p ^ 2 * ((r + s) * j) := by
    calc
      _ = r ^ 2 - s ^ 2 := hgap.symm
      _ = (r - s) * (r + s) := by ring
      _ = _ := by rw [hj]; ring
  exact ⟨j, mul_left_cancel₀ (pow_ne_zero _ hp) he⟩

/-- The sum of reciprocal edge loads pays for the square of the total
number of tagged edges. -/
public theorem card_sq_le_reciprocal_load_product {ι : Type*} (s : Finset ι)
    (w : ι → ℝ) (hpos : ∀ i ∈ s, 0 < w i) :
    (s.card : ℝ) ^ 2 ≤ (∑ i ∈ s, w i) * ∑ i ∈ s, (w i)⁻¹ := by
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq s (fun i ↦ Real.sqrt (w i))
    (fun i ↦ (Real.sqrt (w i))⁻¹)
  have hmul : (∑ i ∈ s, Real.sqrt (w i) * (Real.sqrt (w i))⁻¹) = (s.card : ℝ) := by
    trans ∑ _i ∈ s, (1 : ℝ)
    · exact Finset.sum_congr rfl fun i hi ↦
        mul_inv_cancel₀ (Real.sqrt_pos.2 (hpos i hi)).ne'
    · simp
  have hsq : (∑ i ∈ s, (Real.sqrt (w i)) ^ 2) = ∑ i ∈ s, w i :=
    Finset.sum_congr rfl fun i hi ↦ Real.sq_sqrt (hpos i hi).le
  have hinv : (∑ i ∈ s, ((Real.sqrt (w i))⁻¹) ^ 2) = ∑ i ∈ s, (w i)⁻¹ := by
    apply Finset.sum_congr rfl
    intro i hi
    rw [inv_pow, Real.sq_sqrt (hpos i hi).le]
  rwa [hmul, hsq, hinv] at hcs

#print axioms root_sum_dvd_quotient_gap
#print axioms card_sq_le_reciprocal_load_product

end MathlibResearch.FibrePhaseMatching
