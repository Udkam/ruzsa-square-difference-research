module

public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MathlibResearch

open Finset
open scoped BigOperators

/-- Bound the ordered pairs inside a neighbourhood by charging exceptional
labels for the full neighbourhood and ordinary labels for their codegree. -/
public theorem neighbourhood_pair_budget {Vertex : Type*} (neighbours : Finset Vertex)
    (isClone : Vertex → Prop) [DecidablePred isClone] (degreeInside : Vertex → ℕ)
    {multiplicity codegree : ℕ}
    (hclone : (neighbours.filter isClone).card ≤ multiplicity)
    (hdegree : ∀ x ∈ neighbours,
      degreeInside x ≤ if isClone x then neighbours.card else multiplicity * codegree) :
    (∑ x ∈ neighbours, degreeInside x) ≤
      (multiplicity + multiplicity * codegree) * neighbours.card := by
  have hterm (x : Vertex) (hx : x ∈ neighbours) :
      degreeInside x ≤ (if isClone x then neighbours.card else 0) +
        multiplicity * codegree := by
    have hb := hdegree x hx
    split_ifs at hb ⊢ <;> omega
  calc
    (∑ x ∈ neighbours, degreeInside x) ≤
        ∑ x ∈ neighbours, ((if isClone x then neighbours.card else 0) +
          multiplicity * codegree) := sum_le_sum hterm
    _ = (neighbours.filter isClone).card * neighbours.card +
        neighbours.card * (multiplicity * codegree) := by
      rw [sum_add_distrib, ← sum_filter]
      simp
    _ ≤ multiplicity * neighbours.card + neighbours.card * (multiplicity * codegree) :=
      Nat.add_le_add_right (Nat.mul_le_mul_right _ hclone) _
    _ = (multiplicity + multiplicity * codegree) * neighbours.card := by
      rw [Nat.add_mul, Nat.mul_comm neighbours.card (multiplicity * codegree)]

end MathlibResearch
