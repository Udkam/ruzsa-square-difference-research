module

public import MathlibResearch.Extremal
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Algebra.Squarefree.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.KernelElimination

open MathlibResearch.SquareBlocks
open scoped BigOperators

/-- A set `A ⊆ ℤ` avoids nonzero `c`-scaled squares if `x - y = c * k ^ 2` forces `x = y`. -/
@[expose] public def AvoidsKernelSquares (c : ℤ) (A : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ A → y ∈ A → ∀ k : ℤ, x - y = c * k ^ 2 → x = y

public theorem avoidsKernelSquares_one_iff (A : Set ℤ) :
    AvoidsKernelSquares 1 A ↔ AvoidsSquares A := by
  simp [AvoidsKernelSquares, AvoidsSquares]

public theorem avoidsKernelSquares_mono {c : ℤ} {A B : Set ℤ}
    (hAB : A ⊆ B) (hB : AvoidsKernelSquares c B) :
    AvoidsKernelSquares c A :=
  fun _ _ hx hy k hk ↦ hB (hAB hx) (hAB hy) k hk

/-- Residue-quotient fiber characterization: for `c > 0`, `A` avoids `c * k ^ 2` differences
if and only if every Euclidean quotient fiber modulo `c` avoids integer square differences. -/
public theorem avoidsKernelSquares_iff_quotient_fibers {c : ℤ} (hc : 0 < c) (A : Set ℤ) :
    AvoidsKernelSquares c A ↔
      ∀ r : ℤ, 0 ≤ r → r < c → AvoidsSquares {q : ℤ | r + c * q ∈ A} := by
  constructor
  · intro hA r _ _ q₁ q₂ hq₁ hq₂ k hk
    have hdiff : (r + c * q₁) - (r + c * q₂) = c * k ^ 2 := by
      calc
        (r + c * q₁) - (r + c * q₂) = c * (q₁ - q₂) := by ring
        _ = c * k ^ 2 := by rw [hk]
    have heq := hA hq₁ hq₂ k hdiff
    have hmul : c * (q₁ - q₂) = 0 := by linarith
    exact sub_eq_zero.mp ((mul_eq_zero.mp hmul).resolve_left hc.ne')
  · intro hfib x y hx hy k hk
    have hdvd : c ∣ x - y := ⟨k ^ 2, hk⟩
    have hmod : x % c = y % c := (Int.modEq_iff_dvd.mpr hdvd).symm
    set r := x % c
    have hr0 : 0 ≤ r := Int.emod_nonneg x hc.ne'
    have hr1 : r < c := Int.emod_lt_of_pos x hc
    have hx_eq : r + c * (x / c) = x := Int.emod_add_mul_ediv x c
    have hy_eq : r + c * (y / c) = y := by
      simpa [r, hmod] using Int.emod_add_mul_ediv y c
    have hq_diff : x / c - y / c = k ^ 2 := by
      have hmul : c * (x / c - y / c - k ^ 2) = 0 := by
        linarith [hx_eq, hy_eq, hk]
      have hz := (mul_eq_zero.mp hmul).resolve_left hc.ne'
      linarith
    have hq₁ : x / c ∈ {q : ℤ | r + c * q ∈ A} := by
      change r + c * (x / c) ∈ A
      rwa [hx_eq]
    have hq₂ : y / c ∈ {q : ℤ | r + c * q ∈ A} := by
      change r + c * (y / c) ∈ A
      rwa [hy_eq]
    have hq_eq : x / c = y / c := hfib r hr0 hr1 hq₁ hq₂ k hq_diff
    rw [hq_eq] at hx_eq
    linarith [hx_eq, hy_eq]

/-- Filtering `A` by requiring the Euclidean quotient `x / c` to fall in a translate `B + t`
of a square-difference-free set `B` eliminates all `c * k ^ 2` differences simultaneously. -/
public theorem avoidsKernelSquares_filter_quotient_shift {c : ℤ} (hc : 0 < c)
    (A B : Finset ℤ) (hB : AvoidsSquares (B : Set ℤ)) (t : ℤ) :
    AvoidsKernelSquares c ((A.filter (fun x ↦ x / c - t ∈ B) : Finset ℤ) : Set ℤ) := by
  intro x y hx hy k hk
  rw [Finset.mem_coe, Finset.mem_filter] at hx hy
  have hdvd : c ∣ x - y := ⟨k ^ 2, hk⟩
  have hmod : x % c = y % c := (Int.modEq_iff_dvd.mpr hdvd).symm
  have hx_eq : x % c + c * (x / c) = x := Int.emod_add_mul_ediv x c
  have hy_eq : x % c + c * (y / c) = y := by
    simpa [hmod] using Int.emod_add_mul_ediv y c
  have hq_diff : (x / c - t) - (y / c - t) = k ^ 2 := by
    have hmul : c * ((x / c - t) - (y / c - t) - k ^ 2) = 0 := by
      linarith [hx_eq, hy_eq, hk]
    have hz := (mul_eq_zero.mp hmul).resolve_left hc.ne'
    linarith
  have hq_eq : x / c - t = y / c - t := hB hx.2 hy.2 k hq_diff
  have hdiv_eq : x / c = y / c := by linarith
  rw [hdiv_eq] at hx_eq
  linarith [hx_eq, hy_eq]

/-- Sharp single-kernel elimination theorem: for any `c, M ≥ 1` and `A ⊆ [0, c * M)`,
there exists a subset `A' ⊆ A` avoiding all nonzero `c * k ^ 2` differences with
`(2 * M - 1) * A'.card ≥ A.card * D M` (achieving equality at `M = 1`). -/
public theorem exists_subset_avoidsKernelSquares {c M : ℕ} (hc : 0 < c) (hM : 0 < M)
    (A : Finset ℤ) (hA : (A : Set ℤ) ⊆ Set.Ico 0 ((c * M : ℕ) : ℤ)) :
    ∃ A' : Finset ℤ, A' ⊆ A ∧
      AvoidsKernelSquares (c : ℤ) (A' : Set ℤ) ∧
      (2 * M - 1) * A'.card ≥ A.card * D M := by
  classical
  obtain ⟨B, hB_sub, hB_sq, hB_card⟩ := exists_extremizer M
  set cZ : ℤ := (c : ℤ)
  set MZ : ℤ := (M : ℤ)
  have hcZ : 0 < cZ := Nat.cast_pos.mpr hc
  let T : Finset ℤ := Finset.Icc (-(MZ - 1)) (MZ - 1)
  have hT_card : T.card = 2 * M - 1 := by
    simp only [T, Int.card_Icc]
    omega
  have hT_nonempty : T.Nonempty := ⟨0, Finset.mem_Icc.mpr ⟨by omega, by omega⟩⟩
  let fiber (t : ℤ) : Finset ℤ := A.filter (fun x ↦ x / cZ - t ∈ B)
  have hsum_eq : ∑ t ∈ T, (fiber t).card = A.card * B.card := by
    have hswap :
        ∑ t ∈ T, (fiber t).card =
          ∑ x ∈ A, (T.filter (fun t ↦ x / cZ - t ∈ B)).card := by
      simp only [fiber, Finset.card_filter]
      exact Finset.sum_comm
    rw [hswap]
    have hper_x : ∀ x ∈ A, (T.filter (fun t ↦ x / cZ - t ∈ B)).card = B.card := by
      intro x hx
      have hx_ico := hA hx
      have hq0 : 0 ≤ x / cZ := Int.ediv_nonneg hx_ico.1 hcZ.le
      have hq1 : x / cZ < MZ := by
        apply (Int.ediv_lt_iff_lt_mul hcZ).mpr
        have hcast : ((c * M : ℕ) : ℤ) = MZ * cZ := by push_cast; ring
        linarith [hx_ico.2, hcast]
      symm
      apply Finset.card_bij (fun b _ ↦ x / cZ - b)
      · intro b hb
        obtain ⟨hb0, hb1⟩ := Set.mem_Ico.mp (hB_sub hb)
        rw [Finset.mem_filter, Finset.mem_Icc]
        refine ⟨⟨by linarith, by linarith⟩, ?_⟩
        simpa using hb
      · intro b₁ _ b₂ _ heq
        linarith
      · intro t ht
        rw [Finset.mem_filter] at ht
        exact ⟨x / cZ - t, ht.2, by ring⟩
    rw [Finset.sum_congr rfl hper_x, Finset.sum_const, smul_eq_mul]
  obtain ⟨t₀, ht₀, hmax⟩ := T.exists_max_image (fun t ↦ (fiber t).card) hT_nonempty
  refine ⟨fiber t₀, Finset.filter_subset _ A,
    avoidsKernelSquares_filter_quotient_shift hcZ A B hB_sq t₀, ?_⟩
  have hle : A.card * B.card ≤ T.card * (fiber t₀).card := by
    rw [← hsum_eq]
    calc
      ∑ t ∈ T, (fiber t).card ≤ ∑ _t ∈ T, (fiber t₀).card :=
        Finset.sum_le_sum fun t ht ↦ hmax t ht
      _ = T.card * (fiber t₀).card := by simp
  rw [hT_card, hB_card] at hle
  exact hle

/-- Iterated multi-kernel elimination: given any list `L` of `(c, M)` pairs covering `[0, N)`
(`N ≤ c * M`), any subset `A ⊆ [0, N)` contains a subset `A'` simultaneously avoiding all
`c * k ^ 2` differences (`(c, M) ∈ L`) with explicit product retention factor. -/
public theorem exists_subset_avoidsKernelList {N : ℕ}
    (L : List (ℕ × ℕ))
    (hpos : ∀ p ∈ L, 0 < p.1 ∧ 0 < p.2 ∧ N ≤ p.1 * p.2)
    (A : Finset ℤ) (hA : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) :
    ∃ A' : Finset ℤ, A' ⊆ A ∧
      (∀ p ∈ L, AvoidsKernelSquares (p.1 : ℤ) (A' : Set ℤ)) ∧
      (L.map (fun p ↦ 2 * p.2 - 1)).prod * A'.card ≥
        A.card * (L.map (fun p ↦ D p.2)).prod := by
  induction L generalizing A with
  | nil =>
      exact ⟨A, Finset.Subset.refl A, by simp, by simp⟩
  | cons hd tl ih =>
      have hhd := hpos hd List.mem_cons_self
      obtain ⟨hc, hM, hNle⟩ := hhd
      have hA_hd : (A : Set ℤ) ⊆ Set.Ico 0 ((hd.1 * hd.2 : ℕ) : ℤ) := by
        intro x hx
        exact ⟨(hA hx).1, (hA hx).2.trans_le (by exact_mod_cast hNle)⟩
      obtain ⟨A₁, hA₁_sub, hA₁_av, hA₁_card⟩ :=
        exists_subset_avoidsKernelSquares hc hM A hA_hd
      have hA₁_N : (A₁ : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) :=
        Set.Subset.trans (Finset.coe_subset.mpr hA₁_sub) hA
      obtain ⟨A', hA'_sub, hA'_tl, hA'_card⟩ :=
        ih (fun p hp ↦ hpos p (List.mem_cons_of_mem hd hp)) A₁ hA₁_N
      refine ⟨A', Finset.Subset.trans hA'_sub hA₁_sub, ?_, ?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | htl
        · exact avoidsKernelSquares_mono (Finset.coe_subset.mpr hA'_sub) hA₁_av
        · exact hA'_tl p htl
      · simp only [List.map_cons, List.prod_cons]
        set P_den := (tl.map (fun p ↦ 2 * p.2 - 1)).prod
        set P_num := (tl.map (fun p ↦ D p.2)).prod
        calc
          (2 * hd.2 - 1) * P_den * A'.card
              = (2 * hd.2 - 1) * (P_den * A'.card) := by ring
          _ ≥ (2 * hd.2 - 1) * (A₁.card * P_num) :=
              Nat.mul_le_mul_left _ hA'_card
          _ = ((2 * hd.2 - 1) * A₁.card) * P_num := by ring
          _ ≥ (A.card * D hd.2) * P_num :=
              Nat.mul_le_mul_right _ hA₁_card
          _ = A.card * (D hd.2 * P_num) := by ring

/-- Odd-valuation witness lemma: if `c` is squarefree and `p` is a prime divisor of `c`,
then for every nonzero `w : ℕ`, `multiplicity p (c * w ^ 2)` is odd (`1 + 2 * multiplicity p w`),
certifying that `c * w ^ 2` cannot be a `p`-adic square for any `w ≠ 0`. -/
public theorem odd_multiplicity_mul_sq_of_squarefree {c p w : ℕ}
    (hc : Squarefree c) (hp : p.Prime) (hdvd : p ∣ c) (hw : w ≠ 0) :
    Odd (multiplicity p (c * w ^ 2)) := by
  have : Fact p.Prime := ⟨hp⟩
  have hc_ne : c ≠ 0 := hc.ne_zero
  have hw2_ne : w ^ 2 ≠ 0 := pow_ne_zero 2 hw
  have hp2_ge : 2 ≤ p := hp.two_le
  have hnot_sq : ¬ p ^ 2 ∣ c := by
    intro hp2
    have hunit : IsUnit p := hc p (by simpa [sq] using hp2)
    have hp1 : p = 1 := Nat.isUnit_iff.mp hunit
    omega
  have hval_c : multiplicity p c = 1 := by
    have hge : 1 ≤ multiplicity p c := one_le_multiplicity_of_dvd hc_ne hdvd
    have hlt : ¬ 2 ≤ multiplicity p c := by
      intro h2
      exact hnot_sq ((multiplicity_dvd_iff_le hc_ne).mpr h2)
    omega
  rw [Nat.multiplicity_mul hc_ne hw2_ne, Nat.multiplicity_pow w 2, hval_c]
  exact ⟨multiplicity p w, by ring⟩

end MathlibResearch.KernelElimination
