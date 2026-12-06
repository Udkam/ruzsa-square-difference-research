module

public import MathlibResearch.SquareBlocks
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- Base-four words with digit three on a subset of E and zero elsewhere. -/
@[expose] public def ternaryDigitWords (E : Finset ℕ) : Set ℤ :=
  {x | ∃ U : Finset ℕ, U ⊆ E ∧ x = ∑ j ∈ U, 3 * (4 : ℤ)^j}

private theorem digit_mem {E : Finset ℕ} {i : ℕ} (hi : i ∈ E) :
    3 * (4 : ℤ)^i ∈ ternaryDigitWords E := by
  exact ⟨{i}, Finset.singleton_subset_iff.mpr hi, by simp⟩

/-- The singleton words at i and i+1 differ by (3·2^i)². -/
public theorem adjacent_digit_positions_collide {E : Finset ℕ} {i : ℕ} (hi : i ∈ E)
    (hj : i+1 ∈ E) : ¬ AvoidsSquares (ternaryDigitWords E) := by
  intro h
  have hh : (4 : ℤ)^i = ((2 : ℤ)^i)^2 := by rw [← pow_mul, Nat.mul_comm, pow_mul]; rfl
  have he := h (digit_mem hj) (digit_mem hi) (3*2^i) (by rw [pow_succ, hh]; ring)
  rw [pow_succ] at he
  nlinarith [show (0:ℤ) < 4^i by positivity]

private theorem zero_three_separated : SeparatedMod 16 ({0,3} : Set ℤ) := by
  have check : ∀ b ∈ ({0,3} : Finset ℤ), ∀ c ∈ ({0,3} : Finset ℤ), ∀ k : ZMod 16,
      k^2 = (b : ZMod 16) - (c : ZMod 16) → b = c := by decide +kernel
  intro b c hb hc k hk
  apply check b (by simpa using hb) c (by simpa using hc) (k : ZMod 16)
  have hh := (ZMod.intCast_zmod_eq_zero_iff_dvd (k^2-(b-c)) 16).mpr hk
  simpa [sub_eq_zero] using hh

private theorem split_digit_word {E : Finset ℕ} {i : ℕ} {z : ℤ}
    (hz : z ∈ ternaryDigitWords (insert i E)) :
    ∃ b ∈ ({0,3} : Set ℤ), ∃ u ∈ ternaryDigitWords E, z = b*4^i+u := by
  obtain ⟨U,hU,rfl⟩ := hz
  by_cases hi : i ∈ U
  · have hsub : U.erase i ⊆ E := by
      intro j hj
      exact (Finset.mem_insert.mp (hU (Finset.mem_erase.mp hj).2)).resolve_left (Finset.mem_erase.mp hj).1
    exact ⟨3, by simp, _, ⟨U.erase i,hsub,rfl⟩, (Finset.add_sum_erase U _ hi).symm⟩
  · have hsub : U ⊆ E := by
      intro j hj
      exact (Finset.mem_insert.mp (hU hj)).resolve_left (fun he ↦ hi (he ▸ hj))
    exact ⟨0, by simp, _, ⟨U,hsub,rfl⟩, by ring⟩

private theorem tail_multiple {i : ℕ} {E : Finset ℕ} (hi : ∀ j ∈ E, i+2 ≤ j)
    {x : ℤ} (hx : x ∈ ternaryDigitWords E) : (4:ℤ)^i*16 ∣ x := by
  obtain ⟨U,hU,rfl⟩ := hx
  apply Finset.dvd_sum
  intro j hj
  have hh := hi j (hU hj)
  obtain ⟨t,rfl⟩ := Nat.exists_eq_add_of_le hh
  exact ⟨3*4^t, by simp only [pow_add]; ring⟩

