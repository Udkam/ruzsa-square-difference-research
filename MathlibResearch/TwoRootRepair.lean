module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

namespace MathlibResearch.TwoRootRepair

variable {n : ℕ} [NeZero n]

private theorem sum_shift (x : ZMod n → ℕ) (s : ZMod n) :
    (∑ i, x (i + s)) = ∑ i, x i :=
  Fintype.sum_equiv (Equiv.addRight s) _ _ (fun _ ↦ rfl)

/-- On a cyclic interval, the old selection avoids step s. Its repaired subset
also avoids step 4s. In particular these are the two square steps q² and (2q)²
when s = q². Counting the five-cycle at each starting point bounds both masses. -/
public theorem cyclic_repair_bound (a b : ZMod n → ℕ) (s : ZMod n)
    (hsub : ∀ i, b i ≤ a i) (hold : ∀ i, a i + a (i + s) ≤ 1)
    (hnew : ∀ i, b i + b (i + (s + s + s + s)) ≤ 1) :
    2 * (∑ i, b i) + 3 * (∑ i, a i) ≤ 2 * n := by
  have window (i : ZMod n) :
      b i + a (i + s) + a (i + (s + s)) + a (i + (s + s + s)) +
        b (i + (s + s + s + s)) ≤ 2 := by
    have h₀ := hold i
    have h₁ := hold (i + s)
    have h₂ := hold (i + (s + s))
    have h₃ := hold (i + (s + s + s))
    have h₄ := hnew i
    have hleft := hsub i
    have hright := hsub (i + (s + s + s + s))
    simp only [add_assoc] at h₁ h₂ h₃ h₄ hright ⊢
    omega
  have total := Finset.sum_le_sum (s := (Finset.univ : Finset (ZMod n)))
    (fun i _ ↦ window i)
  simp only [Finset.sum_add_distrib, sum_shift, Finset.sum_const,
    Finset.card_univ, ZMod.card, nsmul_eq_mul, Nat.cast_id] at total
  omega

/-- With period forty the repaired selection has at most sixteen points.
For an old selection of twenty points the sharp ceiling drops to ten. -/
public theorem period_forty_ceilings (a b : ZMod 40 → ℕ) (s : ZMod 40)
    (hsub : ∀ i, b i ≤ a i) (hold : ∀ i, a i + a (i + s) ≤ 1)
    (hnew : ∀ i, b i + b (i + (s + s + s + s)) ≤ 1) :
    (∑ i, b i) ≤ 16 ∧ ((∑ i, a i) = 20 → (∑ i, b i) ≤ 10) := by
  have upper := cyclic_repair_bound a b s hsub hold hnew
  have mono : (∑ i, b i) ≤ ∑ i, a i := Finset.sum_le_sum (fun i _ ↦ hsub i)
  constructor <;> omega

/-- Both patterns have period dividing forty. Their values are indicator
functions, so summing them counts the occupied residues. -/
@[expose] public def evenSites (i : ZMod 40) : ℕ :=
  if i.val % 2 = 0 then 1 else 0

@[expose] public def repairedEvenSites (i : ZMod 40) : ℕ :=
  if i.val % 8 = 0 ∨ i.val % 8 = 2 then 1 else 0

@[expose] public def fifthSites (i : ZMod 40) : ℕ :=
  if i.val % 5 = 0 ∨ i.val % 5 = 2 then 1 else 0

/-- All even residues give the largest possible old mass. Keeping residues
0 and 2 modulo eight realizes the repaired ceiling of ten. -/
public theorem old_peak_witness :
    (∑ i, evenSites i) = 20 ∧ (∑ i, repairedEvenSites i) = 10 ∧
    (∀ i, repairedEvenSites i ≤ evenSites i) ∧
    (∀ i, evenSites i + evenSites (i + 1) ≤ 1) ∧
    (∀ i, repairedEvenSites i + repairedEvenSites (i + 4) ≤ 1) := by
  decide +kernel

/-- Occupying residues 0 and 2 modulo five attains sixteen points while
avoiding both gaps. The old and repaired selections coincide. -/
public theorem reoptimized_witness :
    (∑ i, fifthSites i) = 16 ∧
    (∀ i, fifthSites i + fifthSites (i + 1) ≤ 1) ∧
    (∀ i, fifthSites i + fifthSites (i + 4) ≤ 1) := by
  decide +kernel

end MathlibResearch.TwoRootRepair

#print axioms MathlibResearch.TwoRootRepair.cyclic_repair_bound
#print axioms MathlibResearch.TwoRootRepair.period_forty_ceilings
#print axioms MathlibResearch.TwoRootRepair.old_peak_witness
#print axioms MathlibResearch.TwoRootRepair.reoptimized_witness
