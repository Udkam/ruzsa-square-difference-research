module

public import Mathlib.Algebra.Order.Group.Basic
public import Mathlib.Algebra.Ring.Basic
public import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Tactic.Ring

namespace MathlibResearch.GlobalMomentMask

variable {R : Type*} [CommRing R]
variable {K : Type*}

/-- The unoccupied-site indicator in the Boolean coordinate ring. -/
public theorem complement_sq {x : R} (hx : x ^ 2 = x) : (1 - x) ^ 2 = 1 - x := by
  calc
    _ = 1 - 2 * x + x ^ 2 := by ring
    _ = _ := by rw [hx]; ring

/-- The indicator that neither endpoint of a forbidden edge is occupied. -/
public theorem edge_complement_sq {x y : R} (hx : x ^ 2 = x) (hy : y ^ 2 = y)
    (hxy : x * y = 0) : (1 - x - y) ^ 2 = 1 - x - y := by
  calc
    _ = 1 - 2 * x - 2 * y + x ^ 2 + 2 * (x * y) + y ^ 2 := by ring
    _ = _ := by rw [hx, hy, hxy]; ring

/-- For a linear idempotent `z` and a quadratic test `h`, only the square of the
degree-at-most-three test `h * z` is needed from the moment matrix. -/
public theorem localize_idempotent [Zero K] [LE K] {L : R → K} {h z : R} (hz : z ^ 2 = z)
    (hpos : 0 ≤ L ((h * z) ^ 2)) : 0 ≤ L (h ^ 2 * z) := by
  simpa only [mul_pow, hz] using hpos

/-- Capacity one on two conflicting sites has a positive quadratic localizer. -/
public theorem localize_edge_capacity [Zero K] [LE K] {L : R → K} {h x y : R}
    (hx : x ^ 2 = x) (hy : y ^ 2 = y) (hxy : x * y = 0)
    (hpos : 0 ≤ L ((h * (1 - x - y)) ^ 2)) :
    0 ≤ L (h ^ 2 * (1 - x - y)) :=
  localize_idempotent (edge_complement_sq hx hy hxy) hpos

/-- When both sites may coexist, capacity two follows from the two separate
complement squares. Additivity combines the certificates. -/
public theorem localize_two_site_capacity [AddCommMonoid K] [PartialOrder K] [IsOrderedAddMonoid K]
    {L : R →+ K} {h x y : R}
    (hx : x ^ 2 = x) (hy : y ^ 2 = y)
    (hpx : 0 ≤ L ((h * (1 - x)) ^ 2)) (hpy : 0 ≤ L ((h * (1 - y)) ^ 2)) :
    0 ≤ L (h ^ 2 * (2 - x - y)) := by
  have hx' := localize_idempotent (L := L) (complement_sq hx) hpx
  have hy' := localize_idempotent (L := L) (complement_sq hy) hpy
  calc
    0 ≤ L (h ^ 2 * (1 - x)) + L (h ^ 2 * (1 - y)) := add_nonneg hx' hy'
    _ = L (h ^ 2 * (2 - x - y)) := by rw [← map_add]; congr 1; ring

end MathlibResearch.GlobalMomentMask
