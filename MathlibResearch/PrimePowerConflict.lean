module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Even
import Mathlib.Tactic.Abel

namespace MathlibResearch.PrimePowerConflict

/-- A square modulo a larger modulus remains a square after reduction. -/
public theorem isSquare_intCast_of_dvd {m n : ℕ} (hmn : m ∣ n) {d : ℤ}
    (h : IsSquare (d : ZMod n)) : IsSquare (d : ZMod m) := by
  obtain ⟨r, hr⟩ := h
  let f := ZMod.castHom hmn (ZMod m)
  refine ⟨f r, ?_⟩
  simpa only [map_intCast, map_mul] using congrArg f hr

/-- The zero-depth test has weight one; positive depths double the
indicator of a square residue. -/
public noncomputable def squareWeight (p level : ℕ) (d : ℤ) : ℤ :=
  if level = 0 then 1 else
    haveI : Decidable (IsSquare (d : ZMod (p ^ level))) := Classical.propDecidable _
    if IsSquare (d : ZMod (p ^ level)) then 2 else 0

/-- After the first level, a prime-power step can only remove passing
residues. The increment is zero or minus two. -/
public theorem squareWeight_succ_sub_eq {p a : ℕ} (ha : 0 < a) (d : ℤ) :
    (squareWeight p (a + 1) d - squareWeight p a d = 0) ∨
      (squareWeight p (a + 1) d - squareWeight p a d = -2) := by
  classical
  have hdvd : p ^ a ∣ p ^ (a + 1) := ⟨p, by rw [pow_succ]⟩
  by_cases hnext : IsSquare (d : ZMod (p ^ (a + 1)))
  · have h := isSquare_intCast_of_dvd hdvd hnext
    simp [squareWeight, ha.ne', h, hnext]
  · by_cases h : IsSquare (d : ZMod (p ^ a))
    · simp [squareWeight, ha.ne', h, hnext]
    · simp [squareWeight, ha.ne', h, hnext]

/-- The weight is the constant term plus the sum of increments up to
the shared depth of the two labels. -/
public theorem sum_squareWeight_increments (p a : ℕ) (d : ℤ) :
    1 + (∑ i ∈ Finset.range a, (squareWeight p (i + 1) d - squareWeight p i d)) =
      squareWeight p a d := by
  induction a with
  | zero => simp [squareWeight]
  | succ a ih =>
    rw [Finset.sum_range_succ, ← add_assoc, ih]
    abel

end MathlibResearch.PrimePowerConflict

#print axioms MathlibResearch.PrimePowerConflict.squareWeight_succ_sub_eq
#print axioms MathlibResearch.PrimePowerConflict.sum_squareWeight_increments
