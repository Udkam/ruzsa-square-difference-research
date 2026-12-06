module

public import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

namespace MathlibResearch

/-- A nonsquare superadditive rank-span function with a value `4 * s`
must skip two consecutive square barriers at the indicated larger ranks. -/
public theorem rank_span_skips_two_squares (span : ℕ → ℕ)
    (superadditive : ∀ a b, span a + span b ≤ span (a + b))
    (nonsquare : ∀ k > 0, ∀ r : ℕ, span k ≠ r ^ 2)
    {k s : ℕ} (hk : 0 < k) (hs : 0 < s) (atRank : span k = 4 * s) :
    s * (4 * s) + 1 ≤ span (k * s) ∧
      (s + 1) * (4 * s) + 2 ≤ span (k * (s + 1)) := by
  have repeated (n : ℕ) : n * span k ≤ span (k * n) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.succ_mul, Nat.mul_succ]
      exact (Nat.add_le_add_right ih _).trans (superadditive (k * n) k)
  have square₁ : (2 * s) ^ 2 = s * (4 * s) := by ring
  have firstNot := nonsquare (k * s) (Nat.mul_pos hk hs) (2 * s)
  rw [square₁] at firstNot
  have firstWeak := repeated s
  rw [atRank] at firstWeak
  have first : s * (4 * s) + 1 ≤ span (k * s) := by omega
  have nextWeak := (Nat.add_le_add_right first (span k)).trans (superadditive (k * s) k)
  rw [atRank, ← Nat.mul_succ] at nextWeak
  change s * (4 * s) + 1 + 4 * s ≤ span (k * (s + 1)) at nextWeak
  have secondWeak : (s + 1) * (4 * s) + 1 ≤ span (k * (s + 1)) := by
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have square₂ : (2 * s + 1) ^ 2 = (s + 1) * (4 * s) + 1 := by ring
  have secondNot := nonsquare (k * (s + 1)) (Nat.mul_pos hk (Nat.succ_pos s)) (2 * s + 1)
  rw [square₂] at secondNot
  exact ⟨first, by omega⟩

end MathlibResearch
