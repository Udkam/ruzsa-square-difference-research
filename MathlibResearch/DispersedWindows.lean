module

public import MathlibResearch.Extremal
public import MathlibResearch.PlantedRows
import Mathlib.Data.Nat.Prime.Int

namespace MathlibResearch.DispersedWindows

open SquareBlocks

/-- Each of the p rows has a different residue modulo p². A square
between rows would force their labels to agree modulo p. -/
public theorem macro_rows_avoid {p : ℕ} (hp : p.Prime) {R : ℤ}
    (hR : ¬ (p : ℤ) ∣ R) {B : Set ℤ} (free : AvoidsSquares B) :
    AvoidsSquares {x : ℤ | ∃ b ∈ B, ∃ j ∈ Set.Ico (0 : ℤ) p,
      x = (p : ℤ)^2 * b + p * R * j} := by
  rintro x y ⟨b, hb, j, hj, rfl⟩ ⟨c, hc, k, hk, rfl⟩ r he
  have hpz : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hprime := Nat.prime_iff_prime_int.mp hp
  have hroot : (p : ℤ) ∣ r := hprime.dvd_of_dvd_pow
    (show (p : ℤ) ∣ r^2 from ⟨(p : ℤ)*(b-c) + R*(j-k), by linear_combination -he⟩)
  obtain ⟨v, rfl⟩ := hroot
  have hlin : (p : ℤ)*(b-c) + R*(j-k) = p*v^2 := by
    apply mul_left_cancel₀ hpz
    linear_combination he
  have hd : (p : ℤ) ∣ R*(j-k) := ⟨v^2-(b-c), by linear_combination hlin⟩
  have hjk := hprime.dvd_mul.mp hd |>.resolve_left hR
  have heq : k = j := by
    have hmod := (Int.modEq_of_dvd hjk).eq
    simpa [Int.emod_eq_of_lt hj.1 hj.2, Int.emod_eq_of_lt hk.1 hk.2] using hmod
  subst k
  have hbc : b-c = v^2 := by
    apply mul_left_cancel₀ hpz
    simpa using hlin
  rw [free hb hc v hbc]

/-- If a base difference vanishes modulo p², shifting it by k periods
of p-adic valuation one rules out a square whenever p does not divide k. -/
public theorem shifted_period_not_square {p : ℕ} (hp : p.Prime) {d k s : ℤ}
    (hd : (p : ℤ)^2 ∣ d) (hk : ¬ (p : ℤ) ∣ k) (hs : ¬ (p : ℤ) ∣ s) (r : ℤ) :
    d + k * (p * s) ≠ r^2 := by
  obtain ⟨a, rfl⟩ := hd
  intro he
  have hpz : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hprime := Nat.prime_iff_prime_int.mp hp
  have hroot : (p : ℤ) ∣ r := hprime.dvd_of_dvd_pow
    (show (p : ℤ) ∣ r^2 from ⟨(p : ℤ)*a + k*s, by linear_combination -he⟩)
  obtain ⟨v, rfl⟩ := hroot
  have hlin : (p : ℤ)*a + k*s = p*v^2 := by
    apply mul_left_cancel₀ hpz
    linear_combination he
  exact (hprime.dvd_mul.mp (show (p : ℤ) ∣ k*s from
    ⟨v^2-a, by linear_combination hlin⟩)).elim hk hs

/-- The ordinary-square and wraparound cases in one truncated cyclic period.
A period congruent to three modulo four rules out the wraparound square. -/
public theorem cyclic_parameter_no_square {period : ℤ} (periodMod : period % 4 = 3)
    {B : Set ℤ} (inside : B ⊆ Set.Ico 0 period) (multiples : ∀ b ∈ B, 4 ∣ b)
    (free : AvoidsSquares B) {b c r : ℤ} (hb : b ∈ B) (hc : c ∈ B)
    (small : r^2 < period) (cong : r^2 ≡ b-c [ZMOD period]) : r = 0 := by
  have hb0 := (inside hb).1
  have hc0 := (inside hc).1
  have hb1 := (inside hb).2
  have hc1 := (inside hc).2
  have he := cong.eq
  rw [Int.emod_eq_of_lt (sq_nonneg r) small] at he
  by_cases h : c ≤ b
  · rw [Int.emod_eq_of_lt (by omega) (by omega)] at he
    have heq := free hb hc r he.symm
    rw [heq, sub_self] at he
    by_contra hn
    exact (pow_ne_zero 2 hn) he
  · have hlo : 0 ≤ b - c + period := by omega
    have hhi : b - c + period < period := by omega
    have hr : r^2 = b - c + period := by
      calc
        r^2 = (b-c) % period := he
        _ = (b-c+period) % period := by simp
        _ = _ := Int.emod_eq_of_lt hlo hhi
    obtain ⟨u, hu⟩ := multiples b hb
    obtain ⟨v, hv⟩ := multiples c hc
    have hsq := Int.sq_emod_four r
    omega

