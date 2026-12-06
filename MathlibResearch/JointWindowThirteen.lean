module

public import Mathlib.Data.ZMod.Basic
public import MathlibResearch.SquareBlocks
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace MathlibResearch.JointWindowThirteen

@[expose] public def residues : Finset (ZMod 13) := {0, 2, 5, 7, 10}

/-- The signed square differences within a five-point window of step 1 or 25. -/
@[expose] public def testedDifferences : Finset (ZMod 13) :=
  {1, -1, 4, -4, 25, -25, 100, -100}

public theorem residues_card : residues.card = 5 := by decide +kernel

public theorem residues_avoid_tested_differences :
    ∀ x ∈ residues, ∀ y ∈ residues, x - y ∉ testedDifferences := by
  decide +kernel

@[expose] public def periodic : Set ℤ := {x | (x : ZMod 13) ∈ residues}

public instance (x : ℤ) : Decidable (x ∈ periodic) :=
  inferInstanceAs (Decidable ((x : ZMod 13) ∈ residues))

public theorem periodic_avoids_tested_differences {x y : ℤ}
    (hx : x ∈ periodic) (hy : y ∈ periodic) :
    ((x - y : ℤ) : ZMod 13) ∉ testedDifferences := by
  rw [Int.cast_sub]
  exact residues_avoid_tested_differences _ hx _ hy

private def residueWindow (a d : ZMod 13) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter (fun j ↦ a + d * (j : ZMod 13) ∈ residues)

private theorem residueWindow_counts : ∀ a : ZMod 13,
    (residueWindow a 1 5).card ≤ 2 ∧ (residueWindow a 25 5).card ≤ 2 ∧
    (residueWindow a 1 13).card = 5 := by
  decide +kernel

