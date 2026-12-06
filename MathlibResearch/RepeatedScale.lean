module

public import MathlibResearch.GrowthExponent
public import Mathlib.Topology.Order.LiminfLimsup
import Mathlib.Analysis.SpecificLimits.Basic

/-!
# Repeating one dyadic scale

A near-optimal scale need only reproduce its normalized size along sufficiently
large multiples of its own length. The construction may vary with the multiple.
-/

namespace MathlibResearch.SquareBlocks

open Filter
open scoped Topology

@[expose] public noncomputable def dyadicRate (m : ℕ) : ℝ := dyadicLogSize m / m

private theorem rate_bounded : atTop.IsBoundedUnder (· ≤ ·) dyadicRate := by
  apply isBoundedUnder_of_eventually_le (a := Real.log 2)
  filter_upwards [eventually_ge_atTop 1] with m hm
  have hlog := Real.log_le_log
    (by exact_mod_cast (one_le_D (by positivity : 0 < 2 ^ m) : 0 < D (2 ^ m)))
    (by exact_mod_cast D_le_length (2 ^ m) : (D (2 ^ m) : ℝ) ≤ (2 ^ m : ℕ))
  apply (div_le_iff₀ (by exact_mod_cast (hm : 0 < m) : (0 : ℝ) < m)).mpr
  simpa [dyadicLogSize, Real.log_pow, mul_comm] using hlog

private theorem rate_nonneg (m : ℕ) : 0 ≤ dyadicRate m :=
  div_nonneg (Real.log_nonneg (by exact_mod_cast one_le_D (by positivity : 0 < 2 ^ m))) (by positivity)

