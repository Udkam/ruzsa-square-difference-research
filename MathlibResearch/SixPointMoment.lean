module

public import Mathlib.Algebra.Algebra.Basic
public import Mathlib.LinearAlgebra.Span.Basic
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Cast.Basic

namespace MathlibResearch.SixPointMoment

/-- The sixth falling factorial of a count. -/
public def fallingSix {R : Type*} [CommRing R] (x : R) : R :=
  x * (x - 1) * (x - 2) * (x - 3) * (x - 4) * (x - 5)

private def centered {R : Type*} [CommRing R] (x : R) : R :=
  (x ^ 2 - 1) * (x ^ 2 - 9) * (x ^ 2 - 25)

private def slope {R : Type*} [CommRing R] (x : R) : R :=
  6 * x ^ 5 - 140 * x ^ 3 + 518 * x

private theorem centered_shift {R : Type*} [CommRing R] (x : R) :
    centered (2 * x - 5) = 64 * fallingSix x := by
  unfold centered fallingSix
  ring

private theorem three_squares {R : Type*} [CommRing R] (v t : R) :
    centered v - centered t - slope t * (v - t) =
      ((v - t) * (v ^ 2 + v * t)) ^ 2 +
      (2 * t ^ 2 - 35) * ((v - t) * (v + t)) ^ 2 +
      (3 * t ^ 4 - 70 * t ^ 2 + 259) * (v - t) ^ 2 := by
  unfold centered slope
  ring

private theorem map_scalar_mul {R : Type*} [CommRing R] [Algebra ℝ R]
    (L : R →ₗ[ℝ] ℝ) (a : ℝ) (x : R) :
    L (algebraMap ℝ R a * x) = a * L x := by
  rw [← Algebra.smul_def, map_smul]
  rfl

/-- A normalized moment functional positive on the three displayed squares
controls the aggregate six-distinct-site moment. For a linear count k the
tests before squaring have degrees three, two, and one, respectively. -/
public theorem sixth_factorial_moment_lower {R : Type*} [CommRing R] [Algebra ℝ R]
    (L : R →ₗ[ℝ] ℝ) (k : R) (s : ℝ) (h₁ : L 1 = 1) (hmean : L k = s)
    (hs : 5 ≤ s) :
    (let v := 2 * k - 5
     let t := algebraMap ℝ R (2 * s - 5)
     0 ≤ L (((v - t) * (v ^ 2 + v * t)) ^ 2) ∧
     0 ≤ L (((v - t) * (v + t)) ^ 2) ∧ 0 ≤ L ((v - t) ^ 2)) →
    fallingSix s ≤ L (fallingSix k) := by
  intro hpos
  let v := 2 * k - 5
  let t := 2 * s - 5
  let a : R := algebraMap ℝ R t
  change 0 ≤ L (((v - a) * (v ^ 2 + v * a)) ^ 2) ∧
      0 ≤ L (((v - a) * (v + a)) ^ 2) ∧ 0 ≤ L ((v - a) ^ 2) at hpos
  have hc (z : ℝ) : L (algebraMap ℝ R z) = z := by
    simpa [h₁] using map_scalar_mul L z 1
  have hcenter : L (v - a) = 0 := by
    have hfive : L (5 : R) = 5 := by simpa only [map_ofNat] using hc 5
    simp only [v, a, map_sub, two_mul, map_add, hmean, hfive, hc, t]
    ring
  have ht : 5 ≤ t := by dsimp [t]; linarith
  have ht₂ : 25 ≤ t ^ 2 := by nlinarith [sq_nonneg (t - 5)]
  have hcoef₁ : 0 ≤ 2 * t ^ 2 - 35 := by linarith
  have hcoef₂ : 0 ≤ 3 * t ^ 4 - 70 * t ^ 2 + 259 := by
    have h : 0 ≤ 3 * t ^ 2 - 70 := by linarith
    nlinarith only [mul_nonneg (sq_nonneg t) h]
  have hcoefMap₁ : (2 * a ^ 2 - 35) = algebraMap ℝ R (2 * t ^ 2 - 35) := by simp [a, map_ofNat]
  have hcoefMap₂ : (3 * a ^ 4 - 70 * a ^ 2 + 259) =
      algebraMap ℝ R (3 * t ^ 4 - 70 * t ^ 2 + 259) := by simp [a, map_ofNat]
  have hslope : slope a = algebraMap ℝ R (slope t) := by simp [a, slope, map_ofNat]
  have hvalue : centered a = algebraMap ℝ R (centered t) := by simp [a, centered, map_ofNat]
  have hid := congrArg L (three_squares v a)
  rw [hcoefMap₁, hcoefMap₂, hslope, hvalue, L.map_sub, L.map_sub, L.map_add,
    L.map_add, map_scalar_mul, map_scalar_mul, map_scalar_mul, hc, hcenter] at hid
  have hval : centered t ≤ L (centered v) := by
    linarith only [hid, hpos.1, mul_nonneg hcoef₁ hpos.2.1, mul_nonneg hcoef₂ hpos.2.2]
  have h64 (x : R) : L (64 * x) = 64 * L x := by
    simpa only [map_ofNat] using map_scalar_mul L 64 x
  rw [show centered t = 64 * fallingSix s from centered_shift s,
    show centered v = 64 * fallingSix k from centered_shift k, h64] at hval
  linarith

end MathlibResearch.SixPointMoment
