module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.NumberTheory.LegendreSymbol.Basic
public import MathlibResearch.SquareBlocks
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.NormNum.LegendreSymbol
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareSumMasks

@[expose] public def left8 : Finset (ZMod 8) := {0, 1, 5}
@[expose] public def right8 : Finset (ZMod 8) := {2, 5, 6}
@[expose] public def reflected8 : Finset (ZMod 8) := {1, 2, 5}
@[expose] public def massias32 : Finset (ZMod 32) :=
  {1, 5, 9, 13, 14, 17, 21, 25, 26, 29, 30}

/-- The two size-three masks have no square in their sumset, including zero. -/
public theorem cross8_avoids_square :
    ∀ x ∈ left8, ∀ y ∈ right8, ∀ r : ZMod 8, x + y ≠ r^2 := by
  decide +kernel

/-- Reflection about parameter one gives no square, including for equal inputs. -/
public theorem reflected8_avoids_square :
    ∀ x ∈ reflected8, ∀ y ∈ reflected8, ∀ r : ZMod 8, 1 - x - y ≠ r^2 := by
  decide +kernel

/-- The Massias mask has no square in its sumset, including zero and diagonal sums. -/
public theorem massias32_avoids_square :
    ∀ x ∈ massias32, ∀ y ∈ massias32, ∀ r : ZMod 32, x + y ≠ r^2 := by
  decide +kernel

public theorem mask_cardinalities :
    left8.card = 3 ∧ right8.card = 3 ∧ reflected8.card = 3 ∧ massias32.card = 11 := by
  decide +kernel

open MathlibResearch.SquareBlocks

/-- Reflection in the point with doubled coordinate `K`. -/
@[expose] public def reflectSet (K : ℤ) (B : Finset ℤ) : Finset ℤ :=
  B.image (fun x ↦ K-x)

public theorem reflectSet_avoidsSquares {K : ℤ} {B : Finset ℤ}
    (hB : AvoidsSquares (B : Set ℤ)) : AvoidsSquares (reflectSet K B : Set ℤ) := by
  intro x y hx hy k he
  obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
  have hab := hB hb ha k (show b-a=k^2 by omega)
  rw [hab]

