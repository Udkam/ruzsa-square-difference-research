module

public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Range
import Mathlib.Data.Nat.Find
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- A positive displacement occurring between two members of a finite set. -/
@[expose] public def HasPositiveDifference (A : Finset ℕ) (e : ℕ) : Prop :=
  0 < e ∧ ∃ a ∈ A, a + e ∈ A

private theorem impossible_weighted_collision {A B : Finset ℕ} {d u v x y : ℕ}
    (hd : 0 < d) (h : ∀ e, HasPositiveDifference B e → ¬ HasPositiveDifference A (d * e))
    (hu : u ∈ A) (hv : v ∈ B) (hx : x ∈ A) (hy : y ∈ B)
    (hlt : v < y) (heq : u + d * v = x + d * y) : False := by
  have hvy : v + (y-v) = y := by omega
  have hux : x + d * (y-v) = u := by
    rw [← hvy, Nat.mul_add] at heq
    omega
  exact h (y-v) ⟨by omega, v, hv, by rwa [hvy]⟩
    ⟨Nat.mul_pos hd (by omega), x, hx, by rwa [hux]⟩

/-- Disjoint positive difference scales make the weighted sum injective on the product. -/
public theorem weightedAdd_injOn_of_difference_dilates {A B : Finset ℕ} {d : ℕ} (hd : 0 < d)
    (h : ∀ e, HasPositiveDifference B e → ¬ HasPositiveDifference A (d * e)) :
    Set.InjOn (fun p : ℕ × ℕ ↦ p.1 + d * p.2) ((A ×ˢ B : Finset _) : Set _) := by
  rintro ⟨u,v⟩ hp ⟨x,y⟩ hq heq
  obtain ⟨hu,hv⟩ := Finset.mem_product.mp hp
  obtain ⟨hx,hy⟩ := Finset.mem_product.mp hq
  change u + d*v = x + d*y at heq
  rcases lt_trichotomy v y with hlt | rfl | hlt
  · exact (impossible_weighted_collision hd h hu hv hx hy hlt heq).elim
  · have : u = x := by omega
    simp [this]
  · exact (impossible_weighted_collision hd h hx hy hu hv hlt heq.symm).elim

/-- The product injects into an interval of width determined by both input intervals. -/
public theorem card_mul_le_of_difference_dilates {A B : Finset ℕ} {N M d : ℕ}
    (hA : A ⊆ Finset.range N) (hB : B ⊆ Finset.range M) (hd : 0 < d)
    (h : ∀ e, HasPositiveDifference B e → ¬ HasPositiveDifference A (d * e)) :
    A.card * B.card ≤ (N-1) + d * (M-1) + 1 := by
  let f := fun p : ℕ × ℕ ↦ p.1 + d * p.2
  have hinj := weightedAdd_injOn_of_difference_dilates hd h
  have hsub : (A ×ˢ B).image f ⊆ Finset.range ((N-1) + d * (M-1) + 1) := by
    intro z hz
    obtain ⟨⟨u,v⟩, hm, rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨hu,hv⟩ := Finset.mem_product.mp hm
    have hu' := Finset.mem_range.mp (hA hu)
    have hv' := Finset.mem_range.mp (hB hv)
    have hmul := Nat.mul_le_mul_left d (show v ≤ M-1 by omega)
    apply Finset.mem_range.mpr
    change u + d * v < _
    omega
  simpa [f, Finset.card_image_of_injOn hinj, Finset.card_product] using Finset.card_le_card hsub

/-- If the positive differences of A never contain both e and d*e, its square cardinality
is bounded by the number of possible weighted sums. -/
public theorem card_sq_le_of_difference_dilates {A : Finset ℕ} {N d : ℕ}
    (hA : A ⊆ Finset.range N) (hd : 0 < d)
    (h : ∀ e, HasPositiveDifference A e → ¬ HasPositiveDifference A (d * e)) :
    A.card ^ 2 ≤ (d+1) * (N-1) + 1 := by
  simpa [pow_two, Nat.add_mul, Nat.add_comm] using card_mul_le_of_difference_dilates hA hA hd h

/-- Packing disjoint translates of [0,d) around points separated by at least d. -/
public theorem card_mul_minGap_le {A : Finset ℕ} {N d : ℕ} (hA : A ⊆ Finset.range N)
    (hd : 0 < d) (hmin : ∀ e, HasPositiveDifference A e → d ≤ e) :
    A.card * d ≤ (N-1) + d := by
  have hsep (e : ℕ) (he : HasPositiveDifference A e) :
      ¬ HasPositiveDifference (Finset.range d) (1 * e) := by
    rintro ⟨_,x,_,hx⟩
    have hx' := Finset.mem_range.mp hx
    have := hmin e he
    omega
  have h := card_mul_le_of_difference_dilates (Finset.Subset.refl (Finset.range d)) hA
    (by decide : 0 < 1) hsep
  simp only [Finset.card_range, one_mul] at h
  rw [Nat.mul_comm]
  omega

