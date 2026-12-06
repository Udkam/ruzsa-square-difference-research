module

public import MathlibResearch.SquareBlocks
public import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The first integer increment of a map defined on the natural numbers. -/
@[expose] public def firstIncrement (f : ℕ → ℤ) (n : ℕ) : ℤ := f (n + 1) - f n

/-- Shifting both endpoints of a square edge by one gives a difference of squares
for the change in first increments. The identity itself requires no monotonicity. -/
public theorem square_edge_increment_difference {f : ℕ → ℤ} {n r : ℕ} {u v : ℤ}
    (hu : f (n + r ^ 2) - f n = u ^ 2)
    (hv : f (n + 1 + r ^ 2) - f (n + 1) = v ^ 2) :
    firstIncrement f (n + r ^ 2) - firstIncrement f n = (v - u) * (v + u) := by
  unfold firstIncrement
  rw [show n + r ^ 2 + 1 = n + 1 + r ^ 2 by omega]
  linear_combination hv - hu

/-- Distinct integer roots at least `r` have squares separated by at least `2*r+1`. -/
public theorem firstIncrement_eq_of_close_square_edges {f : ℕ → ℤ} {n r : ℕ} {u v : ℤ}
    (hu : f (n + r ^ 2) - f n = u ^ 2)
    (hv : f (n + 1 + r ^ 2) - f (n + 1) = v ^ 2)
    (hru : (r : ℤ) ≤ u) (hrv : (r : ℤ) ≤ v)
    (hclose : |firstIncrement f (n + r ^ 2) - firstIncrement f n| < 2 * (r : ℤ) + 1) :
    firstIncrement f (n + r ^ 2) = firstIncrement f n := by
  have hdiff := square_edge_increment_difference hu hv
  by_contra hne
  have huv : u ≠ v := by
    intro he
    rw [he, sub_self, zero_mul] at hdiff
    exact hne (sub_eq_zero.mp hdiff)
  have hsum : 2 * (r : ℤ) + 1 ≤ v + u := by
    rcases lt_or_gt_of_ne huv with h | h <;> omega
  have hsum₀ : 0 ≤ v + u := by omega
  have hdif : (1 : ℤ) ≤ |v - u| := Int.one_le_abs (sub_ne_zero.mpr huv.symm)
  have hmul : v + u ≤ |v - u| * (v + u) := by
    simpa only [one_mul] using mul_le_mul_of_nonneg_right hdif hsum₀
  rw [hdiff, abs_mul, abs_of_nonneg hsum₀] at hclose
  have hgap := hsum.trans hmul
  omega

/-- An increasing integer-valued map on the naturals expands every oriented distance. -/
public theorem le_image_difference_of_strictMono {f : ℕ → ℤ} (hf : StrictMono f) (n k : ℕ) :
    (k : ℤ) ≤ f (n + k) - f n := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hstep := hf (show n + k < n + (k + 1) by omega)
    push_cast
    omega

/-- The usual nonnegative square root of an image edge is at least the input root. -/
public theorem root_ge_of_strictMono {f : ℕ → ℤ} (hf : StrictMono f) {n r : ℕ} {u : ℤ}
    (hu₀ : 0 ≤ u) (hu : f (n + r ^ 2) - f n = u ^ 2) : (r : ℤ) ≤ u := by
  have hle := le_image_difference_of_strictMono hf n (r ^ 2)
  rw [hu] at hle
  exact (sq_le_sq₀ (show (0 : ℤ) ≤ (r : ℤ) by omega) hu₀).mp
    (by simpa only [Nat.cast_pow] using hle)

/-- Preservation of every actual undirected square edge. The positive root
also excludes collapsing an edge to a single point. -/
@[expose] public def PreservesSquareEdges (f : ℕ → ℤ) : Prop :=
  ∀ n r : ℕ, 0 < r → ∃ k : ℤ, 0 < k ∧ |f (n + r ^ 2) - f n| = k ^ 2

/-- For an increasing edge-preserving map, the closeness assumption alone
forces the two increments to agree. -/
public theorem firstIncrement_eq_of_preservesSquareEdges {f : ℕ → ℤ}
    (hf : StrictMono f) (hp : PreservesSquareEdges f) {n r : ℕ} (hr : 0 < r)
    (hclose : |firstIncrement f (n + r ^ 2) - firstIncrement f n| < 2 * (r : ℤ) + 1) :
    firstIncrement f (n + r ^ 2) = firstIncrement f n := by
  obtain ⟨u, hu₀, hu⟩ := hp n r hr
  obtain ⟨v, hv₀, hv⟩ := hp (n + 1) r hr
  rw [abs_of_nonneg (sub_nonneg.mpr (hf.monotone (by omega)))] at hu hv
  exact firstIncrement_eq_of_close_square_edges hu hv
    (root_ge_of_strictMono hf hu₀.le hu) (root_ge_of_strictMono hf hv₀.le hv) hclose

private theorem avoidsSquares_pair_of_no_edge {a b : ℤ}
    (h : ¬ ∃ k : ℤ, 0 < k ∧ |b - a| = k ^ 2) : AvoidsSquares ({a, b} : Set ℤ) := by
  intro x y hx hy k hk
  by_cases hk₀ : k = 0
  · subst k
    omega
  have habs : |k ^ 2| = |k| ^ 2 := by
    rw [abs_of_nonneg (sq_nonneg k), sq_abs]
  have hs (he : |b - a| = |k ^ 2|) : False :=
    h ⟨|k|, abs_pos.mpr hk₀, he.trans habs⟩
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
  · rfl
  · exact (hs ((abs_sub_comm _ _).trans (congrArg abs hk))).elim
  · exact (hs (congrArg abs hk)).elim
  · rfl