/-- If the two signed cross differences avoid every modular square, adjoining
the reflection preserves square-difference avoidance and exactly doubles size. -/
public theorem residue_reflection_union {q : ℕ} {r : ZMod q} {K : ℤ} {B : Finset ℤ}
    (hB : AvoidsSquares (B : Set ℤ)) (hres : ∀ x ∈ B, (x : ZMod q) = r)
    (hcert : ∀ z : ZMod q, (K : ZMod q)-2*r ≠ z^2 ∧ -((K : ZMod q)-2*r) ≠ z^2) :
    AvoidsSquares ((B ∪ reflectSet K B : Finset ℤ) : Set ℤ) ∧
      Disjoint B (reflectSet K B) ∧ (B ∪ reflectSet K B).card = 2*B.card := by
  have hd {x y : ℤ} (hx : x ∈ B) (hy : y ∈ reflectSet K B) :
      (y : ZMod q) - (x : ZMod q) = (K : ZMod q)-2*r := by
    obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
    rw [Int.cast_sub, hres _ hx, hres _ hb]
    ring
  have hcross {x y : ℤ} (hx : x ∈ B) (hy : y ∈ reflectSet K B) (k : ℤ) :
      y-x ≠ k^2 ∧ x-y ≠ k^2 := by
    have hc := hcert (k : ZMod q)
    rw [← hd hx hy] at hc
    constructor
    · intro he
      have he' := congrArg (fun a : ℤ ↦ (a : ZMod q)) he
      exact hc.1 (by simpa only [Int.cast_sub, Int.cast_pow] using he')
    · intro he
      rw [neg_sub] at hc
      have he' := congrArg (fun a : ℤ ↦ (a : ZMod q)) he
      exact hc.2 (by simpa only [Int.cast_sub, Int.cast_pow] using he')
  have hdis : Disjoint B (reflectSet K B) := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    exact (hcross hx hy 0).1 (by simp)
  refine ⟨?_, hdis, ?_⟩
  · intro x y hx hy k he
    rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
    · exact hB hx hy k he
    · exact ((hcross hx hy k).2 he).elim
    · exact ((hcross hy hx k).1 he).elim
    · exact reflectSet_avoidsSquares hB hx hy k he
  · rw [Finset.card_union_of_disjoint hdis, reflectSet, Finset.card_image_of_injective]
    · omega
    · intro x y he
      dsimp at he
      omega

/-- From a given input, take one fixed residue class in place. The very same
subset works separately at every listed center. -/
public theorem inplace_residue_reflections {q : ℕ} (r : ZMod q) (centers : Finset ℤ)
    (A : Finset ℤ) (hA : AvoidsSquares (A : Set ℤ))
    (hcert : ∀ K ∈ centers, ∀ z : ZMod q,
      (K : ZMod q)-2*r ≠ z^2 ∧ -((K : ZMod q)-2*r) ≠ z^2) :
    let B := A.filter fun x : ℤ ↦ (x : ZMod q) = r
    B ⊆ A ∧ AvoidsSquares (B : Set ℤ) ∧ ∀ K ∈ centers,
      AvoidsSquares ((B ∪ reflectSet K B : Finset ℤ) : Set ℤ) ∧
      Disjoint B (reflectSet K B) ∧ (B ∪ reflectSet K B).card = 2*B.card := by
  let B := A.filter fun x : ℤ ↦ (x : ZMod q) = r
  have hsub : B ⊆ A := Finset.filter_subset _ _
  have hB : AvoidsSquares (B : Set ℤ) := fun _ _ hx hy ↦ hA (hsub hx) (hsub hy)
  exact ⟨hsub, hB, fun K hK ↦ residue_reflection_union hB
    (fun _ hx ↦ (Finset.mem_filter.mp hx).2) (hcert K hK)⟩

/-- The finite set of modular squares, including zero. -/
@[expose] public def modularSquares (p : ℕ) [NeZero p] : Finset (ZMod p) :=
  Finset.univ.image (fun k ↦ k^2)

public theorem mem_modularSquares {p : ℕ} [NeZero p] {x : ZMod p} :
    x ∈ modularSquares p ↔ ∃ k : ZMod p, k^2 = x := by
  simp [modularSquares]

private theorem square_in_triple_at_zero5 : ∀ x y : ZMod 5,
    x ∈ modularSquares 5 ∨ y ∈ modularSquares 5 ∨ y-x ∈ modularSquares 5 := by
  decide +kernel

/-- Among three residues modulo five, one of their three directed differences is a square. -/
public theorem three_mod5_have_square_difference (a b c : ZMod 5) :
    b-a ∈ modularSquares 5 ∨ c-a ∈ modularSquares 5 ∨ c-b ∈ modularSquares 5 := by
  simpa only [sub_sub_sub_cancel_right] using square_in_triple_at_zero5 (b-a) (c-a)

private def fourAtZero (p : ℕ) [NeZero p] : Prop :=
  ∀ x y z : ZMod p, x ∈ modularSquares p ∨ y ∈ modularSquares p ∨ z ∈ modularSquares p ∨
    y-x ∈ modularSquares p ∨ z-x ∈ modularSquares p ∨ z-y ∈ modularSquares p

private theorem translate_four {p : ℕ} [NeZero p] (h : fourAtZero p) (a b c d : ZMod p) :
    b-a ∈ modularSquares p ∨ c-a ∈ modularSquares p ∨ d-a ∈ modularSquares p ∨
      c-b ∈ modularSquares p ∨ d-b ∈ modularSquares p ∨ d-c ∈ modularSquares p := by
  simpa only [sub_sub_sub_cancel_right] using h (b-a) (c-a) (d-a)

set_option maxRecDepth 20000 in
private theorem square_in_four_at_zero13 : fourAtZero 13 := by
  unfold fourAtZero
  decide +kernel

set_option maxRecDepth 20000 in
private theorem square_in_four_at_zero17 : fourAtZero 17 := by
  unfold fourAtZero
  decide +kernel

/-- Every four residues modulo thirteen have a square difference. -/
public theorem four_mod13_have_square_difference (a b c d : ZMod 13) :
    b-a ∈ modularSquares 13 ∨ c-a ∈ modularSquares 13 ∨ d-a ∈ modularSquares 13 ∨
      c-b ∈ modularSquares 13 ∨ d-b ∈ modularSquares 13 ∨ d-c ∈ modularSquares 13 :=
  translate_four square_in_four_at_zero13 a b c d

/-- Every four residues modulo seventeen have a square difference. -/
public theorem four_mod17_have_square_difference (a b c d : ZMod 17) :
    b-a ∈ modularSquares 17 ∨ c-a ∈ modularSquares 17 ∨ d-a ∈ modularSquares 17 ∨
      c-b ∈ modularSquares 17 ∨ d-b ∈ modularSquares 17 ∨ d-c ∈ modularSquares 17 :=
  translate_four square_in_four_at_zero17 a b c d

/-- All twelve directed differences of this four-point set modulo twenty-nine are nonsquares. -/
public theorem mask29_avoids_square_difference :
    ({0,2,10,12} : Finset (ZMod 29)).card = 4 ∧
    ∀ x ∈ ({0,2,10,12} : Finset (ZMod 29)), ∀ y ∈ ({0,2,10,12} : Finset (ZMod 29)),
      x ≠ y → x-y ∉ modularSquares 29 := by
  decide +kernel

private theorem nonsquare_of_neg_legendre_product {p r : ℕ} [Fact p.Prime] [Fact r.Prime]
    {d : ℤ} (h : legendreSym p d * legendreSym r d < 0) : ¬ IsSquare d := by
  rintro ⟨x,rfl⟩
  rw [legendreSym.mul, legendreSym.mul] at h
  exact (not_lt_of_ge (mul_nonneg (mul_self_nonneg _) (mul_self_nonneg _))) h

/-- For two primes congruent to three modulo four, opposite Legendre signs
exclude integer squares for both orientations of the difference. -/
public theorem signed_nonsquare_of_legendre_product {p r : ℕ} [Fact p.Prime] [Fact r.Prime]
    (hp : p % 4 = 3) (hr : r % 4 = 3) {d : ℤ}
    (h : legendreSym p d * legendreSym r d = -1) : ¬ IsSquare d ∧ ¬ IsSquare (-d) := by
  refine ⟨nonsquare_of_neg_legendre_product (p := p) (r := r) (by omega), ?_⟩
  apply nonsquare_of_neg_legendre_product (p := p) (r := r)
  rw [legendreSym.at_neg (p := p) (by omega), legendreSym.at_neg (p := r) (by omega),
    ZMod.χ₄_nat_three_mod_four hp, ZMod.χ₄_nat_three_mod_four hr, neg_one_mul, neg_one_mul,
    neg_mul_neg, h]
  decide

/-- Arbitrary separate changes by multiples of the two primes preserve the certificate. -/
public theorem signed_nonsquare_of_legendre_congruences {p r : ℕ} [Fact p.Prime] [Fact r.Prime]
    (hp : p % 4 = 3) (hr : r % 4 = 3) {d d' : ℤ}
    (h : legendreSym p d * legendreSym r d = -1)
    (hp' : d' ≡ d [ZMOD (p : ℤ)]) (hr' : d' ≡ d [ZMOD (r : ℤ)]) :
    ¬ IsSquare d' ∧ ¬ IsSquare (-d') := by
  apply signed_nonsquare_of_legendre_product hp hr
  have eqsym (s : ℕ) [Fact s.Prime] (hs : d' ≡ d [ZMOD (s : ℤ)]) :
      legendreSym s d' = legendreSym s d :=
    (legendreSym.mod s d').trans ((congrArg (legendreSym s) hs).trans (legendreSym.mod s d).symm)
  rwa [eqsym p hp', eqsym r hr']

/-- The six directed differences of the three chosen digits all have opposite local signs. -/
public theorem digits21_legendre_products (a b : ℤ) (ha : a ∈ ({0,2,10} : Finset ℤ))
    (hb : b ∈ ({0,2,10} : Finset ℤ)) (hne : a ≠ b) :
    legendreSym 3 (a-b) * @legendreSym 7 ⟨by decide⟩ (a-b) = -1 := by
  simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
  rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;> norm_num at *

/-- The three digits 0, 2, 10 have no directed nonzero square difference modulo 21. -/
public theorem digits21_separated :
    ∀ a ∈ ({0,2,10} : Finset ℤ), ∀ b ∈ ({0,2,10} : Finset ℤ),
      a ≠ b → ∀ k : ZMod 21, (a : ZMod 21) - (b : ZMod 21) ≠ k^2 := by
  decide +kernel

/-- All three modulo-21 columns may simultaneously use their own arbitrary
square-difference-free high sets. The integer step 441 is a square multiple of 21. -/
public theorem digits21_independent_high_sets (U : ℤ → Set ℤ)
    (hU : ∀ a ∈ ({0,2,10} : Finset ℤ), AvoidsSquares (U a)) :
    AvoidsSquares {x : ℤ | ∃ a ∈ ({0,2,10} : Finset ℤ), ∃ u ∈ U a, x = a + 441*u} := by
  rintro x y ⟨a,ha,u,hu,hx⟩ ⟨b,hb,v,hv,hy⟩ z hz
  by_cases hab : a = b
  · subst b
    have hsingle : SeparatedMod ((21 : ℤ)^2) ({a} : Set ℤ) := by
      intro i j hi hj _ _
      exact (Set.mem_singleton_iff.mp hi).trans (Set.mem_singleton_iff.mp hj).symm
    apply blocks_avoid_of_separated (q := 21) (by decide) hsingle (hU a ha) _ _ z hz
    · exact ⟨a, by simp, u, hu, hx⟩
    · exact ⟨a, by simp, v, hv, hy⟩
  · exfalso
    apply digits21_separated a ha b hb hab (z : ZMod 21)
    have hh := congrArg (fun w : ℤ ↦ (w : ZMod 21)) hz
    rw [hx,hy] at hh
    push_cast at hh
    simpa only [show (441 : ZMod 21) = 0 by decide, zero_mul, add_zero] using hh

end MathlibResearch.SquareSumMasks