private theorem positiveDifference_of_lt {A : Finset ℕ} {x y : ℕ}
    (hx : x ∈ A) (hy : y ∈ A) (hlt : x < y) :
    HasPositiveDifference A (y-x) := by
  exact ⟨by omega, x, hx, by rwa [show x+(y-x)=y by omega]⟩

/-- A set with no multiplicative triple among its positive differences has size
at most (2N²)^(1/3), including the case where the two factors coincide. -/
public theorem card_cube_le_of_product_free_differences {A : Finset ℕ} {N : ℕ}
    (hA : A ⊆ Finset.range N)
    (hfree : ∀ d e, HasPositiveDifference A d → HasPositiveDifference A e →
      ¬ HasPositiveDifference A (d * e)) :
    A.card ^ 3 ≤ 2 * N ^ 2 := by
  classical
  have hcard : A.card ≤ N := by simpa using Finset.card_le_card hA
  cases N with
  | zero =>
    have : A.card = 0 := by omega
    simp [this]
  | succ t =>
    by_cases hbig : 1 < A.card
    · obtain ⟨x,hx,y,hy,hxy⟩ := Finset.one_lt_card.mp hbig
      have hex : ∃ e, HasPositiveDifference A e := by
        rcases lt_or_gt_of_ne hxy with hlt | hgt
        · exact ⟨_, positiveDifference_of_lt hx hy hlt⟩
        · exact ⟨_, positiveDifference_of_lt hy hx hgt⟩
      let d := Nat.find hex
      have hdiff : HasPositiveDifference A d := Nat.find_spec hex
      have hd : 0 < d := hdiff.1
      have hpack := card_mul_minGap_le hA hd (fun _ he ↦ Nat.find_min' hex he)
      have hself := card_sq_le_of_difference_dilates hA hd (fun e he ↦ hfree d e hdiff he)
      simp only [Nat.succ_sub_one] at hpack hself
      have hb : A.card-2+2 = A.card := by omega
      have hd' : d-1+1 = d := by omega
      have hsum : d + A.card ≤ t+2 := by
        nlinarith [Nat.zero_le ((A.card-2)*(d-1))]
      have hm := Nat.mul_le_mul_right t hpack
      have hs := Nat.mul_le_mul_left A.card hself
      have ht := Nat.mul_le_mul_right (t+1) hsum
      nlinarith
    · rcases (show A.card = 0 ∨ A.card = 1 by omega) with h | h <;> rw [h] <;> nlinarith

/-- Above the cubic threshold, three positive differences realize d, e and d*e. -/
public theorem exists_product_of_positive_differences {A : Finset ℕ} {N : ℕ}
    (hA : A ⊆ Finset.range N) (hlarge : 2 * N ^ 2 < A.card ^ 3) :
    ∃ d e, HasPositiveDifference A d ∧ HasPositiveDifference A e ∧
      HasPositiveDifference A (d * e) := by
  by_contra habs
  exact (Nat.not_lt_of_ge (card_cube_le_of_product_free_differences hA
    (fun d e hd he hprod ↦ habs ⟨d,e,hd,he,hprod⟩))) hlarge

private theorem scaled_differences_of_oriented_collision {A : Finset ℕ} {a b x y z w : ℕ}
    (ha : 0 < a) (hx : x ∈ A) (hy : y ∈ A) (hz : z ∈ A) (hw : w ∈ A)
    (hxz : x < z) (heq : a*x + b*y = a*z + b*w) :
    ∃ u v, HasPositiveDifference A u ∧ HasPositiveDifference A v ∧ a*u = b*v := by
  have hwy : w < y := by
    by_contra! h
    have h₁ := Nat.mul_le_mul_left b h
    have h₂ := Nat.mul_lt_mul_of_pos_left hxz ha
    omega
  refine ⟨z-x, y-w, positiveDifference_of_lt hx hz hxz, positiveDifference_of_lt hw hy hwy, ?_⟩
  simp only [Nat.mul_sub]
  omega

/-- Counting the inclusive range of possible weighted sums gives a collision threshold. -/
public theorem exists_equal_scaled_differences_of_width_lt {A : Finset ℕ} {N a b : ℕ}
    (hA : A ⊆ Finset.range N) (ha : 0 < a) (hb : 0 < b)
    (hlarge : (a+b)*(N-1)+1 < A.card^2) :
    ∃ u v, HasPositiveDifference A u ∧ HasPositiveDifference A v ∧ a*u = b*v := by
  let f := fun p : ℕ × ℕ ↦ a*p.1 + b*p.2
  let R := Finset.range ((a+b)*(N-1)+1)
  have hcard : R.card < (A ×ˢ A).card := by simpa [R, pow_two] using hlarge
  have hmap : Set.MapsTo f ((A ×ˢ A : Finset _) : Set _) (R : Set _) := by
    rintro ⟨x,y⟩ hxy
    obtain ⟨hx,hy⟩ := Finset.mem_product.mp hxy
    have hx' := Finset.mem_range.mp (hA hx)
    have hy' := Finset.mem_range.mp (hA hy)
    have h₁ := Nat.mul_le_mul_left a (show x ≤ N-1 by omega)
    have h₂ := Nat.mul_le_mul_left b (show y ≤ N-1 by omega)
    apply Finset.mem_range.mpr
    change a*x + b*y < (a+b)*(N-1)+1
    rw [Nat.add_mul]
    omega
  obtain ⟨⟨x,y⟩, hxy, ⟨z,w⟩, hzw, hne, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmap
  obtain ⟨hx,hy⟩ := Finset.mem_product.mp hxy
  obtain ⟨hz,hw⟩ := Finset.mem_product.mp hzw
  change a*x + b*y = a*z + b*w at heq
  rcases lt_trichotomy x z with hlt | rfl | hgt
  · exact scaled_differences_of_oriented_collision ha hx hy hz hw hlt heq
  · have : y = w := Nat.mul_left_cancel hb (by omega)
    exact (hne (by simp [this])).elim
  · exact scaled_differences_of_oriented_collision ha hz hw hx hy hgt heq.symm

/-- Equality in (a+b)N ≤ |A|² is allowed, since an interval of positive length has
only (a+b)(N−1)+1 possible weighted sums. -/
public theorem exists_equal_scaled_differences {A : Finset ℕ} {N a b : ℕ}
    (hN : 0 < N) (hA : A ⊆ Finset.range N) (ha : 0 < a) (hb : 0 < b)
    (hlarge : (a+b)*N ≤ A.card^2) :
    ∃ u v, HasPositiveDifference A u ∧ HasPositiveDifference A v ∧ a*u = b*v := by
  apply exists_equal_scaled_differences_of_width_lt hA ha hb
  exact lt_of_lt_of_le (by
    have hN' : N = (N-1)+1 := by omega
    conv_rhs => rw [hN', Nat.mul_add, Nat.mul_one]
    omega) hlarge

/-- One positive multiplier places both reduced coefficients among the positive differences. -/
public theorem exists_reduced_dilates_of_positive_differences {A : Finset ℕ} {N a b : ℕ}
    (hN : 0 < N) (hA : A ⊆ Finset.range N) (ha : 0 < a) (hb : 0 < b)
    (hlarge : (a+b)*N ≤ A.card^2) :
    ∃ t : ℕ, 0 < t ∧ HasPositiveDifference A ((a / Nat.gcd a b) * t) ∧
      HasPositiveDifference A ((b / Nat.gcd a b) * t) := by
  obtain ⟨u,v,hu,hv,heq⟩ := exists_equal_scaled_differences hN hA ha hb hlarge
  let g := Nat.gcd a b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b ha
  have hga : g*(a/g) = a := by
    rw [Nat.mul_comm]
    exact Nat.div_mul_cancel (Nat.gcd_dvd_left a b)
  have hgb : g*(b/g) = b := by
    rw [Nat.mul_comm]
    exact Nat.div_mul_cancel (Nat.gcd_dvd_right a b)
  have hred : (a/g)*u = (b/g)*v := by
    apply Nat.mul_left_cancel hg
    rwa [← Nat.mul_assoc, ← Nat.mul_assoc, hga, hgb]
  have hcop : (a/g).Coprime (b/g) := Nat.coprime_div_gcd_div_gcd hg
  obtain ⟨t, ht⟩ := hcop.dvd_of_dvd_mul_left (show a/g ∣ b/g*v from ⟨u, hred.symm⟩)
  have hapos : 0 < a/g := Nat.div_pos (Nat.gcd_le_left b ha) hg
  have hu' : u = b/g*t := Nat.mul_left_cancel hapos (by rw [hred, ht]; ring)
  have htpos : 0 < t := by
    by_contra! h
    have : t = 0 := by omega
    simp [this] at ht
    exact (Nat.ne_of_gt hv.1) ht
  exact ⟨t, htpos, ht ▸ hv, hu' ▸ hu⟩

end MathlibResearch.SquareBlocks
