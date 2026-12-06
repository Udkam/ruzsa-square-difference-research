module

public import MathlibResearch.Extremal
public import Mathlib.Algebra.Order.Floor.Div
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- Both signs of each positive ordinary nonsquare below the low-digit width
are quadratic nonresidues modulo the proposed radix. -/
@[expose] public def RejectsShortSignedNonsquares (P : ℤ) (M : ℕ) : Prop :=
  ∀ d : ℤ, 0 < d → d < M → (∀ z : ℤ, d ≠ z ^ 2) →
    ∀ r : ℤ, (¬ P ∣ r ^ 2 - d) ∧ (¬ P ∣ r ^ 2 + d)

/-- Testing short signed nonsquares is equivalent to separating every
square-difference-free alphabet of that width. Two-point alphabets suffice
for the converse, even when the modulus is not a square. -/
public theorem rejectsShortSignedNonsquares_iff {P : ℤ} {M : ℕ} :
    RejectsShortSignedNonsquares P M ↔
      ∀ B : Set ℤ, B ⊆ Set.Ico 0 (M : ℤ) → AvoidsSquares B → SeparatedMod P B := by
  constructor
  · intro h B hi hB x y hx hy r hr
    obtain ⟨hx₀, hx₁⟩ := hi hx
    obtain ⟨hy₀, hy₁⟩ := hi hy
    rcases lt_trichotomy x y with hlt | heq | hgt
    · have hn (s : ℤ) : y - x ≠ s ^ 2 := fun e ↦ hlt.ne' (hB hy hx s e)
      have hd := (h (y - x) (by omega) (by omega) hn r).2
      exact (hd (by rwa [show r ^ 2 + (y - x) = r ^ 2 - (x - y) by omega])).elim
    · exact heq
    · have hn (s : ℤ) : x - y ≠ s ^ 2 := fun e ↦ hgt.ne' (hB hx hy s e)
      exact ((h (x - y) (by omega) (by omega) hn r).1 hr).elim
  · intro h d hpos hlt hn r
    have hi : ({0, d} : Set ℤ) ⊆ Set.Ico 0 (M : ℤ) := by
      intro x hx
      rcases (Set.mem_insert_iff.mp hx) with rfl | hx
      · exact ⟨le_refl _, by omega⟩
      · rw [Set.mem_singleton_iff] at hx
        exact hx ▸ ⟨hpos.le, hlt⟩
    have hsep := h _ hi (pair_avoids hpos hn)
    have hz : (0 : ℤ) ∈ ({0, d} : Set ℤ) := by simp
    have hd : d ∈ ({0, d} : Set ℤ) := by simp
    constructor
    · intro he
      exact hpos.ne' (hsep hd hz r (by simpa using he))
    · intro he
      exact hpos.ne (hsep hz hd r (by simpa using he))

/-- A single modulus valid for all low alphabets transfers the full extremal
size at M to every high-digit width L. -/
public theorem universal_square_radix_growth {q M : ℕ} (hMP : M < q ^ 2)
    (hfilter : RejectsShortSignedNonsquares ((q : ℤ) ^ 2) M) (L : ℕ) :
    D M * D L ≤ D (q ^ 2 * L) := by
  have hzero : D 0 = 0 := Nat.eq_zero_of_le_zero (by
    simpa using D_le_of_interval_cover (N := 0) (k := 0) (Y := 0) (by decide))
  by_cases hM : M = 0
  · simp [hM, hzero]
  rcases Nat.eq_zero_or_pos L with rfl | hL
  · simp [hzero]
  have hq : 2 ≤ q := by
    by_contra! h
    have hsmall : q = 0 ∨ q = 1 := by omega
    rcases hsmall with rfl | rfl <;> simp_all
  obtain ⟨B, hi, hs, hc⟩ := exists_extremizer M
  have hsep := rejectsShortSignedNonsquares_iff.mp hfilter (B : Set ℤ) hi hs
  have hi' : (B : Set ℤ) ⊆ Set.Ico 0 ((q : ℤ) ^ 2) :=
    fun _ hx ↦ ⟨(hi hx).1, (hi hx).2.trans (by exact_mod_cast hMP)⟩
  have hr : RanksSquareDifferences ((q : ℤ) ^ 2) (fun _ ↦ 0) B :=
    fun _ hx _ hy hne r hd ↦ (hne (hsep hx hy r hd)).elim
  simpa [hc] using ranked_growth (H := 1) hq hL hi' hr (by simp)

/-- Divisibility alone excludes all positive offsets whose negatives are
quadratic nonresidues modulo P, for every pair of scaled integers. -/
public theorem scaled_sub_ne_square_add {P s : ℤ} (hreject : ∀ r : ℤ, ¬ P ∣ r ^ 2 + s)
    (u v r : ℤ) : P * u - P * v ≠ r ^ 2 + s := by
  intro he
  exact hreject r ⟨u - v, by linear_combination -he⟩