/-- With coprime slopes, all hit indices in a window occupy one residue class. -/
public theorem coprime_window_hits {m h w : ℕ} [NeZero m] (cop : h.Coprime m)
    (a b : ℤ) (K : Finset ℤ) (inside : (K : Set ℤ) ⊆ Set.Ico 0 (w : ℤ))
    (hit : ∀ k ∈ K, ∃ j : ℤ, a + h*k = b + m*j) :
    K.card ≤ w / m + 1 := by
  let u := ZMod.unitOfCoprime h cop
  let res : ZMod m := (↑u⁻¹ : ZMod m) * ((b : ZMod m) - a)
  apply (Finset.card_le_card (t := PlantedRows.residueRow w 0 res) ?_).trans
    (PlantedRows.residueRow_card_le w 0 res)
  intro k hk
  apply PlantedRows.mem_residueRow.mpr
  refine ⟨by simpa using inside hk, ?_⟩
  obtain ⟨j, he⟩ := hit k hk
  have he' : (a : ZMod m) + (h : ZMod m) * k = b := by
    simpa using congrArg (Int.castRingHom (ZMod m)) he
  have hu : (u : ZMod m) * k = (b : ZMod m) - a := by
    rw [show (u : ZMod m) = h from ZMod.coe_unitOfCoprime h cop]
    linear_combination he'
  change (k : ZMod m) = (↑u⁻¹ : ZMod m) * _
  rw [← hu, ← mul_assoc]
  simp

/-- A uniform bound on actual window occupancies supplies a dual point price.
Coverage and window widths here are expressed as fractions of their totals. -/
public theorem dispersed_cover_price {ι : Type*} [Fintype ι]
    {mass M slope error : ℝ} (hM : 0 ≤ M) (hs : 0 ≤ slope) (herr : 0 ≤ error)
    (weight width price occupancy : ι → ℝ) (weights : ∀ i, 0 ≤ weight i)
    (cover : mass ≤ ∑ i, weight i * occupancy i)
    (flat : ∀ i, occupancy i ≤ slope * width i + error)
    (unitCost : ∀ i, 1 ≤ price i) (scaleCost : ∀ i, M * width i ≤ price i) :
    M * mass ≤ (slope + M * error) * ∑ i, weight i * price i := by
  calc
    M * mass ≤ ∑ i, weight i * (M * occupancy i) := by
      simpa only [Finset.mul_sum, mul_left_comm M] using mul_le_mul_of_nonneg_left cover hM
    _ ≤ ∑ i, weight i * ((slope + M * error) * price i) := by
      refine Finset.sum_le_sum fun i _ ↦ mul_le_mul_of_nonneg_left ?_ (weights i)
      calc
        M * occupancy i ≤ M * (slope * width i + error) :=
          mul_le_mul_of_nonneg_left (flat i) hM
        _ = slope * (M * width i) + M * error := by ring
        _ ≤ slope * price i + M * error * price i :=
          add_le_add (mul_le_mul_of_nonneg_left (scaleCost i) hs)
            (by simpa using mul_le_mul_of_nonneg_left (unitCost i) (mul_nonneg hM herr))
        _ = _ := by ring
    _ = _ := by rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intros; ring

end MathlibResearch.DispersedWindows

#print axioms MathlibResearch.DispersedWindows.macro_rows_avoid
#print axioms MathlibResearch.DispersedWindows.shifted_period_not_square
#print axioms MathlibResearch.DispersedWindows.cyclic_parameter_no_square
#print axioms MathlibResearch.DispersedWindows.coprime_window_hits
#print axioms MathlibResearch.DispersedWindows.dispersed_cover_price
