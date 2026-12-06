module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Powerset

namespace MathlibResearch.NonternaryRootRigidity

/-- The steps 1 and 4 comprise all squares of roots prime to 3 modulo twelve. -/
public theorem unit_mod_three_squares :
    ∀ r : ZMod 12, r.val % 3 ≠ 0 → r ^ 2 = 1 ∨ r ^ 2 = 4 := by
  decide +kernel

@[expose] public def Legal (S : Finset (ZMod 12)) : Prop :=
  ∀ x ∈ S, x + 1 ∉ S ∧ x + 4 ∉ S

public instance (S : Finset (ZMod 12)) : Decidable (Legal S) :=
  inferInstanceAs (Decidable (∀ x ∈ S, x + 1 ∉ S ∧ x + 4 ∉ S))

public theorem legal_iff_avoids_roots (S : Finset (ZMod 12)) :
    Legal S ↔ ∀ r : ZMod 12, r.val % 3 ≠ 0 → ∀ x ∈ S, x + r ^ 2 ∉ S := by
  constructor
  · intro h r hr x hx
    rcases unit_mod_three_squares r hr with he | he
    · simpa only [he] using (h x hx).1
    · simpa only [he] using (h x hx).2
  · intro h x hx
    exact ⟨by simpa using h 1 (by decide) x hx,
      by simpa only [show (2 : ZMod 12) ^ 2 = 4 by decide] using h 2 (by decide) x hx⟩

@[expose] public def threes : Finset (ZMod 12) := {0, 3, 6, 9}
@[expose] public def mixed : Finset (ZMod 12) := {0, 2, 7, 9}

@[expose] public def translate (t : ZMod 12) (S : Finset (ZMod 12)) : Finset (ZMod 12) :=
  S.image (fun x ↦ x + t)

private def column (x : ZMod 12) : Fin 4 := ⟨x.val % 4, Nat.mod_lt _ (by decide)⟩

private def site (r : Fin 4) (k : Fin 3) : ZMod 12 := (r.val + 4 * k.val : ℕ)

private theorem same_column : ∀ x y : ZMod 12, column x = column y →
    x = y ∨ x + 4 = y ∨ y + 4 = x := by decide +kernel

private theorem site_of_column : ∀ x : ZMod 12, ∃ k : Fin 3, x = site (column x) k := by
  decide +kernel

private def choice (a b c d : Fin 3) : Finset (ZMod 12) :=
  {site 0 a, site 1 b, site 2 c, site 3 d}

private theorem choice_card : ∀ a b c d : Fin 3, (choice a b c d).card = 4 := by
  decide +kernel

/-- Each mod-four column is a triangle for the step of four. Pick one site in
each column, filling unoccupied columns arbitrarily. -/
private theorem contained_in_choice (S : Finset (ZMod 12)) (h : Legal S) :
    ∃ a b c d : Fin 3, S ⊆ choice a b c d := by
  have inj {x y : ZMod 12} (hx : x ∈ S) (hy : y ∈ S) (hc : column x = column y) : x = y := by
    rcases same_column x y hc with he | he | he
    · exact he
    · exact ((h x hx).2 (he ▸ hy)).elim
    · exact ((h y hy).2 (he ▸ hx)).elim
  have pick (r : Fin 4) : ∃ k : Fin 3, ∀ x ∈ S, column x = r → x = site r k := by
    by_cases hr : ∃ y ∈ S, column y = r
    · obtain ⟨y, hy, hcol⟩ := hr
      obtain ⟨k, hk⟩ := site_of_column y
      exact ⟨k, fun x hx hc ↦ (inj hx hy (hc.trans hcol.symm)).trans (hcol ▸ hk)⟩
    · exact ⟨0, fun x hx hc ↦ (hr ⟨x, hx, hc⟩).elim⟩
  obtain ⟨a, ha⟩ := pick 0
  obtain ⟨b, hb⟩ := pick 1
  obtain ⟨c, hc⟩ := pick 2
  obtain ⟨d, hd⟩ := pick 3
  refine ⟨a, b, c, d, fun x hx ↦ ?_⟩
  have cases4 : ∀ z : Fin 4, z = 0 ∨ z = 1 ∨ z = 2 ∨ z = 3 := by decide
  rcases cases4 (column x) with he | he | he | he
  · simp [choice, ha x hx he]
  · simp [choice, hb x hx he]
  · simp [choice, hc x hx he]
  · simp [choice, hd x hx he]

public theorem card_le_four (S : Finset (ZMod 12)) (h : Legal S) : S.card ≤ 4 := by
  obtain ⟨a, b, c, d, hs⟩ := contained_in_choice S h
  simpa only [choice_card] using Finset.card_le_card hs

private theorem classify_choices : ∀ a b c d : Fin 3, Legal (choice a b c d) →
    ∃ t : ZMod 12, choice a b c d = translate t threes ∨ choice a b c d = translate t mixed := by
  decide +kernel

private theorem legal_translates : ∀ t : ZMod 12,
    ((translate t threes).card = 4 ∧ Legal (translate t threes)) ∧
    ((translate t mixed).card = 4 ∧ Legal (translate t mixed)) := by decide +kernel

/-- Every maximum set is a translate of exactly one of the two displayed
patterns, and every translate of either pattern is legal and has four sites. -/
public theorem classification (S : Finset (ZMod 12)) :
    (S.card = 4 ∧ Legal S) ↔
      ∃ t : ZMod 12, S = translate t threes ∨ S = translate t mixed := by
  constructor
  · rintro ⟨hsize, h⟩
    obtain ⟨a, b, c, d, hs⟩ := contained_in_choice S h
    have he : S = choice a b c d := Finset.eq_of_subset_of_card_le hs (by rw [hsize, choice_card])
    subst S
    exact classify_choices a b c d h
  · rintro ⟨t, rfl | rfl⟩
    · exact (legal_translates t).1
    · exact (legal_translates t).2

/-- There are three distinct translates of the first pattern and twelve of
the second. Their two translation orbits are disjoint. -/
public theorem orbit_sizes :
    (Finset.univ.image (fun t ↦ translate t threes)).card = 3 ∧
    (Finset.univ.image (fun t ↦ translate t mixed)).card = 12 ∧
    Disjoint (Finset.univ.image (fun t ↦ translate t threes))
      (Finset.univ.image (fun t ↦ translate t mixed)) := by
  decide +kernel

end MathlibResearch.NonternaryRootRigidity

#print axioms MathlibResearch.NonternaryRootRigidity.legal_iff_avoids_roots
#print axioms MathlibResearch.NonternaryRootRigidity.card_le_four
#print axioms MathlibResearch.NonternaryRootRigidity.classification
#print axioms MathlibResearch.NonternaryRootRigidity.orbit_sizes
