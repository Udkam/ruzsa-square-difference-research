module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Int.Sqrt

/-!
# The modulus 42436 periodic mask

The sixteen seed positions are ordinary square-difference-free. The maximum
subalphabet separated modulo 42436 has size three. Assigning each seed position
one high-digit class modulo four gives sixteen positions separated modulo 169744.
-/

namespace MathlibResearch.PeriodicMaskSharp

open MathlibResearch.SquareBlocks

/-- The seed positions in row and column order. -/
@[expose] public def digit : Fin 16 → ℤ :=
  ![21424, 12256, 30704, 23312, 21633, 26321, 4657, 24209,
    29986, 41458, 18946, 24450, 29731, 18051, 36851, 33139]

/-- The sixteen low digits, represented by integers in the radix interval. -/
@[expose] public def seed : Finset ℤ := Finset.univ.image digit

/-- The lift in which the column number is the high digit modulo four. -/
@[expose] public def lifts : Finset ℤ :=
  Finset.univ.image (fun i : Fin 16 ↦ digit i + 42436 * (i.val % 4 : ℕ))

/-- A three-element separated subset of the original seed. -/
@[expose] public def triple : Finset ℤ := {21424, 21633, 29986}

private theorem seed_square_check :
    ∀ x ∈ seed, ∀ y ∈ seed, x ≠ y → (Int.sqrt (x - y)) ^ 2 ≠ x - y := by
  decide +kernel

/-- Ordinary integer square avoidance before lifting. -/
public theorem seed_avoids_squares : AvoidsSquares (seed : Set ℤ) := by
  intro x y hx hy r hr
  by_contra hne
  apply seed_square_check x hx y hy hne
  simpa only [pow_two] using (Int.exists_mul_self (x - y)).mp ⟨r, by simpa [pow_two] using hr.symm⟩

/-- The residue test represented by a bit set. -/
private def residueBit (n bits : ℕ) (d : ℤ) : Bool :=
  bits.testBit (d % (n : ℤ)).toNat

private def squareBits103 : ℕ := 1760368345969468176824550810519

private theorem bits4_check : ∀ r : Fin 4, residueBit 4 3 ((r.val : ℤ) ^ 2) = true := by
  decide +kernel

private theorem bits16_check : ∀ r : Fin 16, residueBit 16 531 ((r.val : ℤ) ^ 2) = true := by
  decide +kernel

private theorem bits103_check :
    ∀ r : Fin 103, residueBit 103 squareBits103 ((r.val : ℤ) ^ 2) = true := by
  decide +kernel

private theorem residueBit_of_square {n bits : ℕ} (hn : 0 < n)
    (hcheck : ∀ a : Fin n, residueBit n bits ((a.val : ℤ) ^ 2) = true)
    {r d : ℤ} (hd : r ^ 2 ≡ d [ZMOD (n : ℤ)]) : residueBit n bits d = true := by
  have hpos : (0 : ℤ) < n := by exact_mod_cast hn
  have hlo := Int.emod_nonneg r hpos.ne'
  have hhi := Int.emod_lt_of_pos r hpos
  let a : Fin n := ⟨(r % (n : ℤ)).toNat, by omega⟩
  have ha : (a.val : ℤ) = r % (n : ℤ) := Int.toNat_of_nonneg hlo
  have hm : (a.val : ℤ) ≡ r [ZMOD (n : ℤ)] := ha ▸ Int.mod_modEq r n
  have he := ((hm.pow 2).trans hd).eq
  simpa only [residueBit, he] using hcheck a

private theorem separated_of_checks {A : Finset ℤ} {Q : ℤ} {n bits : ℕ} (hn : 0 < n)
    (hnQ : (n : ℤ) ∣ Q) (hpQ : (103 : ℤ) ∣ Q)
    (hbits : ∀ a : Fin n, residueBit n bits ((a.val : ℤ) ^ 2) = true)
    (hpair : ∀ x ∈ A, ∀ y ∈ A, x ≠ y →
      (residueBit n bits (x - y) && residueBit 103 squareBits103 (x - y)) = false) :
    SeparatedMod Q (A : Set ℤ) := by
  intro x y hx hy r hr
  by_contra hne
  have h := (Int.modEq_of_dvd hr).symm
  have h₁ := residueBit_of_square hn hbits (h.of_dvd hnQ)
  have h₂ := residueBit_of_square (by decide) bits103_check (h.of_dvd hpQ)
  simpa only [h₁, h₂, Bool.true_and, Bool.true_eq_false] using hpair x hx y hy hne

private def baseSquare (d : ℤ) : Bool :=
  residueBit 4 3 d && residueBit 103 squareBits103 d

/-- Hensel lift of a candidate root modulo 103, followed by parity selection.
Only the finite checks below are used to infer that a candidate is a root. -/
private def rootCandidate (d : ℤ) : ℤ :=
  let r : ℤ := Nat.powMod (d % 103).toNat 26 103
  let inverse : ℤ := Nat.powMod (2 * r % 103).toNat 101 103
  let t := r + 103 * (((d - r ^ 2) / 103 * inverse) % 103)
  if t % 2 = d % 2 then t else t + 10609

private theorem root_checks :
    ∀ x ∈ seed, ∀ y ∈ seed, x ≠ y → baseSquare (x - y) = true →
      rootCandidate (x - y) ^ 2 % 42436 = (x - y) % 42436 := by
  decide +kernel

set_option maxRecDepth 24000 in
private theorem four_point_checks :
    ∀ S ∈ seed.powersetCard 4, ∃ x ∈ S, ∃ y ∈ S, x ≠ y ∧ baseSquare (x - y) = true := by
  decide +kernel

/-- Any subset of the seed separated modulo 42436 has at most three points. -/
public theorem seed_separated_card_le_three {A : Finset ℤ} (hA : A ⊆ seed)
    (hsep : SeparatedMod 42436 (A : Set ℤ)) : A.card ≤ 3 := by
  by_contra! hsize
  obtain ⟨S, hSA, hS⟩ := Finset.exists_subset_card_eq (by omega : 4 ≤ A.card)
  obtain ⟨x, hx, y, hy, hne, htest⟩ := four_point_checks S
    (Finset.mem_powersetCard.mpr ⟨hSA.trans hA, hS⟩)
  have hr := root_checks x (hA (hSA hx)) y (hA (hSA hy)) hne htest
  have hm : x - y ≡ rootCandidate (x - y) ^ 2 [ZMOD 42436] := hr.symm
  exact hne (hsep (hSA hx) (hSA hy) _ hm.dvd)

/-- Three points actually attain the base capacity. -/
public theorem triple_separated : triple ⊆ seed ∧ triple.card = 3 ∧
    SeparatedMod 42436 (triple : Set ℤ) := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  exact separated_of_checks (by decide) (by decide) (by decide) bits4_check (by decide +kernel)

/-- The sixteen lifts are completely separated, including both orientations. -/
public theorem lifts_separated : SeparatedMod 169744 (lifts : Set ℤ) := by
  exact separated_of_checks (by decide) (by decide) (by decide) bits16_check (by decide +kernel)

/-- Counts, range checks, and projection of the sixteen lifted points. -/
public theorem seed_and_lift_counts :
    seed.card = 16 ∧ lifts.card = 16 ∧
    (∀ x ∈ seed, 0 ≤ x ∧ x < 42436) ∧
    (∀ x ∈ lifts, 0 ≤ x ∧ x < 169744) ∧
    lifts.image (fun x ↦ x % 42436) = seed := by
  decide +kernel

end MathlibResearch.PeriodicMaskSharp
