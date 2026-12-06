module

public import MathlibResearch.CommonAlphabetRepair
public import Mathlib.Data.Fintype.Pi
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Arrow in the tournament on the seven residues, in the direction of
a nonzero quadratic residue. -/
@[expose] public def sevenArrow (x y : Fin 7) : Bool :=
  let d := (y-x : Fin 7)
  d == 1 || d == 2 || d == 4

@[expose] public def tritArrow (x y : Fin 3) : Bool := y-x == 1

/-- Arrow of the ternary lexicographic power, reading the first digit first. -/
@[expose] public def ternaryWordArrow :
    (n : ℕ) → (Fin n → Fin 3) → (Fin n → Fin 3) → Bool
  | 0, _, _ => false
  | n+1, x, y => if x 0 = y 0 then ternaryWordArrow n (x ∘ Fin.succ) (y ∘ Fin.succ)
      else tritArrow (x 0) (y 0)

private def firstFive (i : Fin 5) : Fin 7 := ⟨i.val, by omega⟩

private theorem constant_first_digit :
    ∀ c : Fin 5 → Fin 3, (∀ i j : Fin 5, c i ≠ c j →
      sevenArrow (firstFive i) (firstFive j) = tritArrow (c i) (c j)) →
      ∀ i j : Fin 5, c i = c j := by decide +kernel

private theorem firstFive_not_ternary (n : ℕ) (f : Fin 5 → Fin n → Fin 3) :
    ¬ (∀ i j, sevenArrow (firstFive i) (firstFive j) = ternaryWordArrow n (f i) (f j)) := by
  induction n with
  | zero =>
    intro h
    have he := h 0 1
    exact (by decide : sevenArrow (firstFive 0) (firstFive 1) ≠ false) he
  | succ n ih =>
    intro h
    have hc := constant_first_digit (fun i ↦ f i 0) (fun i j hne ↦ by
      simpa [ternaryWordArrow, hne] using h i j)
    apply ih (fun i ↦ f i ∘ Fin.succ)
    intro i j
    simpa only [ternaryWordArrow, hc i j, ite_true] using h i j

set_option maxRecDepth 10000 in
private theorem five_affine :
    ∀ S ∈ (Finset.univ : Finset (Fin 7)).powersetCard 5, ∃ u : Fin 7, ∃ v : Fin 7,
      (∀ i : Fin 5, u*firstFive i+v ∈ S) ∧
      ∀ i j : Fin 5, sevenArrow (u*firstFive i+v) (u*firstFive j+v) =
        sevenArrow (firstFive i) (firstFive j) := by decide +kernel

/-- Any seven-residue subtournament represented by ternary words at any
depth has at most four vertices. No injectivity hypothesis is needed. -/
public theorem seven_ternary_card_le_four {n : ℕ} (S : Finset (Fin 7)) (f : Fin 7 → Fin n → Fin 3)
    (h : ∀ x ∈ S, ∀ y ∈ S, sevenArrow x y = ternaryWordArrow n (f x) (f y)) :
    S.card ≤ 4 := by
  by_contra! hsize
  obtain ⟨E, hES, hE⟩ := Finset.exists_subset_card_eq (by omega : 5 ≤ S.card)
  obtain ⟨u,v,hmem,harr⟩ := five_affine E (Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, hE⟩)
  apply firstFive_not_ternary n (fun i ↦ f (u*firstFive i+v))
  intro i j
  exact (harr i j).symm.trans (h _ (hES (hmem i)) _ (hES (hmem j)))

@[expose] public def mixed189Seeds : Finset ℤ := {0,8,23,29,31,84,107,113,115,128,136,168}

set_option maxRecDepth 10000 in
private theorem low189_separated : SeparatedMod 189 (mixed189Seeds : Set ℤ) := by
  have hcheck : ∀ x ∈ mixed189Seeds, ∀ y ∈ mixed189Seeds, ∀ r : ZMod 189,
      r^2 = (x : ZMod 189)-(y : ZMod 189) → x=y := by decide +kernel
  intro x y hx hy r hr
  apply hcheck x hx y hy (r : ZMod 189)
  have he := (ZMod.intCast_zmod_eq_zero_iff_dvd (r^2-(x-y)) 189).mpr hr
  simpa [sub_eq_zero] using he

