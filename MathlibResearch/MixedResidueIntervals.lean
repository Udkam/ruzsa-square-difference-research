module

public import MathlibResearch.Extremal
public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.SpecificFunctions.Pow

namespace MathlibResearch.MixedResidueIntervals

open MathlibResearch.SquareBlocks

/-- A square difference allowed by the common divisor can only point from a
row whose entire real interval lies before the other row. -/
public structure Layout (k : ℕ) (M : ℝ) where
  root : Fin k → ℕ
  positive : ∀ i, 0 < root i
  residue : Fin k → ℤ
  left : Fin k → ℝ
  right : Fin k → ℝ
  lower : ∀ i, 0 ≤ left i
  upper : ∀ i, right i ≤ M
  width : ∀ i, left i + (root i : ℝ)^2 ≤ right i
  order : ∀ i j, i ≠ j →
    ∀ z : ZMod ((root i ^ 2).gcd (root j ^ 2)),
      (residue i : ZMod _) - (residue j : ZMod _) = z^2 → right i ≤ left j

variable {k : ℕ} {M : ℝ}

private noncomputable def shiftAt (R : Layout k M) (scale : ℝ) (i : Fin k) : ℤ :=
  ⌊(scale * R.left i - R.residue i) / (R.root i : ℝ)^2⌋ + 1

/-- Offset in the integer parameter of the arithmetic progression. -/
public noncomputable def shift (R : Layout k M) (L : ℕ) (i : Fin k) : ℤ :=
  shiftAt R L i

private noncomputable def pointAt (R : Layout k M) (scale : ℝ) (i : Fin k) (x : ℤ) : ℤ :=
  (R.residue i - 1) + (R.root i : ℤ)^2 * (shiftAt R scale i + x)

public noncomputable def point (R : Layout k M) (L : ℕ) (i : Fin k) (x : ℤ) : ℤ :=
  pointAt R L i x

private theorem inBoxAt (R : Layout k M) {scale : ℝ} (i : Fin k) {width : ℕ}
    (room : scale * R.left i + (R.root i : ℝ)^2 * width ≤ scale * R.right i)
    {x : ℤ} (hx : x ∈ Set.Ico 0 (width : ℤ)) :
    (pointAt R scale i x : ℝ) + 1 ∈ Set.Ioc (scale * R.left i) (scale * R.right i) := by
  let m : ℝ := (R.root i : ℝ)^2
  have hm : 0 < m := sq_pos_of_pos (by exact_mod_cast R.positive i)
  let w : ℝ := (scale * R.left i - R.residue i) / m
  have hw : w*m = scale * R.left i - R.residue i := div_mul_cancel₀ _ hm.ne'
  have hlo := mul_lt_mul_of_pos_right (Int.lt_floor_add_one w) hm
  have hhi := mul_le_mul_of_nonneg_right (Int.floor_le w) hm.le
  rw [hw] at hlo hhi
  have hx₀ : (0 : ℝ) ≤ x := by exact_mod_cast hx.1
  have hx₁ : (x : ℝ) + 1 ≤ width := by
    exact_mod_cast (show x + 1 ≤ (width : ℤ) by have := hx.2; omega)
  have he : (pointAt R scale i x : ℝ) + 1 = R.residue i + m * (((⌊w⌋ : ℝ) + 1) + x) := by
    simp [pointAt, shiftAt, m, w]
    ring
  rw [he]
  change _ < _ ∧ _ ≤ _
  change scale * R.left i + m * width ≤ _ at room
  constructor
  · nlinarith only [hlo, mul_nonneg hm.le hx₀]
  · nlinarith only [hhi, room, mul_le_mul_of_nonneg_left hx₁ hm.le]

private theorem uniformRoom (R : Layout k M) (L : ℕ) (i : Fin k) :
    (L : ℝ) * R.left i + (R.root i : ℝ)^2 * L ≤ L * R.right i := by
  simpa [mul_add, mul_comm (L : ℝ) ((R.root i : ℝ)^2)] using
    mul_le_mul_of_nonneg_left (R.width i) (show (0 : ℝ) ≤ L by positivity)