/-- Indices of the selected integers in the given arithmetic progression. -/
@[expose] public def windowHits (a d : ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter (fun j ↦ a + d * (j : ℤ) ∈ periodic)

private theorem windowHits_eq (a d : ℤ) (n : ℕ) :
    windowHits a d n = residueWindow (a : ZMod 13) (d : ZMod 13) n := by
  ext j
  simp [windowHits, residueWindow, periodic]

/-- Every integer translate passes both tests, and each full period contains five points. -/
public theorem integer_window_counts (a : ℤ) :
    (windowHits a 1 5).card ≤ 2 ∧ (windowHits a 25 5).card ≤ 2 ∧
    (windowHits a 1 13).card = 5 := by
  simpa only [windowHits_eq, Int.cast_one, Int.cast_ofNat] using
    residueWindow_counts (a : ZMod 13)

/-- The periodic witness contains the square difference 169 - 0 = 13². -/
public theorem periodic_not_avoidsSquares : ¬ SquareBlocks.AvoidsSquares periodic := by
  intro h
  have he : (169 : ℤ) = 0 :=
    h (x := 169) (y := 0) (by decide +kernel) (by decide +kernel) 13 (by decide)
  exact (by decide : (169 : ℤ) ≠ 0) he

variable {n : ℕ} [NeZero n]

/-- Total mass in the cyclic interval of length U starting at i. -/
@[expose] public def cyclicWindow (x : ZMod n → ℕ) (U : ℕ) (i : ZMod n) : ℕ :=
  ∑ k ∈ Finset.range U, x (i + (k : ZMod n))

private theorem sum_shift (x : ZMod n → ℕ) (s : ZMod n) :
    (∑ i, x (i + s)) = ∑ i, x i :=
  Fintype.sum_equiv (Equiv.addRight s) _ _ (fun _ ↦ rfl)

private theorem sum_all_steps (x : ZMod n → ℕ) (g U : ℕ) :
    (∑ i : ZMod n, ∑ k ∈ Finset.range g, x (i + ((k * U : ℕ) : ZMod n))) =
      g * ∑ i, x i := by
  rw [Finset.sum_comm]
  simp [sum_shift]

omit [NeZero n] in
private theorem iterate_deficit (x δ : ZMod n → ℕ) (U : ℕ)
    (h : ∀ i, x (i + (U : ZMod n)) ≤ x i + δ i) (i : ZMod n) (g : ℕ) :
    x (i + ((g * U : ℕ) : ZMod n)) ≤
      x i + ∑ k ∈ Finset.range g, δ (i + ((k * U : ℕ) : ZMod n)) := by
  induction g with
  | zero => simp
  | succ g ih =>
    rw [Nat.succ_mul, Nat.cast_add, ← add_assoc, Finset.sum_range_succ]
    have hs := h (i + ((g * U : ℕ) : ZMod n))
    omega

/-- A cyclic window capacity and a forbidden pair separated by g times the
window length improve the bound obtained by averaging window capacities. -/
public theorem cyclic_capacity_bound (x : ZMod n → ℕ) (U g D : ℕ)
    (hcap : ∀ i, cyclicWindow x U i ≤ D)
    (hpair : ∀ i, x i = 0 ∨ x (i + ((g * U : ℕ) : ZMod n)) = 0) :
    (g * U + 1) * (∑ i, x i) ≤ g * D * n := by
  let δ (i : ZMod n) := D - cyclicWindow x U i
  have hstep (i : ZMod n) : x (i + (U : ZMod n)) ≤ x i + δ i := by
    have hbalance : cyclicWindow x U i + x (i + (U : ZMod n)) =
        x i + cyclicWindow x U (i + 1) := by
      calc
        _ = ∑ k ∈ Finset.range (U + 1), x (i + (k : ZMod n)) :=
          (Finset.sum_range_succ ..).symm
        _ = _ := by
          rw [Finset.sum_range_succ']
          simp [cyclicWindow, add_comm, add_left_comm]
    have hi := hcap i
    have hi' := hcap (i + 1)
    dsimp [δ]
    omega
  have hx (i : ZMod n) : x (i + ((g * U : ℕ) : ZMod n)) ≤
      ∑ k ∈ Finset.range g, δ (i + ((k * U : ℕ) : ZMod n)) := by
    rcases hpair i with he | he
    · simpa [he] using iterate_deficit x δ U hstep i g
    · rw [he]
      exact Nat.zero_le _
  have hcount : (∑ i, x i) ≤ g * ∑ i, δ i := calc
    _ = ∑ i, x (i + ((g * U : ℕ) : ZMod n)) := (sum_shift ..).symm
    _ ≤ ∑ i, ∑ k ∈ Finset.range g, δ (i + ((k * U : ℕ) : ZMod n)) :=
      Finset.sum_le_sum (fun i _ ↦ hx i)
    _ = _ := sum_all_steps δ g U
  have htotal : (∑ i, δ i) + U * (∑ i, x i) = D * n := by
    have hw : (∑ i, cyclicWindow x U i) = U * (∑ i, x i) := by
      simpa [cyclicWindow] using sum_all_steps x U 1
    have hcancel (i : ZMod n) : δ i + cyclicWindow x U i = D :=
      Nat.sub_add_cancel (hcap i)
    rw [← hw, ← Finset.sum_add_distrib]
    simp [hcancel, ZMod.card, Nat.mul_comm]
  calc
    _ = (∑ i, x i) + g * (U * (∑ i, x i)) := by ring
    _ ≤ g * (∑ i, δ i) + g * (U * (∑ i, x i)) := Nat.add_le_add_right hcount _
    _ = g * D * n := by rw [← Nat.mul_add, htotal, Nat.mul_assoc]

/-- A length-five capacity of two and a forbidden separation of 25 force mass
density at most five thirteenths on every finite cycle. -/
public theorem cyclic_five_thirteenths (x : ZMod n → ℕ)
    (hcap : ∀ i, cyclicWindow x 5 i ≤ 2)
    (hpair : ∀ i, x i = 0 ∨ x (i + 25) = 0) :
    13 * (∑ i, x i) ≤ 5 * n := by
  have h := cyclic_capacity_bound x 5 5 2 hcap (by simpa using hpair)
  omega

end MathlibResearch.JointWindowThirteen

#print axioms MathlibResearch.JointWindowThirteen.residues_card
#print axioms MathlibResearch.JointWindowThirteen.periodic_avoids_tested_differences
#print axioms MathlibResearch.JointWindowThirteen.integer_window_counts
#print axioms MathlibResearch.JointWindowThirteen.periodic_not_avoidsSquares
#print axioms MathlibResearch.JointWindowThirteen.cyclic_capacity_bound
#print axioms MathlibResearch.JointWindowThirteen.cyclic_five_thirteenths
