module

public import MathlibResearch.ConditionedSquareMoments
public import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.TripleWindowParity

/-- The hidden label is the parity of the three visible bits. -/
@[expose] public def parity (x : Fin 3 → Bool) : Bool :=
  (x 0).xor ((x 1).xor (x 2))

/-- Completions with a given label and given observations on a subset of the block. -/
@[expose] public def completions (b : Bool) (s : Finset (Fin 3)) (v : Fin 3 → Bool) :
    Finset (Fin 3 → Bool) :=
  Finset.univ.filter fun x ↦ parity x = b ∧ ∀ i ∈ s, x i = v i

/-- On at most two bits each possible assignment has the same number of
completions for either parity. With no observations there are four completions. -/
public theorem partial_observation_counts :
    ∀ (b : Bool) (s : Finset (Fin 3)) (v : Fin 3 → Bool), s.card ≤ 2 →
      (completions b s v).card = 2 ^ (2 - s.card) := by
  decide +kernel

/-- Exactly one of the four odd words, and none of the even words, occupies all three sites. -/
public theorem all_three_occupied_counts :
    ∀ b : Bool, (completions b Finset.univ (fun _ ↦ true)).card = if b then 1 else 0 := by
  decide +kernel

/-- Five observed sites cannot fully expose two disjoint three-site blocks. -/
public theorem five_sites_no_two_blocks {ι : Type*} [DecidableEq ι]
    {s t q : Finset ι} (hdisj : Disjoint s t) (hs : s.card = 3) (ht : t.card = 3)
    (hq : q.card ≤ 5) : ¬ (s ⊆ q ∧ t ⊆ q) := by
  rintro ⟨hsq, htq⟩
  have hle := Finset.card_le_card (Finset.union_subset hsq htq)
  rw [Finset.card_union_of_disjoint hdisj, hs, ht] at hle
  omega

/-- Positive distances within either {0,2,5} or {0,8,20} avoid every integer square. -/
public theorem template_distances_avoid_squares (r : ℤ) :
    r ^ 2 ∉ ({2, 3, 5, 8, 12, 20} : Finset ℤ) := by
  intro h
  have hle : r ^ 2 ≤ 20 := by
    simp only [Finset.mem_insert, Finset.mem_singleton] at h
    omega
  have hlo : -4 ≤ r := by nlinarith [sq_nonneg (r + 5)]
  have hhi : r ≤ 4 := by nlinarith [sq_nonneg (r - 5)]
  interval_cases r <;> norm_num at h

/-- No genuine finite law has the two stipulated triple-count marginals and cross moment. -/
public theorem impossible_joint_triple_counts {ι : Type*} (s : Finset ι)
    (w f g : ι → ℚ) (hnonneg : ∀ i ∈ s, 0 ≤ w i) (hnorm : ∑ i ∈ s, w i = 1)
    (hf : ∑ i ∈ s, w i * f i = 3/4) (hg : ∑ i ∈ s, w i * g i = 3/4)
    (hff : ∑ i ∈ s, w i * f i ^ 2 = 3/4) (hgg : ∑ i ∈ s, w i * g i ^ 2 = 3/4)
    (hfg : ∑ i ∈ s, w i * (f i * g i) = 0) : False := by
  have hmean : ∑ i ∈ s, w i * (f i + g i) = 3/2 := by
    simp only [mul_add, Finset.sum_add_distrib, hf, hg]
    norm_num
  have hsecond : ∑ i ∈ s, w i * (f i + g i)^2 = 3/2 := by
    calc
      _ = ∑ i ∈ s, (w i * f i^2 + 2 * (w i * (f i * g i)) + w i * g i^2) :=
        Finset.sum_congr rfl fun i _ ↦ by ring
      _ = 3/2 := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hff, hgg, hfg]
        norm_num
  have hv := ConditionedSquareMoments.weighted_variance_nonneg s w (fun i ↦ f i + g i)
    hnonneg hnorm
  change 0 ≤ (∑ i ∈ s, w i * (f i + g i)^2) - (∑ i ∈ s, w i * (f i + g i))^2 at hv
  rw [hsecond, hmean] at hv
  norm_num at hv

end MathlibResearch.TripleWindowParity

#print axioms MathlibResearch.TripleWindowParity.partial_observation_counts
#print axioms MathlibResearch.TripleWindowParity.all_three_occupied_counts
#print axioms MathlibResearch.TripleWindowParity.five_sites_no_two_blocks
#print axioms MathlibResearch.TripleWindowParity.template_distances_avoid_squares
#print axioms MathlibResearch.TripleWindowParity.impossible_joint_triple_counts