/-- The first admissible residue strictly after the left endpoint fits L positions. -/
public theorem in_box (R : Layout k M) (L : ℕ) (i : Fin k) {x : ℤ}
    (hx : x ∈ Set.Ico 0 (L : ℤ)) :
    (point R L i x : ℝ) + 1 ∈ Set.Ioc ((L : ℝ) * R.left i) ((L : ℝ) * R.right i) :=
  inBoxAt R i (uniformRoom R L i) hx

private theorem separateAt (R : Layout k M) {scale : ℝ} (hscale : 0 ≤ scale)
    {i j : Fin k} (ij : i ≠ j) {x y : ℤ}
    (hx : (pointAt R scale i x : ℝ) + 1 ∈ Set.Ioc (scale * R.left i) (scale * R.right i))
    (hy : (pointAt R scale j y : ℝ) + 1 ∈ Set.Ioc (scale * R.left j) (scale * R.right j))
    (r : ℤ) : pointAt R scale i x - pointAt R scale j y ≠ r^2 := by
  intro he
  let g := (R.root i ^ 2).gcd (R.root j ^ 2)
  have hi : ((R.root i : ZMod g)^2) = 0 := by
    rw [← Nat.cast_pow]
    exact (ZMod.natCast_eq_zero_iff _ _).2 (Nat.gcd_dvd_left (R.root i ^ 2) (R.root j ^ 2))
  have hj : ((R.root j : ZMod g)^2) = 0 := by
    rw [← Nat.cast_pow]
    exact (ZMod.natCast_eq_zero_iff _ _).2 (Nat.gcd_dvd_right (R.root i ^ 2) (R.root j ^ 2))
  have hz := congrArg (Int.castRingHom (ZMod g)) he
  have horder := R.order i j ij (r : ZMod g) (by simpa [pointAt, hi, hj] using hz)
  have hlt := (hx.2.trans (mul_le_mul_of_nonneg_left horder hscale)).trans_lt hy.1
  have hlt' : pointAt R scale i x < pointAt R scale j y := by exact_mod_cast (lt_of_add_lt_add_right hlt)
  linarith only [he, sq_nonneg r, hlt']

private noncomputable def outputAt (R : Layout k M) (scale : ℝ) (A : Fin k → Finset ℤ) : Finset ℤ :=
  Finset.univ.biUnion (fun i ↦ (A i).image (pointAt R scale i))

/-- Each row can use a different input set of width L. -/
public noncomputable def output (R : Layout k M) (L : ℕ) (A : Fin k → Finset ℤ) : Finset ℤ :=
  outputAt R L A

private theorem transferAt (R : Layout k M) {scale : ℝ} (hscale : 0 ≤ scale)
    (A : Fin k → Finset ℤ) (width : Fin k → ℕ)
    (room : ∀ i, scale * R.left i + (R.root i : ℝ)^2 * width i ≤ scale * R.right i)
    (inside : ∀ i, (A i : Set ℤ) ⊆ Set.Ico 0 (width i : ℤ))
    (free : ∀ i, AvoidsSquares (A i : Set ℤ)) :
    (outputAt R scale A).card = ∑ i, (A i).card ∧
    (outputAt R scale A : Set ℤ) ⊆ Set.Ico 0 (⌊M * scale⌋₊ : ℤ) ∧
    AvoidsSquares (outputAt R scale A : Set ℤ) := by
  classical
  have box (i : Fin k) {x : ℤ} (hx : x ∈ A i) := inBoxAt R i (room i) (inside i hx)
  have hn (i : Fin k) : (R.root i : ℤ)^2 ≠ 0 :=
    pow_ne_zero 2 (by exact_mod_cast (R.positive i).ne')
  have inj (i : Fin k) : Function.Injective (pointAt R scale i) := by
    intro x y h
    exact add_left_cancel (mul_left_cancel₀ (hn i) (add_left_cancel h))
  have dis : (↑(Finset.univ : Finset (Fin k)) : Set (Fin k)).PairwiseDisjoint
      (fun i ↦ (A i).image (pointAt R scale i)) := by
    intro i _ j _ hij
    apply Finset.disjoint_left.mpr
    intro z hzi hzj
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hzi
    obtain ⟨y,hy,he⟩ := Finset.mem_image.mp hzj
    exact separateAt R hscale hij (box i hx) (box j hy) 0 (by simp [he])
  have mem {z : ℤ} (h : z ∈ outputAt R scale A) :
      ∃ i, ∃ x ∈ A i, pointAt R scale i x = z := by
    obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
    exact ⟨i, Finset.mem_image.mp hi⟩
  refine ⟨?_, ?_, ?_⟩
  · simp [outputAt, Finset.card_biUnion dis, Finset.card_image_of_injective _ (inj _)]
  · intro z hz
    obtain ⟨i,x,hx,rfl⟩ := mem hz
    obtain ⟨hl,hu⟩ := box i hx
    have h₀ := (mul_nonneg hscale (R.lower i)).trans_lt hl
    have h₁ := hu.trans (mul_le_mul_of_nonneg_left (R.upper i) hscale)
    rw [mul_comm scale M] at h₁
    have hz₀ : 0 < pointAt R scale i x + 1 := by exact_mod_cast h₀
    have hz₁ : pointAt R scale i x + 1 ≤ ⌊M * scale⌋ := Int.le_floor.mpr (by exact_mod_cast h₁)
    change 0 ≤ _ ∧ _ < (⌊M * scale⌋₊ : ℤ)
    rw [Int.natCast_floor_eq_floor (h₀.le.trans h₁)]
    omega
  · intro x y hx hy r he
    obtain ⟨i,u,hu,rfl⟩ := mem hx
    obtain ⟨j,v,hv,rfl⟩ := mem hy
    by_cases h : i = j
    · subst j
      have heq : (R.root i : ℤ)^2 * (u-v) = r^2 := by
        unfold pointAt at he
        linear_combination he
      obtain ⟨t, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
        (show (R.root i : ℤ)^2 ∣ r^2 from ⟨u-v,heq.symm⟩)
      rw [mul_pow] at heq
      rw [free i hu hv t (mul_left_cancel₀ (hn i) heq)]
    · exact (separateAt R hscale h (box i hu) (box j hv) r he).elim

public theorem transfer (R : Layout k M) (L : ℕ) (A : Fin k → Finset ℤ)
    (inside : ∀ i, (A i : Set ℤ) ⊆ Set.Ico 0 (L : ℤ))
    (free : ∀ i, AvoidsSquares (A i : Set ℤ)) :
    (output R L A).card = ∑ i, (A i).card ∧
    (output R L A : Set ℤ) ⊆ Set.Ico 0 (⌊M * L⌋₊ : ℤ) ∧
    AvoidsSquares (output R L A : Set ℤ) :=
  transferAt R (by positivity) A (fun _ ↦ L) (uniformRoom R L) inside free

/-- At a common real scale, a row may spend its own box width on an extremizer. -/
public theorem growth_variable (R : Layout k M) {scale : ℝ} (hscale : 0 ≤ scale)
    (width : Fin k → ℕ)
    (room : ∀ i, scale * R.left i + (R.root i : ℝ)^2 * width i ≤ scale * R.right i) :
    ∑ i, D (width i) ≤ D ⌊M * scale⌋₊ := by
  classical
  choose A hi hf hc using fun i ↦ exists_extremizer (width i)
  obtain ⟨hcard, hout, hfree⟩ := transferAt R hscale A width room hi hf
  simpa only [hcard, hc] using card_le_D hout hfree

private theorem scaledSpanRoom (R : Layout k M) (span : Fin k → ℝ)
    (nonneg : ∀ i, 0 ≤ span i)
    (fits : ∀ i, R.left i + (R.root i : ℝ)^2 * span i ≤ R.right i)
    {scale : ℝ} (hscale : 0 ≤ scale) (i : Fin k) :
    scale * R.left i + (R.root i : ℝ)^2 * (⌊scale * span i⌋₊ : ℝ) ≤
      scale * R.right i := by
  have hf := Nat.floor_le (mul_nonneg hscale (nonneg i))
  calc
    scale * R.left i + (R.root i : ℝ)^2 * (⌊scale * span i⌋₊ : ℝ)
        ≤ scale * R.left i + (R.root i : ℝ)^2 * (scale * span i) :=
      add_le_add le_rfl (mul_le_mul_of_nonneg_left hf (sq_nonneg _))
    _ = scale * (R.left i + (R.root i : ℝ)^2 * span i) := by ring
    _ ≤ scale * R.right i := mul_le_mul_of_nonneg_left (fits i) hscale

/-- Filling all dilated rows attains the sum of the short capacities and
preserves the interval and residue of every output point. -/
public theorem exists_scaled_filling (R : Layout k M) (span : Fin k → ℝ)
    (nonneg : ∀ i, 0 ≤ span i)
    (fits : ∀ i, R.left i + (R.root i : ℝ)^2 * span i ≤ R.right i)
    {scale : ℝ} (hscale : 0 ≤ scale) :
    ∃ B : Finset ℤ, B.card = ∑ i, D ⌊scale * span i⌋₊ ∧
      (B : Set ℤ) ⊆ Set.Ico 0 (⌊M * scale⌋₊ : ℤ) ∧ AvoidsSquares (B : Set ℤ) ∧
      ∀ x ∈ B, ∃ i, (x : ℝ) + 1 ∈ Set.Ioc (scale * R.left i) (scale * R.right i) ∧
        (x : ZMod (R.root i ^ 2)) = ((R.residue i - 1 : ℤ) : ZMod (R.root i ^ 2)) := by
  classical
  let width (i : Fin k) := ⌊scale * span i⌋₊
  have room := scaledSpanRoom R span nonneg fits hscale
  choose A hi hf hc using fun i ↦ exists_extremizer (width i)
  obtain ⟨hcard, hout, hfree⟩ := transferAt R hscale A width room hi hf
  refine ⟨outputAt R scale A, ?_, hout, hfree, ?_⟩
  · simpa only [hc] using hcard
  · intro x h
    obtain ⟨i, _, hrow⟩ := Finset.mem_biUnion.mp h
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hrow
    refine ⟨i, inBoxAt R i (room i) (hi i hy), ?_⟩
    have hm : ((R.root i : ZMod (R.root i ^ 2)) ^ 2) = 0 := by
      rw [← Nat.cast_pow]
      exact (ZMod.natCast_eq_zero_iff _ _).2 (dvd_refl _)
    simp [pointAt, hm]

/-- A single layout gives simultaneous capacity bounds at every real dilation. -/
public theorem growth_scaled_spans (R : Layout k M) (span : Fin k → ℝ)
    (nonneg : ∀ i, 0 ≤ span i)
    (fits : ∀ i, R.left i + (R.root i : ℝ)^2 * span i ≤ R.right i)
    {scale : ℝ} (hscale : 0 ≤ scale) :
    ∑ i, D ⌊scale * span i⌋₊ ≤ D ⌊M * scale⌋₊ := by
  obtain ⟨_, hcard, hout, hfree, _⟩ := exists_scaled_filling R span nonneg fits hscale
  simpa only [hcard] using card_le_D hout hfree

public theorem growth_floor (R : Layout k M) (L : ℕ) : k * D L ≤ D ⌊M * L⌋₊ := by
  obtain ⟨A,hi,hs,hcard⟩ := exists_extremizer L
  obtain ⟨hc,ho,hf⟩ := transfer R L (fun _ ↦ A) (fun _ ↦ hi) (fun _ ↦ hs)
  have h := card_le_D ho hf
  simpa [hc, hcard] using h

public theorem growth {budget : ℕ} (R : Layout k budget) (L : ℕ) : k * D L ≤ D (budget*L) := by
  simpa only [← Nat.cast_mul, Nat.floor_natCast] using growth_floor R L

/-- Summing the active widths by cells and then applying concave Jensen
bounds the moment of the individual row widths. -/
public theorem spanMoment_le {ι κ : Type*} (rows : Finset ι) (cells : Finset κ)
    (width : κ → ℝ) (active : ι → κ → Prop) [DecidableRel active]
    (capacity : ℕ) {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t ≤ 1)
    (hnonneg : ∀ c ∈ cells, 0 ≤ width c)
    (hwidth : ∑ c ∈ cells, width c ≤ 1)
    (hcapacity : ∀ c ∈ cells, (rows.filter fun i ↦ active i c).card ≤ capacity) :
    (∑ i ∈ rows, (∑ c ∈ cells, if active i c then width c else 0) ^ t) ≤
      (rows.card : ℝ) ^ (1 - t) * (capacity : ℝ) ^ t := by
  by_cases hempty : rows = ∅
  · rw [hempty, Finset.sum_empty]
    positivity
  let span (i : ι) : ℝ := ∑ c ∈ cells, if active i c then width c else 0
  change (∑ i ∈ rows, span i ^ t) ≤ _
  have hs (i : ι) : 0 ≤ span i := by
    exact Finset.sum_nonneg fun c hc ↦ ite_nonneg (hnonneg c hc) le_rfl
  have htotal : ∑ i ∈ rows, span i ≤ (capacity : ℝ) := by
    unfold span
    rw [Finset.sum_comm]
    calc
      _ = ∑ c ∈ cells, ((rows.filter fun i ↦ active i c).card : ℝ) * width c := by
        apply Finset.sum_congr rfl
        intro c _
        rw [← Finset.sum_filter]
        simp
      _ ≤ ∑ c ∈ cells, (capacity : ℝ) * width c := by
        exact Finset.sum_le_sum fun c hc ↦
          mul_le_mul_of_nonneg_right (by exact_mod_cast hcapacity c hc) (hnonneg c hc)
      _ ≤ (capacity : ℝ) := by
        rw [← Finset.mul_sum]
        simpa using mul_le_mul_of_nonneg_left hwidth (by positivity : 0 ≤ (capacity : ℝ))
  let k : ℝ := rows.card
  have hk : 0 < k := by
    change (0 : ℝ) < (rows.card : ℝ)
    exact_mod_cast Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hempty)
  have hj := (Real.concaveOn_rpow ht₀ ht₁).le_map_sum
    (t := rows) (w := fun _ ↦ k⁻¹) (p := span)
    (fun _ _ ↦ inv_nonneg.mpr hk.le)
    (by
      rw [Finset.sum_const, nsmul_eq_mul]
      change k * k⁻¹ = 1
      exact mul_inv_cancel₀ hk.ne')
    (fun i _ ↦ hs i)
  simp only [smul_eq_mul, ← Finset.mul_sum] at hj
  rw [Real.mul_rpow (inv_nonneg.mpr hk.le) (Finset.sum_nonneg fun i _ ↦ hs i)] at hj
  have hmul := mul_le_mul_of_nonneg_left hj hk.le
  calc
    (∑ i ∈ rows, span i ^ t) ≤ k * (k⁻¹ ^ t * (∑ i ∈ rows, span i) ^ t) := by
      simpa [mul_assoc, hk.ne'] using hmul
    _ = k ^ (1 - t) * (∑ i ∈ rows, span i) ^ t := by
      rw [← mul_assoc, Real.inv_rpow hk.le, Real.rpow_sub hk, Real.rpow_one, div_eq_mul_inv]
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (Real.rpow_le_rpow (Finset.sum_nonneg fun i _ ↦ hs i) htotal ht₀)
      (Real.rpow_nonneg hk.le _)

end MathlibResearch.MixedResidueIntervals

#print axioms MathlibResearch.MixedResidueIntervals.transfer
#print axioms MathlibResearch.MixedResidueIntervals.growth_floor
#print axioms MathlibResearch.MixedResidueIntervals.growth_variable
#print axioms MathlibResearch.MixedResidueIntervals.exists_scaled_filling
#print axioms MathlibResearch.MixedResidueIntervals.growth_scaled_spans
#print axioms MathlibResearch.MixedResidueIntervals.growth
#print axioms MathlibResearch.MixedResidueIntervals.spanMoment_le
