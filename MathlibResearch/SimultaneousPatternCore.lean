module

public import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Basic
import Mathlib.Tactic.Push

namespace MathlibResearch.SquareDifference

/-- Pruning for several pattern families at once. The retained set supports a
pattern of every kind through each retained point. Deleted points can be
covered by one pattern-free subset per kind. -/
public theorem simultaneous_pattern_core {α ι : Type*}
    (family : ι → Finset α → Prop)
    (nonemptyPattern : ∀ i f, family i f → f.Nonempty) (s : Finset α) :
    ∃ (core : Finset α) (removed : ι → Finset α),
      core ⊆ s ∧
      (∀ x ∈ core, ∀ i, ∃ f, family i f ∧ x ∈ f ∧ f ⊆ core) ∧
      (∀ i, removed i ⊆ s ∧ ∀ f, family i f → ¬ f ⊆ removed i) ∧
      (∀ x ∈ s, x ∈ core ∨ ∃ i, x ∈ removed i) := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases h : ∀ x ∈ s, ∀ i, ∃ f, family i f ∧ x ∈ f ∧ f ⊆ s
    · refine ⟨s, fun _ => ∅, fun _ hx => hx, h, ?_, fun _ hx => Or.inl hx⟩
      intro i
      refine ⟨Finset.empty_subset _, ?_⟩
      intro f hf hsub
      obtain ⟨x, hx⟩ := nonemptyPattern i f hf
      simpa using hsub hx
    · push Not at h
      obtain ⟨x, hx, i, hi⟩ := h
      obtain ⟨core, removed, hc, hgood, hfree, hcover⟩ :=
        ih (s.erase x) (Finset.erase_ssubset hx)
      let removed' := fun j => if j = i then insert x (removed j) else removed j
      refine ⟨core, removed', hc.trans (Finset.erase_subset _ _), hgood, ?_, ?_⟩
      · intro j
        have hs : removed j ⊆ s := (hfree j).1.trans (Finset.erase_subset _ _)
        by_cases hj : j = i
        · subst j
          simp only [removed', ↓reduceIte]
          have hins : insert x (removed i) ⊆ s := Finset.insert_subset hx hs
          refine ⟨hins, ?_⟩
          intro f hf hsub
          by_cases hxf : x ∈ f
          · exact hi f hf hxf (hsub.trans hins)
          · apply (hfree i).2 f hf
            intro y hy
            rcases Finset.mem_insert.mp (hsub hy) with heq | hmem
            · exact False.elim (hxf (heq ▸ hy))
            · exact hmem
        · simpa [removed', hj] using And.intro hs (hfree j).2
      · intro y hy
        by_cases heq : y = x
        · subst y
          exact Or.inr ⟨i, by simp [removed']⟩
        · rcases hcover y (Finset.mem_erase.mpr ⟨heq, hy⟩) with hc' | ⟨j, hj⟩
          · exact Or.inl hc'
          · refine Or.inr ⟨j, ?_⟩
            by_cases hji : j = i
            · subst j
              simp [removed', hj]
            · simpa [removed', hji] using hj

end MathlibResearch.SquareDifference
