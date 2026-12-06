module

public import MathlibResearch.GrowthExponent
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Forbid exactly the nonzero squares whose roots are multiples of d. -/
@[expose] public def AvoidsMultipleRoots (d : ℤ) (A : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ A → y ∈ A → ∀ z : ℤ, x - y = (d*z)^2 → x = y

/-- Divisible-root avoidance is exactly ordinary square avoidance on each fibre. -/
public theorem avoidsMultipleRoots_iff_fibres {A : Set ℤ} {d : ℤ} (hd : d ≠ 0) :
    AvoidsMultipleRoots d A ↔
      ∀ r : ℤ, AvoidsSquares ((fun t : ℤ ↦ r+d^2*t) ⁻¹' A) := by
  constructor
  · intro h r x y hx hy z he
    have eq := h hx hy z (show (r+d^2*x)-(r+d^2*y)=(d*z)^2 by linear_combination d^2*he)
    exact mul_left_cancel₀ (pow_ne_zero 2 hd) (add_left_cancel eq)
  · intro h x y hx hy z he
    have eq : y + d^2 * z^2 = x := by linear_combination -he
    have hx' : z^2 ∈ (fun t : ℤ ↦ y+d^2*t) ⁻¹' A := by
      change y + d^2 * z^2 ∈ A
      rwa [eq]
    have hy' : (0:ℤ) ∈ (fun t : ℤ ↦ y+d^2*t) ⁻¹' A := by simpa using hy
    have hz := h y hx' hy' z (sub_zero _)
    simpa [hz] using eq.symm

/-- A square-step affine preimage preserves avoidance of genuine integer square differences. -/
public theorem avoidsSquares_squareStep_preimage {A : Set ℤ} (hs : AvoidsSquares A)
    {q : ℤ} (hq : q ≠ 0) (r : ℤ) :
    AvoidsSquares ((fun t : ℤ ↦ r+q^2*t) ⁻¹' A) := by
  intro x y hx hy z he
  have h := hs hx hy (q*z) (show (r+q^2*x)-(r+q^2*y)=(q*z)^2 by linear_combination q^2*he)
  exact mul_left_cancel₀ (pow_ne_zero 2 hq) (add_left_cancel h)

/-- For 0 < H and r < H, the number of available indices of residue r inside [0,N). -/
@[expose] public def residueLength (N H r : ℕ) : ℕ :=
  N / H + if r < N % H then 1 else 0

private theorem index_lt_residueLength {N H r : ℕ} (hH : 0 < H) {t : ℤ}
    (h : (r : ℤ)+H*t < N) : t < (residueLength N H r : ℤ) := by
  have hH' : 0 < (H : ℤ) := by exact_mod_cast hH
  have hsplit : ((N%H : ℕ) : ℤ)+(H : ℤ)*((N/H : ℕ) : ℤ) = N := by
    exact_mod_cast Nat.mod_add_div N H
  have hrem : ((N%H : ℕ) : ℤ) < H := by exact_mod_cast Nat.mod_lt N hH
  unfold residueLength
  split_ifs with hr
  · simp only [Nat.cast_add, Nat.cast_one]
    by_contra! ht
    have hm := mul_le_mul_of_nonneg_left ht hH'.le
    nlinarith
  · simp only [Nat.add_zero]
    by_contra! ht
    have hm := mul_le_mul_of_nonneg_left ht hH'.le
    have hsmall : ((N%H : ℕ) : ℤ) ≤ r := by exact_mod_cast Nat.le_of_not_gt hr
    omega

/-- The precise upper bound on the r-th square-step fibre. The first N % q² residues
have one extra available index; all other fibres have exactly floor(N/q²) indices. -/
public theorem card_fibre_le_of_avoidsMultipleRoots {A : Finset ℤ} {q N r : ℕ}
    (hq : 0 < q) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (hs : AvoidsMultipleRoots (q : ℤ) (A : Set ℤ)) :
    (A.filter (fun x ↦ x % ((q : ℤ)^2) = (r : ℤ))).card ≤ D (residueLength N (q^2) r) := by
  let H : ℤ := (q : ℤ)^2
  have hq' : 0 < (q : ℤ) := by exact_mod_cast hq
  have hH : 0 < H := sq_pos_of_pos hq'
  let F := A.filter (fun x ↦ x%H = (r : ℤ))
  let Q := F.image (fun x ↦ x/H)
  have repr {x : ℤ} (hx : x ∈ F) : (r : ℤ)+H*(x/H) = x :=
    (Finset.mem_filter.mp hx).2 ▸ Int.emod_add_mul_ediv x H
  have hcard : Q.card = F.card := by
    apply Finset.card_image_of_injOn
    intro x hx y hy he
    change x/H = y/H at he
    rw [← repr hx, he, repr hy]
  change F.card ≤ _
  rw [← hcard]
  apply card_le_D
  · intro w hw
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨hl,hu⟩ := hi (Finset.mem_filter.mp hx).1
    refine ⟨Int.ediv_nonneg hl hH.le, index_lt_residueLength (pow_pos hq _) ?_⟩
    rw [Nat.cast_pow]
    exact (repr hx).trans_lt hu
  · intro w z hw hz s he
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp hz
    apply (avoidsMultipleRoots_iff_fibres hq'.ne').mp hs r _ _ s he
    · change (r : ℤ)+H*(x/H) ∈ A
      rw [repr hx]
      exact (Finset.mem_filter.mp hx).1
    · change (r : ℤ)+H*(y/H) ∈ A
      rw [repr hy]
      exact (Finset.mem_filter.mp hy).1

public theorem card_squareStep_fibre_le {A : Finset ℤ} {q N r : ℕ}
    (hq : 0 < q) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (A : Set ℤ)) :
    (A.filter (fun x ↦ x % ((q : ℤ)^2) = (r : ℤ))).card ≤ D (residueLength N (q^2) r) :=
  card_fibre_le_of_avoidsMultipleRoots hq hi (fun _ _ hx hy z ↦ hs hx hy (q*z))

/-- Summing the available extremal set sizes over all square-step fibres. -/
public theorem card_le_sum_D_of_avoidsMultipleRoots {A : Finset ℤ} {q N : ℕ}
    (hq : 0 < q) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (hs : AvoidsMultipleRoots (q : ℤ) (A : Set ℤ)) :
    A.card ≤ ∑ r ∈ Finset.range (q^2), D (residueLength N (q^2) r) := by
  let rem := fun x : ℤ ↦ (x % (q : ℤ)^2).toNat
  have hp : 0 < (q : ℤ)^2 := by positivity
  have cover : A.filter (fun x ↦ rem x ∈ Finset.range (q^2)) = A := by
    apply Finset.filter_true_of_mem
    intro x _
    apply Finset.mem_range.mpr
    have h := Int.emod_lt_of_pos x hp
    exact_mod_cast (show (rem x : ℤ) < (q : ℤ)^2 by
      simpa [rem, Int.toNat_of_nonneg (Int.emod_nonneg x hp.ne')] using h)
  rw [← cover, ← Finset.sum_card_fiberwise_eq_card_filter]
  apply Finset.sum_le_sum
  intro r _
  apply (Finset.card_le_card ?_).trans (card_fibre_le_of_avoidsMultipleRoots (r := r) hq hi hs)
  intro x hx
  obtain ⟨hA,he⟩ := Finset.mem_filter.mp hx
  refine Finset.mem_filter.mpr ⟨hA, ?_⟩
  exact (Int.toNat_of_nonneg (Int.emod_nonneg x hp.ne')).symm.trans (congrArg Nat.cast he)

/-- At an exact multiple of the square step, every residue fibre has at most D(M) points. -/
public theorem card_squareStep_fibre_le_multiple {A : Finset ℤ} {q M r : ℕ}
    (hq : 0 < q) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (((q^2*M : ℕ) : ℤ)))
    (hs : AvoidsSquares (A : Set ℤ)) :
    (A.filter (fun x ↦ x % ((q : ℤ)^2) = (r : ℤ))).card ≤ D M := by
  simpa [residueLength, Nat.mul_div_cancel_left _ (pow_pos hq 2)] using
    card_squareStep_fibre_le (r := r) hq hi hs

/-- Any specified collection of residue classes can hold at most D(M) points per class. -/
public theorem card_squareStep_residues_le_multiple {A : Finset ℤ} {q M : ℕ}
    (hq : 0 < q) (hi : (A : Set ℤ) ⊆ Set.Ico 0 (((q^2*M : ℕ) : ℤ)))
    (hs : AvoidsSquares (A : Set ℤ)) (R : Finset ℕ) :
    (A.filter (fun x ↦ (x % ((q : ℤ)^2)).toNat ∈ R)).card ≤ R.card * D M := by
  let rem := fun x : ℤ ↦ (x % ((q : ℤ)^2)).toNat
  have hq' : 0 < (q : ℤ) := by exact_mod_cast hq
  have hf (r : ℕ) : (A.filter (fun x ↦ rem x = r)).card ≤ D M := by
    apply (Finset.card_le_card ?_).trans (card_squareStep_fibre_le_multiple (r := r) hq hi hs)
    intro x hx
    obtain ⟨hA,he⟩ := Finset.mem_filter.mp hx
    refine Finset.mem_filter.mpr ⟨hA,?_⟩
    exact (Int.toNat_of_nonneg (Int.emod_nonneg x (pow_ne_zero 2 hq'.ne'))).symm.trans
      (congrArg Nat.cast he)
  calc
    _ = ∑ r ∈ R, (A.filter (fun x ↦ rem x = r)).card :=
      (Finset.sum_card_fiberwise_eq_card_filter A R rem).symm
    _ ≤ ∑ _r ∈ R, D M := Finset.sum_le_sum fun r _ ↦ hf r
    _ = _ := by simp

/-- Count all pairs of a point of a square-difference-free set and a window index.
If all possible window starts lie in `H`, each start supports at most `D L` pairs. -/
public theorem card_mul_window_le_of_squareStep {A H : Finset ℤ} {L : ℕ} {q : ℤ}
    (hq : q ≠ 0) (hs : AvoidsSquares (A : Set ℤ))
    (hH : ∀ x ∈ A, ∀ j ∈ Finset.Ico (0 : ℤ) L, x - q^2*j ∈ H) :
    A.card * L ≤ H.card * D L := by
  let J := Finset.Ico (0 : ℤ) L
  let pairs := A ×ˢ J
  let start := fun v : ℤ × ℤ ↦ v.1 - q^2*v.2
  have hf (y : ℤ) : (pairs.filter (fun v ↦ start v = y)).card ≤ D L := by
    let idx := J.filter (fun j ↦ y + q^2*j ∈ A)
    have lift {v : ℤ × ℤ} (hv : start v = y) : y + q^2*v.2 = v.1 := by
      change v.1 - q^2*v.2 = y at hv
      omega
    apply (Finset.card_le_card_of_injOn (t := idx) Prod.snd ?_ ?_).trans
    · apply card_le_D
      · exact fun _ hj ↦ Finset.mem_Ico.mp (Finset.mem_filter.mp hj).1
      · exact fun _ _ hx hz ↦ avoidsSquares_squareStep_preimage hs hq y
          (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hz).2
    · intro v hv
      obtain ⟨hp, he⟩ := Finset.mem_filter.mp hv
      obtain ⟨ha, hj⟩ := Finset.mem_product.mp hp
      exact Finset.mem_filter.mpr ⟨hj, lift he ▸ ha⟩
    · intro v hv w hw he
      apply Prod.ext _ he
      rw [← lift (Finset.mem_filter.mp hv).2, ← lift (Finset.mem_filter.mp hw).2, he]
  have cover : pairs.filter (fun v ↦ start v ∈ H) = pairs := by
    apply Finset.filter_true_of_mem
    exact fun v hv ↦ hH v.1 (Finset.mem_product.mp hv).1 v.2 (Finset.mem_product.mp hv).2
  calc
    A.card * L = pairs.card := by simp [pairs, J]
    _ = ∑ y ∈ H, (pairs.filter (fun v ↦ start v = y)).card := by
      rw [Finset.sum_card_fiberwise_eq_card_filter, cover]
    _ ≤ ∑ _y ∈ H, D L := Finset.sum_le_sum fun y _ ↦ hf y
    _ = H.card * D L := by simp

/-- All five lifts of the two residues 0 and 2 modulo five. -/
@[expose] public def base25Digits : Finset ℤ := {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}

private theorem checked25 : ∀ x ∈ base25Digits, ∀ y ∈ base25Digits, ∀ k : ZMod 25,
    k^2 = (x : ZMod 25)-(y : ZMod 25) → x=y := by decide +kernel

public theorem base25Digits_separated : SeparatedMod 25 (base25Digits : Set ℤ) := by
  intro x y hx hy k hk
  apply checked25 x hx y hy (k : ZMod 25)
  have hh := (ZMod.intCast_zmod_eq_zero_iff_dvd (k^2-(x-y)) 25).mpr hk
  simpa [sub_eq_zero] using hh

/-- This ten-digit alphabet amplifies every starting interval, including M=0. -/
public theorem transfer25 (M : ℕ) : 10 * D M ≤ D (25*M) := by
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · have h : D 0 = 0 := Nat.eq_zero_of_le_zero (D_le_length 0)
    simp [h]
  have hi : (base25Digits : Set ℤ) ⊆ Set.Ico 0 ((5 : ℤ)^2) := by
    intro x hx
    change x ∈ base25Digits at hx
    simp only [base25Digits, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  have hrank : RanksSquareDifferences ((5 : ℤ)^2) (fun _ ↦ 0) base25Digits := by
    intro x hx y hy hn k hk
    exact (hn (base25Digits_separated hx hy k hk)).elim
  have ht := ranked_growth (q := 5) (H := 1) (by decide) hM hi hrank (fun _ _ ↦ by decide)
  have hcard : base25Digits.card = 10 := by decide
  simpa [hcard] using ht

/-- In a genuine extremizer at 25*M, t chosen residue classes modulo 25
contain at most a fraction t/10 of all points. -/
public theorem extremizer_mod25_concentration {A : Finset ℤ} {M : ℕ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 (((25*M : ℕ) : ℤ))) (hs : AvoidsSquares (A : Set ℤ))
    (hcard : A.card = D (25*M)) (R : Finset ℕ) :
    10 * (A.filter (fun x ↦ (x % 25).toNat ∈ R)).card ≤ R.card * A.card := by
  have h := card_squareStep_residues_le_multiple (q := 5) (M := M) (by decide) hi hs R
  calc
    _ ≤ 10*(R.card * D M) := Nat.mul_le_mul_left _ h
    _ = R.card*(10 * D M) := by ring
    _ ≤ R.card*A.card := Nat.mul_le_mul_left _ (hcard ▸ transfer25 M)

end MathlibResearch.SquareBlocks
