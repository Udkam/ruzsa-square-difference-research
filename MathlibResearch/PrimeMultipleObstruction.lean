module

public import MathlibResearch.Extremal
import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.Data.ZMod.ValMinAbs
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Data.Int.CardIntervalMod

namespace MathlibResearch.SquareBlocks

/-- All multiples of p in the half-open interval [0,N). -/
@[expose] public def multiplePattern (p N : ℕ) : Finset ℤ :=
  (Finset.Ico (0 : ℤ) N).filter (fun x ↦ (p : ℤ) ∣ x)

/-- For N ≤ p², a square between two multiples of p would have to be at least p². -/
public theorem multiplePattern_avoidsSquares {p N : ℕ} (hp : p.Prime) (hN : N ≤ p^2) :
    AvoidsSquares (multiplePattern p N : Set ℤ) := by
  intro x y hx hy z he
  obtain ⟨hxi,hpx⟩ := Finset.mem_filter.mp hx
  obtain ⟨hyi,hpy⟩ := Finset.mem_filter.mp hy
  have hx' := (Finset.mem_Ico.mp hxi).2
  have hy' := (Finset.mem_Ico.mp hyi).1
  have hz : (p : ℤ) ∣ z := (Nat.prime_iff_prime_int.mp hp).dvd_of_dvd_pow
    (show (p : ℤ) ∣ z^2 from he ▸ dvd_sub hpx hpy)
  obtain ⟨k,rfl⟩ := hz
  by_cases hk : k = 0
  · simpa [hk, sub_eq_zero] using he
  have hkpos : (1 : ℤ) ≤ k^2 := by have := sq_pos_of_ne_zero hk; omega
  have hlarge := mul_le_mul_of_nonneg_left hkpos (sq_nonneg (p : ℤ))
  have hN' : (N : ℤ) ≤ (p : ℤ)^2 := by exact_mod_cast hN
  nlinarith

/-- For p ≡ 3 mod 4, every nonzero residue admits one sign of square root
with an integer representative of absolute value at most floor(p/2). -/
public theorem exists_short_signed_prime_root {p : ℕ} (hp : p.Prime) (hfour : p % 4 = 3)
    {y : ℤ} (hy : ¬(p : ℤ) ∣ y) :
    ∃ z : ℤ, z^2 ≤ ((p/2 : ℕ) : ℤ)^2 ∧ ((p : ℤ) ∣ y-z^2 ∨ (p : ℤ) ∣ y+z^2) := by
  let _ : Fact p.Prime := ⟨hp⟩
  have hy' : (y : ZMod p) ≠ 0 := fun h ↦ hy ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h)
  have hsq : IsSquare (y : ZMod p) ∨ IsSquare (-(y : ZMod p)) := by
    by_cases hs : IsSquare (y : ZMod p)
    · exact Or.inl hs
    right
    have hne : ((-y : ℤ) : ZMod p) ≠ 0 := by simpa using hy'
    have hchar := (legendreSym.eq_neg_one_iff p).mpr hs
    have hchar' : legendreSym p (-y) = 1 := by
      rw [legendreSym.at_neg (p := p) (by omega), ZMod.χ₄_nat_three_mod_four hfour, hchar]
      decide
    simpa using (legendreSym.eq_one_iff p hne).mp hchar'
  have hroot : ∃ u : ZMod p, (y : ZMod p) = u^2 ∨ (y : ZMod p) = -(u^2) := by
    rcases hsq with ⟨u,hu⟩ | ⟨u,hu⟩
    · exact ⟨u, Or.inl (by simpa [pow_two] using hu)⟩
    · exact ⟨u, Or.inr (by simpa [pow_two] using congrArg Neg.neg hu)⟩
  obtain ⟨u,hu⟩ := hroot
  refine ⟨u.valMinAbs, ?_, ?_⟩
  · have habs : |u.valMinAbs| ≤ ((p/2 : ℕ) : ℤ) := by
      rw [Int.abs_eq_natAbs]
      exact_mod_cast ZMod.natAbs_valMinAbs_le u
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) habs 2
  · rcases hu with he | he
    · left
      apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
      simp [he]
    · right
      apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
      simp [he]

