module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Finset.Card

namespace MathlibResearch.RootSignFilter

/-- Retaining a set of residues that avoids its negatives excludes the
modulus as a divisor of the sum of any two retained roots. -/
public theorem not_dvd_sum_of_retained_roots {m : ℕ} {r s : ℤ} {T : Set (ZMod m)}
    (hT : ∀ a ∈ T, -a ∉ T) (hr : (r : ZMod m) ∈ T) (hs : (s : ZMod m) ∈ T) :
    ¬ (m : ℤ) ∣ r + s := by
  intro hd
  have hzero := (ZMod.intCast_zmod_eq_zero_iff_dvd (r + s) m).2 hd
  rw [Int.cast_add] at hzero
  have hn : (s : ZMod m) = -(r : ZMod m) :=
    eq_neg_of_add_eq_zero_left (by simpa only [add_comm] using hzero)
  exact hT (r : ZMod m) hr (hn ▸ hs)

/-- A binary filter has a side retaining at least half the input. -/
public theorem exists_larger_bool_cell {α : Type*} (s : Finset α) (f : α → Bool) :
    ∃ b : Bool, s.card ≤ 2 * (s.filter (fun a ↦ f a = b)).card := by
  have h := Finset.card_filter_add_card_filter_not (s := s) (fun a ↦ f a = true)
  have he : s.filter (fun a ↦ ¬ f a = true) = s.filter (fun a ↦ f a = false) := by
    apply Finset.filter_congr
    intro a _
    cases f a <;> simp
  rw [he] at h
  by_cases hsize :
      (s.filter (fun a ↦ f a = true)).card ≤ (s.filter (fun a ↦ f a = false)).card
  · exact ⟨false, by omega⟩
  · exact ⟨true, by omega⟩

/-- Several binary filters can be made simultaneous at a cost of at most
two per filter. -/
public theorem exists_joint_bool_cell {α : Type*} (s : Finset α) (tests : List (α → Bool)) :
    ∃ t : Finset α, t ⊆ s ∧ s.card ≤ 2 ^ tests.length * t.card ∧
      ∀ f ∈ tests, ∀ a ∈ t, ∀ b ∈ t, f a = f b := by
  induction tests with
  | nil =>
      exact ⟨s, Finset.Subset.rfl, by simp, by simp⟩
  | cons f tests ih =>
      obtain ⟨t, hts, hcard, ht⟩ := ih
      obtain ⟨sign, hmajority⟩ := exists_larger_bool_cell t f
      refine ⟨t.filter (fun a ↦ f a = sign), (Finset.filter_subset _ _).trans hts, ?_, ?_⟩
      · exact hcard.trans (by
          simpa only [List.length_cons, pow_succ, Nat.mul_assoc] using
            Nat.mul_le_mul_left (2 ^ tests.length) hmajority)
      · intro g hg a ha b hb
        rcases List.mem_cons.mp hg with rfl | hg
        · exact (Finset.mem_filter.mp ha).2.trans (Finset.mem_filter.mp hb).2.symm
        · exact ht g hg a (Finset.mem_filter.mp ha).1 b (Finset.mem_filter.mp hb).1

#print axioms not_dvd_sum_of_retained_roots
#print axioms exists_joint_bool_cell

end MathlibResearch.RootSignFilter
