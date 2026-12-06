module

public import Mathlib.Analysis.Subadditive

/-!
# A scale-pasting criterion with sublinear loss

For a logarithmic size sequence `u`, a block of length `m` may lose
`err m` whenever it is appended. The loss may grow without bound as long
as it is sublinear in the appended length. The lower envelope of all
increments of length `m` is exactly superadditive, so the ordinary
Fekete lemma in mathlib applies.
-/

namespace MathlibResearch.SquareDifference

open Set Filter
open scoped Topology

/-- A block-dependent, sublinear pasting loss suffices for convergence of the
normalized logarithmic size. The bound must be uniform in the starting scale. -/
public theorem exists_rate_of_block_loss {u err : ℕ → ℝ} (hzero : u 0 = 0)
    (hpaste : ∀ n m, u n + u m - err m ≤ u (n + m))
    (hbound : BddAbove (range fun n : ℕ => u n / n))
    (hloss : Tendsto (fun n : ℕ => err n / n) atTop (𝓝 0)) :
    ∃ L : ℝ, Tendsto (fun n : ℕ => u n / n) atTop (𝓝 L) := by
  let g (m : ℕ) := sInf (range fun n : ℕ => u (n + m) - u n)
  have hincr (n m : ℕ) : u m - err m ≤ u (n + m) - u n := by
    linarith [hpaste n m]
  have hbdd (m : ℕ) : BddBelow (range fun n : ℕ => u (n + m) - u n) :=
    ⟨u m - err m, by rintro _ ⟨n, rfl⟩; exact hincr n m⟩
  have hgle (n m : ℕ) : g m ≤ u (n + m) - u n :=
    csInf_le (hbdd m) (mem_range_self n)
  have hglo (m : ℕ) : u m - err m ≤ g m := by
    apply le_csInf (range_nonempty _)
    rintro _ ⟨n, rfl⟩
    exact hincr n m
  have hghi (m : ℕ) : g m ≤ u m := by simpa [hzero] using hgle 0 m
  have hsub : Subadditive (fun n => -g n) := by
    intro a b
    have hab : g a + g b ≤ g (a + b) := by
      apply le_csInf (range_nonempty _)
      rintro _ ⟨n, rfl⟩
      have h₁ := hgle n a
      have h₂ := hgle (n + a) b
      rw [Nat.add_assoc] at h₂
      linarith
    linarith
  obtain ⟨C, hC⟩ := hbound
  have hneg : BddBelow (range fun n : ℕ => -g n / n) := by
    refine ⟨-C, ?_⟩
    rintro _ ⟨n, rfl⟩
    change -C ≤ -g n / n
    rw [neg_div, neg_le_neg_iff]
    exact (div_le_div_of_nonneg_right (hghi n) (by positivity)).trans (hC (mem_range_self n))
  have hrate : Tendsto (fun n : ℕ => g n / n) atTop (𝓝 (-hsub.lim)) := by
    have hn := (hsub.tendsto_lim hneg).neg
    change Tendsto (fun n : ℕ => -(-g n / n)) atTop (𝓝 (-hsub.lim)) at hn
    simpa only [neg_div, neg_neg] using hn
  refine ⟨-hsub.lim, tendsto_of_tendsto_of_tendsto_of_le_of_le hrate
    (by simpa using hrate.add hloss) ?_ ?_⟩
  · intro n
    exact div_le_div_of_nonneg_right (hghi n) (by positivity)
  · intro n
    change u n / n ≤ g n / n + err n / n
    rw [← add_div]
    exact div_le_div_of_nonneg_right (by linarith [hglo n]) (by positivity)

end MathlibResearch.SquareDifference