/-- Every choice of nonconsecutive free positions is safe. -/
public theorem ternaryDigitWords_avoid_of_nonconsecutive (E : Finset ℕ)
    (hn : ∀ i ∈ E, i+1 ∉ E) : AvoidsSquares (ternaryDigitWords E) := by
  induction E using Finset.induction_on_min with
  | empty =>
    intro x y hx hy _ _
    obtain ⟨U,hU,rfl⟩ := hx
    obtain ⟨V,hV,rfl⟩ := hy
    simp [Finset.subset_empty.mp hU, Finset.subset_empty.mp hV]
  | insert i E hmin ih =>
    have hE : ∀ j ∈ E, j+1 ∉ E := fun j hj hnext ↦
      hn j (Finset.mem_insert_of_mem hj) (Finset.mem_insert_of_mem hnext)
    have hgap : ∀ j ∈ E, i+2 ≤ j := by
      intro j hj
      have hlt := hmin j hj
      have hn' : i+1 ∉ E := fun h ↦ hn i (Finset.mem_insert_self ..) (Finset.mem_insert_of_mem h)
      by_contra! h
      exact hn' ((by omega : j = i+1) ▸ hj)
    intro _ _ hx hy r he
    obtain ⟨b,hb,u,hu,rfl⟩ := split_digit_word hx
    obtain ⟨c,hc,v,hv,rfl⟩ := split_digit_word hy
    obtain ⟨s,hs⟩ := tail_multiple hgap hu
    obtain ⟨t,ht⟩ := tail_multiple hgap hv
    have hp : ((2:ℤ)^i)^2 = 4^i := by rw [← pow_mul, Nat.mul_comm, pow_mul]; rfl
    have hr : ((2:ℤ)^i)^2 ∣ r^2 := by
      rw [hp]
      exact ⟨b-c+16*(s-t), by linear_combination -he + hs - ht⟩
    obtain ⟨k,rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hr
    rw [mul_pow, hp] at he
    have hcancel : (4:ℤ)^i * (k^2-(b-c)) = 4^i * (16*(s-t)) := by linear_combination -he + hs - ht
    have hbc := zero_three_separated hb hc k ⟨s-t, mul_left_cancel₀ (by positivity : (4:ℤ)^i ≠ 0) hcancel⟩
    subst c
    have huv := ih hE hu hv ((2:ℤ)^i*k) (by rw [mul_pow, hp]; linarith only [he])
    rw [huv]

public theorem ternaryDigitWords_avoid_iff (E : Finset ℕ) :
    AvoidsSquares (ternaryDigitWords E) ↔ ∀ i ∈ E, i+1 ∉ E :=
  ⟨fun h _ hi hj ↦ adjacent_digit_positions_collide hi hj h, ternaryDigitWords_avoid_of_nonconsecutive E⟩

/-- Freeing any finite set of even positions gives square-difference-free base-four words. -/
public theorem even_digit_positions_avoid (E : Finset ℕ) (he : ∀ i ∈ E, Even i) :
    AvoidsSquares (ternaryDigitWords E) := by
  apply ternaryDigitWords_avoid_of_nonconsecutive
  intro i hi hj
  obtain ⟨a,ha⟩ := he i hi
  obtain ⟨b,hb⟩ := he (i+1) hj
  omega

/-- A nonconsecutive set of positions in [0,n) occupies at most one from each pair. -/
public theorem card_nonconsecutive_positions {n : ℕ} {E : Finset ℕ} (he : E ⊆ Finset.range n)
    (hn : ∀ i ∈ E, i+1 ∉ E) : E.card ≤ (n+1)/2 := by
  have hinj : Set.InjOn (fun i : ℕ ↦ i/2) (E : Set ℕ) := by
    intro i hi j hj hq
    change i/2 = j/2 at hq
    by_contra hne
    rcases (show i+1 = j ∨ j+1 = i by omega) with hh | hh
    · exact hn i hi (hh ▸ hj)
    · exact hn j hj (hh ▸ hi)
  have hsub : E.image (fun i ↦ i/2) ⊆ Finset.range ((n+1)/2) := by
    intro _ hx
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
    have hh := Finset.mem_range.mp (he hi)
    exact Finset.mem_range.mpr (by omega)
  simpa [Finset.card_image_of_injOn hinj] using Finset.card_le_card hsub

