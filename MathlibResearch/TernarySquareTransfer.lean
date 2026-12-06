module

public import MathlibResearch.ShortPeriodLift
import Mathlib.Data.ZMod.Basic

namespace MathlibResearch.SquareBlocks

/-- The ten ternary codewords of the function-field construction, embedded
in the four integer residue fields of characteristics 3, 7, 11 and 19. -/
@[expose] public def ternaryCRTSeeds : Finset ℤ :=
  {0, 78, 154, 1729, 2299, 2642, 3060, 3137, 3972, 4049}

private abbrev excludesRoot (p : ℕ) (x y : ℤ) : Prop :=
  ∀ s : ZMod p, s^2 ≠ (x : ZMod p) - (y : ZMod p)

private theorem local_certificate :
    ∀ x ∈ ternaryCRTSeeds, ∀ y ∈ ternaryCRTSeeds, x ≠ y →
      excludesRoot 3 x y ∨ excludesRoot 7 x y ∨
      excludesRoot 11 x y ∨ excludesRoot 19 x y := by decide +kernel

/-- Every nonzero ordered difference fails the square test at a prime dividing 4389. -/
public theorem ternaryCRT_separated : SeparatedMod 4389 (ternaryCRTSeeds : Set ℤ) := by
  intro x y hx hy r hr
  by_contra hne
  have local_eq (p : ℕ) (hp : (p : ℤ) ∣ 4389) :
      (r : ZMod p)^2 = (x : ZMod p) - (y : ZMod p) := by
    have he := (ZMod.intCast_zmod_eq_zero_iff_dvd (r^2-(x-y)) p).mpr (hp.trans hr)
    simpa [sub_eq_zero] using he
  rcases local_certificate x hx y hy hne with h | h | h | h
  · exact h _ (local_eq 3 (by decide))
  · exact h _ (local_eq 7 (by decide))
  · exact h _ (local_eq 11 (by decide))
  · exact h _ (local_eq 19 (by decide))

/-- The transferred code amplifies any integer seed at every number of iterations. -/
public theorem ternaryCRT_growth (j M : ℕ) :
    43890 ^ j * D M ≤ D ((4389 ^ 2) ^ j * M) := by
  have hi : (ternaryCRTSeeds : Set ℤ) ⊆ Set.Ico 0 (4389 : ℤ) := by
    change ∀ x ∈ ternaryCRTSeeds, 0 ≤ x ∧ x < 4389
    decide
  have hc : ternaryCRTSeeds.card = 10 := by decide
  have hroot : Nat.ceilRoot 2 4389 = 4389 := by decide +kernel
  have hcard : 10 * (4389 ^ 2 / 4389 : ℕ) = 43890 := by decide
  simpa only [hc, hroot, hcard] using
    shortPeriod_growth (t := 4389) (by decide) hi ternaryCRT_separated j M

end MathlibResearch.SquareBlocks
