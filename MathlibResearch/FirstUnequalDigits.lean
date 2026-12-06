module

public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Fintype.Pi

namespace MathlibResearch.SquareBlocks

/-- The components in each pair are the base-`p` digits at positions
    `2*i` and `2*i+1`, respectively, counting from the least significant digit.
    At the first unequal pair the even-position digits must still agree. -/
@[expose] public def FirstUnequalPairAgreesLow {p j : ℕ}
    (S : Finset (Fin j → Fin p × Fin p)) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, ∀ i : Fin j,
    (∀ k < i, x k = y k) → x i ≠ y i → (x i).1 = (y i).1

/-- All odd-position digits determine the entire word on such a family. -/
public theorem odd_digit_projection_injOn {p j : ℕ}
    (S : Finset (Fin j → Fin p × Fin p)) (hfirst : FirstUnequalPairAgreesLow S) :
    Set.InjOn (fun x (i : Fin j) ↦ (x i).2) (S : Set (Fin j → Fin p × Fin p)) := by
  intro x hx y hy hodd
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    by_cases heq : x i = y i
    · exact heq
    · exact Prod.ext (hfirst x hx y hy i ih heq) (congrFun hodd i)

/-- There are at most `p^j` words, including at the degenerate lengths and bases. -/
public theorem card_le_pow_of_first_unequal_pair {p j : ℕ}
    (S : Finset (Fin j → Fin p × Fin p)) (hfirst : FirstUnequalPairAgreesLow S) :
    S.card ≤ p ^ j := by
  classical
  have hcard := Finset.card_le_card_of_injOn
    (t := (Finset.univ : Finset (Fin j → Fin p)))
    (fun (x : Fin j → Fin p × Fin p) i ↦ (x i).2)
    (fun _ _ ↦ Finset.mem_univ _) (odd_digit_projection_injOn S hfirst)
  simpa using hcard

#print axioms odd_digit_projection_injOn
#print axioms card_le_pow_of_first_unequal_pair

end MathlibResearch.SquareBlocks