/-- The ceiling bound for the number of free positions is attained in every width. -/
public theorem exists_optimal_digit_positions (n : ℕ) : ∃ E : Finset ℕ,
    E ⊆ Finset.range n ∧ AvoidsSquares (ternaryDigitWords E) ∧ E.card = (n+1)/2 := by
  let E := (Finset.range ((n+1)/2)).image (fun i ↦ 2*i)
  refine ⟨E, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
    have hh := Finset.mem_range.mp hi
    exact Finset.mem_range.mpr (by omega)
  · apply even_digit_positions_avoid
    intro x hx
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hx
    exact ⟨i, by omega⟩
  · have hj : Function.Injective (fun i : ℕ ↦ 2*i) := fun _ _ he ↦ by dsimp at he; omega
    simp [E, Finset.card_image_of_injective _ hj]

/-- A seed whose low digit and high digit produce the square (3q-1)² in radix q². -/
@[expose] public def threeDigitAlphabet (q : ℤ) : Finset ℤ := {0, 8, q^2-6*q+1}

private theorem not_square_between {z k : ℤ} (hk : 0 ≤ k)
    (hl : k^2 < z) (hr : z < (k+1)^2) (r : ℤ) : z ≠ r^2 := by
  intro he
  rcases le_or_gt |r| k with h | h
  · have hh := (sq_le_sq₀ (abs_nonneg r) hk).mpr h
    rw [sq_abs] at hh
    omega
  · have hh := (sq_le_sq₀ (show 0 ≤ k+1 by omega) (abs_nonneg r)).mpr (show k+1 ≤ |r| by omega)
    rw [sq_abs] at hh
    omega

public theorem threeDigitAlphabet_avoids {q : ℤ} (hq : 12 ≤ q) :
    AvoidsSquares (threeDigitAlphabet q : Set ℤ) := by
  let d := q^2-6*q+1
  have h₈ : ∀ r : ℤ, 8 ≠ r^2 := not_square_between (k := 2) (by decide) (by decide) (by decide)
  have hd : ∀ r : ℤ, d ≠ r^2 := not_square_between (k := q-4) (by omega)
    (by dsimp [d]; nlinarith) (by dsimp [d]; nlinarith)
  have hd₈ : ∀ r : ℤ, d-8 ≠ r^2 := not_square_between (k := q-4) (by omega)
    (by dsimp [d]; nlinarith) (by dsimp [d]; nlinarith)
  have hgt : 8 < d := by dsimp [d]; nlinarith [sq_nonneg (q-4)]
  intro x y hx hy r he
  change x ∈ ({0,8,d} : Finset ℤ) at hx
  change y ∈ ({0,8,d} : Finset ℤ) at hy
  simp only [Finset.mem_insert, Finset.mem_singleton] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl
  all_goals first | rfl | exact (h₈ r (by simpa using he)).elim | exact (hd r (by simpa using he)).elim |
    exact (hd₈ r he).elim | nlinarith [sq_nonneg r]

/-- The colliding words are (0,0) and (q²-6q+1,8), with the low digit first. -/
public theorem threeDigitAlphabet_square_witness (q : ℤ) :
    0 ∈ blocks (q^2) (threeDigitAlphabet q) (threeDigitAlphabet q) ∧
    (3*q-1)^2 ∈ blocks (q^2) (threeDigitAlphabet q) (threeDigitAlphabet q) := by
  constructor
  · exact ⟨0, by simp [threeDigitAlphabet], 0, by simp [threeDigitAlphabet], by ring⟩
  · exact ⟨q^2-6*q+1, by simp [threeDigitAlphabet], 8, by simp [threeDigitAlphabet], by ring⟩

/-- For every q ≥ 12, a genuine three-element seed in [0,q²) is square-difference-free
in one digit while its two-digit set contains a nonzero square difference. -/
public theorem threeDigitAlphabet_counterexample {q : ℤ} (hq : 12 ≤ q) :
    (threeDigitAlphabet q).card = 3 ∧
    (threeDigitAlphabet q : Set ℤ) ⊆ Set.Ico 0 (q^2) ∧
    AvoidsSquares (threeDigitAlphabet q : Set ℤ) ∧
    ¬ AvoidsSquares (blocks (q^2) (threeDigitAlphabet q) (threeDigitAlphabet q)) := by
  let d := q^2-6*q+1
  have hgt : 8 < d := by dsimp [d]; nlinarith [sq_nonneg (q-4)]
  have hlt : d < q^2 := by dsimp [d]; omega
  refine ⟨?_, ?_, threeDigitAlphabet_avoids hq, ?_⟩
  · change ({0,8,d} : Finset ℤ).card = 3
    simp [show (0 : ℤ) ≠ d by omega, show (8 : ℤ) ≠ d by omega]
  · intro x hx
    change x ∈ ({0,8,d} : Finset ℤ) at hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> constructor <;> omega
  · intro ha
    obtain ⟨hz,hs⟩ := threeDigitAlphabet_square_witness q
    have he := ha hs hz (3*q-1) (sub_zero _)
    nlinarith [sq_pos_of_pos (show 0 < 3*q-1 by omega)]

