module

public import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Convert
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.AffineRowCollision

/-- Every arithmetic progression with index range from zero to `2 * Q` hits at most
two distinct indices. Signed nonzero steps allow either orientation. -/
public def ShortTripleFree (A : Set ℤ) (Q : ℤ) : Prop :=
  ∀ a h : ℤ, h ≠ 0 → ∀ i j k : ℤ,
    i ∈ Set.Icc 0 (2 * Q) → j ∈ Set.Icc 0 (2 * Q) → k ∈ Set.Icc 0 (2 * Q) →
    a + h * i ∈ A → a + h * j ∈ A → a + h * k ∈ A → i = j ∨ j = k ∨ i = k

/-- Complete rows with positive slopes `d*u,d*v` cannot meet on a short-triple-free
host when `u,v ≤ Q`. The common integer factor `d` is unrestricted apart from nonzero. -/
public theorem distinct_rows_disjoint {A S : Set ℤ} {Q d u v t s : ℤ}
    (sparse : ShortTripleFree A Q) (hd : d ≠ 0)
    (hu : 0 < u) (hv : 0 < v) (huQ : u ≤ Q) (hvQ : v ≤ Q)
    (different : u ≠ v ∨ t ≠ s)
    (another : ∀ x ∈ S, ∃ z ∈ S, z ≠ x)
    (left : ∀ x ∈ S, t + d * u * x ∈ A)
    (right : ∀ x ∈ S, s + d * v * x ∈ A)
    {x y : ℤ} (hx : x ∈ S) (hy : y ∈ S) :
    t + d * u * x ≠ s + d * v * y := by
  intro collision
  by_cases eqxy : x = y
  · subst y
    obtain ⟨z, hz, hzx⟩ := another x hx
    have huv : u ≠ v := by
      intro he
      subst v
      rcases different with h | h
      · exact h rfl
      · exact h (add_right_cancel collision)
    let a := t + d * u * x
    let h := d * (z - x)
    have ha : a + h * 0 ∈ A := by simpa [a] using left x hx
    have hb : a + h * u ∈ A := by
      convert left z hz using 1
      dsimp [a, h]
      ring
    have hc : a + h * v ∈ A := by
      change (t + d * u * x) + d * (z - x) * v ∈ A
      rw [collision]
      convert right z hz using 1
      ring
    have hne : h ≠ 0 := mul_ne_zero hd (sub_ne_zero.mpr hzx)
    have e := sparse a h hne 0 u v (by constructor <;> omega)
      (by constructor <;> omega) (by constructor <;> omega) ha hb hc
    omega
  · let a := s + d * v * x
    let h := d * (y - x)
    have ha : a + h * 0 ∈ A := by simpa [a] using right x hx
    have hb : a + h * v ∈ A := by
      convert right y hy using 1
      dsimp [a, h]
      ring
    have e : a + h * (u + v) = t + d * u * y := by
      dsimp [a, h]
      linear_combination -collision
    have hc : a + h * (u + v) ∈ A := e.symm ▸ left y hy
    have hne : h ≠ 0 := mul_ne_zero hd (sub_ne_zero.mpr (Ne.symm eqxy))
    have e' := sparse a h hne 0 v (u + v) (by constructor <;> omega)
      (by constructor <;> omega) (by constructor <;> omega) ha hb hc
    omega

end MathlibResearch.AffineRowCollision

#print axioms MathlibResearch.AffineRowCollision.distinct_rows_disjoint
