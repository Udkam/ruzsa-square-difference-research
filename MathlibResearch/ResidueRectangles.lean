module

public import Mathlib.RingTheory.Coprime.Lemmas
public import Mathlib.Order.Interval.Set.Defs
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- If s is not divisible by p, a square of a multiple of p differs from
the square of s by at least s. -/
public theorem square_multiple_distance_ge {p s a : ℕ} (h : ¬p ∣ s) :
    s ≤ ((s : ℤ) ^ 2 - (p : ℤ) ^ 2 * (a : ℤ) ^ 2).natAbs := by
  have hne : (s : ℤ) - (p : ℤ) * (a : ℤ) ≠ 0 := by
    intro hz
    apply h
    refine ⟨a, ?_⟩
    exact_mod_cast sub_eq_zero.mp hz
  have hpos : 1 ≤ ((s : ℤ) - (p : ℤ) * (a : ℤ)).natAbs := by
    exact Nat.one_le_iff_ne_zero.mpr (fun hz => hne (Int.natAbs_eq_zero.mp hz))
  have hsum : ((s : ℤ) + (p : ℤ) * (a : ℤ)).natAbs = s + p * a := by
    have hcast : ((s + p * a : ℕ) : ℤ) = (s : ℤ) + (p : ℤ) * (a : ℤ) := by
      push_cast
      rfl
    rw [← hcast]
    rfl
  rw [show (s : ℤ) ^ 2 - (p : ℤ) ^ 2 * (a : ℤ) ^ 2 =
      ((s : ℤ) - (p : ℤ) * (a : ℤ)) * ((s : ℤ) + (p : ℤ) * (a : ℤ)) by ring,
      Int.natAbs_mul, hsum]
  calc
    s ≤ s + p * a := Nat.le_add_right _ _
    _ = 1 * (s + p * a) := by simp
    _ ≤ _ := Nat.mul_le_mul_right _ hpos

#print axioms square_multiple_distance_ge

/-- A signed four-point difference in an interval cannot wrap around the product modulus. -/
public theorem residueRectangle_noWrap {N P Q a b c d : ℤ}
    (ha : a ∈ Set.Ico 0 N) (hb : b ∈ Set.Ico 0 N)
    (hc : c ∈ Set.Ico 0 N) (hd : d ∈ Set.Ico 0 N)
    (hPQ : IsCoprime P Q) (hsize : 2 * (N - 1) < P * Q)
    (hP : P ∣ a + d - b - c) (hQ : Q ∣ a + d - b - c) :
    a + d = b + c := by
  obtain ⟨ha₀, ha₁⟩ := ha
  obtain ⟨hb₀, hb₁⟩ := hb
  obtain ⟨hc₀, hc₁⟩ := hc
  obtain ⟨hd₀, hd₁⟩ := hd
  have hdiv := hPQ.mul_dvd hP hQ
  rcases le_total 0 (a + d - b - c) with h | h
  · have := Int.eq_zero_of_dvd_of_nonneg_of_lt h (by omega) hdiv
    omega
  · have := Int.eq_zero_of_dvd_of_nonneg_of_lt (by omega : 0 ≤ -(a + d - b - c))
      (by omega) (dvd_neg.mpr hdiv)
    omega

/-- A modular rectangle with horizontal step divisible by P and vertical step
divisible by Q has the same signed step on each pair of opposite sides. -/
public theorem residueRectangle_eq_grid {N P Q a b c d : ℤ}
    (ha : a ∈ Set.Ico 0 N) (hb : b ∈ Set.Ico 0 N)
    (hc : c ∈ Set.Ico 0 N) (hd : d ∈ Set.Ico 0 N)
    (hPQ : IsCoprime P Q) (hsize : 2 * (N - 1) < P * Q)
    (hab : P ∣ b-a) (hcd : P ∣ d-c) (hac : Q ∣ c-a) (hbd : Q ∣ d-b) :
    ∃ u v : ℤ, b = a + P*u ∧ c = a + Q*v ∧ d = a + P*u + Q*v := by
  have hP : P ∣ a + d - b - c := by
    rw [show a + d - b - c = (d-c)-(b-a) by omega]
    exact dvd_sub hcd hab
  have hQ : Q ∣ a + d - b - c := by
    rw [show a + d - b - c = (d-b)-(c-a) by omega]
    exact dvd_sub hbd hac
  have hsum := residueRectangle_noWrap ha hb hc hd hPQ hsize hP hQ
  obtain ⟨u,hu⟩ := hab
  obtain ⟨v,hv⟩ := hac
  exact ⟨u, v, by omega, by omega, by omega⟩