private theorem dyadic_rate_of_growth {L : ℝ}
    (h : Tendsto (fun N : ℕ => Real.log (D N) / Real.log N) atTop (𝓝 L)) :
    Tendsto dyadicRate atTop (𝓝 (L * Real.log 2)) := by
  have hpow : Tendsto (fun k : ℕ => (2 : ℕ) ^ k) atTop atTop :=
    (pow_right_strictMono₀ (by decide : 1 < (2 : ℕ))).tendsto_atTop
  apply ((h.comp hpow).mul_const (Real.log 2)).congr'
  filter_upwards [eventually_ne_atTop 0] with m hm
  dsimp [dyadicRate, dyadicLogSize]
  simp only [Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
  field_simp [ne_of_gt (Real.log_pos (by norm_num : (1 : ℝ) < 2))]

private theorem dyadic_log_mono : Monotone dyadicLogSize := by
  intro a b hab
  exact Real.log_le_log (by exact_mod_cast (one_le_D (by positivity : 0 < 2 ^ a) : 0 < D (2 ^ a)))
    (by exact_mod_cast D_monotone ((pow_right_strictMono₀ (by decide : 1 < (2 : ℕ))).monotone hab))

/-- An eventual lower bound along multiples of one fixed positive length
extends, up to an arbitrarily small slack, to all sufficiently large lengths. -/
public theorem eventually_lt_rate_of_multiples {m : ℕ} (hm : 0 < m) {b c : ℝ} (hcb : c < b)
    (hseed : ∀ᶠ j : ℕ in atTop, b ≤ dyadicRate (m * j)) :
    ∀ᶠ n : ℕ in atTop, c < dyadicRate n := by
  refine .atTop_of_arithmetic hm.ne' fun r _ ↦ ?_
  have hmult : Tendsto (fun j : ℕ => m * j) atTop atTop :=
    tendsto_atTop_mono (fun j ↦ Nat.le_mul_of_pos_left j hm) tendsto_id
  have hratio := (tendsto_natCast_div_add_atTop (r : ℝ)).comp hmult
  have hb : Tendsto (fun j : ℕ => b * (((m * j : ℕ) : ℝ) / ((m * j : ℕ) + r)))
      atTop (𝓝 b) := by simpa using hratio.const_mul b
  filter_upwards [hseed, hb.eventually (lt_mem_nhds hcb), eventually_ge_atTop 1] with j hj hlt hj₀
  apply lt_of_lt_of_le hlt
  change b * (((m * j : ℕ) : ℝ) / ((m * j : ℕ) + r)) ≤ dyadicLogSize (m * j + r) / (m * j + r : ℕ)
  rw [mul_div_assoc', Nat.cast_add]
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact ((le_div_iff₀ (by exact_mod_cast Nat.mul_pos hm (hj₀ : 0 < j) :
    (0 : ℝ) < (m * j : ℕ))).mp hj).trans (dyadic_log_mono (Nat.le_add_right _ _))

private theorem uniform_repetitions_of_growth (hg : GrowthExponentExists) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, ∀ j : ℕ, 0 < j → dyadicRate m - ε ≤ dyadicRate (m * j) := by
  obtain ⟨L, hL⟩ := hg
  have hr := dyadic_rate_of_growth hL
  have hcut := (hr.eventually (lt_mem_nhds (show L * Real.log 2 - ε / 2 < _ by linarith))).and
    (hr.eventually (gt_mem_nhds (show L * Real.log 2 < L * Real.log 2 + ε / 2 by linarith)))
  obtain ⟨N, hN⟩ := eventually_atTop.mp hcut
  filter_upwards [eventually_ge_atTop N] with m hm
  intro j hj
  have h₁ := (hN m hm).2
  have h₂ := (hN (m * j) (hm.trans (Nat.le_mul_of_pos_right m hj))).1
  linarith

/-- Only one near-limsup seed is needed at each tolerance; the lower bound
may discard finitely many repetitions of that seed. -/
public theorem growthExponentExists_iff_repeated_seeds :
    GrowthExponentExists ↔ ∀ ε : ℝ, 0 < ε → ∃ m : ℕ, 0 < m ∧
      limsup dyadicRate atTop - ε < dyadicRate m ∧
      ∀ᶠ j : ℕ in atTop, dyadicRate m - ε ≤ dyadicRate (m * j) := by
  constructor
  · intro hg ε hε
    obtain ⟨L, hL⟩ := hg
    have hr := dyadic_rate_of_growth hL
    rw [hr.limsup_eq]
    have hhi := hr.eventually (lt_mem_nhds (show L * Real.log 2 - ε < _ by linarith))
    obtain ⟨m, hcut, hlarge, hm⟩ :=
      ((uniform_repetitions_of_growth ⟨L, hL⟩ ε hε).and (hhi.and (eventually_ge_atTop 1))).exists
    exact ⟨m, hm, hlarge, (eventually_ge_atTop 1).mono fun j hj ↦ hcut j hj⟩
  · intro h
    let S := limsup dyadicRate atTop
    have hr : Tendsto dyadicRate atTop (𝓝 S) := by
      refine tendsto_order.mpr ⟨fun b hb ↦ ?_, fun b hb ↦ eventually_lt_of_limsup_lt hb rate_bounded⟩
      let ε := (S - b) / 3
      obtain ⟨m, hm, hgood, hrepeat⟩ := h ε (by dsimp [ε]; linarith)
      change S - ε < dyadicRate m at hgood
      exact eventually_lt_rate_of_multiples hm (by dsimp [ε] at *; linarith : b < dyadicRate m - ε) hrepeat
    exact ⟨_, growth_of_dyadic_rate hr⟩

/-- Equivalently, the loss tends to zero uniformly in all positive repetitions
of each sufficiently large seed. This formulation need not combine distinct seeds. -/
public theorem growthExponentExists_iff_uniform_repetitions :
    GrowthExponentExists ↔ ∀ ε : ℝ, 0 < ε → ∀ᶠ m : ℕ in atTop,
      ∀ j : ℕ, 0 < j → dyadicRate m - ε ≤ dyadicRate (m * j) := by
  refine ⟨uniform_repetitions_of_growth, fun h ↦ growthExponentExists_iff_repeated_seeds.mpr ?_⟩
  intro ε hε
  have hlow : atTop.IsBoundedUnder (· ≥ ·) dyadicRate :=
    isBoundedUnder_of_eventually_ge (Eventually.of_forall rate_nonneg)
  have hhi := frequently_lt_of_lt_limsup hlow.isCobounded_le
    (show limsup dyadicRate atTop - ε < limsup dyadicRate atTop by linarith)
  obtain ⟨m, hgood, hrep, hm⟩ := (hhi.and_eventually ((h ε hε).and (eventually_ge_atTop 1))).exists
  exact ⟨m, hm, hgood, (eventually_ge_atTop 1).mono fun j hj ↦ hrep j hj⟩

end MathlibResearch.SquareBlocks