/-- Two early base-sixteen columns and one later column can be combined
inside the base-four language with digits zero and three. -/
public theorem ordered_three_column_avoid {A B : Set ℤ}
    (ha : AvoidsSquares A) (hb : AvoidsSquares B)
    (hab : ∀ a ∈ A, ∀ b ∈ B, a < b) :
    AvoidsSquares (blocks 16 {0,3} A ∪ blocks 16 {15} B) := by
  have early : AvoidsSquares (blocks 16 {0,3} A) :=
    blocks_avoid_of_separated (q := 4) (by decide) zero_three_separated ha
  have late : AvoidsSquares (blocks 16 {15} B) :=
    blocks_avoid_of_separated (q := 4) (by decide)
      (fun _ _ hx hy _ _ ↦ (Set.mem_singleton_iff.mp hx).trans
        (Set.mem_singleton_iff.mp hy).symm) hb
  have residues : ∀ d ∈ ({0,3} : Finset ℤ), ∀ r : ZMod 16,
      r ^ 2 ≠ 15 - (d : ZMod 16) := by decide +kernel
  intro x y hx hy r he
  rcases hx with hx | hx <;> rcases hy with hy | hy
  · exact early hx hy r he
  · obtain ⟨d, hd, a, hA, rfl⟩ := hx
    obtain ⟨c, hc, b, hB, rfl⟩ := hy
    obtain rfl := Set.mem_singleton_iff.mp hc
    have hd' : d = 0 ∨ d = 3 := by simpa using hd
    have := hab a hA b hB
    have := sq_nonneg r
    omega
  · obtain ⟨c, hc, b, hB, rfl⟩ := hx
    obtain ⟨d, hd, a, hA, rfl⟩ := hy
    obtain rfl := Set.mem_singleton_iff.mp hc
    have hdiv : (16 : ℤ) ∣ r^2 - (15-d) := ⟨b-a, by linarith only [he]⟩
    have hz := (ZMod.intCast_zmod_eq_zero_iff_dvd (r^2-(15-d)) 16).mpr hdiv
    exact False.elim (residues d (by simpa using hd) (r : ZMod 16)
      (by simpa [sub_eq_zero] using hz))
  · exact late hx hy r he

/-- The six rational lower bounds for the four-state window recurrence,
raised to the sixteenth power and cleared of denominators. -/
public theorem ordered_window_powers :
    (404416 : ℕ)^16 * 5^9 ≤ 10^96 ∧
    (677127 : ℕ)^16 * 2^9 ≤ 10^96 ∧
    (273841 : ℕ)^16 * 10^9 ≤ 10^96 ∧
    (638163 : ℕ)^16 * 20^9 ≤ 10^96 * 9^9 ∧
    (310464 : ℕ)^16 * 8^9 ≤ 10^96 ∧
    (371792 : ℕ)^16 * 180^9 ≤ 10^96 * 31^9 := by decide +kernel

/-- Each integer row of the four-state certificate strictly expands
the corresponding coordinate of the positive vector. -/
public theorem ordered_window_rows :
    (10^6 * 10000 : ℕ) < 404416*10000 + 677127*8801 ∧
    (10^6 * 8801 : ℕ) < 273841*9605 + 638163*9674 ∧
    (10^6 * 9605 : ℕ) < 310464*10000 + 677127*9605 ∧
    (10^6 * 9674 : ℕ) < 371792*10000 + 677127*8801 := by decide +kernel

end MathlibResearch.SquareBlocks
