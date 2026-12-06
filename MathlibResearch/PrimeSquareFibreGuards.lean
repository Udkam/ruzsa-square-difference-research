module

public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.Nat.Prime.Basic

namespace MathlibResearch.SquareBlocks

/-- Distinct short roots whose squares coincide modulo the square of an
odd prime must both be divisible by that prime. -/
public theorem prime_dvd_roots_of_congruent_short_squares
    {p r s : ℕ} (hp : p.Prime) (hpTwo : ¬p ∣ 2) (hrs : r < s)
    (hshort : r + s < p ^ 2) (hcongr : r ^ 2 ≡ s ^ 2 [MOD p ^ 2]) :
    p ∣ r ∧ p ∣ s := by
  have hsq : r ^ 2 ≤ s ^ 2 := Nat.pow_le_pow_left hrs.le 2
  have hdiv := (Nat.modEq_iff_dvd' hsq).mp hcongr
  rw [Nat.sq_sub_sq, mul_comm (s + r) (s - r)] at hdiv
  have hdif : p ∣ s - r := by
    by_contra h
    have cop := ((hp.coprime_iff_not_dvd).mpr h).pow_left 2
    have hbig : p ^ 2 ∣ s + r := cop.dvd_of_dvd_mul_left hdiv
    have := Nat.le_of_dvd (by omega : 0 < s + r) hbig
    omega
  have hadd : p ∣ s + r := by
    by_contra h
    have cop := ((hp.coprime_iff_not_dvd).mpr h).pow_left 2
    have hbig : p ^ 2 ∣ s - r := cop.dvd_of_dvd_mul_right hdiv
    have := Nat.le_of_dvd (Nat.sub_pos_of_lt hrs) hbig
    omega
  have htwice : p ∣ 2 * s := by
    obtain ⟨a, ha⟩ := hdif
    obtain ⟨b, hb⟩ := hadd
    refine ⟨a + b, ?_⟩
    calc
      2 * s = s - r + (s + r) := by omega
      _ = p * (a + b) := by rw [ha, hb, Nat.mul_add]
  have hs := (hp.dvd_mul.mp htwice).resolve_left hpTwo
  have hsub := Nat.dvd_sub hs hdif
  have heq : s - (s - r) = r := by omega
  exact ⟨by simpa only [heq] using hsub, hs⟩

/-- An old point outside the residue class cannot have two contacts in the
same prime-square fibre when every possible root is short. -/
public theorem off_fibre_square_guard_unique
    {p a y z r s R : ℕ} (hp : p.Prime) (hpTwo : ¬p ∣ 2)
    (hshort : 2 * R < p ^ 2) (hr : r ≤ R) (hs : s ≤ R)
    (hy : y = a + r ^ 2) (hz : z = a + s ^ 2)
    (hyz : y ≡ z [MOD p ^ 2]) (hoff : ¬ a ≡ y [MOD p ^ 2]) :
    y = z := by
  have hcongr : r ^ 2 ≡ s ^ 2 [MOD p ^ 2] := by
    rw [hy, hz] at hyz
    exact Nat.ModEq.add_left_cancel' a hyz
  by_cases heq : r = s
  · rw [hy, hz, heq]
  have hdiv : p ∣ r := by
    rcases lt_or_gt_of_ne heq with h | h
    · exact (prime_dvd_roots_of_congruent_short_squares hp hpTwo h
        (by omega) hcongr).1
    · exact (prime_dvd_roots_of_congruent_short_squares hp hpTwo h
        (by omega) hcongr.symm).2
  have hsq : p ^ 2 ∣ r ^ 2 := pow_dvd_pow_of_dvd hdiv 2
  have hzero := Nat.modEq_zero_iff_dvd.mpr hsq
  exact (hoff (by simpa [hy] using hzero.symm.add_left a)).elim

/-- A positive root in range can account for an exceptional position at
at most one prime above the short-root threshold. -/
public theorem large_prime_root_divisor_unique
    {p q r R : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hpp : 2 * R < p ^ 2) (hqq : 2 * R < q ^ 2)
    (hr : 0 < r) (hrR : r ≤ R) (hpr : p ∣ r) (hqr : q ∣ r) :
    p = q := by
  by_contra hne
  have hcop := (Nat.coprime_primes hp hq).mpr hne
  have hprod := (Nat.le_of_dvd hr (hcop.mul_dvd_of_dvd_of_dvd hpr hqr)).trans hrR
  rcases le_total p q with hpq | hqp
  · have h := (Nat.mul_le_mul_left p hpq).trans hprod
    rw [← pow_two] at h
    omega
  · have h := (Nat.mul_le_mul_right q hqp).trans hprod
    rw [← pow_two] at h
    omega

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.prime_dvd_roots_of_congruent_short_squares
#print axioms MathlibResearch.SquareBlocks.off_fibre_square_guard_unique
#print axioms MathlibResearch.SquareBlocks.large_prime_root_divisor_unique
