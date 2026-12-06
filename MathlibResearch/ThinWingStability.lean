module

public import MathlibResearch.Extremal
import Mathlib.Algebra.Order.Group.Abs

namespace MathlibResearch.SquareBlocks

/-- The signed capacity surplus of two equal windows shifted by h. -/
public noncomputable def thinWingSurplus (n h : ℕ) : ℤ :=
  2 * (D n : ℤ) - D (n - h) - D (n + h)

/-- Varying the wing width by d changes the surplus by at most D(d).
The two capacity increments enter with opposite signs. -/
public theorem abs_thinWingSurplus_sub_le_D (n h d : ℕ) (hnd : h + d ≤ n) :
    |thinWingSurplus n (h + d) - thinWingSurplus n h| ≤ (D d : ℤ) := by
  have hleftMono : D (n - (h + d)) ≤ D (n - h) :=
    D_monotone (by omega)
  have hrightMono : D (n + h) ≤ D (n + (h + d)) :=
    D_monotone (by omega)
  have hleftBound : D (n - h) ≤ D (n - (h + d)) + D d := by
    have heq : n - (h + d) + d = n - h := by omega
    rw [← heq]
    exact D_add_le _ _
  have hrightBound : D (n + (h + d)) ≤ D (n + h) + D d := by
    rw [← Nat.add_assoc]
    exact D_add_le _ _
  rw [abs_le]
  unfold thinWingSurplus
  omega

/-- For a fixed endpoint, root and orientation, varying a shift in a narrow
interval permits at most D(U) labelled rows in a square-free host. -/
public theorem fixed_sum_shift_rows_le_D {A : Set ℤ} {first total : ℤ} {U : ℕ}
    (rows : Finset (ℤ × ℤ)) (hA : AvoidsSquares A)
    (hrows : ∀ r ∈ rows, r.1 ∈ A ∧ first ≤ r.2 ∧ r.2 < first + (U : ℤ) ∧
      r.1 + r.2 = total) :
    rows.card ≤ D U := by
  let index (r : ℤ × ℤ) : ℤ := r.2 - first
  let indices := rows.image index
  have hinj : Set.InjOn index (rows : Set (ℤ × ℤ)) := by
    rintro ⟨a, t⟩ ht ⟨b, s⟩ hs h
    have htSum := (hrows (a, t) ht).2.2.2
    have hsSum := (hrows (b, s) hs).2.2.2
    have hst : t = s := by
      dsimp [index] at h
      omega
    have hab : a = b := by
      dsimp at htSum hsSum
      omega
    rw [hab, hst]
  have hi : (indices : Set ℤ) ⊆ Set.Ico 0 (U : ℤ) := by
    intro k hk
    obtain ⟨⟨b, t⟩, ht, rfl⟩ := Finset.mem_image.mp hk
    have hr := hrows (b, t) ht
    change 0 ≤ t - first ∧ t - first < (U : ℤ)
    dsimp at hr
    omega
  have hit : ∀ k ∈ indices, total - first - (1 : ℤ) ^ 2 * k ∈ A := by
    intro k hk
    obtain ⟨⟨b, t⟩, ht, rfl⟩ := Finset.mem_image.mp hk
    have hr := hrows (b, t) ht
    have h := hr.2.2.2
    have heq : total - first - (1 : ℤ) ^ 2 * index (b, t) = b := by
      dsimp [index] at *
      simp only [one_mul]
      omega
    rw [heq]
    exact hr.1
  rw [← Finset.card_image_of_injOn hinj]
  exact square_shift_hit_indices_le_D indices (by decide) hA hi hit

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.abs_thinWingSurplus_sub_le_D
#print axioms MathlibResearch.SquareBlocks.fixed_sum_shift_rows_le_D
