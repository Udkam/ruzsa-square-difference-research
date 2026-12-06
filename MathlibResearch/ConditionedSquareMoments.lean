module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Ring.Defs
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.NormNum.Ineq
import Mathlib.Tactic.NormNum.Prime
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.ConditionedSquareMoments

/-- Expansion of the weighted squared deviations around an arbitrary center. -/
public theorem weighted_squared_deviations_eq {ι K : Type*} [CommRing K] (s : Finset ι)
    (w f : ι → K) (m : K) :
    (∑ i ∈ s, w i * (f i - m) ^ 2) =
      (∑ i ∈ s, w i * (f i) ^ 2) - 2 * m * (∑ i ∈ s, w i * f i) +
        m ^ 2 * (∑ i ∈ s, w i) := by
  calc
    _ = ∑ i ∈ s, (w i * (f i) ^ 2 - 2 * m * (w i * f i) + m ^ 2 * w i) :=
      Finset.sum_congr rfl fun i _ => by ring
    _ = _ := by simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]

/-- Finite probability weights over a linearly ordered ring give nonnegative variance. -/
public theorem weighted_variance_nonneg {ι K : Type*} [CommRing K] [LinearOrder K]
    [IsStrictOrderedRing K] (s : Finset ι)
    (w f : ι → K) (hw : ∀ i ∈ s, 0 ≤ w i) (htotal : (∑ i ∈ s, w i) = 1) :
    0 ≤ (∑ i ∈ s, w i * (f i) ^ 2) - (∑ i ∈ s, w i * f i) ^ 2 := by
  let m : K := ∑ i ∈ s, w i * f i
  have hnonneg : 0 ≤ ∑ i ∈ s, w i * (f i - m) ^ 2 :=
    Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  rw [weighted_squared_deviations_eq, htotal] at hnonneg
  change 0 ≤ (∑ i ∈ s, w i * (f i) ^ 2) - 2 * m * m + m ^ 2 * 1 at hnonneg
  change 0 ≤ (∑ i ∈ s, w i * (f i) ^ 2) - m ^ 2
  convert hnonneg using 1
  ring

/-- The equal first and second moments of the proposed triple count cannot occur. -/
public theorem no_equal_triple_moments {ι K : Type*} [Field K] [LinearOrder K]
    [IsStrictOrderedRing K] (s : Finset ι)
    (w f : ι → K) (hw : ∀ i ∈ s, 0 ≤ w i) (htotal : (∑ i ∈ s, w i) = 1)
    (hfirst : (∑ i ∈ s, w i * f i) = 3325 / 3208)
    (hsecond : (∑ i ∈ s, w i * (f i) ^ 2) = 3325 / 3208) : False := by
  have hvariance := weighted_variance_nonneg s w f hw htotal
  rw [hfirst, hsecond] at hvariance
  have hgt : (1 : K) < 3325 / 3208 :=
    (lt_div_iff₀ (by norm_num : (0 : K) < 3208)).2 (by norm_num)
  have hpos : (0 : K) < 3325 / 3208 := zero_lt_one.trans hgt
  have hlt : (3325 / 3208 : K) < (3325 / 3208 : K) ^ 2 := by
    simpa only [mul_one, pow_two] using mul_lt_mul_of_pos_left hgt hpos
  exact (not_lt_of_ge (sub_nonneg.mp hvariance)) hlt

/-- Modulo 401, each residue class inside the stated integer interval is square-difference-free. -/
public theorem no_square_difference_mod_401 {x y r : ℕ}
    (hy : y < 401 ^ 2) (hmod : x ≡ y [MOD 401]) (hr : 0 < r)
    (hxy : y = x + r ^ 2) : False := by
  have hle : x ≤ y := by omega
  have hdvd : 401 ∣ r ^ 2 := by
    have hdiff := (Nat.modEq_iff_dvd' hle).mp hmod
    simpa [hxy] using hdiff
  have hprime : Nat.Prime 401 := by norm_num
  have hrle := Nat.le_of_dvd hr (hprime.dvd_of_dvd_pow hdvd)
  have hpow : (401 : ℕ) ^ 2 ≤ r ^ 2 := Nat.pow_le_pow_left hrle 2
  omega

/-- The first raw moment computed by the proposed table modulo 401. -/
public theorem triple_moment_401 :
    (401 : ℚ) * (Nat.choose 401 3 : ℚ) * (1 / (4 * (401 : ℚ) ^ 2)) ^ 3 *
      (401 : ℚ) ^ 3 = 3325 / 3208 := by
  have hchoose : Nat.choose 401 3 = 10666600 := by
    rw [Nat.choose_eq_descFactorial_div_factorial]
    decide
  rw [hchoose]
  norm_num

/-- With equal first and second raw moments, the reported variance is negative. -/
public theorem triple_variance_401 :
    (3325 / 3208 : ℚ) - (3325 / 3208 : ℚ) ^ 2 = -389025 / 10291264 := by
  norm_num

/-- A common conductor whose positive prime exponents are attained twice has
its square dividing the product of all the individual conductors. -/
public theorem square_dvd_product_of_repeated_factorization {ι : Type*} (s : Finset ι)
    (a : ι → ℕ) {m : ℕ} (hm : m ≠ 0) (ha : ∀ i ∈ s, a i ≠ 0)
    (hrepeat : ∀ p, 0 < m.factorization p →
      ∃ i ∈ s, ∃ j ∈ s, i ≠ j ∧ m.factorization p ≤ (a i).factorization p ∧
        m.factorization p ≤ (a j).factorization p) :
    m ^ 2 ∣ s.prod a := by
  classical
  apply (Nat.factorization_le_iff_dvd (pow_ne_zero _ hm) (Finset.prod_ne_zero_iff.mpr ha)).mp
  intro p
  rw [Nat.factorization_pow, Nat.factorization_prod_apply ha]
  simp only [two_nsmul, Finsupp.add_apply]
  by_cases hp : 0 < m.factorization p
  · obtain ⟨i, hi, j, hj, hij, hpi, hpj⟩ := hrepeat p hp
    have hsubset : ({i, j} : Finset ι) ⊆ s := by
      intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact hi
      · exact hj
    have hsum := Finset.sum_le_sum_of_subset
      (f := fun x => (a x).factorization p) hsubset
    rw [Finset.sum_pair hij] at hsum
    exact (add_le_add hpi hpj).trans hsum
  · simp [Nat.eq_zero_of_not_pos hp]

#print axioms weighted_squared_deviations_eq
#print axioms weighted_variance_nonneg
#print axioms no_equal_triple_moments
#print axioms no_square_difference_mod_401
#print axioms triple_moment_401
#print axioms triple_variance_401
#print axioms square_dvd_product_of_repeated_factorization

end MathlibResearch.ConditionedSquareMoments