/-- If all left endpoints have one Q-residue, all right endpoints have one
Q-residue, and each pair has equal P-residues, all pairs are the same translate. -/
public theorem commonParents_eq_translate {ι : Type*} (i₀ : ι) {N P Q : ℤ}
    (left right : ι → ℤ) (hl : ∀ i, left i ∈ Set.Ico 0 N)
    (hr : ∀ i, right i ∈ Set.Ico 0 N)
    (hPQ : IsCoprime P Q) (hsize : 2 * (N - 1) < P * Q)
    (hp : ∀ i, P ∣ right i - left i)
    (hql : ∀ i, Q ∣ left i - left i₀) (hqr : ∀ i, Q ∣ right i - right i₀) :
    ∃ u : ℤ, ∀ i, right i = left i + P*u := by
  obtain ⟨u,hu⟩ := hp i₀
  refine ⟨u, fun i ↦ ?_⟩
  obtain ⟨u',v,h₁,h₂,h₃⟩ := residueRectangle_eq_grid
    (hl i₀) (hr i₀) (hl i) (hr i) hPQ hsize (hp i₀) (hp i) (hql i) (hqr i)
  omega

/-- Exchange endpoints and labels when the label list depends on each endpoint.
The pool only needs to contain the labels shared by at least one pair. -/
public theorem sum_common_labels {α β δ G : Type*} [DecidableEq δ] [AddCommMonoid G]
    (X : Finset α) (Y : Finset β) (pool : Finset δ) (L : α → Finset δ) (R : β → Finset δ)
    (cover : ∀ x ∈ X, ∀ y ∈ Y, L x ∩ R y ⊆ pool) (w : δ → α → β → G) :
    (∑ x ∈ X, ∑ y ∈ Y, ∑ d ∈ L x ∩ R y, w d x y) =
      ∑ d ∈ pool, ∑ x ∈ X with d ∈ L x, ∑ y ∈ Y with d ∈ R y, w d x y := by
  let term := fun d x y ↦ if d ∈ L x ∧ d ∈ R y then w d x y else 0
  calc
    _ = ∑ x ∈ X, ∑ y ∈ Y, ∑ d ∈ pool, term d x y := by
      refine Finset.sum_congr rfl fun x hx ↦ Finset.sum_congr rfl fun y hy ↦ ?_
      have he : pool.filter (fun d ↦ d ∈ L x ∧ d ∈ R y) = L x ∩ R y := by
        ext d
        simp only [Finset.mem_filter, Finset.mem_inter]
        exact ⟨And.right, fun h ↦ ⟨cover x hx y hy (Finset.mem_inter.mpr h), h⟩⟩
      rw [← he, Finset.sum_filter]
    _ = ∑ d ∈ pool, ∑ x ∈ X, ∑ y ∈ Y, term d x y := by
      simp_rw [Finset.sum_comm (s := Y) (t := pool)]
      exact Finset.sum_comm
    _ = _ := by
      refine Finset.sum_congr rfl fun d _ ↦ ?_
      rw [Finset.sum_filter]
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      by_cases hx : d ∈ L x <;> simp [term, hx, Finset.sum_filter]

