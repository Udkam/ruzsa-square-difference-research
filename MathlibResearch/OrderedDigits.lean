module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Int.GCD
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.Ring

/-!
# Ordered residue classes for disjoint intervals

The index of a digit records the order of the integer intervals occupied by its
branch. Only a difference directed from the earlier to the later interval can
be a positive square. Tails may be arbitrary signed integers.
-/

namespace MathlibResearch.OrderedDigits

/-- A residue and its period describe every integer on one branch. -/
public structure Cylinder where
  residue : ℤ
  period : ℕ

/-- A common lower prefix and square place value followed by this branch. -/
public def Cylinder.point (a : Cylinder) (offset scale tail : ℤ) : ℤ :=
  offset + scale ^ 2 * (a.residue + a.period * tail)

/-- A modular obstruction to the directed difference survives arbitrary tails,
a common lower prefix, and any nonzero square place value. -/
public theorem scaled_difference_ne_square {a b : Cylinder} {q : ℕ}
    (ha : q ∣ a.period) (hb : q ∣ b.period)
    (hmod : ∀ z : ZMod q, (b.residue : ZMod q) - (a.residue : ZMod q) ≠ z ^ 2)
    {scale : ℤ} (hs : scale ≠ 0) (offset earlierTail laterTail k : ℤ) :
    b.point offset scale laterTail - a.point offset scale earlierTail ≠ k ^ 2 := by
  intro he
  let d := b.residue + b.period * laterTail - (a.residue + a.period * earlierTail)
  have hk : k ^ 2 = scale ^ 2 * d := by
    rw [← he]
    unfold Cylinder.point d
    ring
  obtain ⟨z, hz⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
    (show scale ^ 2 ∣ k ^ 2 from ⟨d, hk⟩)
  have hd : d = z ^ 2 := by
    apply mul_left_cancel₀ (pow_ne_zero 2 hs : scale ^ 2 ≠ 0)
    rw [← hk, hz, mul_pow]
  have hred := congrArg (Int.castRingHom (ZMod q)) hd
  apply hmod (z : ZMod q)
  simpa [d, (ZMod.natCast_eq_zero_iff _ _).2 ha,
    (ZMod.natCast_eq_zero_iff _ _).2 hb] using hred

/-- When the two branches occupy strictly ordered integer intervals, the
obstruction excludes the absolute difference of the actual points. -/
public theorem abs_difference_ne_square_of_order {a b : Cylinder} {q : ℕ}
    (ha : q ∣ a.period) (hb : q ∣ b.period)
    (hmod : ∀ z : ZMod q, (b.residue : ZMod q) - (a.residue : ZMod q) ≠ z ^ 2)
    {scale offset earlierTail laterTail : ℤ} (hs : scale ≠ 0)
    (horder : a.point offset scale earlierTail < b.point offset scale laterTail) (k : ℤ) :
    |b.point offset scale laterTail - a.point offset scale earlierTail| ≠ k ^ 2 := by
  rw [abs_of_pos (sub_pos.mpr horder)]
  exact scaled_difference_ne_square ha hb hmod hs _ _ _ _

/-- Ten base-sixteen digits, indexed in temporal order. -/
public def digit16 : Fin 10 → ℤ := ![0, 3, 8, 15, 6, 11, 2, 14, 5, 13]

set_option maxRecDepth 4096 in
public theorem digit16_certificate :
    ∀ i j : Fin 10, i < j → ∀ z : ZMod 16,
      (digit16 j : ZMod 16) - (digit16 i : ZMod 16) ≠ z ^ 2 := by
  decide +kernel

/-- Distinct ordered digits at the first differing place exclude squares for
any higher digits. The common lower place value is any nonzero square. -/
public theorem digit16_difference_ne_square {i j : Fin 10} (h : i < j)
    {scale : ℤ} (hs : scale ≠ 0) (offset earlierTail laterTail k : ℤ) :
    (offset + scale ^ 2 * (digit16 j + 16 * laterTail)) -
      (offset + scale ^ 2 * (digit16 i + 16 * earlierTail)) ≠ k ^ 2 :=
  scaled_difference_ne_square (a := ⟨digit16 i, 16⟩) (b := ⟨digit16 j, 16⟩)
    (q := 16) dvd_rfl dvd_rfl (digit16_certificate i j h) hs _ _ _ _

/-- Two period-four and four period-sixteen branches in temporal order. -/
public def mixed : Fin 6 → Cylinder :=
  ![⟨0, 16⟩, ⟨8, 16⟩, ⟨3, 4⟩, ⟨2, 4⟩, ⟨5, 16⟩, ⟨13, 16⟩]

/-- Each of the fifteen directed differences avoids squares modulo the gcd of
the two actual periods. -/
public theorem mixed_certificate (i j : Fin 6) (h : i < j) :
    ∀ z : ZMod ((mixed i).period.gcd (mixed j).period),
      ((mixed j).residue : ZMod _) - ((mixed i).residue : ZMod _) ≠ z ^ 2 := by
  have hgcd : ∀ i j : Fin 6, (mixed i).period.gcd (mixed j).period = 4 ∨
      (mixed i).period.gcd (mixed j).period = 16 := by decide +kernel
  rcases hgcd i j with hg | hg
  · rw [hg]
    exact (by decide +kernel : ∀ u v : Fin 6, u < v →
      (mixed u).period.gcd (mixed v).period = 4 → ∀ z : ZMod 4,
      ((mixed v).residue : ZMod 4) - ((mixed u).residue : ZMod 4) ≠ z ^ 2) i j h hg
  · rw [hg]
    exact (by decide +kernel : ∀ u v : Fin 6, u < v →
      (mixed u).period.gcd (mixed v).period = 16 → ∀ z : ZMod 16,
      ((mixed v).residue : ZMod 16) - ((mixed u).residue : ZMod 16) ≠ z ^ 2) i j h hg

/-- The first differing variable-width branch excludes a square difference
after any common square-scaled prefix and for arbitrary integer tails. -/
public theorem mixed_difference_ne_square {i j : Fin 6} (h : i < j)
    {scale : ℤ} (hs : scale ≠ 0) (offset earlierTail laterTail k : ℤ) :
    (mixed j).point offset scale laterTail - (mixed i).point offset scale earlierTail ≠ k ^ 2 :=
  scaled_difference_ne_square (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    (mixed_certificate i j h) hs _ _ _ _

end MathlibResearch.OrderedDigits
