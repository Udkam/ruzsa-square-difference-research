module

public import Mathlib.Algebra.MvPolynomial.Polynomial
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Data.Finset.Powerset

namespace MathlibResearch.BooleanSupport

open MvPolynomial

/-- Evaluation on a Boolean assignment, interpreted as zeroes and ones in the coefficient ring. -/
@[expose] public noncomputable def cubeEval {R : Type*} [CommSemiring R] {m : ℕ}
    (p : MvPolynomial (Fin m) R) (x : Fin m → Bool) : R :=
  eval (fun i ↦ if x i then 1 else 0) p

/-- Support of the evaluated Boolean function, even for a non-multilinear polynomial. -/
@[expose] public noncomputable def cubeSupport {R : Type*} [CommSemiring R] {m : ℕ}
    (p : MvPolynomial (Fin m) R) : Finset (Fin m → Bool) := by
  classical
  exact Finset.univ.filter (fun x ↦ cubeEval p x ≠ 0)

private noncomputable def mark {R : Type*} [Zero R] (r : R) : ℕ := by
  classical
  exact if r ≠ 0 then 1 else 0

private theorem support_sum {R : Type*} [CommSemiring R] {m : ℕ}
    (p : MvPolynomial (Fin m) R) :
    (cubeSupport p).card = ∑ x : Fin m → Bool, mark (cubeEval p x) := by
  classical
  simp only [mark, cubeSupport, Finset.sum_boole, Nat.cast_id]

private theorem split_sum {m : ℕ} (f : (Fin (m+1) → Bool) → ℕ) :
    ∑ x, f x = ∑ x : Fin m → Bool, (f (Fin.cons false x) + f (Fin.cons true x)) := by
  rw [← (Fin.consEquiv (fun _ : Fin (m+1) ↦ Bool)).sum_comp f, Fintype.sum_prod_type,
    Fintype.sum_bool, Finset.sum_add_distrib]
  simp [Fin.consEquiv, add_comm]

private theorem cubeEval_cons {R : Type*} [CommSemiring R] {m : ℕ}
    (p : MvPolynomial (Fin (m+1)) R) (b : Bool) (x : Fin m → Bool) :
    cubeEval p (Fin.cons b x) = cubeEval ((finSuccEquiv R m p).eval (if b then 1 else 0)) x := by
  unfold cubeEval
  rw [eval_polynomial_eval_finSuccEquiv]
  congr 2
  funext i
  refine Fin.cases ?_ (fun j ↦ ?_) i <;> cases b <;> simp

private theorem degree_zero_support {R : Type*} [CommSemiring R] {m : ℕ}
    {p : MvPolynomial (Fin m) R} (hd : p.totalDegree = 0) (hn : ∃ x, cubeEval p x ≠ 0) :
    (cubeSupport p).card = 2^m := by
  classical
  obtain ⟨x,hx⟩ := hn
  have h := totalDegree_eq_zero_iff_eq_C.mp hd
  rw [h] at hx ⊢
  have hc : p.coeff 0 ≠ 0 := by simpa [cubeEval] using hx
  simp [cubeSupport, cubeEval, hc]

