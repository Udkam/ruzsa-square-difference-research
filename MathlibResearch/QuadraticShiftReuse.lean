module

public import MathlibResearch.Extremal
public import Mathlib.NumberTheory.Divisors
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The offset in a shift of the form t² + 1 cannot be singular on a
square-difference-free host. -/
public theorem quadratic_shift_difference_offset_ne_zero {A : Set ℤ}
    (hs : AvoidsSquares A) {a b : ℤ} (ha : a ∈ A) (hb : b ∈ A) :
    a - b - 1 ≠ 0 := by
  intro hz
  have hf : a - b = (1 : ℤ) ^ 2 := by norm_num; omega
  have hsame := hs ha hb 1 hf
  omega

/-- For a fixed nonzero offset, positive-direction quadratic-shift
witnesses inject into its positive integer divisors. -/
public theorem quadratic_shift_positive_reuse_le_divisors (rows : Finset (ℤ × ℤ))
    {offset : ℤ} (hoffset : offset ≠ 0)
    (hrows : ∀ row ∈ rows, 0 < row.1 ∧ 0 ≤ row.2 ∧ row.1 ^ 2 - row.2 ^ 2 = offset) :
    rows.card ≤ offset.natAbs.divisors.card := by
  let encode (row : ℤ × ℤ) : ℕ := (row.1 + row.2).natAbs
  have hfactor (row : ℤ × ℤ) (hr : row ∈ rows) :
      offset = (row.1 + row.2) * (row.1 - row.2) := by
    rw [← (hrows row hr).2.2]
    ring
  have hmem (row : ℤ × ℤ) (hr : row ∈ rows) :
      encode row ∈ offset.natAbs.divisors := by
    apply Nat.mem_divisors.mpr
    refine ⟨⟨(row.1 - row.2).natAbs, ?_⟩, ?_⟩
    · simpa only [encode, Int.natAbs_mul] using congrArg Int.natAbs (hfactor row hr)
    · exact fun h ↦ hoffset (Int.natAbs_eq_zero.mp h)
  have hinj : Set.InjOn encode (rows : Set (ℤ × ℤ)) := by
    rintro ⟨t, r⟩ ht ⟨u, s⟩ hu he
    obtain ⟨htp, hrp, _⟩ := hrows (t, r) ht
    obtain ⟨hup, hsp, _⟩ := hrows (u, s) hu
    change 0 < t at htp
    change 0 ≤ r at hrp
    change 0 < u at hup
    change 0 ≤ s at hsp
    have hadd₁ : 0 < t + r := by omega
    have hadd₂ : 0 < u + s := by omega
    have he₁ := congrArg (fun n : ℕ ↦ (n : ℤ)) he
    change ((t + r).natAbs : ℤ) = ((u + s).natAbs : ℤ) at he₁
    have hsum : t + r = u + s := by
      simpa only [Int.natAbs_of_nonneg hadd₁.le, Int.natAbs_of_nonneg hadd₂.le] using he₁
    have hmul := (hfactor (t, r) ht).symm.trans (hfactor (u, s) hu)
    change (t + r) * (t - r) = (u + s) * (u - s) at hmul
    rw [← hsum] at hmul
    have hdiff := mul_left_cancel₀ hadd₁.ne' hmul
    have heq₁ : t = u := by omega
    have heq₂ : r = s := by omega
    simp [heq₁, heq₂]
  exact Finset.card_le_card_of_injOn encode hmem hinj

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.quadratic_shift_difference_offset_ne_zero
#print axioms MathlibResearch.SquareBlocks.quadratic_shift_positive_reuse_le_divisors
