module

public import MathlibResearch.GrowthExponent
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.MovingCutoffEquivalence

open MathlibResearch.SquareBlocks
open Set Filter
open scoped Topology BigOperators

/-- A difference `d` triggers the inclusive `5`-adic moving cutoff `H` if `d = 25 ^ j * u`
for some `j ≥ 0` and integer `u ≥ H` with `u % 5 ∈ {1, 4}` (unit square modulo `5`). -/
@[expose] public def ForbidsFiveCutoff (H : ℕ) (d : ℤ) : Prop :=
  ∃ j : ℕ, ∃ u : ℤ, (H : ℤ) ≤ u ∧ (u % 5 = 1 ∨ u % 5 = 4) ∧ d = (25 : ℤ) ^ j * u

/-- A set `A ⊆ ℤ` obeys the `5`-adic moving cutoff `H` if it avoids nonzero integer square
differences and avoids all cutoff differences `25 ^ j * u` (`u ≥ H`, `u % 5 ∈ {1, 4}`). -/
@[expose] public def AvoidsFiveCutoff (H : ℕ) (A : Set ℤ) : Prop :=
  AvoidsSquares A ∧ ∀ ⦃x y⦄, x ∈ A → y ∈ A → ¬ ForbidsFiveCutoff H (y - x)

