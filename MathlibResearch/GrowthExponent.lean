module

public import MathlibResearch.Extremal
public import MathlibResearch.NearMultiplicativity
import Mathlib.Data.Nat.Log

namespace MathlibResearch.SquareBlocks

open Set Filter
open scoped Topology

/-- Ruzsa's question about the unrestricted interval extremal function. -/
@[expose] public def GrowthExponentExists : Prop :=
  ∃ L : ℝ, Tendsto (fun N : ℕ => Real.log (D N) / Real.log N) atTop (𝓝 L)

@[expose] public noncomputable def dyadicLogSize (k : ℕ) : ℝ := Real.log (D (2 ^ k))

public theorem D_le_length (N : ℕ) : D N ≤ N := by
  obtain ⟨A, hA, _, hc⟩ := exists_extremizer N
  have hs : A ⊆ Finset.Ico (0 : ℤ) N := fun x hx ↦ Finset.mem_Ico.mpr (hA hx)
  simpa [← hc, Int.card_Ico] using Finset.card_le_card hs

public theorem one_le_D {N : ℕ} (hN : 0 < N) : 1 ≤ D N := by
  let A : Finset ℤ := {0}
  have hs : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) := by
    intro x hx
    have : x = 0 := by simpa [A] using hx
    subst x
    exact ⟨le_rfl, by exact_mod_cast hN⟩
  have ha : AvoidsSquares (A : Set ℤ) := by
    intro x y hx hy _ _
    simp [A] at hx hy
    omega
  simpa [A] using card_le_D hs ha

private theorem log_pow_two (k : ℕ) : Real.log ((2 ^ k : ℕ) : ℝ) = k * Real.log 2 := by
  simp [Real.log_pow]

private theorem log_D_mono {a b : ℕ} (ha : 0 < a) (hab : a ≤ b) :
    Real.log (D a) ≤ Real.log (D b) :=
  Real.log_le_log (by exact_mod_cast (one_le_D ha : 0 < D a)) (by exact_mod_cast D_monotone hab)

