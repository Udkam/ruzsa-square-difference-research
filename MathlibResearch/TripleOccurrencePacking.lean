module

public import Mathlib.Data.ZMod.Basic
public import MathlibResearch.SquareBlocks
import Mathlib.Data.Finset.Card

namespace MathlibResearch.TripleOccurrencePacking

open SquareBlocks

/-- The triple at offsets 0,2,5 together with its fourfold dilation shifted by 12. -/
@[expose] public def motif : Finset ℤ := {0, 2, 5, 12, 20, 32}

public theorem motif_card : motif.card = 6 := by decide +kernel

private theorem checked_squares : ∀ x ∈ motif, ∀ y ∈ motif, ∀ r : ZMod 25,
    r ^ 2 = (x : ZMod 25) - (y : ZMod 25) → x = y := by
  decide +kernel

public theorem motif_separated : SeparatedMod 25 (motif : Set ℤ) := by
  intro x y hx hy k hk
  apply checked_squares x hx y hy (k : ZMod 25)
  have hz := (ZMod.intCast_zmod_eq_zero_iff_dvd (k^2 - (x-y)) 25).mpr hk
  simpa [sub_eq_zero] using hz

/-- Every high set avoiding square differences supplies one copy per high point. -/
public theorem lifted_motif_avoids {B : Set ℤ} (hB : AvoidsSquares B) :
    AvoidsSquares (blocks 25 (motif : Set ℤ) B) :=
  blocks_avoid_of_separated (q := 5) (by decide) motif_separated hB

/-- Each positive overlap shift forces a cross square with a root between one and eight. -/
public theorem overlap_certificate : ∀ f ∈ motif, ∀ g ∈ motif, g < f →
    ∃ u ∈ motif, ∃ v ∈ motif, ∃ r : Fin 9, 0 < r.val ∧
      |(f - g) + v - u| = (r.val : ℤ)^2 := by
  decide +kernel

private theorem abs_square_impossible {A : Set ℤ} (hA : AvoidsSquares A)
    {x y r : ℤ} (hx : x ∈ A) (hy : y ∈ A) (hr : 0 < r) (he : |x-y| = r^2) :
    False := by
  have hr2 := sq_pos_of_pos hr
  rcases le_total y x with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)] at he
    have hxy := hA hx hy r he
    omega
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at he
    have hyx := hA hy hx r (by omega)
    omega

/-- Two different occurrences inside the same square-difference-free set cannot overlap. -/
public theorem occurrences_disjoint {A : Set ℤ} (hA : AvoidsSquares A) {a b : ℤ}
    (hab : a ≠ b) (ha : ∀ f ∈ motif, a + f ∈ A) (hb : ∀ f ∈ motif, b + f ∈ A) :
    Disjoint (motif.image (a + ·)) (motif.image (b + ·)) := by
  suffices h : ∀ {s t : ℤ}, s < t → (∀ f ∈ motif, s + f ∈ A) →
      (∀ f ∈ motif, t + f ∈ A) →
      Disjoint (motif.image (s + ·)) (motif.image (t + ·)) by
    rcases lt_or_gt_of_ne hab with hlt | hgt
    · exact h hlt ha hb
    · exact (h hgt hb ha).symm
  intro s t hst hs ht
  apply Finset.disjoint_left.mpr
  intro z hz hz'
  obtain ⟨f, hf, hfz⟩ := Finset.mem_image.mp hz
  obtain ⟨g, hg, hgz⟩ := Finset.mem_image.mp hz'
  have hshift : f - g = t - s := by omega
  obtain ⟨u, hu, v, hv, r, hr, he⟩ := overlap_certificate f hf g hg (by omega)
  have hdiff : (t + v) - (s + u) = (f - g) + v - u := by omega
  exact abs_square_impossible hA (r := (r.val : ℤ)) (ht v hv) (hs u hu) (by omega)
    (by rwa [hdiff])

end MathlibResearch.TripleOccurrencePacking

#print axioms MathlibResearch.TripleOccurrencePacking.motif_separated
#print axioms MathlibResearch.TripleOccurrencePacking.lifted_motif_avoids
#print axioms MathlibResearch.TripleOccurrencePacking.overlap_certificate
#print axioms MathlibResearch.TripleOccurrencePacking.occurrences_disjoint
