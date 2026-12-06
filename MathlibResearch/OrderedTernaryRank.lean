module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Rank

namespace MathlibResearch.SquareBlocks

open scoped BigOperators

/-- In an ordered family of ternary words, suppose every later word differs
from each earlier word by `2` in at least one coordinate modulo three.
Then a family on `m` coordinates has at most `2 ^ m` members. -/
public theorem orderedTernary_card_le {ι : Type*} [LinearOrder ι] [Fintype ι]
    {m : ℕ} (w : ι → Fin m → ZMod 3)
    (h : ∀ i j, i < j → ∃ c, w j c - w i c = 2) :
    Fintype.card ι ≤ 2 ^ m := by
  classical
  -- The kernel factors through the subsets of the coordinate set.
  let A : Matrix ι (Finset (Fin m)) (ZMod 3) :=
    fun i s => ∏ c ∈ s, (1 - w i c)
  let B : Matrix (Finset (Fin m)) ι (ZMod 3) :=
    fun s j => ∏ c ∈ sᶜ, w j c
  have kernel (i j : ι) :
      (A * B) i j = ∏ c, ((1 - w i c) + w j c) := by
    rw [Matrix.mul_apply]
    exact (Fintype.prod_add (fun c => 1 - w i c) (fun c => w j c)).symm
  have tri : (A * B).IsLowerTriangular := by
    intro i j hij
    obtain ⟨c, hc⟩ := h i j hij
    rw [kernel]
    apply Finset.prod_eq_zero (Finset.mem_univ c)
    calc
      (1 - w i c) + w j c = 1 + (w j c - w i c) := by
        simp only [sub_eq_add_neg]
        ac_rfl
      _ = 0 := by rw [hc]; decide
  have det : (A * B).det = 1 := by
    rw [Matrix.det_of_isLowerTriangular _ tri]
    simp [kernel]
  have unitAB : IsUnit (A * B) := (Matrix.isUnit_iff_isUnit_det _).2 (det ▸ isUnit_one)
  calc
    Fintype.card ι = (A * B).rank := (Matrix.rank_of_isUnit _ unitAB).symm
    _ ≤ A.rank := Matrix.rank_mul_le_left _ _
    _ ≤ Fintype.card (Finset (Fin m)) := Matrix.rank_le_card_width _
    _ = 2 ^ m := by simp

end MathlibResearch.SquareBlocks