/-- Convergence at powers of two suffices for the full sequence, and the
dyadic rate is converted from log size per digit to log size per log length. -/
public theorem growth_of_dyadic_rate {L : ℝ}
    (hrate : Tendsto (fun k : ℕ => dyadicLogSize k / k) atTop (𝓝 L)) :
    Tendsto (fun N : ℕ => Real.log (D N) / Real.log N) atTop (𝓝 (L / Real.log 2)) := by
  let k := Nat.log 2
  have hk : Tendsto k atTop atTop := by
    refine tendsto_atTop.mpr fun b ↦ ?_
    filter_upwards [eventually_ge_atTop (2 ^ b), eventually_ge_atTop 1] with N hN hp
    exact (Nat.le_log_iff_pow_le (by decide : 1 < 2) (by omega)).mpr hN
  have hks : Tendsto (fun N ↦ k N + 1) atTop atTop :=
    tendsto_atTop_mono (fun _ ↦ Nat.le_succ _) hk
  have hkn : ∀ᶠ N in atTop, (k N : ℝ) ≠ 0 :=
    (hk.eventually_ge_atTop 1).mono fun N hn ↦ by exact_mod_cast (by omega : k N ≠ 0)
  have hratio : Tendsto (fun N ↦ ((k N + 1 : ℕ) : ℝ) / k N) atTop (𝓝 1) := by
    have hsmall : Tendsto (fun N ↦ (1 : ℝ) / k N) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp hk)
    have hsum := (tendsto_const_nhds (x := (1 : ℝ))).add hsmall
    apply (show Tendsto _ _ (𝓝 (1 : ℝ)) by simpa only [add_zero] using hsum).congr'
    filter_upwards [hkn] with N hN
    push_cast
    field_simp
  have hupp : Tendsto (fun N ↦ dyadicLogSize (k N + 1) / k N) atTop (𝓝 L) := by
    have h := (hrate.comp hks).mul hratio
    apply (show Tendsto _ _ (𝓝 L) by simpa only [mul_one] using h).congr'
    filter_upwards [hkn] with N hn
    dsimp
    field_simp
  have hbracket : ∀ᶠ N : ℕ in atTop, 2 ^ k N ≤ N ∧ N ≤ 2 ^ (k N + 1) := by
    filter_upwards [eventually_ge_atTop 1] with N hN
    exact ⟨Nat.pow_log_le_self 2 (by omega), (Nat.lt_pow_succ_log_self (by decide) N).le⟩
  have hnum : Tendsto (fun N : ℕ => Real.log (D N) / k N) atTop (𝓝 L) := by
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' (hrate.comp hk) hupp
    · filter_upwards [hbracket] with N hn
      exact div_le_div_of_nonneg_right (log_D_mono (by positivity) hn.1) (by positivity)
    · filter_upwards [hbracket, eventually_ge_atTop 1] with N hn hN
      exact div_le_div_of_nonneg_right (log_D_mono hN hn.2) (by positivity)
  have hden : Tendsto (fun N : ℕ => Real.log N / k N) atTop (𝓝 (Real.log 2)) := by
    have hu := hratio.mul_const (Real.log 2)
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds
      (show Tendsto _ _ (𝓝 (Real.log 2)) by simpa only [one_mul] using hu)
    · filter_upwards [hbracket, hkn] with N hn hnk
      have hlo := Real.log_le_log (by positivity : (0 : ℝ) < (2 ^ k N : ℕ))
        (by exact_mod_cast hn.1 : ((2 ^ k N : ℕ) : ℝ) ≤ N)
      rw [log_pow_two] at hlo
      apply (le_div_iff₀ (lt_of_le_of_ne (by positivity) hnk.symm)).mpr
      linarith only [hlo]
    · filter_upwards [hbracket, eventually_ge_atTop 1] with N hn hN
      have hhi := Real.log_le_log (by exact_mod_cast hN : (0 : ℝ) < N)
        (by exact_mod_cast hn.2 : (N : ℝ) ≤ (2 ^ (k N + 1) : ℕ))
      rw [log_pow_two] at hhi
      change Real.log N / k N ≤ ((k N + 1 : ℕ) : ℝ) / k N * Real.log 2
      rw [div_mul_eq_mul_div]
      exact div_le_div_of_nonneg_right hhi (by positivity)
  apply (hnum.div hden (ne_of_gt (Real.log_pos (by norm_num)))).congr'
  filter_upwards [hkn] with N hN
  exact div_div_div_cancel_right₀ hN ..

/-- The only additional input to this sufficient criterion is a uniform
sublinear loss for appending a dyadic block of length m to any starting block. -/
public theorem growthExponentExists_of_dyadic_block_loss {err : ℕ → ℝ}
    (hpaste : ∀ n m, dyadicLogSize n + dyadicLogSize m - err m ≤ dyadicLogSize (n + m))
    (hloss : Tendsto (fun m : ℕ => err m / m) atTop (𝓝 0)) :
    GrowthExponentExists := by
  have hD1 : D 1 = 1 := le_antisymm (D_le_length 1) (one_le_D (by decide))
  have hz : dyadicLogSize 0 = 0 := by simp [dyadicLogSize, hD1]
  have hb : BddAbove (range fun n : ℕ => dyadicLogSize n / n) := by
    refine ⟨Real.log 2, ?_⟩
    rintro _ ⟨n, rfl⟩
    by_cases hn : n = 0
    · subst n; simpa using (Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2))
    have hp := Real.log_le_log
      (by exact_mod_cast (one_le_D (by positivity : 0 < 2 ^ n) : 0 < D (2 ^ n)))
      (by exact_mod_cast D_le_length (2 ^ n) : (D (2 ^ n) : ℝ) ≤ (2 ^ n : ℕ))
    rw [log_pow_two] at hp
    apply (div_le_iff₀ (by exact_mod_cast Nat.pos_of_ne_zero hn : (0 : ℝ) < n)).mpr
    simpa [dyadicLogSize, mul_comm] using hp
  obtain ⟨L, hL⟩ := MathlibResearch.SquareDifference.exists_rate_of_block_loss hz hpaste hb hloss
  exact ⟨_, growth_of_dyadic_rate hL⟩

end MathlibResearch.SquareBlocks