private theorem root_multiple {r : ℤ} (h : 189 ∣ r^2) : 63 ∣ r := by
  have p3 := Nat.prime_iff_prime_int.mp (by decide : Nat.Prime 3)
  have p7 := Nat.prime_iff_prime_int.mp (by decide : Nat.Prime 7)
  obtain ⟨s,hs⟩ := p3.dvd_of_dvd_pow ((by decide : (3 : ℤ) ∣ 189).trans h)
  obtain ⟨t,ht⟩ := p7.dvd_of_dvd_pow ((by decide : (7 : ℤ) ∣ 189).trans h)
  obtain ⟨w,hw⟩ := h
  have hss : (3 : ℤ) ∣ s^2 := by
    refine ⟨7*w, mul_left_cancel₀ (by decide : (9 : ℤ) ≠ 0) ?_⟩
    rw [hs] at hw
    linear_combination hw
  obtain ⟨v,hv⟩ := p3.dvd_of_dvd_pow hss
  exact ⟨4*t-5*v, by linear_combination 36*ht-35*hs-105*hv⟩

/-- All 21 lifts of the twelve indicated residues modulo 189. -/
@[expose] public def mixed3969Digits : Finset ℤ := commonCopies 189 mixed189Seeds (Finset.Ico 0 21)

private theorem low189_range : (mixed189Seeds : Set ℤ) ⊆ Set.Ico 0 189 := by
  change ∀ x ∈ mixed189Seeds, 0 ≤ x ∧ x < 189
  decide

public theorem mixed3969Digits_card : mixed3969Digits.card = 252 := by
  change (commonCopies 189 mixed189Seeds (Finset.Ico 0 21)).card = 252
  rw [commonCopies_card (by decide) low189_range, show mixed189Seeds.card=12 by decide]
  simp

public theorem mixed3969Digits_range : (mixed3969Digits : Set ℤ) ⊆ Set.Ico 0 3969 := by
  intro x hx
  obtain ⟨a,ha,u,hu,rfl⟩ := mem_commonCopies.mp hx
  obtain ⟨ha₀,ha₁⟩ := low189_range ha
  obtain ⟨hu₀,hu₁⟩ := Finset.mem_Ico.mp hu
  exact ⟨by omega, by omega⟩

public theorem mixed3969Digits_separated : SeparatedMod 3969 (mixed3969Digits : Set ℤ) := by
  intro x y hx hy r hr
  have hxR := mixed3969Digits_range hx
  have hyR := mixed3969Digits_range hy
  obtain ⟨a,ha,u,hu,hx'⟩ := mem_commonCopies.mp hx
  obtain ⟨b,hb,v,hv,hy'⟩ := mem_commonCopies.mp hy
  obtain ⟨w,hw⟩ := hr
  have hl : a=b := low189_separated ha hb r ⟨21*w+u-v, by linear_combination hw+hx'-hy'⟩
  have hroot : 189 ∣ r^2 := ⟨21*w+u-v, by linear_combination hw+hx'-hy'+hl⟩
  obtain ⟨z,hz⟩ := root_multiple hroot
  have hdiv : (3969 : ℤ) ∣ x-y := ⟨z^2-w, by rw [hz] at hw; linear_combination -hw⟩
  have hmod := Int.modEq_iff_dvd.mpr hdiv
  change y % 3969 = x % 3969 at hmod
  rwa [Int.emod_eq_of_lt hyR.1 hyR.2, Int.emod_eq_of_lt hxR.1 hxR.2, eq_comm] at hmod

/-- The mixed block copies every high alphabet by a factor 252 in a radix
of 3969, at every repetition depth. -/
public theorem mixed3969_growth (j M : ℕ) : 252^j * D M ≤ D (3969^j*M) := by
  have hzero : D 0 = 0 := Nat.eq_zero_of_le_zero (by
    simpa using D_le_of_interval_cover (N := 0) (k := 0) (Y := 0) (by decide))
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp [hzero]
  have hone (L : ℕ) (hL : 0<L) : 252 * D L ≤ D (3969*L) := by
    have hrank : RanksSquareDifferences (63^2) (fun _ ↦ 0) mixed3969Digits :=
      fun _ hx _ hy hne r hd ↦ (hne (mixed3969Digits_separated hx hy r hd)).elim
    simpa [mixed3969Digits_card] using ranked_growth (q := 63) (H := 1) (by decide) hL
      mixed3969Digits_range hrank (fun _ _ ↦ by decide)
  induction j with
  | zero => simp
  | succ j ih =>
    calc
      _ = 252*(252^j*D M) := by ring
      _ ≤ 252*D (3969^j*M) := Nat.mul_le_mul_left _ ih
      _ ≤ D (3969*(3969^j*M)) := hone _ (by positivity)
      _ = _ := by congr 1; ring

end MathlibResearch.SquareBlocks
