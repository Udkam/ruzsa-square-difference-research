module

public import Mathlib.Data.Finset.Card
public import Mathlib.Logic.Relation
import Mathlib.Data.Fintype.Basic

namespace MathlibResearch.SquareBlocks

/-- The matched labels forced by a set of seeds in a directed implication graph. -/
public noncomputable def forcedLabelClosure {ι : Type*} [Fintype ι]
    (step : ι → ι → Prop) (seeds : Finset ι) : Finset ι := by
  classical
  exact Finset.univ.filter (fun j ↦ ∃ i ∈ seeds, Relation.ReflTransGen step i j)

public theorem mem_forcedLabelClosure {ι : Type*} [Fintype ι]
    (step : ι → ι → Prop) (seeds : Finset ι) (j : ι) :
    j ∈ forcedLabelClosure step seeds ↔
      ∃ i ∈ seeds, Relation.ReflTransGen step i j := by
  classical
  simp [forcedLabelClosure]

/-- The forced labels are the least implication-closed selection containing the seeds. -/
public theorem forcedLabelClosure_least {ι : Type*} [Fintype ι]
    (step : ι → ι → Prop) (seeds : Finset ι) :
    seeds ⊆ forcedLabelClosure step seeds ∧
      (∀ i ∈ forcedLabelClosure step seeds, ∀ j, step i j →
        j ∈ forcedLabelClosure step seeds) ∧
      (∀ T : Finset ι, seeds ⊆ T →
        (∀ i ∈ T, ∀ j, step i j → j ∈ T) → forcedLabelClosure step seeds ⊆ T) := by
  constructor
  · intro i hi
    exact (mem_forcedLabelClosure step seeds i).2 ⟨i, hi, .refl⟩
  constructor
  · intro i hi j hij
    obtain ⟨k, hk, hp⟩ := (mem_forcedLabelClosure step seeds i).1 hi
    exact (mem_forcedLabelClosure step seeds j).2 ⟨k, hk, hp.tail hij⟩
  · intro T hseed hclosed j hj
    obtain ⟨i, hi, hp⟩ := (mem_forcedLabelClosure step seeds j).1 hj
    clear hj
    induction hp with
    | refl => exact hseed hi
    | tail _ hstep ih => exact hclosed _ ih _ hstep

/-- Mandatory repairs for several outside constraints are a coverage function
as long as every repair uses the same two-color support. -/
public theorem forcedLabelClosure_card_submodular {ι : Type*} [Fintype ι]
    [DecidableEq ι] (step : ι → ι → Prop) (s t : Finset ι) :
    (forcedLabelClosure step (s ∪ t)).card + (forcedLabelClosure step (s ∩ t)).card ≤
      (forcedLabelClosure step s).card + (forcedLabelClosure step t).card := by
  have hu : forcedLabelClosure step (s ∪ t) =
      forcedLabelClosure step s ∪ forcedLabelClosure step t := by
    ext j
    simp only [mem_forcedLabelClosure, Finset.mem_union]
    constructor
    · rintro ⟨i, hi | hi, hp⟩
      · exact Or.inl ⟨i, hi, hp⟩
      · exact Or.inr ⟨i, hi, hp⟩
    · rintro (⟨i, hi, hp⟩ | ⟨i, hi, hp⟩)
      · exact ⟨i, Or.inl hi, hp⟩
      · exact ⟨i, Or.inr hi, hp⟩
  have hi : forcedLabelClosure step (s ∩ t) ⊆
      forcedLabelClosure step s ∩ forcedLabelClosure step t := by
    intro j hj
    obtain ⟨i, hi, hp⟩ := (mem_forcedLabelClosure step (s ∩ t) j).1 hj
    obtain ⟨hs, ht⟩ := Finset.mem_inter.mp hi
    exact Finset.mem_inter.mpr
      ⟨(mem_forcedLabelClosure step s j).2 ⟨i, hs, hp⟩,
        (mem_forcedLabelClosure step t j).2 ⟨i, ht, hp⟩⟩
  rw [hu]
  calc
    _ ≤ (forcedLabelClosure step s ∪ forcedLabelClosure step t).card +
        (forcedLabelClosure step s ∩ forcedLabelClosure step t).card :=
      Nat.add_le_add_left (Finset.card_le_card hi) _
    _ = _ := Finset.card_union_add_card_inter _ _

#print axioms forcedLabelClosure_least
#print axioms forcedLabelClosure_card_submodular

end MathlibResearch.SquareBlocks
