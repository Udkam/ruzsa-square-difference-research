module

public import MathlibResearch.Extremal
import Mathlib.Tactic.Ring

namespace MathlibResearch.OrderedResidueBoxes

open MathlibResearch.SquareBlocks

/-- A layout independent of the width of its input. For two distinct rows in
the same box the last field applies in both orders. Across different boxes
only the residue of the later box minus that of the earlier box is tested. -/
public structure Layout (q J k : ℕ) where
  residue : Fin k ↪ ℤ
  box : Fin k → ℤ
  residue_range : ∀ i, residue i ∈ Set.Ico 0 ((q : ℤ)^2)
  box_range : ∀ i, box i ∈ Set.Ico 0 (J : ℤ)
  no_square : ∀ i j, i ≠ j → box j ≤ box i → ∀ r : ℤ,
    ¬ ((q : ℤ)^2 ∣ r^2 - (residue i - residue j))

variable {q J k : ℕ}

private def digits (R : Layout q J k) : Finset ℤ := Finset.univ.map R.residue

private noncomputable def rank (R : Layout q J k) : ℤ → ℤ :=
  Function.extend R.residue R.box (fun _ ↦ 0)

private theorem rank_at (R : Layout q J k) (i : Fin k) : rank R (R.residue i) = R.box i :=
  R.residue.injective.extend_apply _ _ _

private theorem ranked (R : Layout q J k) :
    RanksSquareDifferences ((q : ℤ)^2) (rank R) (digits R) := by
  intro x hx y hy hxy r hr
  obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp hx
  obtain ⟨j, _, rfl⟩ := Finset.mem_map.mp hy
  rw [rank_at, rank_at]
  by_contra! h
  exact R.no_square i j (fun he ↦ hxy (congrArg R.residue he)) h r hr

/-- Paste the same set A into every row, at input width L. -/
public noncomputable def output (R : Layout q J k) (L : ℕ) (A : Finset ℤ) : Finset ℤ :=
  rankedBlocks ((q : ℤ)^2) L (rank R) (digits R) A

public theorem mem_output (R : Layout q J k) (L : ℕ) (A : Finset ℤ) (x : ℤ) :
    x ∈ output R L A ↔ ∃ i : Fin k, ∃ a ∈ A,
      x = (q : ℤ)^2 * L * R.box i + R.residue i + (q : ℤ)^2*a := by
  constructor
  · intro h
    obtain ⟨⟨s,a⟩, hsa, rfl⟩ := Finset.mem_image.mp h
    obtain ⟨hs, ha⟩ := Finset.mem_product.mp hsa
    obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp hs
    exact ⟨i, a, ha, by simp only [rankedCode, rank_at]; ring⟩
  · rintro ⟨i, a, ha, rfl⟩
    apply Finset.mem_image.mpr
    refine ⟨(R.residue i, a), Finset.mem_product.mpr ⟨?_, ha⟩, ?_⟩
    · exact Finset.mem_map.mpr ⟨i, Finset.mem_univ _, rfl⟩
    · simp only [rankedCode, rank_at]
      ring

/-- One layout works for every positive input width. All k copies survive
with their full cardinality inside an interval of width q²JL. -/
public theorem transfer (R : Layout q J k) (hq : 0 < q) (L : ℕ) (hL : 0 < L) (A : Finset ℤ)
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (L : ℤ)) (hs : AvoidsSquares (A : Set ℤ)) :
    (output R L A).card = k*A.card ∧
    (output R L A : Set ℤ) ⊆ Set.Ico 0 (((q^2*J)*L : ℕ) : ℤ) ∧
    AvoidsSquares (output R L A : Set ℤ) := by
  have hqz : (0 : ℤ) < q := by exact_mod_cast hq
  have hp : (0 : ℤ) < (q : ℤ)^2 := sq_pos_of_pos hqz
  have hrange : (digits R : Set ℤ) ⊆ Set.Ico 0 ((q : ℤ)^2) := by
    rintro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp hx
    exact R.residue_range i
  have hboxes : ∀ x ∈ digits R, rank R x ∈ Set.Ico 0 (J : ℤ) := by
    rintro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp hx
    rw [rank_at]
    exact R.box_range i
  refine ⟨?_, ?_, ?_⟩
  · simpa [output, digits] using rankedBlocks_card hp (L : ℤ) (rank R) (digits R) A hrange
  · simpa [output, Nat.cast_mul, Nat.cast_pow, mul_right_comm] using
      rankedBlocks_subset hp (by exact_mod_cast hL : (0 : ℤ) < L) hrange hi hboxes
  · by_cases htwo : 2 ≤ q
    · exact rankedBlocks_avoid (by exact_mod_cast htwo : (2 : ℤ) ≤ q) hrange hi (ranked R) hs
    have hunit : q = 1 := by omega
    subst q
    have zero_residue (i : Fin k) : R.residue i = 0 := by
      obtain ⟨hl, hu⟩ := R.residue_range i
      norm_num at hu
      omega
    intro x y hx hy r he
    obtain ⟨i,a,ha,hx'⟩ := (mem_output R L A x).mp hx
    obtain ⟨j,b,hb,hy'⟩ := (mem_output R L A y).mp hy
    have hij : i = j := R.residue.injective ((zero_residue i).trans (zero_residue j).symm)
    subst j
    simp only [Nat.cast_one, one_pow, one_mul, zero_residue, add_zero] at hx' hy'
    have hab := hs ha hb r (by omega)
    omega

/-- In particular any extremizer for D(L) supplies an output of size k D(L).
The row data do not depend on L. -/
public theorem growth (R : Layout q J k) (hq : 0 < q) (L : ℕ) (hL : 0 < L) :
    k*D L ≤ D ((q^2*J)*L) := by
  obtain ⟨A, hi, hs, hA⟩ := exists_extremizer L
  obtain ⟨hc, hsize, hout⟩ := transfer R hq L hL A hi hs
  rw [← hA, ← hc]
  exact card_le_D hsize hout

end MathlibResearch.OrderedResidueBoxes

#print axioms MathlibResearch.OrderedResidueBoxes.mem_output
#print axioms MathlibResearch.OrderedResidueBoxes.transfer
#print axioms MathlibResearch.OrderedResidueBoxes.growth
