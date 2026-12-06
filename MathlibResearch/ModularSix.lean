module

public import MathlibResearch.SquareDifferenceModular
import all MathlibResearch.SquareDifferenceModular -- unfold the modular alphabet predicate
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace MathlibResearch.SquareDifference

/-- Largest alphabet in Z/m with no nonzero directed square difference. -/
public noncomputable def modularIndependenceNumber (m : ℕ) [NeZero m] : ℕ := by
  classical
  exact ((Finset.univ : Finset (Finset (ZMod m))).filter ModularSDF).sup Finset.card

private theorem lower_modular {m : ℕ} [NeZero m] {A : Finset (ZMod m)}
    (ha : ModularSDF A) : A.card ≤ modularIndependenceNumber m := by
  classical
  exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩)

private theorem upper_modular {m k : ℕ} [NeZero m]
    (h : ∀ A : Finset (ZMod m), ModularSDF A → A.card ≤ k) : modularIndependenceNumber m ≤ k := by
  classical
  exact Finset.sup_le (fun A hA ↦ h A (Finset.mem_filter.mp hA).2)

private theorem related6 : ∀ x y : ZMod 6, ∃ k : ZMod 6, x-y = k*k ∨ y-x = k*k := by
  decide +kernel

public theorem modularIndependenceNumber_six : modularIndependenceNumber 6 = 1 := by
  apply Nat.le_antisymm (upper_modular ?_)
  · have h : ModularSDF ({0} : Finset (ZMod 6)) := by
      intro x hx y hy hxy
      simp only [Finset.mem_singleton] at hx hy
      exact (hxy (hx.trans hy.symm)).elim
    simpa using lower_modular h
  · intro A hA
    apply Finset.card_le_one.mpr
    intro x hx y hy
    by_contra hn
    obtain ⟨r,h | h⟩ := related6 x y
    · exact hA x hx y hy hn r h
    · exact hA y hy x hx (fun he ↦ hn he.symm) r h

@[expose] public def residues36 : Finset (ZMod 36) := {0,2,7,12,14,19,24,26,31}

public theorem residues36_card : residues36.card = 9 := by decide

public theorem residues36_modularSDF : ModularSDF residues36 := by
  change ∀ x ∈ residues36, ∀ y ∈ residues36, x ≠ y → ∀ r : ZMod 36, x-y ≠ r*r
  decide +kernel

/-- The eight elements in two consecutive residue classes modulo 9. -/
private def pairOfColumns : Finset (ZMod 36) := {0,1,9,10,18,19,27,28}

private def edge (x y : ZMod 36) : Prop :=
  x-y = 1 ∨ x-y = 9 ∨ x-y = 28 ∨ y-x = 1 ∨ y-x = 9 ∨ y-x = 28

private instance (x y : ZMod 36) : Decidable (edge x y) := by unfold edge; infer_instance

private theorem column_triples : ∀ x ∈ pairOfColumns, ∀ y ∈ pairOfColumns, ∀ z ∈ pairOfColumns,
    x ≠ y → x ≠ z → y ≠ z → edge x y ∨ edge x z ∨ edge y z := by
  decide +kernel

private theorem nine_upper (A : Finset (ZMod 36)) (ha : ModularSDF A) : A.card ≤ 9 := by
  let R (t x : ZMod 36) := t+x ∈ A
  have hcap (t : ZMod 36) : (pairOfColumns.filter (R t)).card ≤ 2 := by
    have hdir {x y : ZMod 36} (hx : R t x) (hy : R t y) (hn : x ≠ y) :
        ∀ r : ZMod 36, x-y ≠ r*r := by
      intro r he
      exact ha (t+x) hx (t+y) hy (fun hh ↦ hn (add_left_cancel hh)) r (by simpa using he)
    have hno {x y : ZMod 36} (hx : R t x) (hy : R t y) (hn : x ≠ y) : ¬ edge x y := by
      rintro (h | h | h | h | h | h)
      · exact hdir hx hy hn 1 (h.trans (by decide))
      · exact hdir hx hy hn 3 (h.trans (by decide))
      · exact hdir hx hy hn 8 (h.trans (by decide))
      · exact hdir hy hx hn.symm 1 (h.trans (by decide))
      · exact hdir hy hx hn.symm 3 (h.trans (by decide))
      · exact hdir hy hx hn.symm 8 (h.trans (by decide))
    by_contra! h
    obtain ⟨x,y,z,hx,hy,hz,hxy,hxz,hyz⟩ := Finset.two_lt_card_iff.mp h
    obtain ⟨hx,hx'⟩ := Finset.mem_filter.mp hx
    obtain ⟨hy,hy'⟩ := Finset.mem_filter.mp hy
    obtain ⟨hz,hz'⟩ := Finset.mem_filter.mp hz
    rcases column_triples x hx y hy z hz hxy hxz hyz with he | he | he
    · exact hno hx' hy' hxy he
    · exact hno hx' hz' hxz he
    · exact hno hy' hz' hyz he
  have hrow (x : ZMod 36) : (Finset.univ.filter (fun t ↦ R t x)).card = A.card := by
    have hh : (Finset.univ.filter (fun t ↦ R t x)) = A.map (Equiv.addRight x).symm.toEmbedding := by
      ext t
      simp [R, Finset.mem_map_equiv]
    simp [hh]
  have he : (8 : ℕ)*A.card ≤ 36*2 := calc
    _ = ∑ x ∈ pairOfColumns, (Finset.univ.filter (fun t ↦ R t x)).card := by
      simp [hrow, show pairOfColumns.card = 8 by decide]
    _ = ∑ t : ZMod 36, (pairOfColumns.filter (R t)).card :=
      (Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow R).symm
    _ ≤ ∑ _t : ZMod 36, 2 := Finset.sum_le_sum (fun t _ ↦ hcap t)
    _ = _ := by simp
  omega

public theorem modularIndependenceNumber_thirtySix : modularIndependenceNumber 36 = 9 := by
  apply Nat.le_antisymm (upper_modular nine_upper)
  simpa [residues36_card] using lower_modular residues36_modularSDF

/-- The putative upper bound r(m²) ≤ m r(m) fails at m = 6. -/
public theorem modular_square_lift_counterexample :
    6 * modularIndependenceNumber 6 < modularIndependenceNumber (6^2) := by
  change 6 * modularIndependenceNumber 6 < modularIndependenceNumber 36
  rw [modularIndependenceNumber_six, modularIndependenceNumber_thirtySix]
  decide

end MathlibResearch.SquareDifference