/-- The Boolean cube minimum-support bound. The nonvanishing hypothesis is on
an actual Boolean input; the polynomial need not be multilinear or reduced. -/
public theorem pow_le_cubeSupport_card {R : Type*} [CommSemiring R] {m d : ℕ}
    {p : MvPolynomial (Fin m) R} (hd : p.totalDegree ≤ d) (hn : ∃ x, cubeEval p x ≠ 0) :
    2^(m-d) ≤ (cubeSupport p).card := by
  classical
  induction m generalizing d with
  | zero =>
    obtain ⟨x,hx⟩ := hn
    have hpos : 0 < (cubeSupport p).card := Finset.card_pos.mpr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hx⟩⟩
    simpa using hpos
  | succ m ih =>
    by_cases hd₀ : d = 0
    · subst d
      simp [degree_zero_support (Nat.eq_zero_of_le_zero hd) hn]
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hd₀
    let F := finSuccEquiv R m p
    let p₀ := F.coeff 0
    let g := ∑ j ∈ F.support.erase 0, F.coeff j
    have hd₀ : p₀.totalDegree ≤ k+1 := by
      by_cases h : F.coeff 0 = 0
      · simp [p₀,h]
      · have H := totalDegree_coeff_finSuccEquiv_add_le p 0 h
        exact (by simpa [p₀,F] using H : p₀.totalDegree ≤ p.totalDegree).trans hd
    have hg : g.totalDegree ≤ k := by
      apply totalDegree_finsetSum_le
      intro j hj
      obtain ⟨hj',hj⟩ := Finset.mem_erase.mp hj
      have h := totalDegree_coeff_finSuccEquiv_add_le p j (Polynomial.mem_support_iff.mp hj)
      change (F.coeff j).totalDegree + j ≤ p.totalDegree at h
      omega
    have hs₀ (x : Fin m → Bool) : cubeEval p (Fin.cons false x) = cubeEval p₀ x := by
      rw [cubeEval_cons]; simp [p₀, F, Polynomial.coeff_zero_eq_eval_zero]
    have heval : F.eval 1 = p₀+g := by
      rw [Polynomial.eval_eq_sum, Polynomial.sum_def]
      simp only [one_pow, mul_one]
      by_cases h : 0 ∈ F.support
      · exact (Finset.add_sum_erase F.support _ h).symm
      · simp [p₀,g, Polynomial.notMem_support_iff.mp h]
    have hs₁ (x : Fin m → Bool) : cubeEval p (Fin.cons true x) = cubeEval p₀ x + cubeEval g x := by
      rw [cubeEval_cons]
      change cubeEval (F.eval 1) x = _
      rw [heval]
      simp [cubeEval]
    have hsum : (cubeSupport p).card = ∑ x : Fin m → Bool,
        (mark (cubeEval p₀ x) + mark (cubeEval p₀ x + cubeEval g x)) := by
      rw [support_sum, split_sum]
      simp only [hs₀,hs₁]
    by_cases hgn : ∃ x, cubeEval g x ≠ 0
    · have h := ih hg hgn
      rw [Nat.succ_sub_succ_eq_sub, hsum]
      apply h.trans
      rw [support_sum]
      apply Finset.sum_le_sum
      intro x _
      by_cases hz : cubeEval g x = 0 <;> by_cases hu : cubeEval p₀ x = 0 <;> simp [mark,hz,hu]
    · push Not at hgn
      have hp₀ : ∃ x, cubeEval p₀ x ≠ 0 := by
        obtain ⟨x,hx⟩ := hn
        refine ⟨Fin.tail x, ?_⟩
        rw [← Fin.cons_self_tail x] at hx
        cases he : x 0 <;> simpa [he,hs₀,hs₁,hgn] using hx
      have hc := ih hd₀ hp₀
      have hc' : (cubeSupport p).card = 2*(cubeSupport p₀).card := by
        rw [hsum, support_sum, two_mul, ← Finset.sum_add_distrib]
        simp only [hgn, add_zero]
      rw [hc', Nat.succ_sub_succ_eq_sub]
      have he : m-k ≤ (m-(k+1))+1 := by omega
      exact (Nat.pow_le_pow_right (by decide : 0 < 2) he).trans
        (by rw [pow_succ']; exact Nat.mul_le_mul_left 2 hc)

/-- Common zeroes on the Boolean cube of a finite family of binary checks. -/
@[expose] public noncomputable def commonZeros {ι : Type*} [Fintype ι] {m : ℕ}
    (f : ι → MvPolynomial (Fin m) (ZMod 2)) : Finset (Fin m → Bool) := by
  classical
  exact Finset.univ.filter (fun x ↦ ∀ i, cubeEval (f i) x = 0)

/-- One Boolean common zero forces at least 2^(m - sum of degrees) common zeroes
of binary checks, without a multilinearity or a homogeneity hypothesis. -/
public theorem pow_le_commonZeros_card {ι : Type*} [Fintype ι] {m : ℕ}
    (f : ι → MvPolynomial (Fin m) (ZMod 2)) (d : ι → ℕ) (hd : ∀ i, (f i).totalDegree ≤ d i)
    (hn : ∃ x, ∀ i, cubeEval (f i) x = 0) : 2^(m-∑ i, d i) ≤ (commonZeros f).card := by
  classical
  let p := ∏ i, (1 - f i)
  have heval (x : Fin m → Bool) : cubeEval p x ≠ 0 ↔ ∀ i, cubeEval (f i) x = 0 := by
    have hh : ∀ a : ZMod 2, 1-a ≠ 0 ↔ a = 0 := by decide
    simp only [p, cubeEval, map_prod, map_sub, map_one, Finset.prod_ne_zero_iff, hh, Finset.mem_univ, true_implies]
  have hp : p.totalDegree ≤ ∑ i, d i := by
    apply (totalDegree_finsetProd ..).trans
    apply Finset.sum_le_sum
    intro i _
    exact (totalDegree_sub _ _).trans (max_le (by simp) (hd i))
  obtain ⟨x,hx⟩ := hn
  have hsupport : cubeSupport p = commonZeros f := by
    ext y; simp [cubeSupport, commonZeros, heval]
  rw [← hsupport]
  exact pow_le_cubeSupport_card hp ⟨x, (heval x).mpr hx⟩

/-- The quadratic parity-check case, allowing any fixed common zero. -/
public theorem quadratic_checks_commonZeros {m k : ℕ} (f : Fin k → MvPolynomial (Fin m) (ZMod 2))
    (hd : ∀ i, (f i).totalDegree ≤ 2) (hn : ∃ x, ∀ i, cubeEval (f i) x = 0) :
    2^(m-2*k) ≤ (commonZeros f).card := by
  simpa [Nat.mul_comm] using pow_le_commonZeros_card f (fun _ ↦ 2) hd hn

/-- The active coordinates of a Boolean assignment. -/
@[expose] public def trueCoords {m : ℕ} (x : Fin m → Bool) : Finset (Fin m) :=
  Finset.univ.filter (fun i ↦ x i = true)

private theorem trueCoords_injective (m : ℕ) : Function.Injective (trueCoords (m := m)) := by
  intro x y he
  funext i
  have hh : i ∈ trueCoords x ↔ i ∈ trueCoords y := he ▸ Iff.rfl
  simp only [trueCoords, Finset.mem_filter, Finset.mem_univ, true_and] at hh
  cases hx : x i <;> cases hy : y i <;> simp_all

/-- A strict binomial-volume bound forces a common zero with at least r active coordinates. -/
public theorem exists_heavy_quadratic_commonZero {m k r : ℕ}
    (f : Fin k → MvPolynomial (Fin m) (ZMod 2)) (hd : ∀ i, (f i).totalDegree ≤ 2)
    (hn : ∃ x, ∀ i, cubeEval (f i) x = 0)
    (hball : (∑ s ∈ Finset.range r, m.choose s) < 2^(m-2*k)) :
    ∃ x, (∀ i, cubeEval (f i) x = 0) ∧ r ≤ (trueCoords x).card := by
  classical
  by_contra! h
  let F := commonZeros f
  let B := (Finset.range r).biUnion (fun s ↦ (Finset.univ : Finset (Fin m)).powersetCard s)
  have hsub : F.image trueCoords ⊆ B := by
    intro _ hx
    obtain ⟨x,hxF,rfl⟩ := Finset.mem_image.mp hx
    have hzero : ∀ i, cubeEval (f i) x = 0 := by simpa [F,commonZeros] using hxF
    apply Finset.mem_biUnion.mpr
    exact ⟨_, Finset.mem_range.mpr (h x hzero), Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, rfl⟩⟩
  have hc : F.card ≤ ∑ s ∈ Finset.range r, m.choose s := calc
    _ = (F.image trueCoords).card := (Finset.card_image_of_injective _ (trueCoords_injective m)).symm
    _ ≤ B.card := Finset.card_le_card hsub
    _ ≤ _ := by simpa [B, Finset.card_powersetCard] using
      (Finset.card_biUnion_le (s := Finset.range r) (t := fun s ↦ (Finset.univ : Finset (Fin m)).powersetCard s))
  exact (not_lt_of_ge ((quadratic_checks_commonZeros f hd hn).trans hc)) hball

end MathlibResearch.BooleanSupport
