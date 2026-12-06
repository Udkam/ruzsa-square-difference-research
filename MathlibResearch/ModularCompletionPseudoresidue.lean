module

public import Mathlib.NumberTheory.LegendreSymbol.Basic

namespace MathlibResearch

/-- Two units with the same Legendre symbol have a square product. -/
public theorem isSquare_of_same_legendre_symbol {p : ℕ} [Fact p.Prime]
    {a b : ℤ} (ha : (a : ZMod p) ≠ 0) (hb : (b : ZMod p) ≠ 0)
    (hs : legendreSym p a = legendreSym p b) : IsSquare ((a * b : ℤ) : ZMod p) := by
  have hcast : ((a * b : ℤ) : ZMod p) ≠ 0 := by
    push_cast
    exact mul_ne_zero ha hb
  apply (legendreSym.eq_one_iff p hcast).mp
  rw [legendreSym.mul, ← hs, ← pow_two]
  exact legendreSym.sq_one p ha

/-- Two odd integers in the same class modulo eight have product one there. -/
public theorem mod_eight_product_of_same_mod_eight {a b : ℤ}
    (ha : a % 2 = 1) (hab : a % 8 = b % 8) : (a * b) % 8 = 1 := by
  have hcases : a % 8 = 1 ∨ a % 8 = 3 ∨ a % 8 = 5 ∨ a % 8 = 7 := by
    omega
  rw [Int.mul_emod, ← hab]
  rcases hcases with h | h | h | h <;> norm_num [h]

end MathlibResearch
