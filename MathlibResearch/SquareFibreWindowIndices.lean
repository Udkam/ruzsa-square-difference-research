module

public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.GCD.Basic

namespace MathlibResearch.SquareBlocks

/-- Inside a coprime square-step window, the visits to one residue modulo
the square period occur at one congruence class of indices. -/
public theorem square_window_fibre_indices {root period : ℕ}
    (coprimeRoots : period.Coprime root) (start i j : ℕ) :
    (start + root ^ 2 * i ≡ start + root ^ 2 * j [MOD period ^ 2]) ↔
      (i ≡ j [MOD period ^ 2]) := by
  have coprimeSquares : (period ^ 2).Coprime (root ^ 2) :=
    (coprimeRoots.pow_left 2).pow_right 2
  constructor
  · intro occupied
    have h := Nat.ModEq.add_left_cancel' start occupied
    exact h.cancel_left_of_coprime coprimeSquares.gcd_eq_one
  · intro indices
    exact (indices.mul_left _).add_left start

/-- The quotient by the square period is injective within a window fibre. -/
public theorem square_window_fibre_same_quotient {root period : ℕ}
    (coprimeRoots : period.Coprime root) {start i j : ℕ}
    (occupied : start + root ^ 2 * i ≡ start + root ^ 2 * j [MOD period ^ 2])
    (sameQuotient : i / period ^ 2 = j / period ^ 2) : i = j := by
  have indices := (square_window_fibre_indices coprimeRoots start i j).1 occupied
  calc
    i = i % period ^ 2 + period ^ 2 * (i / period ^ 2) := (Nat.mod_add_div _ _).symm
    _ = j % period ^ 2 + period ^ 2 * (j / period ^ 2) := by
      rw [show i % period ^ 2 = j % period ^ 2 from indices, sameQuotient]
    _ = j := Nat.mod_add_div _ _

/-- Two reflected contacts with the same roots in their respective square
phase classes determine a unique old label within the product period. -/
public theorem reflected_root_pair_unique {p q x x' y y' r s : ℕ}
    (coprime : p.Coprime q) (hy : y < p ^ 2 * q ^ 2) (hy' : y' < p ^ 2 * q ^ 2)
    (first : x + y + r ^ 2 ≡ x + y' + r ^ 2 [MOD p ^ 2])
    (second : x' + y + s ^ 2 ≡ x' + y' + s ^ 2 [MOD q ^ 2]) : y = y' := by
  have firstLabel := Nat.ModEq.add_left_cancel' x (Nat.ModEq.add_right_cancel' _ first)
  have secondLabel := Nat.ModEq.add_left_cancel' x' (Nat.ModEq.add_right_cancel' _ second)
  have coprimeSquares := (coprime.pow_left 2).pow_right 2
  have productLabel := (Nat.modEq_and_modEq_iff_modEq_mul coprimeSquares).mp
    ⟨firstLabel, secondLabel⟩
  exact productLabel.eq_of_lt_of_lt hy hy'

#print axioms square_window_fibre_indices
#print axioms square_window_fibre_same_quotient
#print axioms reflected_root_pair_unique

end MathlibResearch.SquareBlocks
