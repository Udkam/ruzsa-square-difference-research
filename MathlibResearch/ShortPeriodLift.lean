module

public import MathlibResearch.CommonAlphabetRepair
public import Mathlib.Data.Nat.Factorization.Root
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- All lifts of given residues modulo `t` to the least square multiple of `t`. -/
@[expose] public def shortPeriodDigits (t : ℕ) (S : Finset ℤ) : Finset ℤ :=
  commonCopies t S (Finset.Ico 0 ((Nat.ceilRoot 2 t ^ 2 / t : ℕ) : ℤ))

private theorem factor_identity (t : ℕ) :
    (t : ℤ) * ((Nat.ceilRoot 2 t ^ 2 / t : ℕ) : ℤ) = (Nat.ceilRoot 2 t : ℤ) ^ 2 := by
  exact_mod_cast Nat.mul_div_cancel' (Nat.dvd_ceilRoot_pow (a := t) (by decide : 2 ≠ 0))

public theorem shortPeriodDigits_card {t : ℕ} (ht : 0 < t) {S : Finset ℤ}
    (hi : (S : Set ℤ) ⊆ Set.Ico 0 t) :
    (shortPeriodDigits t S).card = S.card * (Nat.ceilRoot 2 t ^ 2 / t) := by
  unfold shortPeriodDigits
  rw [commonCopies_card (by exact_mod_cast ht) hi]
  generalize Nat.ceilRoot 2 t ^ 2 / t = k
  simp

public theorem shortPeriodDigits_range {t : ℕ} {S : Finset ℤ}
    (hi : (S : Set ℤ) ⊆ Set.Ico 0 t) :
    (shortPeriodDigits t S : Set ℤ) ⊆ Set.Ico 0 ((Nat.ceilRoot 2 t : ℤ) ^ 2) := by
  intro x hx
  obtain ⟨a,ha,u,hu,rfl⟩ := mem_commonCopies.mp hx
  obtain ⟨ha₀,ha₁⟩ := hi ha
  obtain ⟨hu₀,hu₁⟩ := Finset.mem_Ico.mp hu
  refine ⟨add_nonneg ha₀ (mul_nonneg (Int.natCast_nonneg _) hu₀), ?_⟩
  have h := mul_le_mul_of_nonneg_left (Int.add_one_le_iff.mpr hu₁) (Int.natCast_nonneg t)
  rw [mul_add, mul_one, factor_identity] at h
  omega

/-- A modular square difference between two lifted digits first forces equality of
their original residues. Its root is then divisible by the ceiling factorization root. -/
public theorem shortPeriodDigits_separated {t : ℕ} {S : Finset ℤ}
    (hi : (S : Set ℤ) ⊆ Set.Ico 0 t) (hs : SeparatedMod t (S : Set ℤ)) :
    SeparatedMod ((Nat.ceilRoot 2 t : ℤ) ^ 2) (shortPeriodDigits t S : Set ℤ) := by
  intro x y hx hy r hr
  have hxR := shortPeriodDigits_range hi hx
  have hyR := shortPeriodDigits_range hi hy
  obtain ⟨a,ha,u,_,hx'⟩ := mem_commonCopies.mp hx
  obtain ⟨b,hb,v,_,hy'⟩ := mem_commonCopies.mp hy
  have hfactor : (t : ℤ) ∣ (Nat.ceilRoot 2 t : ℤ) ^ 2 := by
    exact_mod_cast Nat.dvd_ceilRoot_pow (a := t) (by decide : 2 ≠ 0)
  have hlow : (t : ℤ) ∣ r ^ 2 - (a-b) := by
    have hd : (t : ℤ) ∣ (x-y)-(a-b) := ⟨u-v, by rw [hx', hy']; ring⟩
    convert dvd_add (hfactor.trans hr) hd using 1
    ring
  have hab := hs ha hb r hlow
  have hroot : (t : ℤ) ∣ r ^ 2 := by simpa [hab] using hlow
  have hnat : t ∣ r.natAbs ^ 2 := by
    simpa using Int.natCast_dvd_natCast.mp (Int.dvd_natAbs.mpr hroot)
  have hdiv : (Nat.ceilRoot 2 t : ℤ) ∣ r := Int.dvd_natAbs.mp
    (Int.natCast_dvd_natCast.mpr ((Nat.dvd_pow_iff_ceilRoot_dvd (by decide : 2 ≠ 0)).mp hnat))
  have hdxy : (Nat.ceilRoot 2 t : ℤ) ^ 2 ∣ x-y := by
    convert dvd_sub (pow_dvd_pow_of_dvd hdiv 2) hr using 1
    ring
  have hmod := Int.modEq_iff_dvd.mpr hdxy
  change y % _ = x % _ at hmod
  rwa [Int.emod_eq_of_lt hyR.1 hyR.2, Int.emod_eq_of_lt hxR.1 hxR.2, eq_comm] at hmod

/-- The complete lift of a modular alphabet amplifies arbitrary interval extremizers
at every repetition depth, with its exact alphabet size at each step. -/
public theorem shortPeriod_growth {t : ℕ} (ht : 2 ≤ t) {S : Finset ℤ}
    (hi : (S : Set ℤ) ⊆ Set.Ico 0 t) (hs : SeparatedMod t (S : Set ℤ)) (j M : ℕ) :
    (S.card * (Nat.ceilRoot 2 t ^ 2 / t)) ^ j * D M ≤
      D ((Nat.ceilRoot 2 t ^ 2) ^ j * M) := by
  have hzero : D 0 = 0 := Nat.eq_zero_of_le_zero (by
    simpa using D_le_of_interval_cover (N := 0) (k := 0) (Y := 0) (by decide))
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp [hzero]
  have hq : 2 ≤ Nat.ceilRoot 2 t := by
    have hne : Nat.ceilRoot 2 t ≠ 0 := Nat.ceilRoot_ne_zero.mpr ⟨by decide, by omega⟩
    by_contra! h
    have he : Nat.ceilRoot 2 t = 1 := by omega
    have hd := Nat.dvd_ceilRoot_pow (a := t) (by decide : 2 ≠ 0)
    simp [he] at hd
    omega
  have hstep (L : ℕ) (hL : 0 < L) :
      (S.card * (Nat.ceilRoot 2 t ^ 2 / t)) * D L ≤ D (Nat.ceilRoot 2 t ^ 2 * L) := by
    have hr : RanksSquareDifferences ((Nat.ceilRoot 2 t : ℤ) ^ 2) (fun _ ↦ 0)
        (shortPeriodDigits t S) :=
      fun _ hx _ hy hne r hd ↦ (hne (shortPeriodDigits_separated hi hs hx hy r hd)).elim
    simpa [shortPeriodDigits_card (by omega : 0 < t) hi] using
      ranked_growth (q := Nat.ceilRoot 2 t) (H := 1) hq hL (shortPeriodDigits_range hi)
        hr (fun _ _ ↦ by decide)
  induction j with
  | zero => simp
  | succ j ih =>
    let C := S.card * (Nat.ceilRoot 2 t ^ 2 / t)
    calc
      _ = C * (C ^ j * D M) := by dsimp [C]; ring
      _ ≤ C * D ((Nat.ceilRoot 2 t ^ 2) ^ j * M) := Nat.mul_le_mul_left _ ih
      _ ≤ D (Nat.ceilRoot 2 t ^ 2 * ((Nat.ceilRoot 2 t ^ 2) ^ j * M)) :=
        hstep _ (Nat.mul_pos (pow_pos (pow_pos (by omega) _) _) hM)
      _ = _ := by congr 1; ring

end MathlibResearch.SquareBlocks