private theorem avoidsSquares_pullback_of_preservesSquareEdges {f : ℕ → ℤ}
    (hp : PreservesSquareEdges f) {A : Set ℤ} (hA : AvoidsSquares A) :
    AvoidsSquares ((fun n : ℕ ↦ (n : ℤ)) '' (f ⁻¹' A)) := by
  rintro _ _ ⟨m, hm, rfl⟩ ⟨n, hn, rfl⟩ k hk
  by_cases hk₀ : k = 0
  · subst k
    omega
  exfalso
  have hsq : (k.natAbs : ℤ) ^ 2 = k ^ 2 := by
    simpa only [pow_two] using Int.natAbs_mul_self' k
  change (m : ℤ) - (n : ℤ) = k ^ 2 at hk
  have hidx : m = n + k.natAbs ^ 2 := by
    exact_mod_cast (show (m : ℤ) = (n : ℤ) + (k.natAbs : ℤ) ^ 2 by rw [hsq]; omega)
  obtain ⟨u, hu₀, hu⟩ := hp n k.natAbs (Int.natAbs_pos.mpr hk₀)
  rw [← hidx] at hu
  have he : f m = f n := by
    rcases le_total (f n) (f m) with h | h
    · exact hA hm hn u ((abs_of_nonneg (sub_nonneg.mpr h)).symm.trans hu)
    · apply Eq.symm
      exact hA hn hm u (by simpa only [abs_of_nonpos (sub_nonpos.mpr h), neg_sub] using hu)
  rw [he, sub_self, abs_zero] at hu
  exact (pow_ne_zero 2 hu₀.ne') hu.symm

/-- Testing square-difference-free two-point sets suffices to recognize
edge-preservation, even if no injectivity is assumed beforehand. -/
public theorem preservesSquareEdges_iff_pullback_pairs {f : ℕ → ℤ} :
    PreservesSquareEdges f ↔
      ∀ a b : ℤ, AvoidsSquares ({a, b} : Set ℤ) →
        AvoidsSquares ((fun n : ℕ ↦ (n : ℤ)) '' (f ⁻¹' ({a, b} : Set ℤ))) := by
  refine ⟨fun hp _ _ hA ↦ avoidsSquares_pullback_of_preservesSquareEdges hp hA, ?_⟩
  intro h n r hr
  by_contra hno
  let A : Set ℤ := {f n, f (n + r ^ 2)}
  have hA : AvoidsSquares A := avoidsSquares_pair_of_no_edge hno
  have hupper : ((n + r ^ 2 : ℕ) : ℤ) ∈ (fun n : ℕ ↦ (n : ℤ)) '' (f ⁻¹' A) := by
    exact ⟨n + r ^ 2, by change f (n + r ^ 2) ∈ A; simp [A], rfl⟩
  have hlower : (n : ℤ) ∈ (fun n : ℕ ↦ (n : ℤ)) '' (f ⁻¹' A) := by
    exact ⟨n, by change f n ∈ A; simp [A], rfl⟩
  have hdiff : ((n + r ^ 2 : ℕ) : ℤ) - (n : ℤ) = (r : ℤ) ^ 2 := by
    push_cast
    ring
  have he := h _ _ hA hupper hlower (r : ℤ) hdiff
  have hrZ : (r : ℤ) ≠ 0 := by exact_mod_cast hr.ne'
  exact (pow_ne_zero 2 hrZ) (by rw [← hdiff, he, sub_self])

/-- Universal pullback of square-difference-free sets is the square-edge condition. -/
public theorem preservesSquareEdges_iff_pullback_avoidsSquares {f : ℕ → ℤ} :
    PreservesSquareEdges f ↔
      ∀ A : Set ℤ, AvoidsSquares A →
        AvoidsSquares ((fun n : ℕ ↦ (n : ℤ)) '' (f ⁻¹' A)) :=
  ⟨fun hp _ hA ↦ avoidsSquares_pullback_of_preservesSquareEdges hp hA,
    fun h ↦ preservesSquareEdges_iff_pullback_pairs.mpr (fun _ _ hA ↦ h _ hA)⟩

/-- Constant first increment implies an affine formula. -/
public theorem eq_affine_of_constant_firstIncrement {f : ℕ → ℤ} {c : ℤ}
    (h : ∀ n, firstIncrement f n = c) (n : ℕ) : f n = f 0 + c * (n : ℤ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have he : f (n + 1) - f n = c := h n
    change f (n + 1) = f 0 + c * ((n + 1 : ℕ) : ℤ)
    push_cast
    rw [mul_add, mul_one, ← add_assoc, ← ih]
    omega

/-- For an increasing edge-preserving map, a constant first increment
is necessarily a positive square slope. -/
public theorem affine_square_of_constant_firstIncrement {f : ℕ → ℤ}
    (hf : StrictMono f) (hp : PreservesSquareEdges f)
    (h : ∀ n, firstIncrement f n = firstIncrement f 0) :
    ∃ q : ℤ, 0 < q ∧ ∀ n : ℕ, f n = f 0 + q ^ 2 * (n : ℤ) := by
  obtain ⟨q, hq, he⟩ := hp 0 1 (by decide)
  change |f 1 - f 0| = q ^ 2 at he
  rw [abs_of_nonneg (sub_nonneg.mpr (hf.monotone (by decide : 0 ≤ 1)))] at he
  exact ⟨q, hq, eq_affine_of_constant_firstIncrement (fun n ↦ (h n).trans he)⟩

end MathlibResearch.SquareBlocks
