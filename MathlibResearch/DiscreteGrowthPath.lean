module

public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Algebra.Order.Floor.Semiring
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.Linarith

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- On a finite interval a good position admits a forward jump at slope
`β`. A bad position takes one step at slope `κ`. The total loss is bounded
by the sum of all bad unit widths, including positions the path skips. -/
public theorem discrete_growth_path (s X : ℕ) (hs : s ≤ X) (f w : ℕ → ℝ)
    (bad : ℕ → Prop) [DecidablePred bad] (κ β : ℝ) (hslopes : κ ≤ β)
    (hw : Monotone w)
    (hbad : ∀ n, s ≤ n → n < X → bad n →
      κ * (w (n + 1) - w n) ≤ f (n + 1) - f n)
    (hgood : ∀ n, s ≤ n → n < X → ¬ bad n → ∃ v, n < v ∧ v ≤ X ∧
      β * (w v - w n) ≤ f v - f n) :
    β * (w X - w s) -
      (β - κ) * (∑ n ∈ Finset.Ico s X, if bad n then w (n + 1) - w n else 0)
      ≤ f X - f s := by
  let cost (n : ℕ) := if bad n then w (n + 1) - w n else 0
  let totalCost (n : ℕ) := ∑ k ∈ Finset.range n, cost k
  have step (n : ℕ) : totalCost (n + 1) = totalCost n + cost n := Finset.sum_range_succ ..
  have mono : Monotone totalCost := by
    apply monotone_nat_of_le_succ
    intro n
    rw [step]
    apply le_add_of_nonneg_right
    dsimp [cost]
    split
    · exact sub_nonneg.mpr (hw (Nat.le_succ n))
    · exact le_rfl
  have tail : ∀ d n : ℕ, X - n = d → s ≤ n → n ≤ X →
      β * (w X - w n) - (β - κ) * (totalCost X - totalCost n) ≤ f X - f n := by
    intro d
    induction d using Nat.strong_induction_on with
    | ind d ih =>
      intro n hd hn hx
      by_cases he : n = X
      · simp [he]
      have hlt : n < X := by omega
      by_cases hb : bad n
      · have ht := ih (X - (n + 1)) (by omega) (n + 1) rfl (by omega) (by omega)
        rw [step] at ht
        simp only [cost, ite_eq_left hb] at ht
        linarith only [ht, hbad n hn hlt hb]
      · obtain ⟨v, hv, hvX, hg⟩ := hgood n hn hlt hb
        have ht := ih (X - v) (by omega) v rfl (by omega) hvX
        have hskip := mul_le_mul_of_nonneg_left (mono hv.le) (sub_nonneg.mpr hslopes)
        linarith only [ht, hg, hskip]
  have hsum : (∑ n ∈ Finset.Ico s X, cost n) = totalCost X - totalCost s :=
    Finset.sum_Ico_eq_sub _ hs
  change β * (w X - w s) - (β - κ) * (∑ n ∈ Finset.Ico s X, cost n) ≤ f X - f s
  rw [hsum]
  exact tail (X - s) s rfl le_rfl hs

/-- The logarithmic weight gives the sum of the logarithmic widths of
precisely those unit intervals whose left endpoint is bad. -/
public theorem logarithmic_growth_path (X : ℕ) (hX : 1 ≤ X) (f : ℕ → ℝ)
    (bad : ℕ → Prop) [DecidablePred bad] (κ β : ℝ) (hslopes : κ ≤ β)
    (hbad : ∀ n : ℕ, 1 ≤ n → n < X → bad n →
      κ * (Real.log (n + 1 : ℕ) - Real.log n) ≤ f (n + 1) - f n)
    (hgood : ∀ n : ℕ, 1 ≤ n → n < X → ¬ bad n → ∃ v : ℕ, n < v ∧ v ≤ X ∧
      β * (Real.log v - Real.log n) ≤ f v - f n) :
    β * Real.log X - (β - κ) *
      (∑ n ∈ (Finset.Ico 1 X).filter bad, (Real.log (n + 1 : ℕ) - Real.log n))
      ≤ f X - f 1 := by
  have hm : Monotone (fun n : ℕ ↦ Real.log n) := by
    intro m n hmn
    by_cases hm0 : m = 0
    · simpa [hm0] using Real.log_natCast_nonneg n
    · apply Real.log_le_log (by exact_mod_cast Nat.pos_of_ne_zero hm0)
      exact_mod_cast hmn
  rw [Finset.sum_filter]
  simpa only [Nat.cast_one, Real.log_one, sub_zero] using
    discrete_growth_path 1 X hX f (fun n : ℕ ↦ Real.log n) bad κ β hslopes hm hbad hgood

