module

public import MathlibResearch.MaskedTransfer

namespace MathlibResearch.SquareBlocks

/-- A six-digit alphabet avoiding square differences in both directions modulo 16. -/
@[expose] public def base16Digits : Finset ℤ := {0, 2, 5, 8, 10, 13}

public theorem base16Digits_card : base16Digits.card = 6 := by decide

public theorem base16Digits_bounds : (base16Digits : Set ℤ) ⊆ Set.Ico 0 16 := by
  intro b hb
  simp [base16Digits] at hb
  rcases hb with rfl | rfl | rfl | rfl | rfl | rfl <;> decide

private theorem checked16 : ∀ b ∈ base16Digits, ∀ d ∈ base16Digits, ∀ k : ZMod 16,
    k^2 = (b : ZMod 16) - (d : ZMod 16) → b = d := by
  decide +kernel

public theorem base16Digits_separated : SeparatedMod 16 (base16Digits : Set ℤ) := by
  intro b d hb hd k hk
  apply checked16 b hb d hd (k : ZMod 16)
  have hh := (ZMod.intCast_zmod_eq_zero_iff_dvd (k^2 - (b-d)) 16).mpr hk
  simpa [sub_eq_zero] using hh

private def full16 (_ : ℤ) : Finset (ZMod 1) := Finset.univ

private theorem masked16 : MaskedSeparated 16 base16Digits full16 := by
  intro b hb d hd u v _ _ k hk
  apply base16Digits_separated hb hd k
  obtain ⟨w,hw⟩ := hk
  exact ⟨w+u-v, by linear_combination hw⟩

/-- All words of length a in the six low digits, in little-endian positional notation. -/
@[expose] public def base16Words : ℕ → Finset ℤ
  | 0 => {0}
  | a+1 => maskedBlocks 16 base16Digits (base16Words a) (fun _ ↦ (Finset.univ : Finset (ZMod 1))) 0

/-- These are explicit sets of exactly 6^a representatives, with no square
difference between distinct representatives even modulo 16^a. -/
public theorem base16Words_spec (a : ℕ) :
    (base16Words a : Set ℤ) ⊆ Set.Ico 0 (16^a) ∧
    SeparatedMod (16^a) (base16Words a : Set ℤ) ∧ (base16Words a).card = 6^a := by
  induction a with
  | zero =>
    refine ⟨?_, ?_, by simp [base16Words]⟩
    · simp [base16Words]
    · intro x y hx hy _ _
      simpa [base16Words] using (Finset.mem_singleton.mp hx).trans (Finset.mem_singleton.mp hy).symm
  | succ a ih =>
    obtain ⟨hi,hs,hcard⟩ := ih
    change (maskedBlocks 16 base16Digits (base16Words a) full16 0 : Set ℤ) ⊆ _ ∧ _
    refine ⟨?_, ?_, ?_⟩
    · simpa [pow_succ'] using maskedBlocks_subset (by decide : (0 : ℤ) < 16) base16Digits_bounds hi full16 0
    · change SeparatedMod (16^(a+1)) (maskedBlocks 16 base16Digits (base16Words a) full16 0 : Set ℤ)
      simpa [pow_succ'] using maskedBlocks_separated (q := 4) (m := 1) (L := 16^a)
        (by decide) (by simp) masked16 hs 0
    · change (maskedBlocks 16 base16Digits (base16Words a) full16 0).card = 6^(a+1)
      rw [maskedBlocks_card (by decide : (0 : ℤ) < 16) _ _ _ _ base16Digits_bounds]
      simp only [maskedPairs, full16, Finset.mem_univ, Finset.filter_true, Finset.card_product,
        base16Digits_card, hcard, pow_succ']

end MathlibResearch.SquareBlocks
