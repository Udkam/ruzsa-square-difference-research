module

public import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.Order.Ring.Canonical

namespace MathlibResearch.SquareclassCodegrees

open Finset

/-- A positive gap has at most the square of its divisor count many
representations as a positive multiple of a difference of squares.
In a common-neighbour count the two roots also determine the neighbour. -/
public theorem card_le_divisors_sq (rows : Finset (ℕ × ℕ × ℕ))
    {gap : ℕ} (hg : 0 < gap)
    (hrows : ∀ r ∈ rows, r.2.2 < r.2.1 ∧ gap = r.1 * (r.2.1 ^ 2 - r.2.2 ^ 2)) :
    rows.card ≤ gap.divisors.card ^ 2 := by
  let project (r : ℕ × ℕ × ℕ) : ℕ × ℕ := (r.1, r.2.1 - r.2.2)
  have hfac (r : ℕ × ℕ × ℕ) (hr : r ∈ rows) :
      gap = r.1 * (r.2.1 - r.2.2) * (r.2.1 + r.2.2) := by
    rw [(hrows r hr).2, Nat.sq_sub_sq]
    ac_rfl
  have hmap (r : ℕ × ℕ × ℕ) (hr : r ∈ rows) :
      project r ∈ gap.divisors ×ˢ gap.divisors := by
    apply mem_product.mpr
    constructor
    · exact Nat.mem_divisors.mpr
        ⟨⟨(r.2.1 - r.2.2) * (r.2.1 + r.2.2),
          by simpa only [Nat.mul_assoc] using hfac r hr⟩, hg.ne'⟩
    · refine Nat.mem_divisors.mpr ⟨⟨r.1 * (r.2.1 + r.2.2), ?_⟩, hg.ne'⟩
      change gap = (r.2.1 - r.2.2) * (r.1 * (r.2.1 + r.2.2))
      rw [hfac r hr]
      ac_rfl
  have hinj : Set.InjOn project (rows : Set (ℕ × ℕ × ℕ)) := by
    rintro ⟨h, a, b⟩ hu ⟨k, c, d⟩ hv he
    change (h, a - b) = (k, c - d) at he
    have he₁ : h = k := congrArg Prod.fst he
    have hd : a - b = c - d := congrArg Prod.snd he
    subst k
    have ha : gap = h * (a - b) * (a + b) := hfac (h, a, b) hu
    have hb : gap = h * (c - d) * (c + d) := hfac (h, c, d) hv
    have hn : h * (a - b) ≠ 0 := by
      intro hz
      rw [hz, zero_mul] at ha
      exact hg.ne' ha
    have hsum : a + b = c + d := mul_left_cancel₀ hn (by
      simpa only [← hd] using ha.symm.trans hb)
    have hab : b < a := (hrows (h, a, b) hu).1
    have hcd : d < c := (hrows (h, c, d) hv).1
    have eac : a = c := by omega
    have ebd : b = d := by omega
    subst c
    subst d
    rfl
  simpa only [card_product, pow_two] using card_le_card_of_injOn project hmap hinj

end MathlibResearch.SquareclassCodegrees

#print axioms MathlibResearch.SquareclassCodegrees.card_le_divisors_sq
