module

public import MathlibResearch.Base16Alphabet
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- Excludes every signed difference with even 2-adic valuation and odd unit 1 modulo 8.
The orientation is built into the universal quantification over ordered pairs. -/
private def BinaryFree (A : Finset ℤ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, ∀ j : ℕ, ∀ s : ℤ, x-y ≠ 4^j * (8*s+1)

/-- The root remains 1 modulo 4, so its next bit can be lifted without case distinctions. -/
private theorem lift_odd_square (s : ℤ) (n : ℕ) :
    ∃ u w : ℤ, (4*u+1)^2 - (8*s+1) = 8*2^n*w := by
  induction n with
  | zero => exact ⟨0,-s,by ring⟩
  | succ n ih =>
    obtain ⟨u,w,hw⟩ := ih
    exact ⟨u-2^n*w, -2*u*w+2^n*w^2, by rw [pow_succ]; linear_combination hw⟩

private theorem binaryFree_of_separated {A : Finset ℤ} {n : ℕ}
    (h : SeparatedMod ((2 : ℤ)^n) (A : Set ℤ)) : BinaryFree A := by
  intro x hx y hy j s he
  obtain ⟨u,w,hw⟩ := lift_odd_square s n
  have hdiv : (2:ℤ)^n ∣ ((2:ℤ)^j*(4*u+1))^2 - (x-y) := by
    refine ⟨4^j * (8*w), ?_⟩
    rw [he, mul_pow, ← pow_mul, Nat.mul_comm j 2, pow_mul]
    change 4^j * (4*u+1)^2 - 4^j * (8*s+1) = _
    linear_combination (4:ℤ)^j * hw
  have hxy := h hx hy _ hdiv
  rw [hxy, sub_self] at he
  rcases mul_eq_zero.mp he.symm with h₀ | h₀
  · exact (by positivity : (4:ℤ)^j ≠ 0) h₀
  · omega

private def Cap (M : ℤ) (n : ℕ) := ∀ A : Finset ℤ,
  (A : Set ℤ) ⊆ Set.Ico 0 M → BinaryFree A → A.card ≤ n

private theorem count_fibers {A : Finset ℤ} {L H : ℤ} {e n : ℕ} {R : Finset ℤ}
    (hH : H = 4^e) (hr : ∀ x ∈ A, x%H ∈ R) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (H*L))
    (hs : BinaryFree A) (hc : Cap L n) : A.card ≤ R.card * n := by
  have hH₀ : 0 < H := by rw [hH]; positivity
  have hf (r : ℤ) : (A.filter (fun x ↦ x%H = r)).card ≤ n := by
    let F := A.filter (fun x ↦ x%H = r)
    let Q := F.image (fun x ↦ x/H)
    have repr {x : ℤ} (hx : x ∈ F) : r+H*(x/H) = x :=
      (Finset.mem_filter.mp hx).2 ▸ Int.emod_add_mul_ediv x H
    have hcard : Q.card = F.card := by
      apply Finset.card_image_of_injOn
      intro x hx y hy hh
      change x/H = y/H at hh
      rw [← repr hx, hh, repr hy]
    change F.card ≤ n
    rw [← hcard]
    apply hc Q
    · intro z hz
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hz
      obtain ⟨hl,hu⟩ := hi (Finset.mem_filter.mp hx).1
      exact ⟨Int.ediv_nonneg hl hH₀.le, (Int.ediv_lt_iff_lt_mul hH₀).mpr (by simpa [mul_comm] using hu)⟩
    · intro _ hx _ hy j s he
      obtain ⟨x,hxF,rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨y,hyF,rfl⟩ := Finset.mem_image.mp hy
      apply hs x (Finset.mem_filter.mp hxF).1 y (Finset.mem_filter.mp hyF).1 (e+j) s
      rw [pow_add, ← hH]
      linear_combination -(repr hxF) + repr hyF + H*he
  calc
    A.card = ∑ r ∈ R, (A.filter (fun x ↦ x%H = r)).card :=
      Finset.card_eq_sum_card_fiberwise (f := fun x ↦ x%H) hr
    _ ≤ ∑ _r ∈ R, n := Finset.sum_le_sum fun r _ ↦ hf r
    _ = _ := by simp

private def residues4 (S : Finset (ZMod 8)) : Finset ℤ := S.image (fun r ↦ (r.val : ℤ)%4)
private def residues16 (S : Finset (ZMod 8)) : Finset ℤ :=
  (Finset.Ico (0:ℤ) 16).filter (fun r ↦ (r : ZMod 8) ∈ S)

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1500000 in
private theorem octagon : ∀ S : Finset (ZMod 8), (∀ r ∈ S, r+1 ∉ S) →
    (residues4 S).card ≤ 2 ∨ (residues16 S).card ≤ 6 := by
  decide +kernel