private noncomputable def cutoffCandidates (N H : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (Finset.Ico (0 : ℤ) N).powerset.filter (fun A ↦ AvoidsFiveCutoff H (A : Set ℤ))

private theorem mem_cutoffCandidates {N H : ℕ} {A : Finset ℤ} :
    A ∈ cutoffCandidates N H ↔
      (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧ AvoidsFiveCutoff H (A : Set ℤ) := by
  classical
  simp only [cutoffCandidates, Finset.mem_filter, Finset.mem_powerset]
  exact and_congr_left fun _ ↦ ⟨fun h _ hx ↦ Finset.mem_Ico.mp (h hx),
    fun h _ hx ↦ Finset.mem_Ico.mpr (h hx)⟩

/-- Extremal cardinality `C_5(N, H)` on `[0, N)` under the `5`-adic moving cutoff `H`. -/
public noncomputable def C5 (N H : ℕ) : ℕ :=
  (cutoffCandidates N H).sup Finset.card

/-- At `H = 1`, `F5 N := C5 N 1` is the exact `5`-adic local square-difference avoidance
extremal function `F_{5}(N)` on `[0, N)`. -/
@[expose] public noncomputable def F5 (N : ℕ) : ℕ := C5 N 1

public theorem exists_C5_extremizer (N H : ℕ) :
    ∃ A : Finset ℤ, (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧
      AvoidsFiveCutoff H (A : Set ℤ) ∧ A.card = C5 N H := by
  have hne : (cutoffCandidates N H).Nonempty := by
    refine ⟨∅, mem_cutoffCandidates.mpr ⟨by simp, ⟨?_, ?_⟩⟩⟩
    · intro _ _ hx; simp at hx
    · intro _ _ hx; simp at hx
  obtain ⟨A, ha, hc⟩ := Finset.exists_mem_eq_sup _ hne Finset.card
  exact ⟨A, (mem_cutoffCandidates.mp ha).1, (mem_cutoffCandidates.mp ha).2, hc.symm⟩

public theorem card_le_C5 {N H : ℕ} {A : Finset ℤ}
    (ha : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsFiveCutoff H (A : Set ℤ)) :
    A.card ≤ C5 N H :=
  Finset.le_sup (f := Finset.card) (mem_cutoffCandidates.mpr ⟨ha, hs⟩)

public theorem C5_mono_left {H : ℕ} : Monotone (fun N ↦ C5 N H) := by
  intro n m hnm
  change C5 n H ≤ C5 m H
  obtain ⟨A, hA, hs, hcard⟩ := exists_C5_extremizer n H
  rw [← hcard]
  exact card_le_C5 (fun _ hx ↦ ⟨(hA hx).1, (hA hx).2.trans_le (by exact_mod_cast hnm)⟩) hs

public theorem C5_le_D (N H : ℕ) : C5 N H ≤ D N := by
  obtain ⟨A, hA, hs, hcard⟩ := exists_C5_extremizer N H
  rw [← hcard]
  exact card_le_D hA hs.1

public theorem one_le_C5 {N H : ℕ} (hN : 0 < N) (hH : 1 ≤ H) : 1 ≤ C5 N H := by
  let A : Finset ℤ := {0}
  have hsub : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) := by
    intro x hx
    have : x = 0 := by simpa [A] using hx
    subst x
    exact ⟨le_rfl, by exact_mod_cast hN⟩
  have hav : AvoidsFiveCutoff H (A : Set ℤ) := by
    refine ⟨?_, ?_⟩
    · intro x y hx hy _ _; simp [A] at hx hy; omega
    · intro x y hx hy ⟨j, u, hu, _, hd⟩
      simp [A] at hx hy
      subst x; subst y
      have hpow : (1 : ℤ) ≤ (25 : ℤ) ^ j := one_le_pow₀ (by norm_num)
      have hpos : (0 : ℤ) < (25 : ℤ) ^ j * u := mul_pos (by linarith) (by omega)
      linarith
  simpa [A] using card_le_C5 hsub hav

/-- On `[0, H)`, all differences are `< H`, so the cutoff condition is vacuous and `C5 H H = D H`. -/
public theorem C5_self_eq_D {H : ℕ} (hH : 1 ≤ H) : C5 H H = D H := by
  apply le_antisymm (C5_le_D H H)
  obtain ⟨A, hA, hs, hcard⟩ := exists_extremizer H
  rw [← hcard]
  apply card_le_C5 hA
  refine ⟨hs, ?_⟩
  intro x y hx hy ⟨j, u, hu, _, hd⟩
  have hx0 := hA hx
  have hy0 := hA hy
  have hpow : (1 : ℤ) ≤ (25 : ℤ) ^ j := one_le_pow₀ (by norm_num)
  have hu_pos : (0 : ℤ) < u := by omega
  have hge : (H : ℤ) ≤ (25 : ℤ) ^ j * u := by
    calc
      (H : ℤ) ≤ 1 * u := by simpa using hu
      _ ≤ (25 : ℤ) ^ j * u := mul_le_mul_of_nonneg_right hpow hu_pos.le
  linarith [hx0.1, hy0.2, hd, hge]

/-- The 5-cycle graph weight lemma checked exhaustively over all 32 5-bit occupancy masks:
isolated occupied vertices contribute 5 and occupied vertices with an occupied neighbor
at distance `±1 mod 5` contribute 2; the total never exceeds 10. -/
private def cycleWeightMask (m : Fin 32) (i : Fin 5) : ℕ :=
  if m.val.testBit i.val then
    if m.val.testBit ((i.val + 1) % 5) || m.val.testBit ((i.val + 4) % 5) then 2 else 5
  else 0

private theorem sum_cycleWeightMask_le_ten :
    ∀ m : Fin 32, (Finset.univ.sum fun i : Fin 5 ↦ cycleWeightMask m i) ≤ 10 := by
  decide

private def tenRows : Finset ℤ := {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}

private theorem tenRows_mod_five_ball :
    ∀ r₁ ∈ tenRows, ∀ r₂ ∈ tenRows,
      (r₂ - r₁) % 5 = 0 ∨ (r₂ - r₁) % 5 = 2 ∨ (r₂ - r₁) % 5 = 3 := by
  decide

private theorem tenRows_mod_five {r₁ r₂ : ℤ} (h₁ : r₁ ∈ tenRows) (h₂ : r₂ ∈ tenRows) :
    (r₂ - r₁) % 5 = 0 ∨ (r₂ - r₁) % 5 = 2 ∨ (r₂ - r₁) % 5 = 3 :=
  tenRows_mod_five_ball r₁ h₁ r₂ h₂

private theorem sq_mod_five (k : ℤ) :
    k ^ 2 % 5 = 0 ∨ k ^ 2 % 5 = 1 ∨ k ^ 2 % 5 = 4 := by
  have h5 : 0 ≤ k % 5 ∧ k % 5 < 5 := ⟨Int.emod_nonneg k (by decide), Int.emod_lt_of_pos k (by decide)⟩
  have hsq : k ^ 2 % 5 = (k % 5) * (k % 5) % 5 := by
    rw [sq, Int.mul_emod]
  have hcases : k % 5 = 0 ∨ k % 5 = 1 ∨ k % 5 = 2 ∨ k % 5 = 3 ∨ k % 5 = 4 := by omega
  rcases hcases with h | h | h | h | h <;> simp [hsq, h]

private theorem five_dvd_of_sq_mod_five {k : ℤ} (h : k ^ 2 % 5 = 0) : (5 : ℤ) ∣ k := by
  have h5 : 0 ≤ k % 5 ∧ k % 5 < 5 := ⟨Int.emod_nonneg k (by decide), Int.emod_lt_of_pos k (by decide)⟩
  have hsq : k ^ 2 % 5 = (k % 5) * (k % 5) % 5 := by rw [sq, Int.mul_emod]
  rw [hsq] at h
  have hcases : k % 5 = 0 ∨ k % 5 = 1 ∨ k % 5 = 2 ∨ k % 5 = 3 ∨ k % 5 = 4 := by omega
  rcases hcases with hr | hr | hr | hr | hr <;> simp_all [Int.dvd_iff_emod_eq_zero]

/-- Exact recursion `C_5(25 * N, H) = 10 * C_5(N, H)` for all `1 ≤ H ≤ N`. -/
public theorem C5_mul_25 {N H : ℕ} (hH : 1 ≤ H) (hHN : H ≤ N) :
    C5 (25 * N) H = 10 * C5 N H := by
  classical
  apply le_antisymm
  · -- Upper bound via residue classes modulo 5 and the 5-cycle weight lemma
    obtain ⟨A, hA, hAv, hcard⟩ := exists_C5_extremizer (25 * N) H
    rw [← hcard]
    let cls (i : Fin 5) : Finset ℤ := A.filter (fun x ↦ x % 5 = (i.val : ℤ))
    have hpart : A.card = ∑ i : Fin 5, (cls i).card := by
      have hbi : A = Finset.univ.biUnion cls := by
        ext x
        simp only [Finset.mem_biUnion, Finset.mem_univ, true_and, cls, Finset.mem_filter]
        constructor
        · intro hx
          have hm0 : 0 ≤ x % 5 := Int.emod_nonneg x (by decide)
          have hm1 : x % 5 < 5 := Int.emod_lt_of_pos x (by decide)
          refine ⟨⟨(x % 5).toNat, by omega⟩, hx, ?_⟩
          simp only
          omega
        · rintro ⟨_, hx, _⟩; exact hx
      conv_lhs => rw [hbi]
      rw [Finset.card_biUnion]
      intro i _ j _ hij
      change Disjoint (cls i) (cls j)
      rw [Finset.disjoint_left]
      intro x hxi hxj
      simp only [cls, Finset.mem_filter] at hxi hxj
      apply hij
      ext
      omega
    -- Bound 1: every mod-5 class has cardinality ≤ 5 * C5 N H by splitting mod 25
    have hbound5 : ∀ i : Fin 5, (cls i).card ≤ 5 * C5 N H := by
      intro i
      let sub (s : Fin 5) : Finset ℤ := (cls i).filter (fun x ↦ x % 25 = (i.val + 5 * s.val : ℤ))
      have hsub_union : cls i = Finset.univ.biUnion sub := by
        ext x
        simp only [Finset.mem_biUnion, Finset.mem_univ, true_and, sub, cls, Finset.mem_filter]
        constructor
        · rintro ⟨hxA, hx5⟩
          have hm0 : 0 ≤ x % 25 := Int.emod_nonneg x (by decide)
          have hm1 : x % 25 < 25 := Int.emod_lt_of_pos x (by decide)
          let q := ((x % 25) / 5).toNat
          refine ⟨⟨q, by omega⟩, ⟨hxA, hx5⟩, ?_⟩
          simp only [q]
          omega
        · rintro ⟨_, hxi, _⟩; exact hxi
      have hdisj : Set.PairwiseDisjoint ((Finset.univ : Finset (Fin 5)) : Set (Fin 5)) sub := by
        intro s₁ _ s₂ _ hs
        change Disjoint (sub s₁) (sub s₂)
        rw [Finset.disjoint_left]
        intro x hx1 hx2
        simp only [sub, Finset.mem_filter] at hx1 hx2
        apply hs
        ext
        omega
      have hsub_le : ∀ s : Fin 5, (sub s).card ≤ C5 N H := by
        intro s
        let Qset : Finset ℤ := (sub s).image (fun x ↦ x / 25)
        have hcard_eq : (sub s).card = Qset.card := by
          symm
          apply Finset.card_image_of_injOn
          intro x hx y hy hxy
          simp only [Finset.mem_coe, sub, Finset.mem_filter] at hx hy
          have hx_div := Int.emod_add_mul_ediv x 25
          have hy_div := Int.emod_add_mul_ediv y 25
          dsimp at hxy
          rw [hxy] at hx_div
          linarith [hx.2, hy.2, hx_div, hy_div]
        rw [hcard_eq]
        apply card_le_C5
        · intro q hq
          rcases Finset.mem_image.mp hq with ⟨x, hx, rfl⟩
          simp only [sub, cls, Finset.mem_filter] at hx
          have hxIco := hA hx.1.1
          refine ⟨Int.ediv_nonneg hxIco.1 (by norm_num), ?_⟩
          apply (Int.ediv_lt_iff_lt_mul (by norm_num)).mpr
          have hcast : ((25 * N : ℕ) : ℤ) = (N : ℤ) * 25 := by push_cast; ring
          linarith [hxIco.2, hcast]
        · refine ⟨?_, ?_⟩
          · intro q₁ q₂ hq₁ hq₂ k hk
            rcases Finset.mem_image.mp hq₁ with ⟨x₁, hx₁, rfl⟩
            rcases Finset.mem_image.mp hq₂ with ⟨x₂, hx₂, rfl⟩
            simp only [sub, Finset.mem_filter] at hx₁ hx₂
            have hx₁_div := Int.emod_add_mul_ediv x₁ 25
            have hx₂_div := Int.emod_add_mul_ediv x₂ 25
            have hdiff25 : x₁ - x₂ = (5 * k) ^ 2 := by
              have : x₁ - x₂ = 25 * (x₁ / 25 - x₂ / 25) := by linarith [hx₁.2, hx₂.2, hx₁_div, hx₂_div]
              rw [this, hk]; ring
            have heq := hAv.1 (by exact (Finset.mem_filter.mp hx₁.1).1)
              (by exact (Finset.mem_filter.mp hx₂.1).1) (5 * k) hdiff25
            rw [heq]
          · intro q₁ q₂ hq₁ hq₂ ⟨j, u, hu, humod, hd⟩
            rcases Finset.mem_image.mp hq₁ with ⟨x₁, hx₁, rfl⟩
            rcases Finset.mem_image.mp hq₂ with ⟨x₂, hx₂, rfl⟩
            simp only [sub, Finset.mem_filter] at hx₁ hx₂
            have hx₁_div := Int.emod_add_mul_ediv x₁ 25
            have hx₂_div := Int.emod_add_mul_ediv x₂ 25
            apply hAv.2 (by exact (Finset.mem_filter.mp hx₁.1).1)
              (by exact (Finset.mem_filter.mp hx₂.1).1)
            refine ⟨j + 1, u, hu, humod, ?_⟩
            have : x₂ - x₁ = 25 * (x₂ / 25 - x₁ / 25) := by linarith [hx₁.2, hx₂.2, hx₁_div, hx₂_div]
            rw [this, hd, pow_succ']
            ring
      rw [hsub_union, Finset.card_biUnion hdisj]
      calc
        ∑ s : Fin 5, (sub s).card ≤ ∑ _s : Fin 5, C5 N H :=
          Finset.sum_le_sum fun s _ ↦ hsub_le s
        _ = 5 * C5 N H := by simp
    -- Bound 2: any class with an occupied adjacent class mod 5 has cardinality ≤ 2 * C5 N H
    have hbound2 : ∀ i j : Fin 5,
        (j.val = (i.val + 1) % 5 ∨ j.val = (i.val + 4) % 5) → (cls j).Nonempty →
        (cls i).card ≤ 2 * C5 N H := by
      intro i j hij ⟨y₀, hy₀⟩
      have hy₀A : y₀ ∈ A := (Finset.mem_filter.mp hy₀).1
      have hy₀5 : y₀ % 5 = (j.val : ℤ) := (Finset.mem_filter.mp hy₀).2
      have hi_lt : i.val < 5 := i.isLt
      have hj_lt : j.val < 5 := j.isLt
      have hdist : ∀ x ∈ cls i, y₀ - (H : ℤ) < x ∧ x < y₀ + (H : ℤ) := by
        intro x hx
        have hxA : x ∈ A := (Finset.mem_filter.mp hx).1
        have hx5 : x % 5 = (i.val : ℤ) := (Finset.mem_filter.mp hx).2
        have hmod_pos : (x - y₀) % 5 = 1 ∨ (x - y₀) % 5 = 4 := by omega
        have hmod_neg : (y₀ - x) % 5 = 1 ∨ (y₀ - x) % 5 = 4 := by omega
        constructor
        · by_contra hle
          apply hAv.2 hxA hy₀A
          refine ⟨0, y₀ - x, by linarith, hmod_neg, by simp⟩
        · by_contra hge
          apply hAv.2 hy₀A hxA
          refine ⟨0, x - y₀, by linarith, hmod_pos, by simp⟩
      let leftPart : Finset ℤ := (cls i).filter (fun x ↦ x < y₀)
      let rightPart : Finset ℤ := (cls i).filter (fun x ↦ y₀ ≤ x)
      have hsplit : (cls i).card = leftPart.card + rightPart.card := by
        rw [← Finset.card_union_of_disjoint]
        · congr 1
          ext x
          simp only [leftPart, rightPart, Finset.mem_union, Finset.mem_filter]
          exact ⟨fun hx ↦ if h : x < y₀ then Or.inl ⟨hx, h⟩ else Or.inr ⟨hx, le_of_not_gt h⟩,
            fun h ↦ h.elim And.left And.left⟩
        · rw [Finset.disjoint_left]; intro x hx1 hx2
          simp only [leftPart, rightPart, Finset.mem_filter] at hx1 hx2; omega
      have hleft_le : leftPart.card ≤ D H := by
        let shL : Finset ℤ := leftPart.image (fun x ↦ x - (y₀ - (H : ℤ) + 1))
        have hcL : leftPart.card = shL.card := by
          symm; apply Finset.card_image_of_injOn; intro a _ b _ h; dsimp at h; linarith
        rw [hcL]
        apply card_le_D
        · intro z hz
          rcases Finset.mem_image.mp hz with ⟨x, hx, rfl⟩
          simp only [leftPart, Finset.mem_filter] at hx
          have hbd := hdist x hx.1
          exact ⟨by omega, by omega⟩
        · intro z₁ z₂ hz₁ hz₂ k hk
          rcases Finset.mem_image.mp hz₁ with ⟨x₁, hx₁, rfl⟩
          rcases Finset.mem_image.mp hz₂ with ⟨x₂, hx₂, rfl⟩
          simp only [leftPart, cls, Finset.mem_filter] at hx₁ hx₂
          have heq := hAv.1 hx₁.1.1 hx₂.1.1 k (by linarith)
          linarith
      have hright_le : rightPart.card ≤ D H := by
        let shR : Finset ℤ := rightPart.image (fun x ↦ x - y₀)
        have hcR : rightPart.card = shR.card := by
          symm; apply Finset.card_image_of_injOn; intro a _ b _ h; dsimp at h; linarith
        rw [hcR]
        apply card_le_D
        · intro z hz
          rcases Finset.mem_image.mp hz with ⟨x, hx, rfl⟩
          simp only [rightPart, Finset.mem_filter] at hx
          have hbd := hdist x hx.1
          exact ⟨by omega, by omega⟩
        · intro z₁ z₂ hz₁ hz₂ k hk
          rcases Finset.mem_image.mp hz₁ with ⟨x₁, hx₁, rfl⟩
          rcases Finset.mem_image.mp hz₂ with ⟨x₂, hx₂, rfl⟩
          simp only [rightPart, cls, Finset.mem_filter] at hx₁ hx₂
          have heq := hAv.1 hx₁.1.1 hx₂.1.1 k (by linarith)
          linarith
      have hD_le : D H ≤ C5 N H := by
        rw [← C5_self_eq_D hH]
        exact C5_mono_left hHN
      omega
    -- Combine via cycleWeightMask
    let b0 : ℕ := if (cls 0).Nonempty then 1 else 0
    let b1 : ℕ := if (cls 1).Nonempty then 2 else 0
    let b2 : ℕ := if (cls 2).Nonempty then 4 else 0
    let b3 : ℕ := if (cls 3).Nonempty then 8 else 0
    let b4 : ℕ := if (cls 4).Nonempty then 16 else 0
    have hb_lt : b0 + b1 + b2 + b3 + b4 < 32 := by
      have h0 : b0 ≤ 1 := by dsimp [b0]; split_ifs <;> decide
      have h1 : b1 ≤ 2 := by dsimp [b1]; split_ifs <;> decide
      have h2 : b2 ≤ 4 := by dsimp [b2]; split_ifs <;> decide
      have h3 : b3 ≤ 8 := by dsimp [b3]; split_ifs <;> decide
      have h4 : b4 ≤ 16 := by dsimp [b4]; split_ifs <;> decide
      omega
    let mask : Fin 32 := ⟨b0 + b1 + b2 + b3 + b4, hb_lt⟩
    have hbit : ∀ i : Fin 5, mask.val.testBit i.val = decide (cls i).Nonempty := by
      intro i
      have hi5 : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by
        rcases i with ⟨v, hv⟩
        have hcases : v = 0 ∨ v = 1 ∨ v = 2 ∨ v = 3 ∨ v = 4 := by omega
        rcases hcases with rfl | rfl | rfl | rfl | rfl
        · exact Or.inl rfl
        · exact Or.inr (Or.inl rfl)
        · exact Or.inr (Or.inr (Or.inl rfl))
        · exact Or.inr (Or.inr (Or.inr (Or.inl rfl)))
        · exact Or.inr (Or.inr (Or.inr (Or.inr rfl)))
      rcases hi5 with rfl | rfl | rfl | rfl | rfl <;>
        by_cases h0 : (cls 0).Nonempty <;>
        by_cases h1 : (cls 1).Nonempty <;>
        by_cases h2 : (cls 2).Nonempty <;>
        by_cases h3 : (cls 3).Nonempty <;>
        by_cases h4 : (cls 4).Nonempty <;>
        simp [mask, b0, b1, b2, b3, b4, h0, h1, h2, h3, h4] <;> decide
    have hpt : ∀ i : Fin 5, (cls i).card ≤ cycleWeightMask mask i * C5 N H := by
      intro i
      unfold cycleWeightMask
      let j1 : Fin 5 := ⟨(i.val + 1) % 5, Nat.mod_lt _ (by decide)⟩
      let j4 : Fin 5 := ⟨(i.val + 4) % 5, Nat.mod_lt _ (by decide)⟩
      have hb1 : mask.val.testBit ((i.val + 1) % 5) = decide (cls j1).Nonempty := hbit j1
      have hb4 : mask.val.testBit ((i.val + 4) % 5) = decide (cls j4).Nonempty := hbit j4
      rw [hbit i, hb1, hb4]
      by_cases hi : (cls i).Nonempty
      · by_cases hadj1 : (cls j1).Nonempty
        · simp only [hi, hadj1, decide_true, Bool.true_or, ↓reduceIte]
          exact hbound2 i j1 (Or.inl rfl) hadj1
        · by_cases hadj4 : (cls j4).Nonempty
          · simp only [hi, hadj1, hadj4, decide_true, decide_false, Bool.false_or, ↓reduceIte]
            exact hbound2 i j4 (Or.inr rfl) hadj4
          · simp only [hi, hadj1, hadj4, decide_true, decide_false, Bool.or_self,
              Bool.false_eq_true, ↓reduceIte]
            exact hbound5 i
      · simp only [hi, decide_false, Bool.false_eq_true, ↓reduceIte, zero_mul]
        have hemp : cls i = ∅ := Finset.not_nonempty_iff_eq_empty.mp hi
        simp [hemp]
    rw [hpart]
    calc
      ∑ i : Fin 5, (cls i).card
          ≤ ∑ i : Fin 5, cycleWeightMask mask i * C5 N H := Finset.sum_le_sum fun i _ ↦ hpt i
      _ = (∑ i : Fin 5, cycleWeightMask mask i) * C5 N H := (Finset.sum_mul _ _ _).symm
      _ ≤ 10 * C5 N H := Nat.mul_le_mul_right _ (sum_cycleWeightMask_le_ten mask)
  · -- Lower bound: place an extremizer of C5 N H on each of the 10 rows with r % 5 ∈ {0, 2}
    obtain ⟨B, hB, hBv, hBcard⟩ := exists_C5_extremizer N H
    rw [← hBcard]
    let Lset : Finset ℤ := (tenRows ×ˢ B).image (fun p ↦ p.1 + 25 * p.2)
    have hten_bounds : ∀ r ∈ tenRows, 0 ≤ r ∧ r < 25 := by decide
    have hLcard : Lset.card = 10 * B.card := by
      have hinj : Set.InjOn (fun p : ℤ × ℤ ↦ p.1 + 25 * p.2)
          ((tenRows ×ˢ B : Finset (ℤ × ℤ)) : Set (ℤ × ℤ)) := by
        rintro ⟨r₁, b₁⟩ hp₁ ⟨r₂, b₂⟩ hp₂ heq
        simp only [Finset.mem_coe, Finset.mem_product] at hp₁ hp₂
        dsimp at heq
        obtain ⟨hr₁0, hr₁1⟩ := hten_bounds r₁ hp₁.1
        obtain ⟨hr₂0, hr₂1⟩ := hten_bounds r₂ hp₂.1
        ext <;> omega
      have h10 : tenRows.card = 10 := by decide
      rw [Finset.card_image_of_injOn hinj, Finset.card_product, h10]
    rw [← hLcard]
    apply card_le_C5
    · intro z hz
      rcases Finset.mem_image.mp hz with ⟨⟨r, b⟩, hp, rfl⟩
      simp only [Finset.mem_product] at hp
      obtain ⟨hr0, hr1⟩ := hten_bounds r hp.1
      obtain ⟨hb0, hb1⟩ := Set.mem_Ico.mp (hB hp.2)
      refine ⟨by linarith, ?_⟩
      have hcast : ((25 * N : ℕ) : ℤ) = 25 * (N : ℤ) := by push_cast; ring
      linarith
    · refine ⟨?_, ?_⟩
      · intro z₁ z₂ hz₁ hz₂ k hk
        rcases Finset.mem_image.mp hz₁ with ⟨⟨r₁, b₁⟩, hp₁, rfl⟩
        rcases Finset.mem_image.mp hz₂ with ⟨⟨r₂, b₂⟩, hp₂, rfl⟩
        simp only [Finset.mem_product] at hp₁ hp₂
        obtain ⟨hr₁0, hr₁1⟩ := hten_bounds r₁ hp₁.1
        obtain ⟨hr₂0, hr₂1⟩ := hten_bounds r₂ hp₂.1
        have hrmod := tenRows_mod_five hp₂.1 hp₁.1
        have hkmod := sq_mod_five k
        have hdiff_mod : ((r₁ + 25 * b₁) - (r₂ + 25 * b₂)) % 5 = (r₁ - r₂) % 5 := by omega
        have hk5_zero : k ^ 2 % 5 = 0 := by
          rw [hk] at hdiff_mod
          rcases hrmod with h0 | h2 | h3 <;> rcases hkmod with hk0 | hk1 | hk4 <;> omega
        obtain ⟨k', rfl⟩ := five_dvd_of_sq_mod_five hk5_zero
        have hr_eq : r₁ = r₂ := by
          have : (r₁ + 25 * b₁) - (r₂ + 25 * b₂) = 25 * k' ^ 2 := by linear_combination hk
          omega
        subst hr_eq
        have hb_sq : b₁ - b₂ = k' ^ 2 := by
          have : 25 * (b₁ - b₂) = 25 * k' ^ 2 := by linear_combination hk
          linarith
        have hb_eq := hBv.1 hp₁.2 hp₂.2 k' hb_sq
        rw [hb_eq]
      · intro z₁ z₂ hz₁ hz₂ ⟨j, u, hu, humod, hd⟩
        rcases Finset.mem_image.mp hz₁ with ⟨⟨r₁, b₁⟩, hp₁, rfl⟩
        rcases Finset.mem_image.mp hz₂ with ⟨⟨r₂, b₂⟩, hp₂, rfl⟩
        simp only [Finset.mem_product] at hp₁ hp₂
        obtain ⟨hr₁0, hr₁1⟩ := hten_bounds r₁ hp₁.1
        obtain ⟨hr₂0, hr₂1⟩ := hten_bounds r₂ hp₂.1
        rcases j with _ | j
        · simp only [pow_zero, one_mul] at hd
          have hrmod := tenRows_mod_five hp₁.1 hp₂.1
          have hdiff_mod : ((r₂ + 25 * b₂) - (r₁ + 25 * b₁)) % 5 = (r₂ - r₁) % 5 := by omega
          rw [hd] at hdiff_mod
          rcases hrmod with h0 | h2 | h3 <;> rcases humod with hu1 | hu4 <;> omega
        · rw [pow_succ'] at hd
          set K : ℤ := (25 : ℤ) ^ j * u
          have hmul25 : r₂ - r₁ = 25 * (K - (b₂ - b₁)) := by linarith
          have hk0 : K - (b₂ - b₁) = 0 := by nlinarith
          have hr_eq : r₁ = r₂ := by
            rw [hk0, mul_zero] at hmul25
            linarith
          subst hr_eq
          apply hBv.2 hp₁.2 hp₂.2
          refine ⟨j, u, hu, humod, ?_⟩
          linarith

/-- Iterated recursion `C_5(25 ^ m * H, H) = 10 ^ m * D(H)` for all `m ≥ 0` and `H ≥ 1`. -/
public theorem C5_pow_25_mul {H : ℕ} (hH : 1 ≤ H) (m : ℕ) :
    C5 (25 ^ m * H) H = 10 ^ m * D H := by
  induction m with
  | zero => simp [C5_self_eq_D hH]
  | succ m ih =>
      have hle : H ≤ 25 ^ m * H := by
        have hp : 1 ≤ 25 ^ m := Nat.one_le_pow m 25 (by decide)
        exact Nat.le_mul_of_pos_left H hp
      calc
        C5 (25 ^ (m + 1) * H) H = C5 (25 * (25 ^ m * H)) H := by rw [pow_succ', mul_assoc]
        _ = 10 * C5 (25 ^ m * H) H := C5_mul_25 hH hle
        _ = 10 * (10 ^ m * D H) := by rw [ih]
        _ = 10 ^ (m + 1) * D H := by rw [pow_succ', mul_assoc]

/-- Exact value of the `5`-adic local avoidance function at powers of `25`: `F_5(25 ^ m) = 10 ^ m`. -/
public theorem F5_pow_25 (m : ℕ) : F5 (25 ^ m) = 10 ^ m := by
  have hD1 : D 1 = 1 := le_antisymm (D_le_length 1) (one_le_D (by decide))
  simpa [F5, hD1] using C5_pow_25_mul (by decide : 1 ≤ 1) m

/-- Two-sided sandwich inequality for `C_5(N, H)` across all scales `1 ≤ H ≤ N`:
`D(H) * 10 ^ ⌊log_{25}(N / H)⌋ ≤ C_5(N, H) ≤ 10 * D(H) * 10 ^ ⌊log_{25}(N / H)⌋`. -/
public theorem C5_sandwich {N H : ℕ} (hH : 1 ≤ H) (hHN : H ≤ N) :
    10 ^ Nat.log 25 (N / H) * D H ≤ C5 N H ∧
      C5 N H ≤ 10 * (10 ^ Nat.log 25 (N / H) * D H) := by
  set m := Nat.log 25 (N / H)
  have hdiv_pos : 0 < N / H := Nat.div_pos hHN hH
  have hlo_div : 25 ^ m ≤ N / H := Nat.pow_log_le_self 25 hdiv_pos.ne'
  have hhi_div : N / H < 25 ^ (m + 1) := Nat.lt_pow_succ_log_self (by decide) (N / H)
  have hlo_N : 25 ^ m * H ≤ N :=
    (Nat.mul_le_mul_right H hlo_div).trans (Nat.div_mul_le_self N H)
  have hhi_N : N ≤ 25 ^ (m + 1) * H := by
    have hlt : N < (N / H + 1) * H := by
      calc
        N = H * (N / H) + N % H := (Nat.div_add_mod N H).symm
        _ < H * (N / H) + H := Nat.add_lt_add_left (Nat.mod_lt N hH) _
        _ = (N / H + 1) * H := by ring
    exact le_of_lt (hlt.trans_le (Nat.mul_le_mul_right H hhi_div))
  constructor
  · rw [← C5_pow_25_mul hH m]
    exact C5_mono_left hlo_N
  · calc
      C5 N H ≤ C5 (25 ^ (m + 1) * H) H := C5_mono_left hhi_N
      _ = 10 ^ (m + 1) * D H := C5_pow_25_mul hH (m + 1)
      _ = 10 * (10 ^ m * D H) := by rw [pow_succ', mul_assoc]

/-- Asymptotic convergence of the `5`-adic local avoidance exponent:
`lim_{N → ∞} log F_5(N) / log N = log 10 / log 25`. -/
public theorem tendsto_log_F5_div_log :
    Tendsto (fun N : ℕ => Real.log (F5 N) / Real.log N)
      atTop (𝓝 (Real.log 10 / Real.log 25)) := by
  let k := Nat.log 25
  have hk : Tendsto k atTop atTop := by
    refine tendsto_atTop.mpr fun b ↦ ?_
    filter_upwards [eventually_ge_atTop (25 ^ b), eventually_ge_atTop 1] with N hN hp
    exact (Nat.le_log_iff_pow_le (by decide : 1 < 25) (by omega)).mpr hN
  have hkn : ∀ᶠ N in atTop, (k N : ℝ) ≠ 0 :=
    (hk.eventually_ge_atTop 1).mono fun N hn ↦ by exact_mod_cast (by omega : k N ≠ 0)
  have hsmall : Tendsto (fun N ↦ (1 : ℝ) / k N) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp hk)
  have hratio : Tendsto (fun N ↦ ((k N + 1 : ℕ) : ℝ) / k N) atTop (𝓝 1) := by
    have hsum := (tendsto_const_nhds (x := (1 : ℝ))).add hsmall
    apply (show Tendsto _ _ (𝓝 (1 : ℝ)) by simpa only [add_zero] using hsum).congr'
    filter_upwards [hkn] with N hN; push_cast; field_simp
  have hbracket : ∀ᶠ N : ℕ in atTop, 25 ^ k N ≤ N ∧ N ≤ 25 ^ (k N + 1) := by
    filter_upwards [eventually_ge_atTop 1] with N hN
    exact ⟨Nat.pow_log_le_self 25 (by omega), (Nat.lt_pow_succ_log_self (by decide) N).le⟩
  have hF_mono : ∀ {a b : ℕ}, 0 < a → a ≤ b → Real.log (F5 a) ≤ Real.log (F5 b) := by
    intro a b ha hab
    exact Real.log_le_log
      (by exact_mod_cast (one_le_C5 ha (by decide) : 0 < F5 a))
      (by exact_mod_cast C5_mono_left hab)
  have hnum : Tendsto (fun N : ℕ => Real.log (F5 N) / k N) atTop (𝓝 (Real.log 10)) := by
    have hhi_lim : Tendsto (fun N ↦ ((k N + 1 : ℕ) : ℝ) / k N * Real.log 10)
        atTop (𝓝 (Real.log 10)) := by
      simpa only [one_mul] using hratio.mul_const (Real.log 10)
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hhi_lim
    · filter_upwards [hbracket, hkn] with N hn hnk
      have hlo := hF_mono (by positivity) hn.1
      rw [F5_pow_25] at hlo
      have hpow : Real.log ((10 ^ k N : ℕ) : ℝ) = k N * Real.log 10 := by simp [Real.log_pow]
      rw [hpow] at hlo
      apply (le_div_iff₀ (lt_of_le_of_ne (by positivity) hnk.symm)).mpr
      linarith
    · filter_upwards [hbracket, eventually_ge_atTop 1] with N hn hN
      have hhi := hF_mono hN hn.2
      rw [F5_pow_25] at hhi
      have hpow : Real.log ((10 ^ (k N + 1) : ℕ) : ℝ) = ((k N + 1 : ℕ) : ℝ) * Real.log 10 := by
        simp [Real.log_pow]
      rw [hpow] at hhi
      rw [div_mul_eq_mul_div]
      exact div_le_div_of_nonneg_right hhi (by positivity)
  have hden : Tendsto (fun N : ℕ => Real.log N / k N) atTop (𝓝 (Real.log 25)) := by
    have hhi_lim : Tendsto (fun N ↦ ((k N + 1 : ℕ) : ℝ) / k N * Real.log 25)
        atTop (𝓝 (Real.log 25)) := by
      simpa only [one_mul] using hratio.mul_const (Real.log 25)
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hhi_lim
    · filter_upwards [hbracket, hkn] with N hn hnk
      have hlo := Real.log_le_log (by positivity : (0 : ℝ) < (25 ^ k N : ℕ))
        (by exact_mod_cast hn.1 : ((25 ^ k N : ℕ) : ℝ) ≤ N)
      have hpow : Real.log ((25 ^ k N : ℕ) : ℝ) = k N * Real.log 25 := by simp [Real.log_pow]
      rw [hpow] at hlo
      apply (le_div_iff₀ (lt_of_le_of_ne (by positivity) hnk.symm)).mpr
      linarith
    · filter_upwards [hbracket, eventually_ge_atTop 1] with N hn hN
      have hhi := Real.log_le_log (by exact_mod_cast hN : (0 : ℝ) < N)
        (by exact_mod_cast hn.2 : (N : ℝ) ≤ (25 ^ (k N + 1) : ℕ))
      have hpow : Real.log ((25 ^ (k N + 1) : ℕ) : ℝ) = ((k N + 1 : ℕ) : ℝ) * Real.log 25 := by
        simp [Real.log_pow]
      rw [hpow] at hhi
      rw [div_mul_eq_mul_div]
      exact div_le_div_of_nonneg_right hhi (by positivity)
  apply (hnum.div hden (ne_of_gt (Real.log_pos (by norm_num)))).congr'
  filter_upwards [hkn] with N hN
  exact div_div_div_cancel_right₀ hN ..

/-- Non-asymptotic logarithmic bridge inequality: for all `1 ≤ H ≤ N`,
`|log C_5(N, H) - ((log 10 / log 25) * (log N - log H) + log D(H))| ≤ log 10`. -/
public theorem log_C5_bridge_bounds {N H : ℕ} (hH : 1 ≤ H) (hHN : H ≤ N) :
    let τ₅ := Real.log 10 / Real.log 25
    τ₅ * (Real.log N - Real.log H) + Real.log (D H) - Real.log 10 ≤ Real.log (C5 N H) ∧
      Real.log (C5 N H) ≤ τ₅ * (Real.log N - Real.log H) + Real.log (D H) + Real.log 10 := by
  intro τ₅
  set m := Nat.log 25 (N / H)
  have hdiv_pos : 0 < N / H := Nat.div_pos hHN hH
  have hlo_N : 25 ^ m * H ≤ N :=
    (Nat.mul_le_mul_right H (Nat.pow_log_le_self 25 hdiv_pos.ne')).trans (Nat.div_mul_le_self N H)
  have hhi_N : N ≤ 25 ^ (m + 1) * H := by
    have hlt : N < (N / H + 1) * H := by
      calc
        N = H * (N / H) + N % H := (Nat.div_add_mod N H).symm
        _ < H * (N / H) + H := Nat.add_lt_add_left (Nat.mod_lt N hH) _
        _ = (N / H + 1) * H := by ring
    exact le_of_lt (hlt.trans_le
      (Nat.mul_le_mul_right H (Nat.lt_pow_succ_log_self (by decide) (N / H))))
  have hH_pos : (0 : ℝ) < H := by exact_mod_cast hH
  have hN_pos : (0 : ℝ) < N := by exact_mod_cast (hH.trans hHN)
  have hDH_pos : (0 : ℝ) < D H := by exact_mod_cast (one_le_D hH)
  have hC5_pos : (0 : ℝ) < C5 N H := by exact_mod_cast (one_le_C5 (hH.trans hHN) hH)
  have hlog25_pos : 0 < Real.log 25 := Real.log_pos (by norm_num)
  have hlog10_pos : 0 < Real.log 10 := Real.log_pos (by norm_num)
  have hm_hi : (m : ℝ) * Real.log 25 + Real.log H ≤ Real.log N := by
    have hle := Real.log_le_log (by positivity : (0 : ℝ) < ((25 ^ m * H : ℕ) : ℝ))
      (by exact_mod_cast hlo_N : ((25 ^ m * H : ℕ) : ℝ) ≤ N)
    rw [Nat.cast_mul, Real.log_mul (by positivity) hH_pos.ne', Nat.cast_pow, Real.log_pow] at hle
    simpa using hle
  have hm_lo : Real.log N ≤ ((m : ℝ) + 1) * Real.log 25 + Real.log H := by
    have hle := Real.log_le_log hN_pos
      (by exact_mod_cast hhi_N : (N : ℝ) ≤ ((25 ^ (m + 1) * H : ℕ) : ℝ))
    rw [Nat.cast_mul, Real.log_mul (by positivity) hH_pos.ne', Nat.cast_pow, Real.log_pow] at hle
    push_cast at hle
    linarith
  obtain ⟨hC_lo, hC_hi⟩ := C5_sandwich hH hHN
  have h10m_nat_pos : 0 < 10 ^ m := Nat.pos_of_ne_zero (by positivity)
  have hDH_nat_pos : 0 < D H := one_le_D hH
  have hprod_nat_pos : 0 < 10 ^ m * D H := Nat.mul_pos h10m_nat_pos hDH_nat_pos
  have hprod_real_pos : (0 : ℝ) < ((10 ^ m * D H : ℕ) : ℝ) := by exact_mod_cast hprod_nat_pos
  have h10m_real_ne : ((10 ^ m : ℕ) : ℝ) ≠ 0 := by exact_mod_cast h10m_nat_pos.ne'
  have hlogC_lo : (m : ℝ) * Real.log 10 + Real.log (D H) ≤ Real.log (C5 N H) := by
    have hle := Real.log_le_log hprod_real_pos
      (by exact_mod_cast hC_lo : ((10 ^ m * D H : ℕ) : ℝ) ≤ C5 N H)
    rw [Nat.cast_mul, Real.log_mul h10m_real_ne hDH_pos.ne', Nat.cast_pow, Real.log_pow] at hle
    simpa using hle
  have hlogC_hi : Real.log (C5 N H) ≤ Real.log 10 + ((m : ℝ) * Real.log 10 + Real.log (D H)) := by
    have hle := Real.log_le_log hC5_pos
      (by exact_mod_cast hC_hi : (C5 N H : ℝ) ≤ ((10 * (10 ^ m * D H) : ℕ) : ℝ))
    rw [Nat.cast_mul, Real.log_mul (by norm_num) hprod_real_pos.ne',
      Nat.cast_mul, Real.log_mul h10m_real_ne hDH_pos.ne', Nat.cast_pow, Real.log_pow] at hle
    simpa using hle
  have hm10_lo : τ₅ * (Real.log N - Real.log H) - Real.log 10 ≤ (m : ℝ) * Real.log 10 := by
    have h1 : Real.log N - Real.log H - Real.log 25 ≤ (m : ℝ) * Real.log 25 := by linarith
    have h2 : (Real.log N - Real.log H) / Real.log 25 - 1 ≤ (m : ℝ) := by
      rw [sub_le_iff_le_add, div_le_iff₀ hlog25_pos]
      linarith
    have h3 := mul_le_mul_of_nonneg_right h2 hlog10_pos.le
    dsimp [τ₅]
    linarith [show ((Real.log N - Real.log H) / Real.log 25 - 1) * Real.log 10 =
      (Real.log 10 / Real.log 25) * (Real.log N - Real.log H) - Real.log 10 by ring]
  have hm10_hi : (m : ℝ) * Real.log 10 ≤ τ₅ * (Real.log N - Real.log H) := by
    have h1 : (m : ℝ) ≤ (Real.log N - Real.log H) / Real.log 25 :=
      (le_div_iff₀ hlog25_pos).mpr (by linarith)
    have h2 := mul_le_mul_of_nonneg_right h1 hlog10_pos.le
    dsimp [τ₅]
    linarith [show (Real.log N - Real.log H) / Real.log 25 * Real.log 10 =
      (Real.log 10 / Real.log 25) * (Real.log N - Real.log H) by ring]
  exact ⟨by linarith, by linarith⟩

/-- Moving-cutoff equivalence theorem: along any cutoff schedule `H(N) → ∞` with `H(N) ≤ N`,
`log H(N) / log N → γ > 0`, and eventual right-inverse `g(M) → ∞` (`H(g(M)) = M`),
convergence of `log C_5(N, H(N)) / log N` is logically equivalent to Ruzsa's
`GrowthExponentExists` conjecture. -/
public theorem growthExponentExists_iff_C5_scale {H g : ℕ → ℕ} {γ : ℝ}
    (hγ : 0 < γ)
    (hH_top : Tendsto H atTop atTop)
    (hH_le : ∀ᶠ N in atTop, H N ≤ N)
    (hH_rate : Tendsto (fun N : ℕ => Real.log (H N) / Real.log N) atTop (𝓝 γ))
    (hg_top : Tendsto g atTop atTop)
    (hg_inv : ∀ᶠ M in atTop, H (g M) = M) :
    (∃ Lc : ℝ, Tendsto (fun N : ℕ => Real.log (C5 N (H N)) / Real.log N) atTop (𝓝 Lc)) ↔
      GrowthExponentExists := by
  set τ₅ := Real.log 10 / Real.log 25
  have hlogN_top : Tendsto (fun N : ℕ => Real.log N) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have herr : Tendsto (fun N : ℕ => Real.log 10 / Real.log N) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop hlogN_top
  have hev_N : ∀ᶠ N in atTop, 1 ≤ H N ∧ H N ≤ N ∧ 0 < Real.log N := by
    filter_upwards [hH_top.eventually_ge_atTop 1, hH_le, eventually_ge_atTop 2] with N h1 h2 hN2
    exact ⟨h1, h2, Real.log_pos (by exact_mod_cast hN2)⟩
  constructor
  · rintro ⟨Lc, hLc⟩
    let target := (Lc - τ₅ * (1 - γ)) / γ
    refine ⟨target, ?_⟩
    have hC_sub : Tendsto (fun M : ℕ => Real.log (C5 (g M) (H (g M))) / Real.log (g M))
        atTop (𝓝 Lc) := hLc.comp hg_top
    have hH_sub : Tendsto (fun M : ℕ => Real.log (H (g M)) / Real.log (g M))
        atTop (𝓝 γ) := hH_rate.comp hg_top
    have herr_sub : Tendsto (fun M : ℕ => Real.log 10 / Real.log (g M))
        atTop (𝓝 0) := herr.comp hg_top
    have hmain_lo : Tendsto (fun M : ℕ =>
        Real.log (C5 (g M) (H (g M))) / Real.log (g M) -
          τ₅ * (1 - Real.log (H (g M)) / Real.log (g M)) -
          Real.log 10 / Real.log (g M))
        atTop (𝓝 (Lc - τ₅ * (1 - γ))) := by
      simpa using (hC_sub.sub (tendsto_const_nhds.mul (tendsto_const_nhds.sub hH_sub))).sub herr_sub
    have hmain_hi : Tendsto (fun M : ℕ =>
        Real.log (C5 (g M) (H (g M))) / Real.log (g M) -
          τ₅ * (1 - Real.log (H (g M)) / Real.log (g M)) +
          Real.log 10 / Real.log (g M))
        atTop (𝓝 (Lc - τ₅ * (1 - γ))) := by
      simpa using (hC_sub.sub (tendsto_const_nhds.mul (tendsto_const_nhds.sub hH_sub))).add herr_sub
    have hD_over_g : Tendsto (fun M : ℕ => Real.log (D M) / Real.log (g M))
        atTop (𝓝 (Lc - τ₅ * (1 - γ))) := by
      apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hmain_lo hmain_hi
      · filter_upwards [hg_top.eventually hev_N, hg_inv] with M ⟨h1, h2, hlogpos⟩ hinv
        obtain ⟨blo, bhi⟩ := log_C5_bridge_bounds h1 h2
        rw [hinv] at blo bhi ⊢
        have hdiv := div_le_div_of_nonneg_right bhi hlogpos.le
        have hsplit : (τ₅ * (Real.log (g M) - Real.log M) + Real.log (D M) + Real.log 10) /
            Real.log (g M) =
            τ₅ * (1 - Real.log M / Real.log (g M)) +
              Real.log (D M) / Real.log (g M) + Real.log 10 / Real.log (g M) := by
          field_simp [hlogpos.ne']
        linarith
      · filter_upwards [hg_top.eventually hev_N, hg_inv] with M ⟨h1, h2, hlogpos⟩ hinv
        obtain ⟨blo, _⟩ := log_C5_bridge_bounds h1 h2
        rw [hinv] at blo ⊢
        have hdiv := div_le_div_of_nonneg_right blo hlogpos.le
        have hsplit : (τ₅ * (Real.log (g M) - Real.log M) + Real.log (D M) - Real.log 10) /
            Real.log (g M) =
            τ₅ * (1 - Real.log M / Real.log (g M)) +
              Real.log (D M) / Real.log (g M) - Real.log 10 / Real.log (g M) := by
          field_simp [hlogpos.ne']
        linarith
    have hM_over_g : Tendsto (fun M : ℕ => Real.log M / Real.log (g M)) atTop (𝓝 γ) := by
      apply hH_sub.congr'
      filter_upwards [hg_inv] with M hinv
      rw [hinv]
    apply (hD_over_g.div hM_over_g hγ.ne').congr'
    filter_upwards [hg_top.eventually hev_N, eventually_ge_atTop 2] with M ⟨_, _, hlogg⟩ hM2
    have hlogM : Real.log (M : ℝ) ≠ 0 := (Real.log_pos (by exact_mod_cast hM2)).ne'
    exact div_div_div_cancel_right₀ hlogg.ne' ..
  · rintro ⟨L, hL⟩
    refine ⟨τ₅ * (1 - γ) + L * γ, ?_⟩
    have hDH : Tendsto (fun N : ℕ => Real.log (D (H N)) / Real.log (H N)) atTop (𝓝 L) :=
      hL.comp hH_top
    have hprod : Tendsto (fun N : ℕ =>
        (Real.log (D (H N)) / Real.log (H N)) * (Real.log (H N) / Real.log N))
        atTop (𝓝 (L * γ)) := hDH.mul hH_rate
    have hlo_lim : Tendsto (fun N : ℕ =>
        τ₅ * (1 - Real.log (H N) / Real.log N) +
          (Real.log (D (H N)) / Real.log (H N)) * (Real.log (H N) / Real.log N) -
          Real.log 10 / Real.log N)
        atTop (𝓝 (τ₅ * (1 - γ) + L * γ)) := by
      simpa using ((tendsto_const_nhds.mul (tendsto_const_nhds.sub hH_rate)).add hprod).sub herr
    have hhi_lim : Tendsto (fun N : ℕ =>
        τ₅ * (1 - Real.log (H N) / Real.log N) +
          (Real.log (D (H N)) / Real.log (H N)) * (Real.log (H N) / Real.log N) +
          Real.log 10 / Real.log N)
        atTop (𝓝 (τ₅ * (1 - γ) + L * γ)) := by
      simpa using ((tendsto_const_nhds.mul (tendsto_const_nhds.sub hH_rate)).add hprod).add herr
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo_lim hhi_lim
    · filter_upwards [hev_N, hH_top.eventually_ge_atTop 2] with N ⟨h1, h2, hlogN⟩ hH2
      obtain ⟨blo, _⟩ := log_C5_bridge_bounds h1 h2
      have hlogH : Real.log (H N : ℝ) ≠ 0 := (Real.log_pos (by exact_mod_cast hH2)).ne'
      have hdiv := div_le_div_of_nonneg_right blo hlogN.le
      have hsplit : (τ₅ * (Real.log N - Real.log (H N)) + Real.log (D (H N)) - Real.log 10) /
          Real.log N =
          τ₅ * (1 - Real.log (H N) / Real.log N) +
            (Real.log (D (H N)) / Real.log (H N)) * (Real.log (H N) / Real.log N) -
            Real.log 10 / Real.log N := by
        field_simp [hlogN.ne', hlogH]
      linarith
    · filter_upwards [hev_N, hH_top.eventually_ge_atTop 2] with N ⟨h1, h2, hlogN⟩ hH2
      obtain ⟨_, bhi⟩ := log_C5_bridge_bounds h1 h2
      have hlogH : Real.log (H N : ℝ) ≠ 0 := (Real.log_pos (by exact_mod_cast hH2)).ne'
      have hdiv := div_le_div_of_nonneg_right bhi hlogN.le
      have hsplit : (τ₅ * (Real.log N - Real.log (H N)) + Real.log (D (H N)) + Real.log 10) /
          Real.log N =
          τ₅ * (1 - Real.log (H N) / Real.log N) +
            (Real.log (D (H N)) / Real.log (H N)) * (Real.log (H N) / Real.log N) +
            Real.log 10 / Real.log N := by
        field_simp [hlogN.ne', hlogH]
      linarith

/-- Explicit specialization at the square-root cutoff `H(N) = ⌊√N⌋`:
convergence of `log C_5(N, Nat.sqrt N) / log N` is equivalent to `GrowthExponentExists`. -/
public theorem growthExponentExists_iff_C5_sqrt :
    (∃ Lc : ℝ, Tendsto (fun N : ℕ => Real.log (C5 N (Nat.sqrt N)) / Real.log N) atTop (𝓝 Lc)) ↔
      GrowthExponentExists := by
  apply growthExponentExists_iff_C5_scale (g := fun M ↦ M ^ 2) (γ := (1 : ℝ) / 2)
  · norm_num
  · refine tendsto_atTop.mpr fun b ↦ ?_
    filter_upwards [eventually_ge_atTop (b ^ 2)] with N hN
    simpa [Nat.sqrt_eq'] using Nat.sqrt_le_sqrt hN
  · filter_upwards [eventually_ge_atTop 0] with N _
    exact Nat.sqrt_le_self N
  · have hlogN_top : Tendsto (fun N : ℕ => Real.log N) atTop atTop :=
      Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
    have hlo : Tendsto (fun N : ℕ => (1 : ℝ) / 2 - Real.log 2 / Real.log N)
        atTop (𝓝 ((1 : ℝ) / 2)) := by
      simpa using tendsto_const_nhds.sub (tendsto_const_nhds.div_atTop hlogN_top)
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo tendsto_const_nhds
    · filter_upwards [eventually_ge_atTop 4] with N hN4
      have hs_pos : 1 ≤ Nat.sqrt N := by
        simpa using Nat.sqrt_le_sqrt (by omega : 1 ≤ N)
      have hhi : N < (2 * Nat.sqrt N) ^ 2 := by
        have hlt := Nat.lt_succ_sqrt N
        nlinarith
      have hlogN : 0 < Real.log (N : ℝ) := Real.log_pos (by exact_mod_cast (by omega : 1 < N))
      have hlog_ineq := Real.log_le_log (by exact_mod_cast (by omega : 0 < N))
        (by exact_mod_cast hhi.le : (N : ℝ) ≤ ((2 * Nat.sqrt N) ^ 2 : ℕ))
      have hs_ne : ((Nat.sqrt N : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (by omega : Nat.sqrt N ≠ 0)
      rw [Nat.cast_pow, Real.log_pow, Nat.cast_mul, Real.log_mul (by norm_num) hs_ne] at hlog_ineq
      push_cast at hlog_ineq
      have hdiv := div_le_div_of_nonneg_right hlog_ineq hlogN.le
      rw [div_self hlogN.ne'] at hdiv
      have hsplit : (2 * (Real.log 2 + Real.log (Nat.sqrt N))) / Real.log N =
          2 * (Real.log 2 / Real.log N) + 2 * (Real.log (Nat.sqrt N) / Real.log N) := by
        field_simp [hlogN.ne']
      linarith
    · filter_upwards [eventually_ge_atTop 2] with N hN2
      have hlo_sq : (Nat.sqrt N) ^ 2 ≤ N := by simpa [sq] using Nat.sqrt_le N
      have hs_pos : 0 < Nat.sqrt N := Nat.sqrt_pos.mpr (by omega)
      have hs_sq_pos : (0 : ℝ) < ((Nat.sqrt N ^ 2 : ℕ) : ℝ) := by
        exact_mod_cast (pow_pos hs_pos 2)
      have hlogN : 0 < Real.log (N : ℝ) := Real.log_pos (by exact_mod_cast (by omega : 1 < N))
      have hlog_ineq := Real.log_le_log hs_sq_pos
        (by exact_mod_cast hlo_sq : ((Nat.sqrt N ^ 2 : ℕ) : ℝ) ≤ N)
      rw [Nat.cast_pow, Real.log_pow] at hlog_ineq
      push_cast at hlog_ineq
      have hdiv := div_le_div_of_nonneg_right hlog_ineq hlogN.le
      rw [div_self hlogN.ne'] at hdiv
      have hsplit : (2 * Real.log (Nat.sqrt N)) / Real.log N =
          2 * (Real.log (Nat.sqrt N) / Real.log N) := by ring
      linarith
  · refine tendsto_atTop.mpr fun b ↦ ?_
    filter_upwards [eventually_ge_atTop b] with M hM
    nlinarith
  · filter_upwards [eventually_ge_atTop 0] with M _
    simp [sq]

end MathlibResearch.MovingCutoffEquivalence
