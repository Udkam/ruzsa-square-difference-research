module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Push

namespace MathlibResearch.HeightPhaseBias

/-- The lifted phase differs from a physical rational character by the
displayed small phase and an integer contribution from the circular cut. -/
public theorem lifted_rotation_phase {m : ℤ} (hm : m ≠ 0)
    (a s u j : ℤ) (θ : ℝ) :
    let θ₀ : ℝ := 2 * (m : ℝ) / 5 - (j : ℝ)
    let a' : ℤ := (a + s) % m
    (j : ℝ) * (a : ℝ) / (m : ℝ) + θ * (u : ℝ) =
      -(j : ℝ) * (s : ℝ) / (m : ℝ) +
        2 * ((m : ℝ) * (u : ℝ) + (a' : ℝ)) / 5 +
        (θ - θ₀) * (u : ℝ) - θ₀ * (a' : ℝ) / (m : ℝ) +
        (j : ℝ) * ((((a + s) / m : ℤ) : ℝ) - (u : ℝ)) := by
  dsimp only
  have hmR : (m : ℝ) ≠ 0 := by exact_mod_cast hm
  have hqr :
      (((a + s) % m : ℤ) : ℝ) + (m : ℝ) * (((a + s) / m : ℤ) : ℝ) =
        (a : ℝ) + (s : ℝ) := by
    exact_mod_cast Int.emod_add_mul_ediv (a + s) m
  field_simp [hmR]
  linear_combination -5 * (j : ℝ) * hqr

#print axioms lifted_rotation_phase

end MathlibResearch.HeightPhaseBias
