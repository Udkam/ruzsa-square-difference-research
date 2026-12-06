module

public import Mathlib.Algebra.Order.Ring.Int
public import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.PermutationLiftedPackings

/-- Lift a permutation `π` of residue representatives modulo `p` to `ℤ` by keeping
the Euclidean quotient `x / p` unchanged and replacing `x % p` with `π (x % p)`. -/
public def permLift (p : ℤ) (π : ℤ → ℤ) (x : ℤ) : ℤ :=
  π (x % p) + p * (x / p)

/-- Whenever `p ∣ y - x`, the lifted difference `permLift p π y - permLift p π x`
coincides with the integer difference `y - x` identically for any map `π`. -/
public theorem permLift_sub_eq_of_dvd {p : ℤ} (π : ℤ → ℤ) {x y : ℤ}
    (hdvd : p ∣ y - x) :
    permLift p π y - permLift p π x = y - x := by
  have hmeq : x ≡ y [ZMOD p] := Int.modEq_iff_dvd.mpr hdvd
  have hmod : x % p = y % p := hmeq
  unfold permLift
  have hy : y % p + p * (y / p) = y := Int.emod_add_mul_ediv y p
  have hx : x % p + p * (x / p) = x := Int.emod_add_mul_ediv x p
  rw [hmod]
  linarith [hy, hx]

/-- If `π` maps `{0, ..., p - 1}` injectively into `{0, ..., p - 1}`, then divisibility by `p`
is preserved in both directions between `y - x` and `permLift p π y - permLift p π x`. -/
public theorem permLift_dvd_prime_iff {p : ℤ} (hp : 0 < p) {π : ℤ → ℤ}
    (hrange : ∀ r, 0 ≤ r → r < p → 0 ≤ π r ∧ π r < p)
    (hinj : ∀ r s, 0 ≤ r → r < p → 0 ≤ s → s < p → π r = π s → r = s)
    (x y : ℤ) :
    p ∣ permLift p π y - permLift p π x ↔ p ∣ y - x := by
  constructor
  · intro h
    have hx0 : 0 ≤ x % p := Int.emod_nonneg x hp.ne'
    have hx1 : x % p < p := Int.emod_lt_of_pos x hp
    have hy0 : 0 ≤ y % p := Int.emod_nonneg y hp.ne'
    have hy1 : y % p < p := Int.emod_lt_of_pos y hp
    obtain ⟨hπx0, hπx1⟩ := hrange (x % p) hx0 hx1
    obtain ⟨hπy0, hπy1⟩ := hrange (y % p) hy0 hy1
    rcases h with ⟨m, hm⟩
    unfold permLift at hm
    have hdiff : π (y % p) - π (x % p) = p * (m - (y / p - x / p)) := by
      linarith
    set k : ℤ := m - (y / p - x / p)
    have hk0 : k = 0 := by nlinarith
    have hπeq : π (y % p) = π (x % p) := by
      rw [hk0, mul_zero] at hdiff
      linarith
    have hmodeq : y % p = x % p := hinj (y % p) (x % p) hy0 hy1 hx0 hx1 hπeq
    have hy : y % p + p * (y / p) = y := Int.emod_add_mul_ediv y p
    have hx : x % p + p * (x / p) = x := Int.emod_add_mul_ediv x p
    refine ⟨y / p - x / p, ?_⟩
    linarith
  · intro hdvd
    rw [permLift_sub_eq_of_dvd π hdvd]
    exact hdvd

/-- Exact preservation of all positive powers `p ^ k` (`k ≥ 1`) in differences, hence
exact preservation of both `p`-adic valuations and `p ^ k`-cylinder partitions. -/
public theorem permLift_pow_dvd_iff {p : ℤ} (hp : 0 < p) {π : ℤ → ℤ}
    (hrange : ∀ r, 0 ≤ r → r < p → 0 ≤ π r ∧ π r < p)
    (hinj : ∀ r s, 0 ≤ r → r < p → 0 ≤ s → s < p → π r = π s → r = s)
    {k : ℕ} (hk : 1 ≤ k) (x y : ℤ) :
    p ^ k ∣ permLift p π y - permLift p π x ↔ p ^ k ∣ y - x := by
  have h1 : p ^ 1 ∣ p ^ k := pow_dvd_pow p hk
  constructor
  · intro hpk
    have hp1 : p ∣ permLift p π y - permLift p π x := by
      simpa using dvd_trans h1 hpk
    have hdvd : p ∣ y - x := (permLift_dvd_prime_iff hp hrange hinj x y).mp hp1
    rwa [permLift_sub_eq_of_dvd π hdvd] at hpk
  · intro hpk
    have hdvd : p ∣ y - x := by
      simpa using dvd_trans h1 hpk
    rwa [permLift_sub_eq_of_dvd π hdvd]

