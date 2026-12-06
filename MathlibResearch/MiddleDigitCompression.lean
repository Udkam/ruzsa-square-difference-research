module

public import MathlibResearch.SquareBlocks
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- A fixed middle block may be deleted if the observed low residues are
separated modulo their width. A square difference at equal low residues
would lift to a square difference before deletion. -/
public theorem avoidsSquares_delete_middle {M q y : ℤ} (hM : M ≠ 0) (hq : q ≠ 0)
    {P : Set (ℤ × ℤ)} {C : Set ℤ} (hC : SeparatedMod M C)
    (hlow : ∀ a ∈ P, a.1 ∈ C)
    (hA : AvoidsSquares ((fun a : ℤ × ℤ ↦ a.1 + M*y + M*q^2*a.2) '' P)) :
    AvoidsSquares ((fun a : ℤ × ℤ ↦ a.1 + M*a.2) '' P) := by
  rintro _ _ ⟨a, ha, rfl⟩ ⟨b, hb, rfl⟩ k hk
  have hdvd : M ∣ k^2 - (a.1 - b.1) := ⟨a.2 - b.2, by linear_combination -hk⟩
  have hx := hC (hlow a ha) (hlow b hb) k hdvd
  have hwide : a.1 + M*y + M*q^2*a.2 = b.1 + M*y + M*q^2*b.2 :=
    hA (Set.mem_image_of_mem _ ha) (Set.mem_image_of_mem _ hb) (q*k)
      (by linear_combination q^2*hk + (1-q^2)*hx)
  have hd : M*q^2*(a.2 - b.2) = 0 := by linear_combination hwide - hx
  have hz : a.2 = b.2 :=
    sub_eq_zero.mp ((mul_eq_zero.mp hd).resolve_left (mul_ne_zero hM (pow_ne_zero 2 hq)))
  change a.1 + M*a.2 = b.1 + M*b.2
  rw [hx, hz]

end MathlibResearch.SquareBlocks

#print axioms MathlibResearch.SquareBlocks.avoidsSquares_delete_middle
