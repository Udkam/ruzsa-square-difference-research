module

public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.Squarefree.Basic
import Mathlib.RingTheory.UniqueFactorizationDomain.Nat
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareclassCliqueThinning

/-- A four-point set with all six positive differences square. -/
@[expose] public def fourSquareClique : Finset ℕ := {0, 23409, 34225, 485809}

public theorem fourSquareClique_pair {x y : ℕ}
    (hx : x ∈ fourSquareClique) (hy : y ∈ fourSquareClique) (hxy : x < y) :
    ∃ r : ℕ, 0 < r ∧ y - x = r ^ 2 := by
  simp [fourSquareClique] at hx hy
  rcases hx with h | h | h | h <;> rcases hy with j | j | j | j <;>
    subst x <;> subst y <;> norm_num at hxy <;>
    first
    | exact ⟨153, by decide, by decide⟩
    | exact ⟨185, by decide, by decide⟩
    | exact ⟨104, by decide, by decide⟩
    | exact ⟨697, by decide, by decide⟩
    | exact ⟨680, by decide, by decide⟩
    | exact ⟨672, by decide, by decide⟩

/-- The class forbidden by a square-free multiplier is exactly its own square class. -/
public theorem squarefree_mul_eq_sq_iff {d n : ℕ} (hd : Squarefree d) :
    (∃ r : ℕ, d * n = r ^ 2) ↔ ∃ t : ℕ, n = d * t ^ 2 := by
  constructor
  · rintro ⟨r, hr⟩
    have hdiv : d ∣ r ^ 2 := ⟨n, hr.symm⟩
    obtain ⟨t, rfl⟩ := (hd.dvd_pow_iff_dvd two_ne_zero).mp hdiv
    refine ⟨t, Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hd.ne_zero) ?_⟩
    calc
      d * n = (d * t) ^ 2 := hr
      _ = d * (d * t ^ 2) := by ring
  · rintro ⟨t, rfl⟩
    exact ⟨d * t, by ring⟩

/-- A subset avoiding a specified square class retains at most one point in each
clique fibre, counted by an arbitrary finite index set. -/
public theorem card_le_fibre_indices {ι : Type*} {A R : Finset ℕ} {I : Finset ι}
    {f : ℕ → ι} {d : ℕ} (hsub : R ⊆ A) (hmap : ∀ x ∈ A, f x ∈ I)
    (hfibre : ∀ x ∈ A, ∀ y ∈ A, x < y → f x = f y → ∃ r : ℕ, y - x = d * r ^ 2)
    (havoid : ∀ x ∈ R, ∀ y ∈ R, x < y → ¬ ∃ r : ℕ, y - x = d * r ^ 2) :
    R.card ≤ I.card := by
  apply Finset.card_le_card_of_injOn f (fun x hx ↦ hmap x (hsub hx))
  intro x hx y hy heq
  rcases lt_trichotomy x y with hlt | hxy | hgt
  · exact (havoid x hx y hy hlt (hfibre x (hsub hx) y (hsub hy) hlt heq)).elim
  · exact hxy
  · exact (havoid y hy x hx hgt (hfibre y (hsub hy) x (hsub hx) hgt heq.symm)).elim

end MathlibResearch.SquareclassCliqueThinning