/-- Two integers fall in the same `p ^ k`-cylinder under `permLift p π` if and only if
they are congruent modulo `p ^ k` in `ℤ`. -/
public theorem permLift_modEq_pow_iff {p : ℤ} (hp : 0 < p) {π : ℤ → ℤ}
    (hrange : ∀ r, 0 ≤ r → r < p → 0 ≤ π r ∧ π r < p)
    (hinj : ∀ r s, 0 ≤ r → r < p → 0 ≤ s → s < p → π r = π s → r = s)
    {k : ℕ} (hk : 1 ≤ k) (x y : ℤ) :
    permLift p π x ≡ permLift p π y [ZMOD p ^ k] ↔ x ≡ y [ZMOD p ^ k] := by
  rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd]
  exact permLift_pow_dvd_iff hp hrange hinj hk x y

/-- Shared binary time prefix bound: if `x < y` lie in the same dyadic bin of index
`⌊2 ^ j * x / N⌋ = ⌊2 ^ j * y / N⌋` (`N > 0`), then `2 ^ j * (y - x) < N`. -/
public theorem two_pow_mul_gap_lt_of_same_dyadic_bin {N x y : ℤ} {j : ℕ}
    (hN : 0 < N) (hbin : (2 ^ j * x) / N = (2 ^ j * y) / N) :
    2 ^ j * (y - x) < N := by
  have hx0 : 0 ≤ (2 ^ j * x) % N := Int.emod_nonneg (2 ^ j * x) hN.ne'
  have hy1 : (2 ^ j * y) % N < N := Int.emod_lt_of_pos (2 ^ j * y) hN
  have hx : (2 ^ j * x) % N + N * ((2 ^ j * x) / N) = 2 ^ j * x :=
    Int.emod_add_mul_ediv (2 ^ j * x) N
  have hy : (2 ^ j * y) % N + N * ((2 ^ j * y) / N) = 2 ^ j * y :=
    Int.emod_add_mul_ediv (2 ^ j * y) N
  rw [hbin] at hx
  linarith [hx0, hy1, hx, hy]

/-- Two-center common-kernel uniqueness: for any kernel `c` and distinct lower points
`x ≠ y`, at most one upper point `z` can satisfy `z - x = c * u ^ 2` and `z - y = c * v ^ 2`
with a prescribed root difference `u - v`. -/
public theorem common_kernel_unique_of_root_diff {c x y z₁ z₂ u₁ v₁ u₂ v₂ : ℤ}
    (hxy : x ≠ y)
    (hx₁ : z₁ - x = c * u₁ ^ 2) (hy₁ : z₁ - y = c * v₁ ^ 2)
    (hx₂ : z₂ - x = c * u₂ ^ 2) (hy₂ : z₂ - y = c * v₂ ^ 2)
    (hdiff : u₁ - v₁ = u₂ - v₂) :
    z₁ = z₂ := by
  have hfac₁ : y - x = c * (u₁ - v₁) * (u₁ + v₁) := by
    linear_combination hx₁ - hy₁
  have hfac₂ : y - x = c * (u₂ - v₂) * (u₂ + v₂) := by
    linear_combination hx₂ - hy₂
  have hcd_ne : c * (u₁ - v₁) ≠ 0 := by
    intro hzero
    apply hxy
    have : y - x = 0 := by rw [hfac₁, hzero, zero_mul]
    linarith
  have hsum : u₁ + v₁ = u₂ + v₂ := by
    apply mul_left_cancel₀ hcd_ne
    calc
      c * (u₁ - v₁) * (u₁ + v₁) = y - x := hfac₁.symm
      _ = c * (u₂ - v₂) * (u₂ + v₂) := hfac₂
      _ = c * (u₁ - v₁) * (u₂ + v₂) := by rw [hdiff]
  have hu : u₁ = u₂ := by linarith [hdiff, hsum]
  have hz₁ : z₁ = x + c * u₁ ^ 2 := by linarith [hx₁]
  have hz₂ : z₂ = x + c * u₂ ^ 2 := by linarith [hx₂]
  rw [hz₁, hz₂, hu]

end MathlibResearch.PermutationLiftedPackings
