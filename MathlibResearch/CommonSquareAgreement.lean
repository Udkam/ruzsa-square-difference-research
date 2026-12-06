module

public import Mathlib.Data.Nat.Dist
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.GCDMonoid.Nat
public import Mathlib.RingTheory.Coprime.Lemmas

namespace MathlibResearch.SquareBlocks

private theorem modEq_iff_dvd_dist (m x y : ℕ) :
    (x ≡ y [MOD m]) ↔ m ∣ Nat.dist x y := by
  rcases le_total x y with h | h
  · rw [Nat.dist_eq_sub_of_le h, Nat.modEq_iff_dvd' h]
  · rw [Nat.dist_eq_sub_of_le_right h]
    exact (Nat.ModEq.comm).trans (Nat.modEq_iff_dvd' h)

/-- A common residue of the two endpoints and a common square neighbour
forces the squared prime to divide the endpoint distance. -/
public theorem prime_sq_dvd_dist_of_common_square_neighbour
    {p x y z r s : ℕ} (hp : p.Prime)
    (hx : x ≡ z [MOD p]) (hy : y ≡ z [MOD p])
    (hr : Nat.dist x z = r ^ 2) (hs : Nat.dist y z = s ^ 2) :
    p ^ 2 ∣ Nat.dist x y := by
  have hpr : p ∣ r := hp.dvd_of_dvd_pow (hr ▸ (modEq_iff_dvd_dist p x z).mp hx)
  have hps : p ∣ s := hp.dvd_of_dvd_pow (hs ▸ (modEq_iff_dvd_dist p y z).mp hy)
  have hx' : x ≡ z [MOD p ^ 2] := (modEq_iff_dvd_dist (p ^ 2) x z).mpr (by
    rw [hr]
    exact pow_dvd_pow_of_dvd hpr 2)
  have hy' : y ≡ z [MOD p ^ 2] := (modEq_iff_dvd_dist (p ^ 2) y z).mpr (by
    rw [hs]
    exact pow_dvd_pow_of_dvd hps 2)
  exact (modEq_iff_dvd_dist (p ^ 2) x y).mp (hx'.trans hy'.symm)

/-- First powers for all pairwise agreements and second powers for the
chosen triple agreements divide the same endpoint distance. -/
public theorem agreement_prime_powers_dvd_dist
    {x y z r s : ℕ} (pair triple : Finset ℕ)
    (primes : ∀ p ∈ pair, p.Prime)
    (agree : ∀ p ∈ pair, x ≡ y [MOD p])
    (agreeWithNeighbour : ∀ p ∈ triple, x ≡ z [MOD p])
    (hr : Nat.dist x z = r ^ 2) (hs : Nat.dist y z = s ^ 2) :
    (∏ p ∈ pair, p ^ (if p ∈ triple then 2 else 1 : ℕ)) ∣ Nat.dist x y := by
  apply Finset.prod_dvd_of_isRelPrime
  · intro p hp q hq hne
    exact Nat.coprime_iff_isRelPrime.mp
      ((((Nat.coprime_primes (primes p hp) (primes q hq)).mpr hne).pow_left _).pow_right _)
  · intro p hp
    by_cases ht : p ∈ triple
    · rw [ite_eq_left ht]
      have hx := agreeWithNeighbour p ht
      exact prime_sq_dvd_dist_of_common_square_neighbour (primes p hp)
        hx ((agree p hp).symm.trans hx) hr hs
    · simpa [ht] using (modEq_iff_dvd_dist p x y).mp (agree p hp)

#print axioms prime_sq_dvd_dist_of_common_square_neighbour
#print axioms agreement_prime_powers_dvd_dist

end MathlibResearch.SquareBlocks
