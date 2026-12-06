module

public import Mathlib.Data.Int.ModEq
import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith

namespace MathlibResearch.SquareBlocks

/-- A sufficiently wide one-sided interval realizes every root residue
class, even when the base point is prescribed. The same length criterion
on a left interval follows by reflection. -/
public theorem square_residue_hit_in_wide_right_interval
    {x lo hi q R : ℤ} (z : ℤ)
    (hlo : x ≤ lo) (hR : 0 ≤ R) (hq : 0 < q)
    (hhi : hi ≤ x + R ^ 2) (hwide : 2 * R * q < hi - lo) :
    ∃ r : ℤ, 0 < r ∧ lo ≤ x + r ^ 2 ∧ x + r ^ 2 < hi ∧
      r ≡ z [ZMOD q] := by
  let n := (lo - x).toNat
  let u : ℤ := n.sqrt
  have hn : (n : ℤ) = lo - x := Int.toNat_of_nonneg (sub_nonneg.mpr hlo)
  have hu : 0 ≤ u := by
    dsimp [u]
    exact Int.natCast_nonneg _
  have huLo : u ^ 2 ≤ lo - x := by
    rw [← hn]
    dsimp [u]
    exact_mod_cast Nat.sqrt_le' n
  have huHi : lo - x < (u + 1) ^ 2 := by
    rw [← hn]
    dsimp [u]
    exact_mod_cast Nat.lt_succ_sqrt' n
  have hwidthBound : 2 * R * q < R ^ 2 - u ^ 2 := by linarith
  have huR : u ≤ R := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (show 0 < u + R by omega),
      mul_nonneg (show 0 ≤ 2 * R by omega) hq.le]
  have hcap : u + q ≤ R := by
    by_contra! h
    have hlen : R - u ≤ q := by omega
    have hupper : (R - u) * (R + u) ≤ q * (2 * R) :=
      mul_le_mul hlen (by omega) (by omega) hq.le
    nlinarith
  let r := u + 1 + (z - (u + 1)) % q
  have hrLow : u + 1 ≤ r := by
    dsimp [r]
    linarith [Int.emod_nonneg (z - (u + 1)) hq.ne']
  have hrHigh : r ≤ u + q := by
    dsimp [r]
    have := Int.emod_lt_of_pos (z - (u + 1)) hq
    omega
  have hsqLower : (u + 1) ^ 2 ≤ r ^ 2 := by
    nlinarith [mul_nonneg (show 0 ≤ r - (u + 1) by omega)
      (show 0 ≤ r + (u + 1) by omega)]
  have hsqUpper : r ^ 2 - u ^ 2 ≤ q * (2 * R) := by
    have hupper : (r - u) * (r + u) ≤ q * (2 * R) :=
      mul_le_mul (by omega) (by omega) (by omega) hq.le
    nlinarith
  have hmod : r ≡ z [ZMOD q] := by
    change r % q = z % q
    dsimp [r]
    rw [Int.add_emod, Int.emod_emod, ← Int.add_emod]
    congr 1
    omega
  refine ⟨r, by omega, by linarith, ?_, hmod⟩
  linarith

/-- For this range of widths, a modular square from the prescribed base point
is enough to produce a positive square displacement in the window. -/
public theorem square_contact_residue_iff_of_wide_right_interval
    {x lo hi q R c : ℤ}
    (hlo : x ≤ lo) (hR : 0 ≤ R) (hq : 0 < q)
    (hhi : hi ≤ x + R ^ 2) (hwide : 2 * R * q < hi - lo) :
    (∃ r : ℤ, 0 < r ∧ lo ≤ x + r ^ 2 ∧ x + r ^ 2 < hi ∧
        x + r ^ 2 ≡ c [ZMOD q]) ↔
      ∃ z : ℤ, x + z ^ 2 ≡ c [ZMOD q] := by
  constructor
  · rintro ⟨r, _, _, _, hr⟩
    exact ⟨r, hr⟩
  · rintro ⟨z, hz⟩
    obtain ⟨r, hr, hleft, hright, hmod⟩ :=
      square_residue_hit_in_wide_right_interval z hlo hR hq hhi hwide
    exact ⟨r, hr, hleft, hright, ((hmod.pow 2).add_left x).trans hz⟩

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.square_residue_hit_in_wide_right_interval
#print axioms MathlibResearch.SquareBlocks.square_contact_residue_iff_of_wide_right_interval
