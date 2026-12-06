module

public import Mathlib.Algebra.BigOperators.Group.Finset.Defs
public import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.PhaseRotationKernel

/-- A simultaneous permutation which rotates the test vector by a scalar
of unit modulus preserves its quadratic evaluation against the kernel. -/
public theorem rotation_quadratic_eval_eq {ι R : Type*} [Fintype ι]
    [CommRing R] [StarRing R] (e : ι ≃ ι) (f : ι → R)
    (K : ι → ι → R) (phase : R) (hunit : star phase * phase = 1)
    (hphase : ∀ i, f (e i) = phase * f i) :
    (∑ i, ∑ j, star (f i) * K (e i) (e j) * f j) =
      ∑ i, ∑ j, star (f i) * K i j * f j := by
  calc
    _ = ∑ i, ∑ j, star (f (e i)) * K (e i) (e j) * f (e j) := by
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      rw [hphase, hphase, star_mul]
      calc
        _ = 1 * (star (f i) * K (e i) (e j) * f j) := by rw [one_mul]
        _ = _ := by rw [← hunit]; ring
    _ = ∑ i, ∑ j, star (f (e i)) * K (e i) j * f j := by
      apply Finset.sum_congr rfl
      intro i _
      exact Equiv.sum_comp e (fun j => star (f (e i)) * K (e i) j * f j)
    _ = _ := Equiv.sum_comp e (fun i => ∑ j, star (f i) * K i j * f j)

#print axioms rotation_quadratic_eval_eq

end MathlibResearch.PhaseRotationKernel
