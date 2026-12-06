module

public import MathlibResearch.ProgressionCover
public import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Sqrt
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.NormNum

open scoped BigOperators

namespace MathlibResearch.HiddenSquareDirections

open SquareBlocks

/-- Along the full diagonal the physical step is the sum of all periods.
Subtracting the minimum coordinate puts every address on one of exactly
$K^h-(K-1)^h$ square-step progressions per seed. No independence of the
periods is required for this upper bound. -/
public theorem diagonal_box_capacity {h K : ℕ} [NeZero h] (p : Fin h → ℤ)
    {s : ℤ} (hs : s ≠ 0) (hsum : ∑ i, p i = s ^ 2) (B S : Finset ℤ)
    (hav : AvoidsSquares (S : Set ℤ))
    (hsub : ∀ x ∈ S, ∃ b ∈ B, ∃ t : Fin h → ℕ, (∀ i, t i < K) ∧
      x = b + ∑ i, p i * (t i : ℤ)) :
    S.card ≤ B.card * (K ^ h - (K - 1) ^ h) * D K := by
  classical
  let box := Fintype.piFinset fun _ : Fin h ↦ Finset.range K
  let inside := Fintype.piFinset fun _ : Fin h ↦ Finset.Ico 1 K
  let boundary := box \ inside
  have hinside : inside ⊆ box := Fintype.piFinset_subset _ _ fun _ _ hx ↦
    Finset.mem_range.mpr (Finset.mem_Ico.mp hx).2
  have hcard : boundary.card = K ^ h - (K - 1) ^ h := by
    dsimp only [boundary]
    rw [Finset.card_sdiff_of_subset hinside]
    simp [inside, box]
  let row (b : ℤ) (u : Fin h → ℕ) :=
    S ∩ squareProgression (b + ∑ i, p i * (u i : ℤ)) s K
  have cover : S ⊆ B.biUnion (fun b ↦ boundary.biUnion (row b)) := by
    intro x hx
    obtain ⟨b, hb, t, ht, hxt⟩ := hsub x hx
    obtain ⟨j, _, hj⟩ := Finset.exists_min_image Finset.univ t Finset.univ_nonempty
    have hmin (i : Fin h) : t j ≤ t i := hj i (Finset.mem_univ i)
    let u (i : Fin h) := t i - t j
    have hu : u ∈ boundary := by
      refine Finset.mem_sdiff.mpr ⟨Fintype.mem_piFinset.mpr (fun i ↦
        Finset.mem_range.mpr ((Nat.sub_le _ _).trans_lt (ht i))), ?_⟩
      intro he
      have hi := (Finset.mem_Ico.mp (Fintype.mem_piFinset.mp he j)).1
      simp [u] at hi
    have hsplit : ∑ i, p i * (t i : ℤ) =
        (∑ i, p i * (u i : ℤ)) + s ^ 2 * (t j : ℤ) := by
      rw [← hsum, Finset.sum_mul, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      dsimp [u]
      rw [Nat.cast_sub (hmin i)]
      ring
    refine Finset.mem_biUnion.mpr ⟨b, hb, Finset.mem_biUnion.mpr ⟨u, hu, ?_⟩⟩
    apply Finset.mem_inter.mpr
    refine ⟨hx, Finset.mem_image.mpr ⟨(t j : ℤ), Finset.mem_Ico.mpr
      ⟨by positivity, by exact_mod_cast ht j⟩, ?_⟩⟩
    rw [hxt, hsplit]
    ring
  calc
    S.card ≤ (B.biUnion (fun b ↦ boundary.biUnion (row b))).card :=
      Finset.card_le_card cover
    _ ≤ B.card * (boundary.card * D K) := by
      apply Finset.card_biUnion_le_card_mul
      intro b _
      apply Finset.card_biUnion_le_card_mul
      intro u _
      exact card_inter_squareProgression_le_D hs le_rfl hav
    _ = _ := by rw [hcard, Nat.mul_assoc]

/-- The two origins and three ternary address coordinates, in mixed-radix order. -/
public abbrev Label := Fin 54

/-- The periods in the example are distinct primes and sum to a positive square. -/
public theorem period_values : Nat.Prime 509 ∧ Nat.Prime 743 ∧ Nat.Prime 773 ∧
    509 < 743 ∧ 743 < 773 ∧ 509 + 743 + 773 = (45 : ℕ) ^ 2 := by
  decide +kernel

@[expose] public def origin (x : Label) : ℕ := x.val / 27
@[expose] public def coord (x : Label) (i : Fin 3) : ℕ := (x.val / 3 ^ i.val) % 3

@[expose] public def point (x : Label) : ℤ :=
  2 * (origin x : ℤ) + 509 * (coord x 0 : ℤ) +
    743 * (coord x 1 : ℤ) + 773 * (coord x 2 : ℤ)

/-- One positive body-diagonal step with the origin held fixed. -/
@[expose] public def next (x y : Label) : Prop :=
  origin x = origin y ∧ coord y 0 = coord x 0 + 1 ∧
    coord y 1 = coord x 1 + 1 ∧ coord y 2 = coord x 2 + 1

public instance (x y : Label) : Decidable (next x y) := by
  unfold next
  infer_instance

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem edgeCheck : ∀ x y : Label,
    (let d := point y - point x; Int.sqrt d * Int.sqrt d = d) ↔ x = y ∨ next x y := by
  decide +kernel

/-- Classification against all integer roots, including negative roots and zero. -/
public theorem square_difference_iff (x y : Label) :
    (∃ k : ℤ, point y - point x = k ^ 2) ↔ x = y ∨ next x y := by
  rw [← edgeCheck x y, ← Int.exists_mul_self]
  simp only [pow_two, eq_comm]

public theorem point_injective : Function.Injective point := by
  intro x y h
  have hx := (square_difference_iff x y).mp ⟨0, by simp [h]⟩
  have hy := (square_difference_iff y x).mp ⟨0, by simp [h]⟩
  rcases hx with h | h
  · exact h
  rcases hy with h' | h'
  · exact h'.symm
  have h₁ := h.2.1
  have h₂ := h'.2.1
  omega

@[expose] public def points : Finset ℤ := Finset.univ.image point

public theorem points_card : points.card = 54 := by
  simp [points, Finset.card_image_of_injective _ point_injective]

@[expose] public def face (i v : Fin 3) : Finset ℤ :=
  (Finset.univ.filter (fun x : Label ↦ coord x i = v.val)).image point

public theorem face_avoids (i v : Fin 3) : AvoidsSquares (face i v : Set ℤ) := by
  intro y x hy hx k he
  obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
  obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
  rcases (square_difference_iff a b).mp ⟨k, he⟩ with h | h
  · rw [h]
  · have hc : coord b i = coord a i := (Finset.mem_filter.mp hb).2.trans
        (Finset.mem_filter.mp ha).2.symm
    obtain ⟨_, h₀, h₁, h₂⟩ := h
    have hstep (j : Fin 3) : coord b j = coord a j + 1 := by
      fin_cases j
      · exact h₀
      · exact h₁
      · exact h₂
    have := hstep i
    omega

public theorem face_card : ∀ i v : Fin 3, (face i v).card = 18 := by
  intro i v
  rw [face, Finset.card_image_of_injective _ point_injective]
  revert i v
  decide +kernel

set_option maxRecDepth 15000 in
/-- Each nonloop edge is counted once in its positive physical direction. -/
public theorem square_edge_count :
    ((Finset.univ : Finset (Label × Label)).filter
      (fun xy : Label × Label ↦ next xy.1 xy.2)).card = 16 := by
  decide +kernel

private def level (x : Label) := min (coord x 0) (min (coord x 1) (coord x 2))

/-- Keep the lower endpoint of each of the 14 disjoint matched pairs, the
unmatched endpoints of the two three-point paths, and all isolated points. -/
private def kept : Finset Label := Finset.univ.filter fun x ↦ level x ≠ 1

private def representative (x : Label) : Label :=
  if level x = 1 then ⟨x.val - 13, (Nat.sub_le _ _).trans_lt x.isLt⟩ else x

set_option maxRecDepth 10000 in
private theorem representative_check :
    (∀ x : Label, representative x ∈ kept) ∧
    (∀ x y : Label, representative x = representative y → x = y ∨ next x y ∨ next y x) ∧
    (∀ x ∈ kept, ∀ y ∈ kept, ¬ next x y) ∧ kept.card = 40 := by
  decide +kernel

/-- An upper bound for any physical subset, and an explicit equally large witness. -/
public theorem capacity_exact :
    (∀ S : Finset ℤ, S ⊆ points → AvoidsSquares (S : Set ℤ) → S.card ≤ 40) ∧
    ∃ S : Finset ℤ, S ⊆ points ∧ AvoidsSquares (S : Set ℤ) ∧ S.card = 40 := by
  obtain ⟨hmem, hrep, hkept, hsize⟩ := representative_check
  constructor
  · intro S hsub hav
    let labels := Finset.univ.filter fun x : Label ↦ point x ∈ S
    have him : labels.image point = S := by
      ext x
      constructor
      · rintro hx
        obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
        exact (Finset.mem_filter.mp hi).2
      · intro hx
        obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp (hsub hx)
        exact Finset.mem_image.mpr ⟨i, Finset.mem_filter.mpr ⟨hi, hx⟩, rfl⟩
    have avoid (x y : Label) (hx : point x ∈ S) (hy : point y ∈ S) (hn : next x y) : y = x := by
      obtain ⟨k, hk⟩ := (square_difference_iff x y).mpr (Or.inr hn)
      exact point_injective (hav hy hx k hk)
    rw [← him, Finset.card_image_of_injective _ point_injective, ← hsize]
    apply Finset.card_le_card_of_injOn representative (fun i _ ↦ hmem i)
    intro x hx y hy he
    rcases hrep x y he with e | e | e
    · exact e
    · exact (avoid x y (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2 e).symm
    · exact avoid y x (Finset.mem_filter.mp hy).2 (Finset.mem_filter.mp hx).2 e
  · refine ⟨kept.image point, Finset.image_subset_image (Finset.subset_univ _), ?_, ?_⟩
    · intro y x hy hx k he
      obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
      rcases (square_difference_iff a b).mp ⟨k, he⟩ with h | h
      · rw [h]
      · exact (hkept a ha b hb h).elim
    · rw [Finset.card_image_of_injective _ point_injective, hsize]

/-- Move the seven nonzero binary addresses one place right at both origins. -/
@[expose] public def repairBit (x : Label) : ℤ :=
  if x.val % 27 ≠ 0 ∧ coord x 0 ≤ 1 ∧ coord x 1 ≤ 1 ∧ coord x 2 ≤ 1 then 1 else 0

@[expose] public def repairedPoint (x : Label) : ℤ := point x + repairBit x

/-- The labels whose physical position changes under a proposed repair. -/
@[expose] public def changedLabels (f : Label → ℤ) : Finset Label :=
  Finset.univ.filter fun x ↦ f x ≠ point x

public theorem repair_size :
    (∀ x : Label, repairBit x = 0 ∨ repairBit x = 1) ∧
      (changedLabels repairedPoint).card = 14 := by
  decide +kernel

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem repairCheck : ∀ x y : Label,
    (let d := repairedPoint y - repairedPoint x; Int.sqrt d * Int.sqrt d = d) ↔ x = y := by
  decide +kernel

/-- An integer square (including zero) occurs only on an equal pair of labels. -/
public theorem repaired_square_iff (x y : Label) :
    (∃ k : ℤ, repairedPoint y - repairedPoint x = k ^ 2) ↔ x = y := by
  rw [← repairCheck x y, ← Int.exists_mul_self]
  simp only [pow_two, eq_comm]

/-- All 54 physical points survive and their actual integer differences are safe. -/
public theorem full_repair :
    (Finset.univ.image repairedPoint).card = 54 ∧
      AvoidsSquares (Finset.univ.image repairedPoint : Set ℤ) := by
  have hinj : Function.Injective repairedPoint := fun x y h ↦
    (repaired_square_iff x y).mp ⟨0, by simp [h]⟩
  constructor
  · simp [Finset.card_image_of_injective _ hinj]
  · intro y x hy hx k he
    obtain ⟨b, _, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hx
    rw [(repaired_square_iff a b).mp ⟨k, he⟩]

/-- The original capacity of 40 forces at least 14 changes even when arbitrary
integer displacements are permitted. The bound is attained by the binary rule. -/
public theorem minimum_changes {f : Label → ℤ}
    (hf : AvoidsSquares (Finset.univ.image f : Set ℤ)) :
    14 ≤ (changedLabels f).card := by
  let fixed := Finset.univ.filter fun x : Label ↦ f x = point x
  have hsub : fixed.image point ⊆ points := Finset.image_subset_image (Finset.subset_univ _)
  have hsafe : fixed.image point ⊆ Finset.univ.image f := by
    intro z hz
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hz
    exact Finset.mem_image.mpr ⟨i, Finset.mem_univ _, (Finset.mem_filter.mp hi).2⟩
  have hle := capacity_exact.1 _ hsub (fun _ _ hx hy ↦ hf (hsafe hx) (hsafe hy))
  rw [Finset.card_image_of_injective _ point_injective] at hle
  have hsum := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset Label))
    (fun x ↦ f x = point x)
  change fixed.card + (changedLabels f).card = _ at hsum
  have hall : (Finset.univ : Finset Label).card = 54 := by simp
  omega