private theorem cap_step {L : ℤ} {u v : ℕ} (h₄ : Cap (4*L) u) (h₁₆ : Cap L v) :
    Cap (16*L) (max (2*u) (6*v)) := by
  intro A hi hs
  let S := A.image (fun x : ℤ ↦ (x : ZMod 8))
  have hind : ∀ r ∈ S, r+1 ∉ S := by
    intro _ hr hsucc
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hr
    obtain ⟨y,hy,hxy⟩ := Finset.mem_image.mp hsucc
    have hh : ((y-x-1 : ℤ) : ZMod 8) = 0 := by push_cast; linear_combination hxy
    obtain ⟨s,hw⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 8).mp hh
    change y-x-1 = 8*s at hw
    exact hs y hy x hx 0 s (by simpa using (show y-x = 8*s+1 by linarith only [hw]))
  rcases octagon S hind with h4 | h16
  · refine (count_fibers (H := 4) (e := 1) (by decide) (R := residues4 S) ?_ ?_ hs h₄).trans
      ((Nat.mul_le_mul_right u h4).trans (le_max_left ..))
    · intro x hx
      apply Finset.mem_image.mpr
      refine ⟨(x : ZMod 8), Finset.mem_image_of_mem _ hx, ?_⟩
      rw [ZMod.val_intCast]
      omega
    · simpa [← mul_assoc] using hi
  · refine (count_fibers (H := 16) (e := 2) (by decide) (R := residues16 S) ?_ hi hs h₁₆).trans
      ((Nat.mul_le_mul_right v h16).trans (le_max_right ..))
    intro x hx
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_Ico.mpr ⟨Int.emod_nonneg _ (by decide), Int.emod_lt_of_pos _ (by decide)⟩, ?_⟩
    have hh : ((x%16 : ℤ) : ZMod 8) = (x : ZMod 8) := by
      apply ZMod.val_injective 8
      apply Int.ofNat_inj.mp
      rw [ZMod.val_intCast, ZMod.val_intCast]
      omega
    rw [hh]
    exact Finset.mem_image_of_mem _ hx

private theorem cap_start : Cap 1 1 ∧ Cap 4 2 := by
  constructor
  · intro A hi _
    have hsub : A ⊆ {0} := by
      intro x hx
      obtain ⟨h₁,h₂⟩ := hi hx
      simp only [Finset.mem_singleton]
      omega
    simpa using Finset.card_le_card hsub
  · intro A hi hs
    have chk : ∀ B ∈ (Finset.Ico (0:ℤ) 4).powerset, (∀ x ∈ B, x+1 ∉ B) → B.card ≤ 2 := by decide +kernel
    apply chk A (Finset.mem_powerset.mpr (fun x hx ↦ Finset.mem_Ico.mpr (hi hx)))
    intro x hx hy
    exact hs (x+1) hy x hx 0 0 (by ring)

private theorem paired_cap (a : ℕ) :
    Cap (16^a) (6^a) ∧ Cap (4*16^a) (2*6^a) := by
  induction a with
  | zero => simpa using cap_start
  | succ a ih =>
    obtain ⟨h₁,h₄⟩ := ih
    have hfirst := cap_step h₄ h₁
    have hnext : Cap (16^(a+1)) (6^(a+1)) := by
      convert hfirst using 1
      · rw [pow_succ']
      · rw [pow_succ']; omega
    refine ⟨hnext, ?_⟩
    have hm : Cap (4*(4*16^a)) (6^(a+1)) := by convert hnext using 1; ring
    have hh := cap_step hm h₄
    convert hh using 1
    · rw [pow_succ']; ring
    · rw [pow_succ']; ring_nf; simp

/-- Modular separation at radix 16 forces at most six choices per digit on average. -/
public theorem card_le_six_pow_of_separated {a : ℕ} {A : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (16^a)) (hs : SeparatedMod (16^a) (A : Set ℤ)) :
    A.card ≤ 6^a := by
  apply (paired_cap a).1 A hi
  apply binaryFree_of_separated (n := 4*a)
  rw [pow_mul]
  exact hs

/-- The modular bound is attained by the explicit six-digit alphabet at every depth. -/
public theorem base16Words_maximal {a : ℕ} {A : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (16^a)) (hs : SeparatedMod (16^a) (A : Set ℤ)) :
    A.card ≤ (base16Words a).card := by
  rw [(base16Words_spec a).2.2]
  exact card_le_six_pow_of_separated hi hs

end MathlibResearch.SquareBlocks
