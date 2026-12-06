module

public import MathlibResearch.Extremal
public import MathlibResearch.SquareDifferenceModular
import Mathlib.Data.Nat.Squarefree

/-!
# Amplification with the modulus 205 alphabet

Use a Beigel–Gasarch residue for the units digit and allow any second digit.
Squarefreeness of 205 forces a square which vanishes modulo 205 to vanish
modulo its square. This makes the two-digit alphabet a rank-zero block.
-/

namespace MathlibResearch.SquareBlocks

open MathlibResearch.SquareDifference

private def digit205 (p : ZMod 205 × ℕ) : ℤ := p.1.val + 205 * (p.2 : ℤ)

private theorem digit205_residue (p : ZMod 205 × ℕ) :
    ((digit205 p : ℤ) : ZMod 205) = p.1 := by
  simp [digit205, show (205 : ZMod 205) = 0 by decide]

private theorem digit205_injective : Function.Injective digit205 := by
  rintro ⟨x, i⟩ ⟨y, j⟩ he
  have hxy := congrArg (fun z : ℤ ↦ (z : ZMod 205)) he
  change ((digit205 (x, i) : ℤ) : ZMod 205) = (digit205 (y, j) : ℤ) at hxy
  simp only [digit205_residue] at hxy
  change x = y at hxy
  subst y
  change (x.val : ℤ) + 205 * i = (x.val : ℤ) + 205 * j at he
  exact congrArg (Prod.mk x) (show i = j by omega)

private def block205 : Finset ℤ :=
  (residues205 ×ˢ Finset.range 205).image digit205

private theorem block205_card : block205.card = 2460 := by
  rw [block205, Finset.card_image_of_injective _ digit205_injective,
    Finset.card_product, residues205_card, Finset.card_range]

private theorem block205_digit {x : ℤ} (hx : x ∈ block205) :
    x ∈ Set.Ico 0 ((205 : ℤ) ^ 2) ∧ (x : ZMod 205) ∈ residues205 := by
  obtain ⟨⟨a, i⟩, hai, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨ha, hi⟩ := Finset.mem_product.mp hai
  refine ⟨?_, by simpa only [digit205_residue] using ha⟩
  have h₁ := a.val_lt
  have h₂ := Finset.mem_range.mp hi
  change 0 ≤ (a.val : ℤ) + 205 * i ∧ (a.val : ℤ) + 205 * i < 42025
  omega

private theorem block205_rank : RanksSquareDifferences ((205 : ℤ) ^ 2) (fun _ ↦ 0) block205 := by
  intro x hx y hy hne k hdiv
  obtain ⟨hxI, hxS⟩ := block205_digit hx
  obtain ⟨hyI, hyS⟩ := block205_digit hy
  have hred : (205 : ℤ) ∣ k ^ 2 - (x - y) :=
    (dvd_pow_self 205 (by decide : 2 ≠ 0)).trans hdiv
  have he := (ZMod.intCast_eq_intCast_iff_dvd_sub (x-y) (k^2) 205).2 hred
  have he' : (x : ZMod 205) - (y : ZMod 205) = (k : ZMod 205) * (k : ZMod 205) := by
    simpa [pow_two] using he
  have hz : ((y + k*k : ℤ) : ZMod 205) = (x : ZMod 205) := by
    push_cast
    linear_combination -he'
  have hxy : (x : ZMod 205) = (y : ZMod 205) := hz.symm.trans
    (same_residue_of_square_difference residues205_modularSDF (r := k)
      (hz.symm ▸ hxS) hyS (by ring))
  have hd : (205 : ℤ) ∣ x-y := (ZMod.intCast_eq_intCast_iff_dvd_sub y x 205).1 hxy.symm
  have hsq : Squarefree (205 : ℤ) := by
    apply Int.squarefree_natCast.mpr
    exact (Nat.squarefree_mul (by decide : Nat.Coprime 5 41)).mpr
      ⟨(Nat.prime_iff.mp (by decide : Nat.Prime 5)).squarefree,
       (Nat.prime_iff.mp (by decide : Nat.Prime 41)).squarefree⟩
  have hk := (hsq.dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp ((dvd_sub_left hd).mp hred)
  have hbig : (205 : ℤ) ^ 2 ∣ x-y := (dvd_sub_right (pow_dvd_pow_of_dvd hk 2)).mp hdiv
  obtain ⟨z, hz⟩ := hbig
  change x-y = 42025 * z at hz
  obtain ⟨hx₀, hx₁⟩ := hxI
  obtain ⟨hy₀, hy₁⟩ := hyI
  change x < (42025 : ℤ) at hx₁
  change y < (42025 : ℤ) at hy₁
  exact False.elim (hne (by omega))

/-- The 12 residues modulo 205 transfer every positive starting scale with a
factor of 2460 in cardinality for a factor of 42025 in length. -/
public theorem transfer205 {M : ℕ} (hM : 0 < M) :
    2460 * D M ≤ D (42025 * M) := by
  have ht := ranked_growth (q := 205) (H := 1) (by decide) hM
    (fun x hx ↦ (block205_digit hx).1) block205_rank (fun _ _ ↦ by decide)
  rw [block205_card] at ht
  exact ht

/-- The digit block also gives a separated residue alphabet that can
distinguish two underlying labels before any further lifts are chosen. -/
public theorem exists_separated205_alphabet :
    ∃ digits : Finset ℤ, digits.card = 2460 ∧
      (digits : Set ℤ) ⊆ Set.Ico 0 42025 ∧ SeparatedMod 42025 digits := by
  refine ⟨block205, block205_card, ?_, ?_⟩
  · intro x hx
    exact (block205_digit hx).1
  · intro x y hx hy k hd
    by_contra hne
    exact (lt_irrefl (0 : ℤ)) (block205_rank x hx y hy hne k hd)

end MathlibResearch.SquareBlocks