/-- Every extension of the prescribed multiples has only multiples in the central interval.
The upper endpoint is strict because N itself does not belong to [0,N). -/
public theorem multiplePattern_central_rigidity {p N : ℕ} (hp : p.Prime) (hfour : p % 4 = 3)
    {A : Finset ℤ} (hsub : multiplePattern p N ⊆ A) (hs : AvoidsSquares (A : Set ℤ))
    {y : ℤ} (hy : y ∈ A) (hlo : ((p/2 : ℕ) : ℤ)^2 ≤ y)
    (hhi : y+((p/2 : ℕ) : ℤ)^2 < N) : (p : ℤ) ∣ y := by
  by_contra h
  obtain ⟨z,hz,hminus | hplus⟩ := exists_short_signed_prime_root hp hfour h
  · have hy' : y-z^2 ∈ multiplePattern p N := Finset.mem_filter.mpr
      ⟨Finset.mem_Ico.mpr (by constructor <;> nlinarith [sq_nonneg z]), hminus⟩
    have he := hs hy (hsub hy') z (show y-(y-z^2)=z^2 by ring)
    exact h (he.symm ▸ hminus)
  · have hy' : y+z^2 ∈ multiplePattern p N := Finset.mem_filter.mpr
      ⟨Finset.mem_Ico.mpr (by constructor <;> nlinarith [sq_nonneg z]), hplus⟩
    have he := hs (hsub hy') hy z (show (y+z^2)-y=z^2 by ring)
    exact h (he ▸ hplus)

/-- The prescribed pattern has exactly ceil(N/p) points. -/
public theorem multiplePattern_card {p : ℕ} (hp : 0 < p) (N : ℕ) :
    ((multiplePattern p N).card : ℤ) = ⌈(N : ℚ)/p⌉ := by
  have hc : 0 ≤ ⌈(N : ℚ)/p⌉ := Int.ceil_nonneg (by positivity)
  simpa [multiplePattern, max_eq_left hc] using
    Int.Ico_filter_dvd_card (0 : ℤ) N (r := (p : ℤ)) (by exact_mod_cast hp)

private theorem translated_interval_card_le {L : ℕ} {A : Finset ℤ} {s : ℤ}
    (hi : ∀ x ∈ A, s ≤ x ∧ x < s+L) (hs : AvoidsSquares (A : Set ℤ)) : A.card ≤ D L := by
  let shift : ℤ ↪ ℤ := ⟨fun x ↦ x-s, by intro x y h; dsimp at h; omega⟩
  have hbound : (A.map shift).card ≤ D L := by
    apply card_le_D
    · intro x hx
      obtain ⟨y,hy,rfl⟩ := Finset.mem_map.mp hx
      have := hi _ hy
      change 0 ≤ y-s ∧ y-s < (L : ℤ)
      omega
    · intro x y hx hy z he
      obtain ⟨u,hu,rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨v,hv,rfl⟩ := Finset.mem_map.mp hy
      change (u-s)-(v-s)=z^2 at he
      rw [hs hu hv z (by omega)]
  simpa only [Finset.card_map] using hbound

/-- Only two boundary intervals of length floor(p/2)² can contribute new points. -/
public theorem multiplePattern_extension_card_le {p N : ℕ} (hp : p.Prime) (hfour : p % 4 = 3)
    {A : Finset ℤ} (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (A : Set ℤ))
    (hsub : multiplePattern p N ⊆ A) :
    A.card ≤ (multiplePattern p N).card + 2*D ((p/2)^2) := by
  let H : ℕ := (p/2)^2
  let L := A.filter (fun x ↦ x < (H : ℤ))
  let R := A.filter (fun x ↦ (N : ℤ) ≤ x+H)
  have hleft : L.card ≤ D H := by
    apply translated_interval_card_le (s := 0)
    · intro x hx
      obtain ⟨hm,hxH⟩ := Finset.mem_filter.mp hx
      exact ⟨(hi hm).1, by simpa using hxH⟩
    · exact fun _ _ hx hy ↦ hs (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hy).1
  have hright : R.card ≤ D H := by
    apply translated_interval_card_le (s := (N : ℤ)-H)
    · intro x hx
      obtain ⟨hm,hNx⟩ := Finset.mem_filter.mp hx
      have hxN := (hi hm).2
      change (N : ℤ) ≤ x+H at hNx
      omega
    · exact fun _ _ hx hy ↦ hs (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hy).1
  have hcov : A ⊆ (multiplePattern p N ∪ L) ∪ R := by
    intro x hx
    by_cases hl : x < (H : ℤ)
    · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hx,hl⟩))
    by_cases hr : (N : ℤ) ≤ x+H
    · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hx,hr⟩)
    apply Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨Finset.mem_Ico.mpr (hi hx),?_⟩))
    apply multiplePattern_central_rigidity hp hfour hsub hs hx
    · simpa [H, Nat.cast_pow] using le_of_not_gt hl
    · simpa [H, Nat.cast_pow] using lt_of_not_ge hr
  have h₁ := Finset.card_le_card hcov
  have h₂ := Finset.card_union_le (multiplePattern p N) L
  have h₃ := Finset.card_union_le (multiplePattern p N ∪ L) R
  change A.card ≤ (multiplePattern p N).card + 2*D H
  omega

end MathlibResearch.SquareBlocks