#print axioms discrete_growth_path
#print axioms logarithmic_growth_path

/-- A positive excursion above a chord forces a midpoint excess somewhere in
the same interval, with no continuity assumption on the function. -/
public theorem exists_midpoint_excess_of_endpoint_zero (f : ℝ → ℝ) {lo hi x : ℝ}
    (hx : x ∈ Set.Icc lo hi) (hlo : f lo = 0) (hhi : f hi = 0) (hpos : 0 < f x)
    (hbounded : BddAbove (f '' Set.Icc lo hi)) :
    ∃ u ∈ Set.Icc lo hi, ∃ v ∈ Set.Icc lo hi, u ≤ v ∧
      f x / 4 ≤ f ((u + v) / 2) - (f u + f v) / 2 := by
  let values := f '' Set.Icc lo hi
  let upper := sSup values
  have hxVal : f x ∈ values := ⟨x, hx, rfl⟩
  have hne : values.Nonempty := ⟨f x, hxVal⟩
  have hcap (y : ℝ) (hy : y ∈ Set.Icc lo hi) : f y ≤ upper :=
    le_csSup hbounded ⟨y, hy, rfl⟩
  have hends : lo ≤ hi := hx.1.trans hx.2
  by_contra hnone
  have small (u v : ℝ) (hu : u ∈ Set.Icc lo hi) (hv : v ∈ Set.Icc lo hi) (huv : u ≤ v) :
      f ((u + v) / 2) - (f u + f v) / 2 < f x / 4 := by
    exact lt_of_not_ge (fun hn ↦ hnone ⟨u, hu, v, hv, huv, hn⟩)
  have hpoint (y : ℝ) (hy : y ∈ Set.Icc lo hi) : f y ≤ upper / 2 + f x / 4 := by
    obtain ⟨hylo, hyhi⟩ := hy
    by_cases hmid : y ≤ (lo + hi) / 2
    · let v := 2 * y - lo
      have hv : v ∈ Set.Icc lo hi := ⟨by dsimp [v]; linarith, by dsimp [v]; linarith⟩
      have mid : (lo + v) / 2 = y := by dsimp [v]; ring
      have hb := small lo v ⟨le_rfl, hends⟩ hv hv.1
      rw [mid, hlo] at hb
      linarith only [hb, hcap v hv]
    · let u := 2 * y - hi
      have hu : u ∈ Set.Icc lo hi := ⟨by dsimp [u]; linarith, by dsimp [u]; linarith⟩
      have mid : (u + hi) / 2 = y := by dsimp [u]; ring
      have hb := small u hi hu ⟨hends, le_rfl⟩ hu.2
      rw [mid, hhi] at hb
      linarith only [hb, hcap u hu]
  have hs : upper ≤ upper / 2 + f x / 4 := csSup_le hne (by
    rintro _ ⟨y, hy, rfl⟩
    exact hpoint y hy)
  linarith only [hs, hcap x hx, hpos]

#print axioms exists_midpoint_excess_of_endpoint_zero

/-- A chord error on two adjacent intervals bounds the loss between their
secant increments, without requiring the intervals to have equal length. -/
public theorem weighted_secant_loss_of_chord_error {left right first middle last error : ℝ}
    (hl : 0 < left) (hr : 0 < right)
    (hchord : middle ≤ (right * first + left * last) / (left + right) + error) :
    right * (middle - first) ≤ left * (last - middle) + (left + right) * error := by
  have hsub : middle - error ≤ (right * first + left * last) / (left + right) := by
    linarith only [hchord]
  have hmul := (le_div_iff₀ (add_pos hl hr)).mp hsub
  nlinarith only [hmul]

