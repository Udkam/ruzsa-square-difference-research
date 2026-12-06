module

public import Mathlib.Algebra.Ring.Defs

import Mathlib.Tactic.Ring

namespace MathlibResearch

/-- The square of a sum in any commutative semiring. -/
public theorem add_sq_expand {R : Type*} [CommSemiring R] (a b : R) :
    (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  ring

end MathlibResearch
