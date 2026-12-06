module

public import MathlibResearch.SquareStepFibres
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The actual distance between the extreme points, measured in steps of size M.
The empty fibre and every singleton have span zero. -/
@[expose] public def fibreStepSpan (M : ℤ) (F : Finset ℤ) : ℕ :=
  if h : F.Nonempty then ((F.max' h - F.min' h) / M).toNat else 0

/-- The cardinal bound uses the occupied span of this fibre, including both endpoints. -/
public theorem card_le_D_fibreStepSpan_succ {F : Finset ℤ} {q : ℤ} (hq : q ≠ 0)
    (hn : F.Nonempty) (hs : AvoidsSquares (F : Set ℤ))
    (hmod : ∀ x ∈ F, q^2 ∣ x - F.min' hn) :
    F.card ≤ D (fibreStepSpan (q^2) F + 1) := by
  let lo := F.min' hn
  let idx := fun x : ℤ ↦ (x-lo)/q^2
  have hpos : 0 < q^2 := sq_pos_of_ne_zero hq
  have repr {x : ℤ} (hx : x ∈ F) : lo + q^2 * idx x = x := by
    have hrec := Int.ediv_mul_cancel (hmod x hx)
    dsimp [idx, lo]
    rw [mul_comm (q^2), hrec]
    omega
  have hc : (F.image idx).card = F.card := by
    apply Finset.card_image_of_injOn
    intro x hx y hy he
    rw [← repr hx, he, repr hy]
  rw [← hc]
  apply card_le_D
  · intro i hi
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hi
    have hl := F.min'_le x hx
    have hu := F.le_max' x hx
    have he := Int.ediv_le_ediv hpos (sub_le_sub_right hu lo)
    simp only [fibreStepSpan, dite_eq_left hn, Nat.cast_add, Nat.cast_one]
    change 0 ≤ (x-lo)/q^2 ∧ (x-lo)/q^2 < _ + 1
    exact ⟨Int.ediv_nonneg (sub_nonneg.mpr hl) hpos.le, by dsimp [lo] at he ⊢; omega⟩
  · intro i j hi hj r he
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hi
    obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp hj
    apply avoidsSquares_squareStep_preimage hs hq lo _ _ r he
    · change lo+q^2*idx x ∈ F
      rwa [repr hx]
    · change lo+q^2*idx y ∈ F
      rwa [repr hy]

/-- Removing one endpoint pays for the difference between closed and half-open spans. -/
public theorem card_le_one_add_D_fibreStepSpan {F : Finset ℤ} {q : ℤ} (hq : q ≠ 0)
    (hn : F.Nonempty) (hs : AvoidsSquares (F : Set ℤ))
    (hmod : ∀ x ∈ F, q^2 ∣ x - F.min' hn) :
    F.card ≤ 1 + D (fibreStepSpan (q^2) F) := by
  have h := (card_le_D_fibreStepSpan_succ hq hn hs hmod).trans
    (D_add_le (fibreStepSpan (q^2) F) 1)
  have := D_le_length 1
  omega

/-- Every occupied residue contributes one endpoint; its remaining points are
bounded by D of its own quotient span. No enclosing interval or extremality is needed. -/
public theorem card_sub_residueCount_le_sum_D_spans {A : Finset ℤ} {q : ℤ}
    (hq : q ≠ 0) (hs : AvoidsSquares (A : Set ℤ)) :
    A.card - (A.image (fun x ↦ x % q^2)).card ≤
      ∑ r ∈ A.image (fun x ↦ x % q^2), D (fibreStepSpan (q^2)
        (A.filter (fun x ↦ x % q^2 = r))) := by
  let rem := fun x : ℤ ↦ x % q^2
  let F := fun r : ℤ ↦ A.filter (fun x ↦ rem x = r)
  have hb (r : ℤ) (hr : r ∈ A.image rem) : (F r).card ≤ 1 + D (fibreStepSpan (q^2) (F r)) := by
    obtain ⟨x,hx,he⟩ := Finset.mem_image.mp hr
    have hn : (F r).Nonempty := ⟨x, Finset.mem_filter.mpr ⟨hx,he⟩⟩
    apply card_le_one_add_D_fibreStepSpan hq hn
    · exact fun _ _ hy hz ↦ hs (Finset.mem_filter.mp hy).1 (Finset.mem_filter.mp hz).1
    · intro y hy
      apply Int.ModEq.dvd
      exact (Finset.mem_filter.mp ((F r).min'_mem hn)).2.trans (Finset.mem_filter.mp hy).2.symm
  have hsum := Finset.sum_le_sum hb
  have hcount := Finset.card_eq_sum_card_image rem A
  change A.card = ∑ r ∈ A.image rem, (F r).card at hcount
  rw [Finset.sum_add_distrib] at hsum
  simp only [Finset.sum_const, smul_eq_mul, mul_one] at hsum
  change A.card - (A.image rem).card ≤ ∑ r ∈ A.image rem, D (fibreStepSpan (q^2) (F r))
  omega

/-- A finite bound on the sum of inverse scale weights improves the total mass
by the excess exponent at the smallest allowed terminal scale. -/
public theorem terminalMass_le_of_weight_sum {ι : Type*} (I : Finset ι)
    (scale mass : ι → ℝ) {S T β γ budget : ℝ} (hS : 0 ≤ S) (hT : 0 < T) (hγ : β ≤ γ)
    (hscale : ∀ i ∈ I, T ≤ scale i) (hw : ∑ i ∈ I, (scale i) ^ (-β) ≤ budget)
    (hm : ∀ i ∈ I, mass i ≤ S * (2 / scale i) ^ γ) :
    ∑ i ∈ I, mass i ≤ S * (2 : ℝ) ^ γ * T ^ (-(γ - β)) * budget := by
  let C := S * (2 : ℝ) ^ γ * T ^ (-(γ - β))
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hi (i : ι) (h : i ∈ I) : mass i ≤ C * (scale i) ^ (-β) := by
    have hp : 0 < scale i := hT.trans_le (hscale i h)
    have hd := Real.rpow_le_rpow_of_nonpos hT (hscale i h) (by linarith : -(γ - β) ≤ 0)
    calc
      mass i ≤ S * (2 / scale i) ^ γ := hm i h
      _ = (S * (2 : ℝ) ^ γ * (scale i) ^ (-β)) * (scale i) ^ (-(γ - β)) := by
        rw [Real.div_rpow (by norm_num) hp.le, div_eq_mul_inv, ← Real.rpow_neg hp.le,
          show -γ = -β + -(γ - β) by ring, Real.rpow_add hp]
        ring
      _ ≤ (S * (2 : ℝ) ^ γ * (scale i) ^ (-β)) * T ^ (-(γ - β)) :=
        mul_le_mul_of_nonneg_left hd (by positivity)
      _ = C * (scale i) ^ (-β) := by dsimp [C]; ring
  calc
    _ ≤ ∑ i ∈ I, C * (scale i) ^ (-β) := Finset.sum_le_sum hi
    _ = C * ∑ i ∈ I, (scale i) ^ (-β) := (Finset.mul_sum ..).symm
    _ ≤ C * budget := mul_le_mul_of_nonneg_left hw hC

/-- The three-quarter terminal weight bound with integer terminal populations. -/
public theorem terminalCount_le_of_threeQuarters {ι : Type*} (I : Finset ι)
    (scale : ι → ℝ) (count : ι → ℕ) {S T γ : ℝ} (hS : 0 ≤ S) (hT : 1 ≤ T)
    (hγ : 3 / 4 ≤ γ) (hscale : ∀ i ∈ I, T ≤ scale i)
    (hw : ∑ i ∈ I, (scale i) ^ (-(3/4 : ℝ)) ≤ 1)
    (hm : ∀ i ∈ I, (count i : ℝ) ≤ S * (2 / scale i) ^ γ) :
    ((∑ i ∈ I, count i : ℕ) : ℝ) ≤ S * (2 : ℝ) ^ γ * T ^ (-(γ - 3/4)) := by
  simpa only [Nat.cast_sum, mul_one] using
    terminalMass_le_of_weight_sum I scale (fun i ↦ (count i : ℝ)) hS (by linarith : 0 < T)
      hγ hscale hw hm

end MathlibResearch.SquareBlocks