/-- Weighted Cauchy–Schwarz after collecting the two endpoint sums for each shared
label. The endpoint weights may be signed; only the label weight is nonnegative. -/
public theorem common_labels_weighted_cauchy {α β δ K : Type*} [DecidableEq δ]
    [CommSemiring K] [LinearOrder K] [IsStrictOrderedRing K] [ExistsAddOfLE K]
    (X : Finset α) (Y : Finset β) (pool : Finset δ) (L : α → Finset δ) (R : β → Finset δ)
    (cover : ∀ x ∈ X, ∀ y ∈ Y, L x ∩ R y ⊆ pool)
    (f : δ → K) (hf : ∀ d ∈ pool, 0 ≤ f d) (u : δ → α → K) (v : δ → β → K) :
    (∑ x ∈ X, ∑ y ∈ Y, ∑ d ∈ L x ∩ R y, f d * u d x * v d y)^2 ≤
      (∑ d ∈ pool, f d * (∑ x ∈ X with d ∈ L x, u d x)^2) *
        ∑ d ∈ pool, f d * (∑ y ∈ Y with d ∈ R y, v d y)^2 := by
  let U := fun d ↦ ∑ x ∈ X with d ∈ L x, u d x
  let V := fun d ↦ ∑ y ∈ Y with d ∈ R y, v d y
  have factor : (∑ x ∈ X, ∑ y ∈ Y, ∑ d ∈ L x ∩ R y, f d * u d x * v d y) =
      ∑ d ∈ pool, f d * U d * V d := by
    rw [sum_common_labels X Y pool L R cover (fun d x y ↦ f d * u d x * v d y)]
    refine Finset.sum_congr rfl fun d _ ↦ ?_
    calc
      _ = ∑ x ∈ X with d ∈ L x, (f d * u d x) * V d := by
        exact Finset.sum_congr rfl fun x _ ↦ (Finset.mul_sum ..).symm
      _ = (∑ x ∈ X with d ∈ L x, f d * u d x) * V d := (Finset.sum_mul ..).symm
      _ = _ := congrArg (fun a ↦ a * V d) (Finset.mul_sum _ (u d) (f d)).symm
  rw [factor]
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul pool
    (f := fun d ↦ f d * U d ^ 2) (g := fun d ↦ f d * V d ^ 2)
  · exact fun d hd ↦ mul_nonneg (hf d hd) (sq_nonneg _)
  · exact fun d hd ↦ mul_nonneg (hf d hd) (sq_nonneg _)
  · exact fun d _ ↦ le_of_eq (by ring)

/-- Charge a label once per endpoint bearing it, equivalently summing the
charges on the actual list of each endpoint. -/
public theorem sum_labelWeight_mul_card {α δ : Type*} [DecidableEq δ]
    (X : Finset α) (pool : Finset δ) (L : α → Finset δ) (f : δ → ℝ) :
    (∑ d ∈ pool, f d * ((X.filter (fun x ↦ d ∈ L x)).card : ℝ)) =
      ∑ x ∈ X, ∑ d ∈ L x ∩ pool, f d := by
  calc
    _ = ∑ d ∈ pool, ∑ x ∈ X with d ∈ L x, f d := by simp [mul_comm]
    _ = ∑ x ∈ X, ∑ d ∈ pool with d ∈ L x, f d := by
      simp_rw [Finset.sum_filter]
      exact Finset.sum_comm
    _ = _ := by
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      have he : pool.filter (fun d ↦ d ∈ L x) = L x ∩ pool := by
        ext d
        simp [and_comm]
      rw [he]

/-- Each label contributes the geometric mean of its two endpoint counts;
its total is controlled by the two point-by-point list budgets. -/
public theorem endpointLabelBudget_sqrt {α β δ : Type*} [DecidableEq δ]
    (X : Finset α) (Y : Finset β) (pool : Finset δ) (L : α → Finset δ) (R : β → Finset δ)
    (f : δ → ℝ) (hf : ∀ d ∈ pool, 0 ≤ f d) :
    (∑ d ∈ pool, f d * Real.sqrt
      (((X.filter (fun x ↦ d ∈ L x)).card : ℝ) * ((Y.filter (fun y ↦ d ∈ R y)).card : ℝ))) ≤
      Real.sqrt ((∑ x ∈ X, ∑ d ∈ L x ∩ pool, f d) * ∑ y ∈ Y, ∑ d ∈ R y ∩ pool, f d) := by
  rw [← sum_labelWeight_mul_card X pool L f, ← sum_labelWeight_mul_card Y pool R f]
  apply Real.le_sqrt_of_sq_le
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul pool
  · exact fun d hd ↦ mul_nonneg (hf d hd) (Nat.cast_nonneg _)
  · exact fun d hd ↦ mul_nonneg (hf d hd) (Nat.cast_nonneg _)
  · intro d _
    rw [mul_pow, Real.sq_sqrt (by positivity)]
    exact le_of_eq (by ring)

end MathlibResearch.SquareBlocks
