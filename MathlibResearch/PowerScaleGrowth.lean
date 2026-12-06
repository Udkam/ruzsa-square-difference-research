module

public import MathlibResearch.GrowthExponent
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecificLimits.Basic

namespace MathlibResearch.SquareBlocks

open Filter
open scoped Topology

/-- The integer endpoint of a real power window. -/
@[expose] public noncomputable def floorPowerScale (a : ℝ) (n : ℕ) : ℕ := ⌊(n : ℝ)^a⌋₊

public theorem floorPowerScale_tendsto_atTop {a : ℝ} (ha : 0 < a) :
    Tendsto (floorPowerScale a) atTop atTop :=
  tendsto_nat_floor_atTop.comp ((tendsto_rpow_atTop ha).comp tendsto_natCast_atTop_atTop)

/-- Taking the natural floor preserves the limiting logarithmic scale factor. -/
public theorem log_floorPowerScale_div_log {a : ℝ} (ha : 0 < a) :
    Tendsto (fun n : ℕ ↦ Real.log (floorPowerScale a n) / Real.log n) atTop (𝓝 a) := by
  have hp : Tendsto (fun n : ℕ ↦ (n : ℝ)^a) atTop atTop :=
    (tendsto_rpow_atTop ha).comp tendsto_natCast_atTop_atTop
  have hquot : Tendsto (fun n : ℕ ↦ (floorPowerScale a n : ℝ)/(n : ℝ)^a) atTop (𝓝 1) :=
    tendsto_nat_floor_div_atTop.comp hp
  have hlog : Tendsto (fun n : ℕ ↦ Real.log ((floorPowerScale a n : ℝ)/(n : ℝ)^a)) atTop (𝓝 0) := by
    simpa only [Real.log_one, Function.comp_def] using
      (Real.continuousAt_log (by norm_num : (1 : ℝ) ≠ 0)).tendsto.comp hquot
  have hsmall := hlog.div_atTop (Real.tendsto_log_atTop.comp
    (tendsto_natCast_atTop_atTop : Tendsto (Nat.cast : ℕ → ℝ) atTop atTop))
  apply (show Tendsto _ _ (𝓝 a) by simpa only [zero_add] using hsmall.add_const a).congr'
  filter_upwards [eventually_ge_atTop 2, (floorPowerScale_tendsto_atTop ha).eventually_ge_atTop 1]
    with n hn ht
  have hn' : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  have ht' : (0 : ℝ) < floorPowerScale a n := by exact_mod_cast ht
  dsimp
  rw [Real.log_div ht'.ne' (Real.rpow_pos_of_pos (by linarith : (0 : ℝ) < n) _).ne',
    Real.log_rpow (by linarith : (0 : ℝ) < n)]
  field_simp [(Real.log_pos hn').ne']
  ring

/-- The logarithmic gain of the normalized extremal size has an exact power exponent
along every map with a limiting logarithmic scale factor. -/
public theorem normalized_D_log_gain_limit {b γ a : ℝ} {t : ℕ → ℕ}
    (hD : Tendsto (fun n : ℕ ↦ Real.log (D n) / Real.log n) atTop (𝓝 b))
    (ht : Tendsto t atTop atTop)
    (ha : Tendsto (fun n : ℕ ↦ Real.log (t n) / Real.log n) atTop (𝓝 a)) :
    Tendsto (fun n : ℕ ↦ ((Real.log (D (t n)) - γ*Real.log (t n)) -
      (Real.log (D n) - γ*Real.log n)) / Real.log n) atTop (𝓝 ((a-1)*(b-γ))) := by
  have h := (((hD.comp ht).sub_const γ).mul ha).sub (hD.sub_const γ)
  have hval : (b-γ)*a-(b-γ) = (a-1)*(b-γ) := by ring
  rw [hval] at h
  apply h.congr'
  filter_upwards [eventually_ge_atTop 2, ht.eventually_ge_atTop 2] with n hn hm
  have hn' : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  have hm' : (1 : ℝ) < t n := by exact_mod_cast (show 1 < t n by omega)
  dsimp
  field_simp [(Real.log_pos hn').ne', (Real.log_pos hm').ne']

/-- At every sufficiently large start, the specific integer endpoint
`floor(n^(1+η))` strictly increases the normalized size when `γ<b`. -/
public theorem eventually_normalized_D_lt_floorPowerScale {b γ η : ℝ}
    (hD : Tendsto (fun n : ℕ ↦ Real.log (D n) / Real.log n) atTop (𝓝 b))
    (hγ : γ < b) (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, (D n : ℝ) / (n : ℝ)^γ <
      (D (floorPowerScale (1+η) n) : ℝ) / (floorPowerScale (1+η) n : ℝ)^γ := by
  let t := floorPowerScale (1+η)
  have ha : 0 < 1+η := by linarith
  have ht : Tendsto t atTop atTop := floorPowerScale_tendsto_atTop ha
  have hg := normalized_D_log_gain_limit (γ := γ) hD ht (log_floorPowerScale_div_log ha)
  have hpos : 0 < (1+η-1)*(b-γ) := mul_pos (by linarith) (sub_pos.mpr hγ)
  filter_upwards [hg.eventually_const_lt hpos, eventually_ge_atTop 2, ht.eventually_ge_atTop 2]
    with n h hn hm
  have hn' : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  have hm' : (1 : ℝ) < t n := by exact_mod_cast (show 1 < t n by omega)
  have pn : (0 : ℝ) < n := by linarith
  have pm : (0 : ℝ) < t n := by linarith
  have dn : (0 : ℝ) < D n := by exact_mod_cast (one_le_D (by omega : 0 < n) : 0 < D n)
  have dm : (0 : ℝ) < D (t n) := by exact_mod_cast (one_le_D (by omega : 0 < t n) : 0 < D (t n))
  change (D n : ℝ)/(n : ℝ)^γ < (D (t n) : ℝ)/(t n : ℝ)^γ
  apply (Real.log_lt_log_iff (div_pos dn (Real.rpow_pos_of_pos pn γ))
    (div_pos dm (Real.rpow_pos_of_pos pm γ))).mp
  rw [Real.log_div dn.ne' (Real.rpow_pos_of_pos pn γ).ne',
    Real.log_div dm.ne' (Real.rpow_pos_of_pos pm γ).ne', Real.log_rpow pn, Real.log_rpow pm]
  exact sub_pos.mp ((div_pos_iff_of_pos_right (Real.log_pos hn')).mp h)

/-- Sublinear errors in each halving step sum to a sublinear total error. -/
private theorem sublinear_of_halving {w : ℕ → ℝ}
    (hstep : ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, |w n - w (n/2)| ≤ ε * (n/2 : ℕ)) :
    Tendsto (fun n : ℕ ↦ w n / n) atTop (𝓝 0) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  obtain ⟨K, hK⟩ := eventually_atTop.mp (hstep (ε/2) (half_pos hε))
  let A := ∑ j ∈ Finset.range (K+1), |w j|
  have hbound (n : ℕ) : |w n| ≤ A + (ε/2)*n := by
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      by_cases hn : K < n
      · have hn' : n/2 < n := by omega
        have htriangle : |w n| ≤ |w n-w (n/2)| + |w (n/2)| := by
          simpa only [sub_add_cancel] using abs_add_le (w n-w (n/2)) (w (n/2))
        have htwo : 2*((n/2 : ℕ) : ℝ) ≤ n := by exact_mod_cast (show 2*(n/2) ≤ n by omega)
        linarith [htriangle, hK n (by omega), ih (n/2) hn', mul_le_mul_of_nonneg_left htwo (half_pos hε).le]
      · have hsmall : |w n| ≤ A := Finset.single_le_sum (fun j _ ↦ abs_nonneg (w j))
          (Finset.mem_range.mpr (by omega : n < K+1))
        exact hsmall.trans (le_add_of_nonneg_right (by positivity))
  have hvan : Tendsto (fun n : ℕ ↦ A / (n : ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  filter_upwards [hvan.eventually_lt_const (half_pos hε), eventually_ge_atTop 1] with n hA hn
  have hp : (0 : ℝ) < n := by exact_mod_cast hn
  rw [Real.dist_eq, sub_zero, abs_div, abs_of_pos hp, div_lt_iff₀ hp]
  have hAn := (div_lt_iff₀ hp).mp hA
  linarith [hbound n]

/-- It suffices to know the square increments at dyadic starting lengths. -/
public theorem growth_of_dyadic_square_increment {L : ℝ}
    (hinc : Tendsto (fun k : ℕ ↦ (Real.log (D ((2^k)^2)) - Real.log (D (2^k))) /
      Real.log ((2^k : ℕ) : ℝ)) atTop (𝓝 L)) :
    Tendsto (fun n : ℕ ↦ Real.log (D n) / Real.log n) atTop (𝓝 L) := by
  let c := L * Real.log 2
  let w (k : ℕ) := dyadicLogSize k - c*k
  have hlog : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hi : Tendsto (fun k : ℕ ↦ (w (2*k) - w k) / k) atTop (𝓝 0) := by
    have H := (hinc.mul_const (Real.log 2)).sub_const c
    rw [show L*Real.log 2-c = 0 by dsimp [c]; ring] at H
    apply H.congr'
    filter_upwards [eventually_ge_atTop 1] with k hk
    have hk' : (0 : ℝ) < k := by exact_mod_cast hk
    dsimp [w, dyadicLogSize]
    rw [show (2*k : ℕ) = k*2 from Nat.mul_comm .., pow_mul]
    simp only [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_mul, Real.log_pow]
    field_simp [hlog.ne', hk'.ne']
    ring
  have hdiff (k : ℕ) : |w (k+1)-w k| ≤ Real.log 2 + |c| := by
    have hpos : (0 : ℝ) < D (2^k) := by
      exact_mod_cast (one_le_D (by positivity : 0 < 2^k) : 0 < D (2^k))
    have hnext : (2 : ℕ)^(k+1) = 2^k + 2^k := by rw [pow_succ, Nat.mul_two]
    have hupper : (D (2^(k+1)) : ℝ) ≤ 2*D (2^k) := by
      rw [hnext]
      exact_mod_cast (show D (2^k+2^k) ≤ 2*D (2^k) by simpa [two_mul] using D_add_le (2^k) (2^k))
    have hle := Real.log_le_log (by exact_mod_cast (one_le_D (by positivity : 0 < 2^(k+1)) : 0 < D (2^(k+1)))) hupper
    rw [Real.log_mul (by norm_num) hpos.ne'] at hle
    have htwo : (2:ℕ)^k ≤ 2^(k+1) := hnext ▸ Nat.le_add_right _ _
    have hlo : dyadicLogSize k ≤ dyadicLogSize (k+1) :=
      Real.log_le_log hpos (by exact_mod_cast D_monotone htwo)
    change Real.log (D (2^(k+1))) ≤ _ at hle
    change Real.log (D (2^k)) ≤ Real.log (D (2^(k+1))) at hlo
    dsimp [w, dyadicLogSize]
    push_cast
    exact abs_le.mpr ⟨by linarith [le_abs_self c], by linarith [neg_abs_le c]⟩
  have hhalf : Tendsto (fun n : ℕ ↦ n/2) atTop atTop := by
    exact tendsto_atTop.mpr fun K ↦ (eventually_ge_atTop (2*K)).mono (fun _ hn ↦ by omega)
  have hw := sublinear_of_halving (w := w) (by
    intro ε hε
    have hsmall := Metric.tendsto_nhds.mp hi (ε/2) (half_pos hε)
    have hlarge : Tendsto (fun n : ℕ ↦ (ε/2) * ((n/2 : ℕ) : ℝ)) atTop atTop :=
      (tendsto_natCast_atTop_atTop.comp hhalf).const_mul_atTop (half_pos hε)
    filter_upwards [hhalf.eventually hsmall, hlarge.eventually_ge_atTop (Real.log 2+|c|),
      hhalf.eventually_ge_atTop 1] with n herr hC hn
    let m := n/2
    have hm : (0 : ℝ) < m := by exact_mod_cast hn
    change dist ((w (2*m)-w m)/m) 0 < ε/2 at herr
    rw [Real.dist_eq, sub_zero, abs_div, abs_of_pos hm, div_lt_iff₀ hm] at herr
    change Real.log 2+|c| ≤ (ε/2)*m at hC
    have hclose : |w n - w (2*m)| ≤ Real.log 2 + |c| := by
      have cases' : n = 2*m ∨ n = 2*m+1 := by dsimp [m]; omega
      rcases cases' with he | he
      · rw [he, sub_self, abs_zero]
        positivity
      · rw [he]
        exact hdiff (2*m)
    have htri := abs_add_le (w n-w (2*m)) (w (2*m)-w m)
    rw [sub_add_sub_cancel] at htri
    change |w n-w m| ≤ ε*m
    linarith)
  have hrate : Tendsto (fun k : ℕ ↦ dyadicLogSize k / k) atTop (𝓝 c) := by
    apply (show Tendsto _ _ (𝓝 c) by simpa only [zero_add] using hw.add_const c).congr'
    filter_upwards [eventually_ge_atTop 1] with k hk
    have hk' : (0 : ℝ) < k := by exact_mod_cast hk
    dsimp [w]
    field_simp [hk'.ne']
    ring
  simpa only [c, mul_div_cancel_right₀ L hlog.ne'] using growth_of_dyadic_rate hrate

/-- Convergence of the increment from each integer to its square implies
convergence of the unrestricted logarithmic exponent to the same value. -/
public theorem growth_of_square_increment {L : ℝ}
    (hinc : Tendsto (fun n : ℕ ↦ (Real.log (D (n^2)) - Real.log (D n)) / Real.log n)
      atTop (𝓝 L)) :
    Tendsto (fun n : ℕ ↦ Real.log (D n) / Real.log n) atTop (𝓝 L) :=
  growth_of_dyadic_square_increment (hinc.comp
    (pow_right_strictMono₀ (by decide : 1 < (2 : ℕ))).tendsto_atTop)

/-- An exact two-way criterion using only the square increments at powers of two. -/
public theorem growth_iff_dyadic_square_increment (L : ℝ) :
    Tendsto (fun n : ℕ ↦ Real.log (D n) / Real.log n) atTop (𝓝 L) ↔
    Tendsto (fun k : ℕ ↦ (Real.log (D ((2^k)^2)) - Real.log (D (2^k))) /
      Real.log ((2^k : ℕ) : ℝ)) atTop (𝓝 L) := by
  refine ⟨fun h ↦ ?_, growth_of_dyadic_square_increment⟩
  have ht : Tendsto (fun n : ℕ ↦ n^2) atTop atTop :=
    tendsto_atTop_mono (fun n ↦ by simpa [sq] using Nat.le_mul_self n) tendsto_id
  have ha : Tendsto (fun n : ℕ ↦ Real.log ((n^2 : ℕ) : ℝ) / Real.log n) atTop (𝓝 2) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_ge_atTop 2] with n hn
    have hn' : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
    simp [Real.log_pow, (Real.log_pos hn').ne']
  have hg := normalized_D_log_gain_limit (γ := 0) h ht ha
  have hs : Tendsto (fun n : ℕ ↦ (Real.log (D (n^2)) - Real.log (D n)) / Real.log n)
      atTop (𝓝 L) := by simpa [show (2:ℝ)-1=1 by norm_num] using hg
  exact hs.comp (pow_right_strictMono₀ (by decide : 1 < (2 : ℕ))).tendsto_atTop

end MathlibResearch.SquareBlocks
