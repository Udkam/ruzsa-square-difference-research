module

public import Mathlib.Data.Nat.Basic

namespace MathlibResearch

/-- Distinct blocks of the same parity exclude all distances below the
common block width, independently of the shared origin. -/
public theorem width_le_gap_of_same_parity_blocks
    {origin width i j x y : ℕ}
    (hij : i < j) (hparity : i % 2 = j % 2)
    (hx : x < origin + (i + 1) * width) (hy : origin + j * width ≤ y) :
    width + 1 ≤ y - x := by
  have hstep : (i + 1) + 1 ≤ j := by omega
  have hscale := Nat.mul_le_mul_right width hstep
  rw [Nat.add_mul, Nat.one_mul] at hscale
  omega

end MathlibResearch