/-- Scaling a square-difference-free set by q² preserves its zero-offset
property and simultaneously excludes every positive offset through H when
the corresponding negative residues are nonsquares. -/
public theorem scaled_avoids_square_band {q : ℤ} (hq : 2 ≤ q) {H : ℕ}
    (hreject : ∀ s : ℤ, 1 ≤ s → s ≤ H → ∀ r : ℤ, ¬ q ^ 2 ∣ r ^ 2 + s)
    {A : Set ℤ} (hA : AvoidsSquares A) {u v : ℤ} (hu : u ∈ A) (hv : v ∈ A)
    {r s : ℤ} (hs₀ : 0 ≤ s) (hsH : s ≤ H) (he : q ^ 2 * u - q ^ 2 * v = r ^ 2 + s) :
    u = v := by
  by_cases hs : s = 0
  · have hz : SeparatedMod (q ^ 2) ({0} : Set ℤ) :=
      fun _ _ hx hy _ _ ↦ (Set.mem_singleton_iff.mp hx).trans (Set.mem_singleton_iff.mp hy).symm
    have hmem (x : ℤ) (hx : x ∈ A) : q ^ 2 * x ∈ blocks (q ^ 2) {0} A :=
      ⟨0, by simp, x, hx, by simp⟩
    have heq := blocks_avoid_of_separated hq hz hA (hmem u hu) (hmem v hv) r (by simpa [hs] using he)
    exact mul_left_cancel₀ (pow_ne_zero 2 (by omega : q ≠ 0)) heq
  · exact (scaled_sub_ne_square_add (hreject s (by omega) hsH) u v r he).elim

