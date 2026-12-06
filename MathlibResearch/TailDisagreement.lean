module

public import Mathlib.Algebra.Ring.Int.Parity
public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases

namespace MathlibResearch.SquareBlocks

/-- Two integer squares cannot differ by two, so two such tail sites have
no common square neighbour on their left. -/
public theorem square_sub_square_ne_two (s r : ℤ) : s ^ 2 - r ^ 2 ≠ 2 := by
  intro h
  have hs := Int.sq_emod_four s
  have hr := Int.sq_emod_four r
  omega

/-- Each vertex count other than one is covered by its ordered pair count. -/
public theorem size_le_singleton_and_ordered_pairs (n : ℕ) :
    n ≤ (if n = 1 then 1 else 0) + n * (n - 1) := by
  by_cases hzero : n = 0
  · simp [hzero]
  by_cases hone : n = 1
  · simp [hone]
  have hlarge : 1 ≤ n - 1 := by omega
  simpa [hone] using Nat.mul_le_mul_left n hlarge

@[expose] public def tailPathChord {R : Type*} [Ring R] (r : R) (index : Fin 6) : R :=
  ([2, r ^ 2 + 2, 2 * r ^ 2 + 2, 2 * r - 1, (r + 1) ^ 2 - 2, 2 * r ^ 2] : List R).get index

private theorem tailPathChord_cast (r : ℤ) (index : Fin 6) :
    ((tailPathChord r index : ℤ) : ZMod 16) = tailPathChord (r : ZMod 16) index := by
  fin_cases index <;> simp [tailPathChord]

private theorem tailPathChord_zmod :
    ∀ (a k : ZMod 16) (index : Fin 6), k ^ 2 ≠ tailPathChord (4 * a + 2) index := by
  decide +kernel

/-- For every root of the form 4*a+2, all six nonconsecutive gaps in the
five-site alternating tail path are excluded by their residues modulo sixteen. -/
public theorem tail_path_six_nonsquare_chords (a k : ℤ) (index : Fin 6) :
    k ^ 2 ≠ tailPathChord (4 * a + 2) index := by
  intro h
  have hc := congrArg (fun n : ℤ => (n : ZMod 16)) h
  exact tailPathChord_zmod (a : ZMod 16) (k : ZMod 16) index (by
    simpa [tailPathChord_cast] using hc)

#print axioms square_sub_square_ne_two
#print axioms size_le_singleton_and_ordered_pairs
#print axioms tail_path_six_nonsquare_chords

end MathlibResearch.SquareBlocks
