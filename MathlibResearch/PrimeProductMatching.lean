module

public import Mathlib.NumberTheory.LegendreSymbol.Basic

/-!
# Uniqueness of a signed square root in the lower half of a prime residue system

For a prime equal to three modulo four, a nonzero residue and its negative
cannot both be squares. Of the two roots with the same square, at most one
has its natural representative in the lower half.
-/

namespace MathlibResearch.SquareDifference

variable {r : ℕ} [Fact r.Prime]

/-- Opposite orientations of a nonzero residue cannot both have a square root. -/
public theorem not_both_signed_square_roots (hr : r % 4 = 3) {u : ZMod r}
    (hu : u ≠ 0) {x y : ZMod r} (hx : x ^ 2 = u) (hy : y ^ 2 = -u) : False := by
  have hne : x ≠ 0 := fun h ↦ hu (by simpa [h] using hx.symm)
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_sq' hne (hy.trans (congrArg Neg.neg hx).symm) hr

/-- Two natural representatives below the real midpoint with the same square agree. -/
public theorem eq_of_small_roots_sq_eq {t t' : ℕ} (ht : 2 * t < r) (ht' : 2 * t' < r)
    (h : (t : ZMod r) ^ 2 = (t' : ZMod r) ^ 2) : t = t' := by
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp h with he | he
  · simpa only [ZMod.val_natCast_of_lt (show t < r by omega),
      ZMod.val_natCast_of_lt (show t' < r by omega)] using congrArg ZMod.val he
  · have hzero : ((t + t' : ℕ) : ZMod r) = 0 := by
      rw [Nat.cast_add, he, neg_add_cancel]
    have hsum := Nat.eq_zero_of_dvd_of_lt ((ZMod.natCast_eq_zero_iff _ _).mp hzero)
      (show t + t' < r by omega)
    omega

/-- A nonzero residue has at most one pair consisting of a sign and a small
natural root. The bounds use twice the root to include `(r - 1) / 2`. -/
public theorem small_signed_square_root_unique (hr : r % 4 = 3) {u : ZMod r}
    (hu : u ≠ 0) {t t' : ℕ} (ht : 2 * t < r) (ht' : 2 * t' < r)
    {σ σ' : ZMod r} (hσ : σ = 1 ∨ σ = -1) (hσ' : σ' = 1 ∨ σ' = -1)
    (hx : (t : ZMod r) ^ 2 = σ * u) (hy : (t' : ZMod r) ^ 2 = σ' * u) :
    t = t' ∧ σ = σ' := by
  have hsign : σ = σ' := by
    rcases hσ with rfl | rfl <;> rcases hσ' with rfl | rfl
    · rfl
    · exact (not_both_signed_square_roots hr hu (by simpa using hx) (by simpa using hy)).elim
    · exact (not_both_signed_square_roots hr hu (by simpa using hy) (by simpa using hx)).elim
    · rfl
  exact ⟨eq_of_small_roots_sq_eq ht ht' (hx.trans (hsign ▸ hy).symm), hsign⟩

end MathlibResearch.SquareDifference