/-- Differences in the union of the integer bands [r²,r²+H] are forbidden,
with r a positive integer. -/
@[expose] public def AvoidsSquareBand (H : ℕ) (A : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ A → y ∈ A → ∀ r s : ℤ, 1 ≤ r → 0 ≤ s → s ≤ H → x - y = r ^ 2 + s → x = y

private noncomputable def bandCandidates (H N : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (Finset.Ico (0 : ℤ) N).powerset.filter (fun A ↦ AvoidsSquareBand H (A : Set ℤ))

private theorem mem_bandCandidates {A : Finset ℤ} {H N : ℕ} :
    A ∈ bandCandidates H N ↔ (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧ AvoidsSquareBand H (A : Set ℤ) := by
  classical
  simp only [bandCandidates, Finset.mem_filter, Finset.mem_powerset]
  exact and_congr_left fun _ ↦ ⟨fun h _ hx ↦ Finset.mem_Ico.mp (h hx),
    fun h _ hx ↦ Finset.mem_Ico.mpr (h hx)⟩

/-- Largest cardinality of a set avoiding the one-sided square band in [0,N). -/
public noncomputable def DOneSided (H N : ℕ) : ℕ := (bandCandidates H N).sup Finset.card

public theorem isGreatest_oneSided_card (H N : ℕ) :
    IsGreatest {m : ℕ | ∃ A : Finset ℤ, (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧
      AvoidsSquareBand H (A : Set ℤ) ∧ A.card = m} (DOneSided H N) := by
  constructor
  · have hne : (bandCandidates H N).Nonempty :=
      ⟨∅, mem_bandCandidates.mpr ⟨by simp, by intro _ _ hx; simp at hx⟩⟩
    obtain ⟨A, ha, hc⟩ := Finset.exists_mem_eq_sup _ hne Finset.card
    exact ⟨A, (mem_bandCandidates.mp ha).1, (mem_bandCandidates.mp ha).2, hc.symm⟩
  · rintro _ ⟨A, hi, hs, rfl⟩
    exact Finset.le_sup (f := Finset.card) (mem_bandCandidates.mpr ⟨hi, hs⟩)

public theorem DOneSided_le_D (H N : ℕ) : DOneSided H N ≤ D N := by
  obtain ⟨A, hi, hs, hc⟩ := (isGreatest_oneSided_card H N).1
  rw [← hc]
  apply card_le_D hi
  intro x y hx hy r he
  by_cases hr : r = 0
  · simpa [hr, sub_eq_zero] using he
  · exact hs hx hy |r| 0 (by have := abs_pos.mpr hr; omega) le_rfl
      (by positivity) (by simpa only [sq_abs, add_zero] using he)

/-- In-place extraction from any square-difference-free set. One residue class
preserves at least a fraction 1/P of the points and excludes the full band. -/
public theorem exists_oneSided_fibre {P H : ℕ} (hP : 0 < P)
    (hreject : ∀ s : ℤ, 1 ≤ s → s ≤ H → ∀ r : ℤ, ¬ (P : ℤ) ∣ r ^ 2 + s)
    {A : Finset ℤ} (hA : AvoidsSquares (A : Set ℤ)) :
    ∃ t ∈ Finset.Ico (0 : ℤ) P, let F := A.filter (fun x ↦ x % (P : ℤ) = t)
      AvoidsSquareBand H (F : Set ℤ) ∧ A.card ≤ P * F.card := by
  have hp : 0 < (P : ℤ) := by exact_mod_cast hP
  let R := Finset.Ico (0 : ℤ) P
  let F (t : ℤ) := A.filter (fun x ↦ x % (P : ℤ) = t)
  obtain ⟨t, ht, hmax⟩ := Finset.exists_max_image R (fun t ↦ (F t).card)
    ⟨0, Finset.mem_Ico.mpr ⟨le_rfl, hp⟩⟩
  refine ⟨t, ht, ?_, ?_⟩
  · intro x y hx hy r s _hr hs₀ hsH he
    obtain ⟨hxA, hxmod⟩ := Finset.mem_filter.mp hx
    obtain ⟨hyA, hymod⟩ := Finset.mem_filter.mp hy
    by_cases hs : s = 0
    · exact hA hxA hyA r (by simpa [hs] using he)
    · have hmod : y ≡ x [ZMOD (P : ℤ)] := hymod.trans hxmod.symm
      exact (hreject s (by omega) hsH r (he ▸ Int.modEq_iff_dvd.mp hmod)).elim
  · calc
      A.card = ∑ i ∈ R, (F i).card :=
        Finset.card_eq_sum_card_fiberwise (f := fun x : ℤ ↦ x % (P : ℤ))
          (fun x _ ↦ Finset.mem_Ico.mpr ⟨Int.emod_nonneg x hp.ne', Int.emod_lt_of_pos x hp⟩)
      _ ≤ ∑ _i ∈ R, (F t).card := Finset.sum_le_sum fun i hi ↦ hmax i hi
      _ = P * (F t).card := by simp [R]

/-- The thickened extremum loses at most a factor P, for every N and every
positive modulus P excluding the negatives of the positive offsets. -/
public theorem D_le_modulus_mul_DOneSided {P H : ℕ} (hP : 0 < P)
    (hreject : ∀ s : ℤ, 1 ≤ s → s ≤ H → ∀ r : ℤ, ¬ (P : ℤ) ∣ r ^ 2 + s) (N : ℕ) :
    D N ≤ P * DOneSided H N := by
  obtain ⟨A, hi, hs, hc⟩ := exists_extremizer N
  obtain ⟨t, _, hband, hcount⟩ := exists_oneSided_fibre hP hreject hs
  rw [← hc]
  apply hcount.trans (Nat.mul_le_mul_left P ?_)
  exact (isGreatest_oneSided_card H N).2 ⟨_, fun _ hx ↦ hi (Finset.mem_filter.mp hx).1, hband, rfl⟩

/-- The zero residue class in [0,N) accommodates exactly ceil(N/q²) indices.
An extremizer on that interval gives a second lower bound for the thickened extremum. -/
public theorem D_ceil_le_DOneSided {q H : ℕ} (hq : 2 ≤ q)
    (hreject : ∀ s : ℤ, 1 ≤ s → s ≤ H → ∀ r : ℤ, ¬ (q : ℤ) ^ 2 ∣ r ^ 2 + s) (N : ℕ) :
    D (N ⌈/⌉ q ^ 2) ≤ DOneSided H N := by
  have hq' : 2 ≤ (q : ℤ) := by exact_mod_cast hq
  have hp : 0 < q ^ 2 := pow_pos (by omega) 2
  have hp' : 0 < (q : ℤ) ^ 2 := by exact_mod_cast hp
  obtain ⟨A, hi, hs, hc⟩ := exists_extremizer (N ⌈/⌉ q ^ 2)
  let f : ℤ ↪ ℤ := ⟨fun x ↦ (q : ℤ) ^ 2 * x, mul_right_injective₀ hp'.ne'⟩
  have himage : ((A.map f : Finset ℤ) : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) := by
    intro x hx
    obtain ⟨u, hu, rfl⟩ := Finset.mem_map.mp hx
    obtain ⟨hu₀, hu₁⟩ := hi hu
    have hun := Int.toNat_of_nonneg hu₀
    have ht : u.toNat < N ⌈/⌉ q ^ 2 := by exact_mod_cast (hun ▸ hu₁ : (u.toNat : ℤ) < _)
    have hstrict : q ^ 2 * u.toNat < N := by
      by_contra! h
      exact ht.not_ge ((ceilDiv_le_iff_le_mul hp).mpr h)
    refine ⟨mul_nonneg hp'.le hu₀, ?_⟩
    change (q : ℤ) ^ 2 * u < N
    simpa only [Nat.cast_mul, Nat.cast_pow, hun] using
      (show (↑(q ^ 2 * u.toNat) : ℤ) < N by exact_mod_cast hstrict)
  have hband : AvoidsSquareBand H (A.map f : Set ℤ) := by
    intro x y hx hy r s _hr hs₀ hsH he
    obtain ⟨u, hu, rfl⟩ := Finset.mem_map.mp hx
    obtain ⟨v, hv, rfl⟩ := Finset.mem_map.mp hy
    exact congrArg f (scaled_avoids_square_band hq' hreject hs hu hv hs₀ hsH he)
  exact (isGreatest_oneSided_card H N).2 ⟨A.map f, himage, hband, by simpa using hc⟩

end MathlibResearch.SquareBlocks
