module

public import MathlibResearch.Extremal
public import MathlibResearch.RowPacking
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.WholeSeedCopy

open MathlibResearch.SquareBlocks

/-- The only squares at offsets of absolute value strictly less than 4k-3
from k²+1 have roots of absolute value k-1, k, or k+1. -/
public theorem square_offsets {k r d : ℤ} (hk : 2 ≤ k)
    (hlo : -(4*k-3) < d) (hhi : d < 4*k-3) (he : k^2+1+d = r^2) :
    d = -2*k ∨ d = -1 ∨ d = 2*k := by
  have h₁ : k-1 ≤ |r| := by
    by_contra! hn
    have hb : |r|^2 ≤ (k-2)^2 := (sq_le_sq₀ (abs_nonneg _) (by omega)).mpr (by omega)
    rw [sq_abs] at hb
    nlinarith
  have h₂ : |r| ≤ k+1 := by
    by_contra! hn
    have hb : (k+2)^2 ≤ |r|^2 := (sq_le_sq₀ (by omega) (abs_nonneg _)).mpr (by omega)
    rw [sq_abs] at hb
    nlinarith
  have hroot : |r| = k-1 ∨ |r| = k ∨ |r| = k+1 := by omega
  rw [← sq_abs r] at he
  rcases hroot with hr | hr | hr
  · left
    rw [hr] at he
    nlinarith
  · right; left
    rw [hr] at he
    linarith
  · right; right
    rw [hr] at he
    nlinarith

/-- For k=2v² the offset 2k is itself a square. -/
@[expose] public def displacement (v : ℕ) : ℕ := (2*v^2)^2+1

@[expose] public def shifted (A : Finset ℤ) (t : ℕ) : Finset ℤ :=
  A.map (Equiv.addRight (t : ℤ)).toEmbedding

/-- A whole square-difference-free seed in [0,N) and its translate by
(2v²)²+1 form a square-difference-free set with twice the cardinality
whenever N+3 ≤ 8v². -/
public theorem whole_seed_copy (A : Finset ℤ) {N v : ℕ} (hv : 0 < v) (hN : N+3 ≤ 8*v^2)
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (A : Set ℤ)) :
    (A ∪ shifted A (displacement v)).card = 2*A.card ∧
    AvoidsSquares ((A ∪ shifted A (displacement v) : Finset ℤ) : Set ℤ) := by
  let k : ℤ := 2*(v : ℤ)^2
  let t := displacement v
  have ht : (t : ℤ) = k^2+1 := by simp [t, k, displacement]
  have hv' : (1 : ℤ) ≤ (v : ℤ) := by exact_mod_cast hv
  have hk : 2 ≤ k := by
    have hsq := (sq_le_sq₀ (by decide : (0 : ℤ) ≤ 1) (by omega : (0 : ℤ) ≤ v)).mpr hv'
    dsimp [k]
    nlinarith
  have hwidth : (N : ℤ) ≤ 4*k-3 := by
    have hz : (N : ℤ)+3 ≤ 8*(v : ℤ)^2 := by exact_mod_cast hN
    dsimp [k]
    linarith
  have hNt : (N : ℤ) ≤ (t : ℤ) := by nlinarith [sq_nonneg (k-2)]
  have hsqv : (2*(v : ℤ))^2 = 2*k := by dsimp [k]; ring
  have back (y : ℤ) (hy : y ∈ shifted A t) : y-(t : ℤ) ∈ A := by
    obtain ⟨z, hz, rfl⟩ := Finset.mem_map.mp hy
    simpa [Equiv.addRight] using hz
  have sep (x : ℤ) (hx : x ∈ A) (y : ℤ) (hy : y ∈ shifted A t) (r : ℤ) :
      x-y ≠ r^2 ∧ y-x ≠ r^2 := by
    have hz := back y hy
    obtain ⟨hx₀, hx₁⟩ := hi hx
    obtain ⟨hz₀, hz₁⟩ := hi hz
    constructor
    · have hpos := sq_nonneg r
      omega
    · intro he
      have offsets := square_offsets (r := r) (d := y-(t : ℤ)-x) hk (by omega) (by omega) (by omega)
      rcases offsets with h | h | h
      · have eq := hs hx hz (2*(v : ℤ)) (by omega)
        omega
      · have eq := hs hx hz 1 (by norm_num; omega)
        omega
      · have eq := hs hz hx (2*(v : ℤ)) (by omega)
        omega
  obtain ⟨hc, hu⟩ := append_shifted_piece A A (shifted A t) (t : ℤ) hs hs back sep
  exact ⟨by simpa [shifted, t, two_mul] using hc, hu⟩

/-- The construction transports an actual interval extremizer into the
stated output interval without deleting a point of either copy. -/
public theorem double_D (N v : ℕ) (hv : 0 < v) (hN : N+3 ≤ 8*v^2) :
    2*D N ≤ D (displacement v+N) := by
  obtain ⟨A, hi, hs, hA⟩ := exists_extremizer N
  obtain ⟨hc, hu⟩ := whole_seed_copy A hv hN hi hs
  rw [← hA, ← hc]
  apply card_le_D _ hu
  intro x hx
  rcases Finset.mem_union.mp hx with h | h
  · obtain ⟨h₀,h₁⟩ := hi h
    exact ⟨h₀, by push_cast; omega⟩
  · obtain ⟨z, hz, rfl⟩ := Finset.mem_map.mp h
    obtain ⟨h₀,h₁⟩ := hi hz
    change 0 ≤ z+(displacement v : ℤ) ∧ z+(displacement v : ℤ) < ((displacement v+N : ℕ) : ℤ)
    push_cast
    constructor <;> omega

end MathlibResearch.WholeSeedCopy

#print axioms MathlibResearch.WholeSeedCopy.square_offsets
#print axioms MathlibResearch.WholeSeedCopy.whole_seed_copy
#print axioms MathlibResearch.WholeSeedCopy.double_D
