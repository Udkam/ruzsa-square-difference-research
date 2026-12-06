module

public import MathlibResearch.RankedPadding
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! Independent high alphabets in a ranked square block, with room for decoding
two-term sums without a carry between the residue and the high coordinate. -/

namespace MathlibResearch.SquareBlocks.TaggedRows

@[expose] public def code (P width : ℤ) (rank : ℤ → ℤ) (r z : ℤ) : ℤ :=
  r + (4 * P) * (z + width * rank r)

/-- Equality of two physical sums recovers the low sum and the sum of the
high coordinates modulo their common width, even when the ranks differ. -/
public theorem decode {P width : ℤ} {rank : ℤ → ℤ} {a b c d u v w z : ℤ}
    (ha : a ∈ Set.Ico 0 P) (hb : b ∈ Set.Ico 0 P)
    (hc : c ∈ Set.Ico 0 P) (hd : d ∈ Set.Ico 0 P)
    (he : code P width rank a u + code P width rank b v =
          code P width rank c w + code P width rank d z) :
    a + b = c + d ∧ width ∣ (u + v) - (w + z) := by
  obtain ⟨ha₀, ha₁⟩ := ha
  obtain ⟨hb₀, hb₁⟩ := hb
  obtain ⟨hc₀, hc₁⟩ := hc
  obtain ⟨hd₀, hd₁⟩ := hd
  let x := (u + width * rank a) + (v + width * rank b)
  let y := (w + width * rank c) + (z + width * rank d)
  have hs : (a+b) + (4*P)*x = (c+d) + (4*P)*y := by
    unfold code at he
    dsimp [x, y]
    linear_combination he
  have hsmod := congrArg (fun n : ℤ ↦ n % (4*P)) hs
  change ((a+b) + (4*P)*x) % (4*P) = ((c+d) + (4*P)*y) % (4*P) at hsmod
  rw [Int.add_mul_emod_self_left, Int.add_mul_emod_self_left,
      Int.emod_eq_of_lt (by omega : 0 ≤ a+b) (by omega : a+b < 4*P),
      Int.emod_eq_of_lt (by omega : 0 ≤ c+d) (by omega : c+d < 4*P)] at hsmod
  refine ⟨hsmod, ?_⟩
  rw [hsmod] at hs
  have hx : x = y := mul_left_cancel₀ (by omega : 4*P ≠ 0) (add_left_cancel hs)
  refine ⟨rank c + rank d - (rank a + rank b), ?_⟩
  dsimp [x, y] at hx
  linear_combination hx

/-- Every row may use a separate square-difference-free high alphabet. -/
public theorem avoids {q width : ℤ} (hq : 0 < q)
    {B : Finset ℤ} {rank : ℤ → ℤ} {U : ℤ → Set ℤ}
    (low : (B : Set ℤ) ⊆ Set.Ico 0 (q^2))
    (order : RanksSquareDifferences (q^2) rank B)
    (high : ∀ r ∈ B, U r ⊆ Set.Ico 0 width)
    (free : ∀ r ∈ B, AvoidsSquares (U r)) :
    AvoidsSquares {n : ℤ | ∃ r ∈ B, ∃ z ∈ U r, n = code (q^2) width rank r z} := by
  rintro _ _ ⟨a, ha, u, hu, rfl⟩ ⟨b, hb, v, hv, rfl⟩ k he
  unfold code at he ⊢
  by_cases hab : a = b
  · subst b
    have hd : (2*q)^2 ∣ k^2 := ⟨u-v, by linear_combination -he⟩
    obtain ⟨j, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hd
    have hs : (2*q)^2 * (u-v) = (2*q)^2 * j^2 := by linear_combination he
    have hn : (2*q)^2 ≠ 0 := pow_ne_zero _ (mul_ne_zero (by decide) hq.ne')
    obtain rfl := free a ha hu hv j (mul_left_cancel₀ hn hs)
    rfl
  · have hd : q^2 ∣ k^2 - (a-b) :=
      ⟨4*((u + width*rank a) - (v + width*rank b)), by linear_combination -he⟩
    have hr := order a ha b hb hab k hd
    obtain ⟨_, ha₁⟩ := low ha
    obtain ⟨hb₀, _⟩ := low hb
    obtain ⟨hu₀, hu₁⟩ := high a ha hu
    obtain ⟨hv₀, _⟩ := high b hb hv
    have hgap := mul_le_mul_of_nonneg_left (show rank a + 1 ≤ rank b by omega)
      (show 0 ≤ width by omega)
    have hle : u + width*rank a + 1 ≤ v + width*rank b := by linarith
    have hle' := mul_le_mul_of_nonneg_left hle (by positivity : 0 ≤ 4*q^2)
    exfalso
    linarith only [hle', ha₁, hb₀, he, sq_nonneg k, sq_nonneg q]

end MathlibResearch.SquareBlocks.TaggedRows

#print axioms MathlibResearch.SquareBlocks.TaggedRows.decode
#print axioms MathlibResearch.SquareBlocks.TaggedRows.avoids
