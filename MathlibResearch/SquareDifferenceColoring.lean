module

public import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex
public import Mathlib.Data.Nat.Dist
import Mathlib.Data.Nat.Sqrt

namespace MathlibResearch.SquareDifferenceColoring

/-- The square-difference graph on the first `n` nonnegative integers. -/
@[expose] public def graph (n : ℕ) : SimpleGraph (Fin n) where
  Adj x y := x ≠ y ∧ ∃ r : ℕ, r ^ 2 = Nat.dist x.val y.val
  symm := ⟨fun _ _ ⟨h, r, hr⟩ ↦ ⟨h.symm, r, hr.trans (Nat.dist_comm _ _)⟩⟩
  loopless := ⟨fun _ h ↦ h.1 rfl⟩

public instance {n : ℕ} : DecidableRel (graph n).Adj := fun x y ↦ by
  letI : Decidable (∃ r : ℕ, r ^ 2 = Nat.dist x.val y.val) :=
    decidable_of_iff _ (Nat.exists_mul_self' _).symm
  change Decidable (x ≠ y ∧ _)
  infer_instance

private def witness {n q : ℕ} [NeZero q] (x : Fin n) : Fin q :=
  let colors : Array ℕ := #[2, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 2, 1, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 2, 0, 3]
  Fin.ofNat q (colors[x.val]?.getD 0)

private theorem thirdColor : ∀ a b c d : Fin 3,
    a ≠ b → a ≠ c → b ≠ c → a ≠ d → b ≠ d → c = d := by decide

private theorem noFourth : ∀ a b c d : Fin 3,
    a ≠ b → a ≠ c → b ≠ c → a ≠ d → b ≠ d → c ≠ d → False := by
  intro a b c d
  have check : ∀ a b c d : Fin 3,
      ¬(a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ a ≠ d ∧ b ≠ d ∧ c ≠ d) := by decide +kernel
  exact fun ab ac bc ad bd cd ↦ check a b c d ⟨ab, ac, bc, ad, bd, cd⟩

private theorem not_three : ¬ (graph 29).Colorable 3 := by
  rintro ⟨f⟩
  have edge (i j : Fin 29) (h : (graph 29).Adj i j) := f.valid h
  have diamond (i j a b : Fin 29) (hij : (graph 29).Adj i j)
      (hia : (graph 29).Adj i a) (hja : (graph 29).Adj j a)
      (hib : (graph 29).Adj i b) (hjb : (graph 29).Adj j b) : f a = f b :=
    thirdColor _ _ _ _ (edge i j hij) (edge i a hia) (edge j a hja)
      (edge i b hib) (edge j b hjb)
  have h₀ : f 9 = f 16 := diamond 0 25 9 16 (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)
  have h₁ : f 10 = f 17 := diamond 1 26 10 17 (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)
  have h₃ : f 12 = f 19 := diamond 3 28 12 19 (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)
  apply noFourth (f 16) (f 17) (f 19) (f 18)
  · exact edge 16 17 (by decide +kernel)
  · rw [← h₃]; exact edge 16 12 (by decide +kernel)
  · rw [← h₁]; exact edge 10 19 (by decide +kernel)
  · rw [← h₀]; exact edge 9 18 (by decide +kernel)
  · exact edge 17 18 (by decide +kernel)
  · exact edge 19 18 (by decide +kernel)

set_option maxRecDepth 10000 in
public theorem chromaticNumber_28 : (graph 28).chromaticNumber = 3 := by
  apply (SimpleGraph.chromaticNumber_eq_iff_colorable_not_colorable (n := 2)).2
  constructor
  · have ok : ∀ i j : Fin 28, (graph 28).Adj i j →
        witness (q := 3) i ≠ witness j := by decide +kernel
    exact ⟨.mk witness (fun h ↦ ok _ _ h)⟩
  · rintro ⟨f⟩
    have noThird : ∀ a b c : Fin 2, a ≠ b → a ≠ c → b ≠ c → False := by decide
    exact noThird (f 0) (f 9) (f 25) (f.valid (by decide +kernel)) (f.valid (by decide +kernel))
      (f.valid (by decide +kernel))

set_option maxRecDepth 10000 in
public theorem chromaticNumber_29 : (graph 29).chromaticNumber = 4 := by
  apply (SimpleGraph.chromaticNumber_eq_iff_colorable_not_colorable (n := 3)).2
  refine ⟨?_, not_three⟩
  have ok : ∀ i j : Fin 29, (graph 29).Adj i j →
      witness (q := 4) i ≠ witness j := by decide +kernel
  exact ⟨.mk witness (fun h ↦ ok _ _ h)⟩

end MathlibResearch.SquareDifferenceColoring
