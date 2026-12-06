module

public import Mathlib.Data.Nat.Basic

namespace MathlibResearch

/-- A linear family of triples uses three different pairs per triple.
The pair budget within at most seven old vertices rules out a gain. -/
public theorem linear_triple_count_le_small_coalition {sites triples : ℕ}
    (hsmall : sites ≤ 7) (hpair : 6 * triples ≤ sites * (sites - 1)) :
    triples ≤ sites := by
  have hbound : sites - 1 ≤ 6 := by omega
  have hproduct := Nat.mul_le_mul_left sites hbound
  omega

end MathlibResearch
