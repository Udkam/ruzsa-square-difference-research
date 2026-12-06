module

public import MathlibResearch.Extremal
import Mathlib.Logic.Relation

namespace MathlibResearch.SquareBlocks

/-- Moving `a` left while leaving `b` still creates a square edge or a collision. -/
@[expose] public def leftSlideArc (t a b : ℤ) : Prop :=
  a ≠ b ∧ ∃ r : ℤ, (a - t) - b = r ^ 2 ∨ b - (a - t) = r ^ 2

/-- A move set closed under the square-conflict implications preserves all chosen labels. -/
public theorem card_le_D_of_leftSlide_closed {A moved : Finset ℤ} {N : ℕ} {t : ℤ}
    (hs : AvoidsSquares (A : Set ℤ))
    (hfit : ∀ a ∈ A, (if a ∈ moved then a - t else a) ∈ Set.Ico 0 (N : ℤ))
    (hclosed : ∀ ⦃a b⦄, a ∈ A → b ∈ A → a ∈ moved → leftSlideArc t a b → b ∈ moved) :
    A.card ≤ D N := by
  let f (a : ℤ) := if a ∈ moved then a - t else a
  have hsafe {a b : ℤ} (ha : a ∈ A) (hb : b ∈ A) (r : ℤ)
      (he : f a - f b = r ^ 2) : a = b := by
    by_contra hne
    by_cases ham : a ∈ moved <;> by_cases hbm : b ∈ moved
    · simp only [f, ite_eq_left ham, ite_eq_left hbm] at he
      exact hne (hs ha hb r (by omega))
    · simp only [f, ite_eq_left ham, ite_eq_right hbm] at he
      exact hbm (hclosed ha hb ham ⟨hne, r, Or.inl he⟩)
    · simp only [f, ite_eq_right ham, ite_eq_left hbm] at he
      exact ham (hclosed hb ha hbm ⟨fun heq ↦ hne heq.symm, r, Or.inr he⟩)
    · simp only [f, ite_eq_right ham, ite_eq_right hbm] at he
      exact hne (hs ha hb r he)
  have hcard : (A.image f).card = A.card := by
    apply Finset.card_image_of_injOn
    intro a ha b hb he
    exact hsafe ha hb 0 (by rw [he]; simp)
  rw [← hcard]
  apply card_le_D
  · intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    exact hfit a ha
  · intro x y hx hy r he
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
    exact congrArg f (hsafe ha hb r he)

/-- If no forced-move point can reach a forced-stay point, the whole set compresses. -/
public theorem card_le_D_of_no_leftSlide_path {A : Finset ℤ} {N t : ℕ}
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 ((N + t : ℕ) : ℤ)) (hs : AvoidsSquares (A : Set ℤ))
    (hno : ∀ x ∈ A, ∀ y ∈ A, (N : ℤ) ≤ x → y < (t : ℤ) →
      ¬ Relation.ReflTransGen (fun a b ↦ a ∈ A ∧ b ∈ A ∧ leftSlideArc t a b) x y) :
    A.card ≤ D N := by
  classical
  let rel := fun a b ↦ a ∈ A ∧ b ∈ A ∧ leftSlideArc (t : ℤ) a b
  let moved := A.filter fun y ↦ ∃ x ∈ A, (N : ℤ) ≤ x ∧ Relation.ReflTransGen rel x y
  apply card_le_D_of_leftSlide_closed (moved := moved) (t := t) hs
  · intro a ha
    obtain ⟨hlo, hhi⟩ := hA ha
    push_cast at hhi
    by_cases hm : a ∈ moved
    · rw [ite_eq_left hm]
      obtain ⟨_, x, hx, hN, hreach⟩ := Finset.mem_filter.mp hm
      have ht : (t : ℤ) ≤ a := le_of_not_gt fun ht ↦ hno x hx a ha hN ht hreach
      exact ⟨by omega, by omega⟩
    · rw [ite_eq_right hm]
      exact ⟨hlo, lt_of_not_ge fun hN ↦ hm (Finset.mem_filter.mpr
        ⟨ha, a, ha, hN, Relation.ReflTransGen.refl⟩)⟩
  · intro a b ha hb hm hstep
    obtain ⟨_, x, hx, hN, hreach⟩ := Finset.mem_filter.mp hm
    exact Finset.mem_filter.mpr ⟨hb, x, hx, hN, hreach.tail ⟨ha, hb, hstep⟩⟩

