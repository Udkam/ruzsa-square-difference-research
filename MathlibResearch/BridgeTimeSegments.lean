module

public import Mathlib.Data.Nat.Basic

namespace MathlibResearch

/-- Two traversal times divide a walk into a prefix, a gap and a suffix.
With enough padding, at least one of them can be used for mixing. -/
public theorem bridge_has_long_segment {steps first second padding : ℕ}
    (hfirst : 1 ≤ first) (hordered : first < second) (hlast : second ≤ steps)
    (hsteps : 3 * padding + 2 ≤ steps) :
    padding ≤ first - 1 ∨ padding ≤ second - first - 1 ∨ padding ≤ steps - second := by
  omega

end MathlibResearch
