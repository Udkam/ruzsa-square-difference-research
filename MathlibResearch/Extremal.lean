module

public import MathlibResearch.RankedPadding
public import Mathlib.Data.Int.Interval
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Nat.Log

namespace MathlibResearch.SquareBlocks

private noncomputable def candidates (N : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (Finset.Ico (0 : ℤ) N).powerset.filter (fun A ↦ AvoidsSquares (A : Set ℤ))

private theorem mem_candidates {N : ℕ} {A : Finset ℤ} : A ∈ candidates N ↔
    (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧ AvoidsSquares (A : Set ℤ) := by
  classical
  simp only [candidates, Finset.mem_filter, Finset.mem_powerset]
  exact and_congr_left fun _ ↦ ⟨fun h _ hx ↦ Finset.mem_Ico.mp (h hx),
    fun h _ hx ↦ Finset.mem_Ico.mpr (h hx)⟩

/-- The maximum size of an integer square-difference-free set in [0,N).
Translation by one gives the usual definition on [1,N]. -/
public noncomputable def D (N : ℕ) : ℕ := (candidates N).sup Finset.card

public theorem exists_extremizer (N : ℕ) :
    ∃ A : Finset ℤ, (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧
      AvoidsSquares (A : Set ℤ) ∧ A.card = D N := by
  have hne : (candidates N).Nonempty := by
    refine ⟨∅, mem_candidates.mpr ⟨by simp, ?_⟩⟩
    intro _ _ hx
    simp at hx
  obtain ⟨A, ha, hc⟩ := Finset.exists_mem_eq_sup _ hne Finset.card
  exact ⟨A, (mem_candidates.mp ha).1, (mem_candidates.mp ha).2, hc.symm⟩

public theorem card_le_D {N : ℕ} {A : Finset ℤ}
    (ha : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (A : Set ℤ)) :
    A.card ≤ D N := Finset.le_sup (f := Finset.card) (mem_candidates.mpr ⟨ha, hs⟩)

/-- Shift indices that send a square-difference-free set through a fixed
point, by a common square step, are themselves square-difference-free. -/
public theorem square_shift_hit_indices_le_D {A : Set ℤ} {p x : ℤ} {N : ℕ}
    (T : Finset ℤ) (hp : p ≠ 0) (hA : AvoidsSquares A)
    (hT : (T : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (hit : ∀ t ∈ T, x - p ^ 2 * t ∈ A) : T.card ≤ D N := by
  apply card_le_D hT
  intro i j hi hj k hdiff
  have hd : (x - p ^ 2 * j) - (x - p ^ 2 * i) = (p * k) ^ 2 := by
    calc
      _ = p ^ 2 * (i - j) := by ring
      _ = (p * k) ^ 2 := by rw [hdiff]; ring
  have hsame := hA (hit j hj) (hit i hi) (p * k) hd
  have hzero : p ^ 2 * (i - j) = 0 := by
    calc
      _ = (x - p ^ 2 * j) - (x - p ^ 2 * i) := by ring
      _ = 0 := sub_eq_zero.mpr hsame
  exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_left (pow_ne_zero _ hp))

#print axioms square_shift_hit_indices_le_D

/-- If the nominal total span is a square and spending one unit on either
adjacent pair would create a square, the three gaps need two units of slack. -/
public theorem three_square_cut_span_add_two {A : Set ℤ} (hA : AvoidsSquares A)
    {x₀ x₁ x₂ x₃ a b c r s t : ℤ}
    (hx₀ : x₀ ∈ A) (hx₁ : x₁ ∈ A) (hx₂ : x₂ ∈ A) (hx₃ : x₃ ∈ A)
    (ha : a ≤ x₁ - x₀) (hb : b ≤ x₂ - x₁) (hc : c ≤ x₃ - x₂)
    (ha₀ : 0 < a) (hb₀ : 0 < b) (hc₀ : 0 < c)
    (htotal : a + b + c = r ^ 2) (hleft : a + b + 1 = s ^ 2)
    (hright : b + c + 1 = t ^ 2) : a + b + c + 2 ≤ x₃ - x₀ := by
  have ht : x₃ - x₀ ≠ a + b + c := by
    intro h
    have he := hA hx₃ hx₀ r (h.trans htotal)
    omega
  have hl : x₂ - x₀ ≠ a + b + 1 := by
    intro h
    have he := hA hx₂ hx₀ s (h.trans hleft)
    omega
  have hr : x₃ - x₁ ≠ b + c + 1 := by
    intro h
    have he := hA hx₃ hx₁ t (h.trans hright)
    omega
  omega

#print axioms three_square_cut_span_add_two

public theorem D_monotone : Monotone D := by
  intro n m h
  obtain ⟨A, hA, hs, hcard⟩ := exists_extremizer n
  rw [← hcard]
  exact card_le_D (fun _ hx ↦ ⟨(hA hx).1, (hA hx).2.trans_le (by exact_mod_cast h)⟩) hs

/-- Splitting an integer interval into two consecutive pieces. -/
public theorem D_add_le (m n : ℕ) : D (m + n) ≤ D m + D n := by
  classical
  obtain ⟨A, hA, hs, hcard⟩ := exists_extremizer (m + n)
  let p (x : ℤ) := x < m
  let left := A.filter p
  let right := A.filter (fun x ↦ ¬ p x)
  let shift : ℤ ↪ ℤ := ⟨fun x ↦ x - m, by intro x y h; dsimp at h; omega⟩
  have hleft : left.card ≤ D m := by
    apply card_le_D
    · intro x hx
      obtain ⟨ha, hp⟩ := Finset.mem_filter.mp hx
      exact ⟨(hA ha).1, hp⟩
    · intro x y hx hy
      exact hs (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hy).1
  have hright : (right.map shift).card ≤ D n := by
    apply card_le_D
    · intro x hx
      obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨haA, hp⟩ := Finset.mem_filter.mp ha
      have hu := (hA haA).2
      change ¬a < (m : ℤ) at hp
      change 0 ≤ a - m ∧ a - m < n
      push_cast at hu
      omega
    · intro x y hx hy k he
      obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨b, hb, rfl⟩ := Finset.mem_map.mp hy
      change (a - m) - (b - m) = k ^ 2 at he
      have hab := hs (Finset.mem_filter.mp ha).1 (Finset.mem_filter.mp hb).1 k (by omega)
      rw [hab]
  rw [Finset.card_map] at hright
  rw [← hcard, ← Finset.card_filter_add_card_filter_not (s := A) p]
  exact Nat.add_le_add hleft hright

/-- An interval covered by k consecutive pieces of length Y. -/
public theorem D_le_of_interval_cover {N k Y : ℕ} (hN : N ≤ k * Y) : D N ≤ k * D Y := by
  apply (D_monotone hN).trans
  clear hN
  induction k with
  | zero =>
    simp only [Nat.zero_mul]
    obtain ⟨A, hA, _, hc⟩ := exists_extremizer 0
    have he : A = ∅ := Finset.eq_empty_iff_forall_notMem.mpr fun x hx ↦ by
      have := hA hx
      simp at this
    simp [← hc, he]
  | succ k ih =>
    rw [Nat.succ_mul, Nat.succ_mul]
    exact (D_add_le _ _).trans (Nat.add_le_add_right ih _)

/-- A single ranked digit block amplifies every starting interval by its full size. -/
public theorem ranked_growth {q H M : ℕ} (hq : 2 ≤ q) (hM : 0 < M) {B : Finset ℤ}
    {h : ℤ → ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 ((q : ℤ) ^ 2))
    (hr : RanksSquareDifferences ((q : ℤ) ^ 2) h B) (hh : ∀ x ∈ B, h x ∈ Set.Ico 0 (H : ℤ)) :
    B.card * D M ≤ D ((q ^ 2 * H) * M) := by
  obtain ⟨U, hU, hs, hc⟩ := exists_extremizer M
  have hq' : (2 : ℤ) ≤ q := by exact_mod_cast hq
  have hp : 0 < (q : ℤ) ^ 2 := sq_pos_of_pos (by omega)
  have ha := rankedBlocks_avoid hq' hB hU hr hs
  have hi := rankedBlocks_subset hp (by exact_mod_cast hM : 0 < (M : ℤ)) hB hU hh
  have hi' : (rankedBlocks ((q : ℤ) ^ 2) M h B U : Set ℤ) ⊆
      Set.Ico 0 (((q ^ 2 * H) * M : ℕ) : ℤ) := by
    simpa [Nat.cast_mul, Nat.cast_pow, mul_right_comm] using hi
  rw [← hc, ← rankedBlocks_card hp (M : ℤ) h B U hB]
  exact card_le_D hi' ha

/-- A scale-uniform discrete amplification extends to every real power exponent
a supported by that block. Q is the fixed size of the alphabet, independent of N and M. -/
public theorem uniform_power_growth {L Q : ℕ} {a : ℝ} (hL : 1 < L) (ha : 0 ≤ a)
    (hsize : (L : ℝ) ^ a ≤ Q) (hamp : ∀ M > 0, Q * D M ≤ D (L * M))
    {N M : ℕ} (hN : 0 < N) (hM : 0 < M) :
    (N : ℝ) ^ a * D M ≤ (Q : ℝ) * D (N * M) := by
  have hiter (k : ℕ) : Q ^ k * D M ≤ D (L ^ k * M) := by
    induction k with
    | zero => simp
    | succ k ih =>
      calc
        Q ^ (k + 1) * D M = Q * (Q ^ k * D M) := by ring
        _ ≤ Q * D (L ^ k * M) := Nat.mul_le_mul_left _ ih
        _ ≤ D (L * (L ^ k * M)) := hamp _ (by positivity)
        _ = D (L ^ (k + 1) * M) := by congr 1; ring
  let k := Nat.log L N
  have hlow : L ^ k ≤ N := Nat.pow_log_le_self L hN.ne'
  have hhigh : N < L ^ (k + 1) := Nat.lt_pow_succ_log_self hL N
  have hreal : (N : ℝ) ^ a ≤ (Q : ℝ) ^ (k + 1) := calc
    _ ≤ ((L : ℝ) ^ (k + 1)) ^ a :=
      Real.rpow_le_rpow (by positivity) (by exact_mod_cast hhigh.le) ha
    _ = ((L : ℝ) ^ a) ^ (k + 1) := by
      rw [← Real.rpow_natCast_mul, ← Real.rpow_mul_natCast, mul_comm] <;> positivity
    _ ≤ (Q : ℝ) ^ (k + 1) := pow_le_pow_left₀ (by positivity) hsize _
  have hd : Q ^ k * D M ≤ D (N * M) :=
    (hiter k).trans (D_monotone (Nat.mul_le_mul_right M hlow))
  calc
    (N : ℝ) ^ a * D M ≤ (Q : ℝ) ^ (k + 1) * D M :=
      mul_le_mul_of_nonneg_right hreal (by positivity)
    _ = (Q : ℝ) * ((Q : ℝ) ^ k * D M) := by ring
    _ ≤ (Q : ℝ) * D (N * M) := mul_le_mul_of_nonneg_left (by exact_mod_cast hd) (by positivity)

end MathlibResearch.SquareBlocks
