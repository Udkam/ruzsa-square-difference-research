module

public import MathlibResearch.SquareBlocks
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Ring

namespace MathlibResearch.CarryLanguage

/-- Residues safe from both signs of a square, including zero. -/
@[expose] public def safeEight : Finset (ZMod 8) := {2, 3, 5, 6}

public theorem safeEight_avoids : ∀ x ∈ safeEight, ∀ r : ZMod 8,
    x ≠ r ^ 2 ∧ x ≠ -(r ^ 2) := by decide +kernel

/-- Any requested difference or sum leaves a permissible first coordinate. -/
public theorem safeEight_anchors : ∀ d : ZMod 8,
    (∃ x ∈ safeEight, x + d ∈ safeEight) ∧
    (∃ x ∈ safeEight, d - x ∈ safeEight) := by decide +kernel

public theorem eight_mod_sixteen_avoids : ∀ r : ZMod 16,
    (8 : ZMod 16) ≠ r ^ 2 ∧ (8 : ZMod 16) ≠ -(r ^ 2) := by decide +kernel

/-- The low k places of a digit stream, least significant first. -/
@[expose] public def value (P : ℤ) (f : ℕ → ℤ) (k : ℕ) : ℤ :=
  ∑ i ∈ Finset.range k, P ^ i * f i

/-- The error in the multiplication rule for one transition. -/
@[expose] public def defect (P m : ℤ) (a b s : ℕ → ℤ) (i : ℕ) : ℤ :=
  b i - m * a i - s i + P * s (i + 1)

/-- Arbitrary replacement digits affect a word only through their weighted defects. -/
public theorem carry_sum (P m : ℤ) (a b s : ℕ → ℤ) (k : ℕ) :
    value P b k = m * value P a k + s 0 - P ^ k * s k +
      value P (defect P m a b s) k := by
  induction k with
  | zero => simp [value]
  | succ k ih =>
    simp only [value, Finset.sum_range_succ] at ih ⊢
    rw [ih, pow_succ]
    unfold defect
    ring

/-- Fixing the boundary carries and every nonzero defect preserves all differences
up to the same dilation, even if intermediate states depend on the path. -/
public theorem slice_difference (P m : ℤ) (a b s a' b' s' : ℕ → ℤ) (k : ℕ)
    (h₀ : s 0 = s' 0) (hₖ : s k = s' k)
    (h : ∀ i < k, defect P m a b s i = defect P m a' b' s' i) :
    value P b k - value P b' k = m * (value P a k - value P a' k) := by
  have he : value P (defect P m a b s) k = value P (defect P m a' b' s') k := by
    unfold value
    apply Finset.sum_congr rfl
    intro i hi
    rw [h i (Finset.mem_range.mp hi)]
  rw [carry_sum P m a b s k, carry_sum P m a' b' s' k, h₀, hₖ, he]
  ring

/-- A nonzero square dilation preserves and reflects integer square differences. -/
public theorem square_iff_dilated {q d : ℤ} (hq : q ≠ 0) :
    (∃ r : ℤ, q ^ 2 * d = r ^ 2) ↔ ∃ t : ℤ, d = t ^ 2 := by
  constructor
  · rintro ⟨r, hr⟩
    have hd : q ^ 2 ∣ r ^ 2 := ⟨d, hr.symm⟩
    obtain ⟨t, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hd
    rw [mul_pow] at hr
    exact ⟨t, mul_left_cancel₀ (pow_ne_zero 2 hq) hr⟩
  · rintro ⟨t, rfl⟩
    exact ⟨q * t, (mul_pow q t 2).symm⟩

/-- After fixing a low digit in a square radix, the full high fibre of an
integer square-difference-free input is an admissible set of children. -/
public theorem high_fibre_avoids {E : Set ℤ} (hE : SquareBlocks.AvoidsSquares E)
    {q : ℤ} (hq : q ≠ 0) (c : ℤ) :
    SquareBlocks.AvoidsSquares {u : ℤ | c + q ^ 2 * u ∈ E} := by
  intro x y hx hy r hr
  have he : (c + q ^ 2 * x) - (c + q ^ 2 * y) = (q * r) ^ 2 := by
    rw [show (c + q ^ 2 * x) - (c + q ^ 2 * y) = q ^ 2 * (x - y) by ring, hr, mul_pow]
  exact mul_left_cancel₀ (pow_ne_zero 2 hq) (add_left_cancel (hE hx hy (q*r) he))

/-- The small positive multiples of a prime cannot supply square differences
inside the low digit set of the progression construction. -/
public theorem prime_step_not_square {p d : ℕ} (hp : p.Prime)
    (hd : 0 < d) (hsmall : d < p) (r : ℕ) : p * d ≠ r ^ 2 := by
  intro he
  have hr : p ∣ r := hp.dvd_of_dvd_pow (show p ∣ r ^ 2 from ⟨d, he.symm⟩)
  obtain ⟨u, rfl⟩ := hr
  have hmul : p * d = p * (p * u ^ 2) := he.trans (by ring)
  have hdiv : p ∣ d := ⟨u ^ 2, Nat.eq_of_mul_eq_mul_left hp.pos hmul⟩
  exact (Nat.not_le_of_gt hsmall) (Nat.le_of_dvd hd hdiv)

/-- A square-radix word with individually permitted branches can be a square
multiple of an arbitrary consecutive index. -/
public theorem progression_word (t j : ℕ) :
    16 * (2 * t + 1) * j + t ^ 2 * (16 * j) = (4 * (t + 1)) ^ 2 * j := by ring

end MathlibResearch.CarryLanguage
