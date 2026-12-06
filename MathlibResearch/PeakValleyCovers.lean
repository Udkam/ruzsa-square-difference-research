module

public import MathlibResearch.Extremal
public import Mathlib.Data.Nat.Squarefree

namespace MathlibResearch.SquareBlocks

/-- Removing the square part of the step splits its remaining square conflicts into
independent residue classes, each with the original square-difference relation. -/
public theorem progression_square_edge_iff {q d h : ℕ} (hq : 0 < q)
    (hd : 0 < d) (free : Squarefree d) :
    (∃ r : ℕ, q^2 * (d*h) = r^2) ↔ ∃ v : ℕ, h = d * v^2 := by
  constructor
  · rintro ⟨r, hr⟩
    obtain ⟨z, rfl⟩ := (Nat.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
      (show q^2 ∣ r^2 from ⟨d*h, hr.symm⟩)
    rw [mul_pow] at hr
    have hz : d*h = z^2 := Nat.eq_of_mul_eq_mul_left (pow_pos hq _) hr
    obtain ⟨v, rfl⟩ := (free.dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp
      (show d ∣ z^2 from ⟨h, hz.symm⟩)
    refine ⟨v, Nat.eq_of_mul_eq_mul_left hd ?_⟩
    calc
      d*h = (d*v)^2 := hz
      _ = d*(d*v^2) := by ring
  · rintro ⟨v, rfl⟩
    exact ⟨q*d*v, by ring⟩

/-- Compare a weighted family of square-step fibres at an upper and a lower record.
The charge of each occupied fibre rounds up at the comparison scale. -/
public theorem peak_valley_cover {ι : Type*} [Fintype ι] {X U : ℕ}
    (hX : 0 < X) (hU : 0 < U) {s t δ : ℝ}
    (ht : 0 ≤ t) (hts : t ≤ s)
    (upper : ∀ j : ℕ, 0 < j → j ≤ X → (D j : ℝ) ≤ D X * ((j : ℝ) / X) ^ s)
    (lower : ∀ j : ℕ, 0 < j → j ≤ U → (D U : ℝ) * ((j : ℝ) / U) ^ t ≤ D j)
    (width : ι → ℕ) (weight : ι → ℝ)
    (positive : ∀ i, 0 < width i) (fits : ∀ i, width i ≤ X)
    (small : ∀ i, (width i : ℝ) / X ≤ δ) (weights : ∀ i, 0 ≤ weight i)
    {mass : ℝ} (covered : mass ≤ ∑ i, weight i * D (width i)) :
    mass * D U ≤ (D X * δ ^ (s-t)) *
      ∑ i, weight i * D ⌈(U : ℝ) * ((width i : ℝ) / X)⌉₊ := by
  have hxr : (0 : ℝ) < X := by exact_mod_cast hX
  have hur : (0 : ℝ) < U := by exact_mod_cast hU
  have per (i : ι) : (D (width i) : ℝ) * D U ≤
      (D X * δ ^ (s-t)) * D ⌈(U : ℝ) * ((width i : ℝ) / X)⌉₊ := by
    let x : ℝ := (width i : ℝ) / X
    let j := ⌈(U : ℝ) * x⌉₊
    have hx : 0 < x := div_pos (by exact_mod_cast positive i) hxr
    have hx1 : x ≤ 1 := (div_le_one hxr).mpr (by exact_mod_cast fits i)
    have hj : 0 < j := Nat.ceil_pos.mpr (mul_pos hur hx)
    have hju : j ≤ U := Nat.ceil_le.mpr (by simpa using mul_le_mul_of_nonneg_left hx1 hur.le)
    have hxj : x ≤ (j : ℝ) / U := (le_div_iff₀ hur).mpr
      (by simpa [mul_comm] using Nat.le_ceil ((U : ℝ) * x))
    have hdelta : 0 ≤ δ := hx.le.trans (small i)
    have hspl : x ^ s = x ^ (s-t) * x ^ t := by
      rw [← Real.rpow_add hx, sub_add_cancel]
    have hhi : (D (width i) : ℝ) ≤ D X * (δ ^ (s-t) * x ^ t) := by
      apply (upper _ (positive i) (fits i)).trans
      change (D X : ℝ) * x ^ s ≤ _
      rw [hspl]
      gcongr
      exact small i
    have hlo : (D U : ℝ) * x ^ t ≤ D j :=
      (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hx.le hxj ht) (by positivity)).trans
        (lower j hj hju)
    calc
      (D (width i) : ℝ) * D U ≤ (D X * (δ ^ (s-t) * x ^ t)) * D U :=
        mul_le_mul_of_nonneg_right hhi (by positivity)
      _ = (D X * δ ^ (s-t)) * (D U * x ^ t) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hlo (by positivity)
  calc
    mass * D U ≤ (∑ i, weight i * D (width i)) * D U :=
      mul_le_mul_of_nonneg_right covered (by positivity)
    _ = ∑ i, weight i * ((D (width i) : ℝ) * D U) := by
      rw [Finset.sum_mul]; simp only [mul_assoc]
    _ ≤ ∑ i, weight i * ((D X * δ ^ (s-t)) *
         D ⌈(U : ℝ) * ((width i : ℝ) / X)⌉₊) :=
      Finset.sum_le_sum fun i _ ↦ mul_le_mul_of_nonneg_left (per i) (weights i)
    _ = _ := by rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intros; ring

/-- A relative amplification bound at a high point constrains the next
low endpoint with both exponents measured above the amplification exponent. -/
public theorem downcrossing_amplification_endpoint {x y c α β γ capacity : ℝ}
    (hx : 0 < x) (hy : 0 < y)
    (amplified : c * (y / x) ^ γ * x ^ β ≤ capacity)
    (valley : capacity ≤ y ^ α) : c * x ^ (β - γ) ≤ y ^ (α - γ) := by
  have hxpower : 0 < x ^ γ := Real.rpow_pos_of_pos hx _
  have hypower : 0 < y ^ γ := Real.rpow_pos_of_pos hy _
  calc
    c * x ^ (β - γ) = (c * (y / x) ^ γ * x ^ β) / y ^ γ := by
      rw [Real.rpow_sub hx, Real.div_rpow hy.le hx.le]
      field_simp [hxpower.ne', hypower.ne']
    _ ≤ y ^ α / y ^ γ := div_le_div_of_nonneg_right (amplified.trans valley) hypower.le
    _ = y ^ (α - γ) := (Real.rpow_sub hy _ _).symm

/-- A monotone penalty with controlled relative growth costs at most its
exponent, in addition to the fixed power tilt. -/
public theorem tilted_profile_amplification {x y c dₓ dᵧ gₓ gᵧ rate τ η : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hgₓ : 0 < gₓ) (hgᵧ : 0 < gᵧ)
    (hc : 0 ≤ c) (hdₓ : 0 ≤ dₓ)
    (hamplify : c * (y / x) ^ rate * dₓ ≤ dᵧ)
    (hpenalty : gᵧ ≤ (y / x) ^ η * gₓ) :
    c * (y / x) ^ (rate - τ - η) * (dₓ / (x ^ τ * gₓ)) ≤ dᵧ / (y ^ τ * gᵧ) := by
  have hr : 0 < y / x := div_pos hy hx
  have hprod : 0 < x ^ τ * gₓ := mul_pos (Real.rpow_pos_of_pos hx _) hgₓ
  have hyprod : 0 < y ^ τ * gᵧ := mul_pos (Real.rpow_pos_of_pos hy _) hgᵧ
  have hyfactor : y = (y / x) * x := (div_mul_cancel₀ y hx.ne').symm
  have hpow : y ^ τ = (y / x) ^ τ * x ^ τ := by
    calc
      y ^ τ = ((y / x) * x) ^ τ := congrArg (fun z : ℝ ↦ z ^ τ) hyfactor
      _ = _ := Real.mul_rpow hr.le hx.le
  have hcombine : (y / x) ^ (rate - τ - η) * (y / x) ^ τ * (y / x) ^ η =
      (y / x) ^ rate := by
    rw [← Real.rpow_add hr, ← Real.rpow_add hr]
    congr 1
    ring
  apply (le_div_iff₀ hyprod).mpr
  have hn : 0 ≤ c * (y / x) ^ (rate - τ - η) * (dₓ / (x ^ τ * gₓ)) := by positivity
  calc
    _ ≤ c * (y / x) ^ (rate - τ - η) * (dₓ / (x ^ τ * gₓ)) *
        (y ^ τ * ((y / x) ^ η * gₓ)) :=
      mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left hpenalty (Real.rpow_nonneg hy.le _)) hn
    _ = c * ((y / x) ^ (rate - τ - η) * (y / x) ^ τ * (y / x) ^ η) * dₓ := by
      rw [hpow]
      field_simp [hprod.ne']
    _ ≤ _ := by simpa only [hcombine] using hamplify

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.peak_valley_cover
#print axioms MathlibResearch.SquareBlocks.progression_square_edge_iff
#print axioms MathlibResearch.SquareBlocks.tilted_profile_amplification