#print axioms weighted_secant_loss_of_chord_error

/-- A monotone growth profile lies between its average over the interval on
its left and its average over the interval on its right. -/
public theorem monotone_between_interval_means {f : ℝ → ℝ} (hf : Monotone f)
    {left center right : ℝ} (hl : left < center) (hr : center < right) :
    (∫ x in left..center, f x) / (center - left) ≤ f center ∧
      f center ≤ (∫ x in center..right, f x) / (right - center) := by
  constructor
  · apply (div_le_iff₀ (sub_pos.mpr hl)).mpr
    calc
      (∫ x in left..center, f x) ≤ ∫ _ in left..center, f center :=
        intervalIntegral.integral_mono_on hl.le hf.intervalIntegrable intervalIntegrable_const
          (fun _ hx ↦ hf hx.2)
      _ = f center * (center - left) := by rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
  · apply (le_div_iff₀ (sub_pos.mpr hr)).mpr
    calc
      f center * (right - center) = ∫ _ in center..right, f center := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      _ ≤ ∫ x in center..right, f x :=
        intervalIntegral.integral_mono_on hr.le intervalIntegrable_const hf.intervalIntegrable
          (fun _ hx ↦ hf hx.1)

#print axioms monotone_between_interval_means

/-- Rounding cumulative weights gives one selection valid at every prefix.
A location of weight zero is never selected. -/
public theorem exists_prefix_selection_eq_floor (w : ℕ → ℝ)
    (hnonneg : ∀ i, 0 ≤ w i) (hleone : ∀ i, w i ≤ 1) :
    ∃ keep : ℕ → Prop, ∃ dec : DecidablePred keep,
      (∀ i, keep i → 0 < w i) ∧
      ∀ n, (@Finset.filter ℕ keep dec (Finset.range n)).card =
        ⌊∑ i ∈ Finset.range n, w i⌋₊ := by
  classical
  let total (n : ℕ) := ∑ i ∈ Finset.range n, w i
  let keep (i : ℕ) := ⌊total i⌋₊ < ⌊total (i + 1)⌋₊
  let dec : DecidablePred keep := Classical.decPred keep
  let _ : DecidablePred keep := dec
  have step (n : ℕ) : total (n + 1) = total n + w n := Finset.sum_range_succ ..
  refine ⟨keep, dec, ?_, ?_⟩
  · intro i hi
    by_contra hn
    have hz : w i = 0 := le_antisymm (not_lt.mp hn) (hnonneg i)
    dsimp [keep] at hi
    rw [step, hz, add_zero] at hi
    exact (lt_irrefl _ hi)
  · intro n
    change ((Finset.range n).filter keep).card = ⌊total n⌋₊
    induction n with
    | zero => simp [total]
    | succ n ih =>
      have hnonneg_total : 0 ≤ total n :=
        Finset.sum_nonneg fun i _ ↦ hnonneg i
      have hlo := Nat.floor_mono (show total n ≤ total (n + 1) by
        rw [step]
        exact le_add_of_nonneg_right (hnonneg n))
      have hhi := Nat.floor_mono (show total (n + 1) ≤ total n + 1 by
        rw [step]
        exact add_le_add le_rfl (hleone n))
      rw [Nat.floor_add_one hnonneg_total] at hhi
      rw [Finset.range_add_one]
      by_cases hn : keep n
      · rw [Finset.filter_insert, ite_eq_left hn, Finset.card_insert_of_notMem]
        · dsimp [keep] at hn
          omega
        · simp
      · rw [Finset.filter_insert, ite_eq_right hn]
        dsimp [keep] at hn
        omega

#print axioms exists_prefix_selection_eq_floor

end MathlibResearch.SquareBlocks
