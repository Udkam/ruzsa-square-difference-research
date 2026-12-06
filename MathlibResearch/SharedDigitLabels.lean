module

public import Mathlib.Data.Nat.Basic
import Lean.Elab.Tactic.Omega

namespace MathlibResearch.SharedDigitLabels

/-- A label encoded both in a low radix block and a high radix block can be read
independently on each side of any intermediate cut. -/
public theorem decode_shared_label {Label : Type*} {x low cut tail : ℕ} {f g : ℕ → Label}
    (hdiv : low ∣ cut) (hencode : f (x % low) = g (x / (cut * tail))) :
    f ((x % cut) % low) = g ((x / cut) / tail) := by
  simpa only [Nat.mod_mod_of_dvd x hdiv, Nat.div_div_eq_div_mul] using hencode

/-- A window of a suitable length has an endpoint between the two label blocks,
including windows with an endpoint at the edge of the full digit string. -/
public theorem one_cut_between_label_blocks {margin upper start width : ℕ}
    (hlo : margin ≤ width) (hhi : width + margin ≤ upper + 1)
    (hwindow : start + width ≤ upper + margin) :
    (margin ≤ start ∧ start ≤ upper) ∨ (margin ≤ start + width ∧ start + width ≤ upper) := by
  omega

end MathlibResearch.SharedDigitLabels
