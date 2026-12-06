module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Nat.Prime.Int
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Range
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- A prime divisor of the difference of two squares gives either choice of
signed offset for an exact integral representation of the root. -/
public theorem prime_square_offset_root {p : ℕ} (hp : p.Prime) {r j : ℤ}
    (hd : (p : ℤ) ∣ r ^ 2 - j ^ 2) :
    ∃ t k : ℤ, |k| = |j| ∧ r = p * t + k := by
  have hprod : (p : ℤ) ∣ (r-j)*(r+j) := by rwa [show (r-j)*(r+j) = r^2-j^2 by ring]
  rcases (Nat.prime_iff_prime_int.mp hp).dvd_mul.mp hprod with ⟨t, ht⟩ | ⟨t, ht⟩
  · exact ⟨t, j, rfl, by omega⟩
  · exact ⟨t, -j, abs_neg j, by omega⟩

/-- If the middle coefficient stays inside one radix, a square minus a
signed square offset forces equality of both the high and the middle digit. -/
public theorem square_offset_lift_no_carry {p : ℤ} (hp : 0 < p)
    {A : Set ℤ} (hA : AvoidsSquares A) {a a' b b' r t k : ℤ}
    (ha : a ∈ A) (ha' : a' ∈ A) (hr : r = p*t+k)
    (hsmall : 2 * |k| * |t| + |b-b'| < p)
    (he : (p^2*a+p*b)-(p^2*a'+p*b') = r^2-k^2) :
    a = a' ∧ b = b' := by
  subst r
  have hcoeff : p*(a-a'-t^2) = 2*k*t-(b-b') := by
    apply mul_left_cancel₀ hp.ne'
    linear_combination he
  have habs : |p*(a-a'-t^2)| < p := calc
    _ = |2*k*t + -(b-b')| := by rw [hcoeff, sub_eq_add_neg]
    _ ≤ |2*k*t| + |-(b-b')| := abs_add_le _ _
    _ < p := by simpa only [abs_mul, abs_of_nonneg (by decide : (0 : ℤ) ≤ 2), abs_neg] using hsmall
  rw [abs_mul, abs_of_pos hp] at habs
  have hdiff : a-a' = t^2 := by
    by_contra h
    have hpos := abs_pos.mpr (sub_ne_zero.mpr h)
    have hh := mul_le_mul_of_nonneg_left (show 1 ≤ |a-a'-t^2| by omega) hp.le
    exact (not_le.mpr habs) (by simpa only [mul_one] using hh)
  have haa := hA ha ha' t hdiff
  have ht : t = 0 := by simpa [haa] using hdiff.symm
  simp [haa, ht] at hcoeff
  exact ⟨haa, by omega⟩

/-- A bound on the actual integer root gives a usable rectangular set of
allowed offsets, without a root representation in the hypotheses. -/
public theorem prime_square_offset_lift {p : ℕ} (hp : p.Prime)
    {A : Set ℤ} (hA : AvoidsSquares A) {a a' b b' r j T : ℤ}
    (ha : a ∈ A) (ha' : a' ∈ A)
    (hrange : |r|+|j| ≤ (p : ℤ)*T)
    (hsmall : 2 * |j| * T + |b-b'| < p)
    (he : ((p : ℤ)^2*a+p*b)-((p : ℤ)^2*a'+p*b') = r^2-j^2) :
    a = a' ∧ b = b' := by
  have hpos : 0 < (p : ℤ) := by exact_mod_cast hp.pos
  have hd : (p : ℤ) ∣ r^2-j^2 := ⟨p*(a-a') + (b-b'), by linear_combination -he⟩
  obtain ⟨t, k, hk, hr⟩ := prime_square_offset_root hp hd
  have htk : (p : ℤ)*t = r-k := by omega
  have hsize : (p : ℤ)*|t| ≤ (p : ℤ)*T := calc
    _ = |(p : ℤ)*t| := by rw [abs_mul, abs_of_pos hpos]
    _ = |r + -k| := by rw [htk, sub_eq_add_neg]
    _ ≤ |r| + |-k| := abs_add_le _ _
    _ ≤ (p : ℤ)*T := by rwa [abs_neg, hk]
  have ht : |t| ≤ T := le_of_mul_le_mul_left hsize hpos
  have hsq : k^2=j^2 := by rw [← sq_abs k, hk, sq_abs]
  apply square_offset_lift_no_carry hpos hA ha ha' hr _ (by simpa only [hsq] using he)
  rw [hk]
  have hjpos : 0 ≤ 2 * |j| := mul_nonneg (by decide : (0 : ℤ) ≤ 2) (abs_nonneg j)
  exact (add_le_add_left (mul_le_mul_of_nonneg_left ht hjpos) |b-b'|).trans_lt hsmall

/-- A single actual square matches the two middle-digit columns after a shift
by h. Their combined occupancy in one high row is at most p+h. -/
public theorem middle_fibre_matching_bound {S : Set ℤ} (hs : AvoidsSquares S)
    {p h : ℕ} {z c c' r : ℤ} (hr : r ≠ 0) (he : (p : ℤ)*h+c-c' = r^2)
    {X Y : Finset ℕ} (hX : X ⊆ Finset.range p) (hY : Y ⊆ Finset.range p)
    (hxS : ∀ b ∈ X, z+(p : ℤ)*b+c ∈ S) (hyS : ∀ b ∈ Y, z+(p : ℤ)*b+c' ∈ S) :
    X.card + Y.card ≤ p+h := by
  let shift : ℕ ↪ ℕ := ⟨fun b ↦ b+h, fun _ _ e ↦ Nat.add_right_cancel e⟩
  have hdis : Disjoint X (Y.map shift) := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    obtain ⟨y, hYy, rfl⟩ := Finset.mem_map.mp hy
    have hd : (z+(p : ℤ)*(shift y)+c)-(z+(p : ℤ)*y+c') = r^2 := by
      change (z+(p : ℤ)*((y+h : ℕ) : ℤ)+c)-(z+(p : ℤ)*y+c') = r^2
      push_cast
      linear_combination he
    have hsame := hs (hxS _ hx) (hyS _ hYy) r hd
    rw [hsame, sub_self] at hd
    exact hr (by simpa using hd.symm)
  have hsub : X ∪ Y.map shift ⊆ Finset.range (p+h) := by
    intro x hx
    apply Finset.mem_range.mpr
    rcases Finset.mem_union.mp hx with h | h
    · have := Finset.mem_range.mp (hX h)
      omega
    · obtain ⟨y,hy,rfl⟩ := Finset.mem_map.mp h
      exact Nat.add_lt_add_right (Finset.mem_range.mp (hY hy)) _
  simpa only [Finset.card_union_of_disjoint hdis, Finset.card_map, Finset.card_range]
    using Finset.card_le_card hsub

end MathlibResearch.SquareBlocks