/-- Any vertex cut for the forced boundary labels pays the deficit in the
capacity of the compressed interval. -/
public theorem card_le_D_add_cut_of_no_leftSlide_path
    {A C : Finset ℤ} {N t : ℕ} (hcut : C ⊆ A)
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 ((N + t : ℕ) : ℤ)) (hs : AvoidsSquares (A : Set ℤ))
    (hno : ∀ x ∈ A \ C, ∀ y ∈ A \ C, (N : ℤ) ≤ x → y < (t : ℤ) →
      ¬ Relation.ReflTransGen
        (fun a b ↦ a ∈ A \ C ∧ b ∈ A \ C ∧ leftSlideArc t a b) x y) :
    A.card ≤ D N + C.card := by
  have bound := card_le_D_of_no_leftSlide_path (A := A \ C) (N := N) (t := t)
    (fun _ hx ↦ hA (Finset.sdiff_subset hx))
    (fun _ _ hx hy ↦ hs (Finset.sdiff_subset hx) (Finset.sdiff_subset hy)) hno
  rw [Finset.card_sdiff_of_subset hcut] at bound
  omega

#print axioms card_le_D_of_no_leftSlide_path
#print axioms card_le_D_add_cut_of_no_leftSlide_path

/-- The max of a feasible profile and a translate of another feasible profile
preserves the same pairwise difference bounds. -/
public theorem max_translate_respects_difference_bounds {ι : Type*}
    (a b : ι → ℤ) (weight : ι → ι → ℤ) (shift : ℤ)
    (ha : ∀ i j, a i + weight i j ≤ a j) (hb : ∀ i j, b i + weight i j ≤ b j)
    (i j : ι) : max (a i - shift) (b i) + weight i j ≤ max (a j - shift) (b j) := by
  rcases le_total (a i - shift) (b i) with h | h
  · rw [max_eq_right h]
    exact (hb i j).trans (le_max_right _ _)
  · rw [max_eq_left h]
    exact (show a i - shift + weight i j ≤ a j - shift by have := ha i j; omega).trans
      (le_max_left _ _)

/-- Unit left moves of two labels cannot move their difference across a
forbidden square unless one of the intermediate differences equals it. -/
public theorem initial_span_lt_square_of_unit_slides
    {x y : ℕ → ℤ} {t : ℕ} {q : ℤ}
    (hstep : ∀ s < t, (x s - 1 ≤ x (s + 1) ∧ x (s + 1) ≤ x s) ∧
      (y s - 1 ≤ y (s + 1) ∧ y (s + 1) ≤ y s))
    (havoid : ∀ s ≤ t, y s - x s ≠ q ^ 2)
    (hfinal : y t - x t < q ^ 2) : y 0 - x 0 < q ^ 2 := by
  have hside : ∀ s ≤ t, (y s - x s < q ^ 2 ↔ y 0 - x 0 < q ^ 2) := by
    intro s
    induction s with
    | zero => simp
    | succ s ih =>
      intro hs
      have hlt : s < t := Nat.lt_of_succ_le hs
      have ⟨⟨hx₁, hx₂⟩, ⟨hy₁, hy₂⟩⟩ := hstep s hlt
      have hn₁ := havoid s hlt.le
      have hn₂ := havoid (s + 1) hs
      have hsame : (y (s + 1) - x (s + 1) < q ^ 2 ↔ y s - x s < q ^ 2) := by omega
      exact hsame.trans (ih hlt.le)
  exact (hside t le_rfl).mp hfinal

#print axioms initial_span_lt_square_of_unit_slides

/-- Crossing a forbidden square in one legal step with left moves bounded
by two requires the right label to move twice and the left label to stay. -/
public theorem right_label_moves_two_to_cross_square {a b u v square : ℤ}
    (hu : 0 ≤ u ∧ u ≤ 2) (hv : 0 ≤ v ∧ v ≤ 2)
    (hbefore : square < b - a) (hafter : (b - v) - (a - u) < square) :
    u = 0 ∧ v = 2 ∧ b - a = square + 1 ∧ (b - v) - (a - u) = square - 1 := by
  omega

end MathlibResearch.SquareBlocks