/-- The first square strictly above a prime gives a positive nonsquare gap.
The loss is at most twice the floor square root plus one. -/
public theorem prime_successor_square_gap {p : ℕ} (hp : p.Prime) (hlarge : 7 ≤ p) :
    let r := p.sqrt + 1
    let d := r ^ 2 - p
    0 < d ∧ d ≤ 2 * p.sqrt + 1 ∧ p + d = r ^ 2 ∧ ∀ k : ℤ, (d : ℤ) ≠ k ^ 2 := by
  let r := p.sqrt + 1
  let d := r ^ 2 - p
  change 0 < d ∧ d ≤ 2 * p.sqrt + 1 ∧ p + d = r ^ 2 ∧ _
  have hp_lt : p < r ^ 2 := Nat.lt_succ_sqrt' p
  have heq : p + d = r ^ 2 := by dsimp [d]; omega
  have hfloor := Nat.sqrt_le' p
  have hgap : d ≤ 2 * p.sqrt + 1 := by dsimp [r] at heq; nlinarith
  have hnarrow : 2 * p.sqrt + 1 < p := by
    by_cases hsmall : p.sqrt ≤ 2
    · omega
    · have hm := Nat.mul_le_mul_right p.sqrt (by omega : 3 ≤ p.sqrt)
      nlinarith
  refine ⟨by omega, hgap, heq, ?_⟩
  change ∀ k : ℤ, (d : ℤ) ≠ k ^ 2
  intro k hk
  let a := k.natAbs
  have ha : d = a ^ 2 := by
    have hz := congrArg Int.natAbs hk
    simpa [a, pow_two, Int.natAbs_mul] using hz
  have har : a < r := Nat.mul_self_lt_mul_self_iff.mp (by
    simpa [pow_two] using (show a ^ 2 < r ^ 2 by omega))
  have hfac : p = (r + a) * (r - a) := by rw [← sq_tsub_sq]; omega
  have hr : 2 ≤ r := by
    have := Nat.sqrt_pos.mpr (by omega : 0 < p)
    dsimp [r]
    omega
  have hsmall : r + a < p := by dsimp [r] at har ⊢; omega
  exact (Nat.prime_def_lt'.mp hp).2 (r + a) (by omega) hsmall ⟨r - a, hfac⟩

/-- A common translation cannot save both complete copies of this two-point
seed at the prescribed prime spacing: the upper copy of d and the lower copy
of 0 give exactly the square from the preceding theorem. -/
public theorem prime_two_point_obstruction {p : ℕ} (hp : p.Prime) (hlarge : 7 ≤ p) :
    let d : ℕ := (p.sqrt + 1) ^ 2 - p
    let E := ({0, (d : ℤ)} : Set ℤ)
    AvoidsSquares E ∧ ∀ t : ℤ, ¬ AvoidsSquares
      (((fun x : ℤ ↦ t + x) '' E) ∪ ((fun x : ℤ ↦ t + p + x) '' E)) := by
  let d : ℕ := (p.sqrt + 1) ^ 2 - p
  let E := ({0, (d : ℤ)} : Set ℤ)
  obtain ⟨hd, _, heq, hns⟩ := prime_successor_square_gap hp hlarge
  change 0 < d at hd
  change p + d = (p.sqrt + 1) ^ 2 at heq
  change ∀ k : ℤ, (d : ℤ) ≠ k ^ 2 at hns
  have hd' : 0 < (d : ℤ) := by exact_mod_cast hd
  change AvoidsSquares E ∧ _
  constructor
  · intro x y hx hy k he
    simp only [E, Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
    · rfl
    · nlinarith [sq_nonneg k]
    · exact (hns k (by simpa using he)).elim
    · rfl
  · intro t hav
    let U := ((fun x : ℤ ↦ t + x) '' E) ∪ ((fun x : ℤ ↦ t + p + x) '' E)
    have hl : t + 0 ∈ U := Or.inl ⟨0, by simp [E], rfl⟩
    have hr : t + p + (d : ℤ) ∈ U := Or.inr ⟨(d : ℤ), by simp [E], rfl⟩
    have heq' : (p : ℤ) + d = ((p.sqrt : ℤ) + 1) ^ 2 := by exact_mod_cast heq
    have := hav hr hl ((p.sqrt : ℤ) + 1) (by linarith only [heq'])
    omega

end MathlibResearch.HiddenSquareDirections

#print axioms MathlibResearch.HiddenSquareDirections.diagonal_box_capacity
#print axioms MathlibResearch.HiddenSquareDirections.period_values
#print axioms MathlibResearch.HiddenSquareDirections.square_difference_iff
#print axioms MathlibResearch.HiddenSquareDirections.points_card
#print axioms MathlibResearch.HiddenSquareDirections.face_avoids
#print axioms MathlibResearch.HiddenSquareDirections.face_card
#print axioms MathlibResearch.HiddenSquareDirections.square_edge_count
#print axioms MathlibResearch.HiddenSquareDirections.capacity_exact
#print axioms MathlibResearch.HiddenSquareDirections.repair_size
#print axioms MathlibResearch.HiddenSquareDirections.full_repair
#print axioms MathlibResearch.HiddenSquareDirections.minimum_changes
#print axioms MathlibResearch.HiddenSquareDirections.prime_successor_square_gap
#print axioms MathlibResearch.HiddenSquareDirections.prime_two_point_obstruction
