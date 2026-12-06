module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

namespace MathlibResearch.SquareBlocks

/-- If the row centers in each group form an actual square-difference clique,
at most one filled cell per low coordinate and group can occur in an
independent selection. -/
public theorem card_le_low_mul_groups_of_square_centers {ι γ : Type*}
    [DecidableEq ι] [DecidableEq γ] (S : Finset (ℤ × ι))
    (A : Finset ℤ) (G : Finset γ) (center : ι → ℤ) (group : ι → γ)
    (hA : ∀ p ∈ S, p.1 ∈ A) (hG : ∀ p ∈ S, group p.2 ∈ G)
    (hsquare : ∀ i j, group i = group j → i ≠ j →
      ∃ r : ℤ, r ≠ 0 ∧ (center i - center j = r ^ 2 ∨ center j - center i = r ^ 2))
    (hfree : AvoidsSquares ((S.image (fun p ↦ p.1 + center p.2) : Finset ℤ) : Set ℤ)) :
    S.card ≤ A.card * G.card := by
  classical
  let project (p : ℤ × ι) := (p.1, group p.2)
  have hmap : ∀ p ∈ S, project p ∈ A ×ˢ G := fun p hp ↦
    Finset.mem_product.mpr ⟨hA p hp, hG p hp⟩
  have hinj : Set.InjOn project (S : Set (ℤ × ι)) := by
    rintro ⟨x,i⟩ hi ⟨y,j⟩ hj he
    obtain ⟨rfl, hg⟩ := Prod.mk.inj he
    have hxi : x + center i ∈ S.image (fun p ↦ p.1 + center p.2) :=
      Finset.mem_image.mpr ⟨(x,i), hi, rfl⟩
    have hxj : x + center j ∈ S.image (fun p ↦ p.1 + center p.2) :=
      Finset.mem_image.mpr ⟨(x,j), hj, rfl⟩
    by_contra hne
    have hne' : i ≠ j := fun h ↦ hne (by rw [h])
    obtain ⟨r, hr, h | h⟩ := hsquare i j hg hne'
    · have he := hfree hxi hxj r (by change x + center i - (x + center j) = r ^ 2; linarith)
      change x + center i = x + center j at he
      exact hr (by nlinarith)
    · have he := hfree hxj hxi r (by change x + center j - (x + center i) = r ^ 2; linarith)
      change x + center j = x + center i at he
      exact hr (by nlinarith)
  simpa using Finset.card_le_card_of_injOn (s := S) (t := A ×ˢ G) project hmap hinj

/-- Actual integer centers for the four rows 0, 13, 19, 270 at q = 509. -/
@[expose] public def eulerRowCenter : Fin 4 → ℤ :=
  ![0, 144 * 153 ^ 2, 144 * 185 ^ 2, 144 * 697 ^ 2]

public theorem euler_centers_form_square_clique (i j : Fin 4) (hij : i ≠ j) :
    ∃ r : ℤ, r ≠ 0 ∧
      (eulerRowCenter i - eulerRowCenter j = r ^ 2 ∨
        eulerRowCenter j - eulerRowCenter i = r ^ 2) := by
  fin_cases i <;> fin_cases j <;> first
    | exact (hij rfl).elim
    | exact ⟨1836, by decide, by decide⟩
    | exact ⟨2220, by decide, by decide⟩
    | exact ⟨8364, by decide, by decide⟩
    | exact ⟨1248, by decide, by decide⟩
    | exact ⟨8160, by decide, by decide⟩
    | exact ⟨8064, by decide, by decide⟩

#print axioms card_le_low_mul_groups_of_square_centers
#print axioms euler_centers_form_square_clique

end MathlibResearch.SquareBlocks
