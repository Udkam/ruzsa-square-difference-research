module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Finset.Insert
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The base-nine alphabet 0, 2, 5, 8. -/
@[expose] public def nineDigits : Finset ℤ := {0, 2, 5, 8}

/-- Words of length n, with the lowest digit appended by the existing block operation. -/
@[expose] public def nineWords : ℕ → Set ℤ
  | 0 => {0}
  | n + 1 => blocks 9 (nineDigits : Set ℤ) (nineWords n)

private theorem digit_bounds {b : ℤ} (hb : b ∈ nineDigits) : 0 ≤ b ∧ b ≤ 8 := by
  simp [nineDigits] at hb
  omega

public theorem nineDigits_avoid : AvoidsSquares (nineDigits : Set ℤ) := by
  have check : ∀ b ∈ nineDigits, ∀ c ∈ nineDigits, ∀ r ∈ ({-2,-1,0,1,2} : Finset ℤ),
      b - c = r ^ 2 → b = c := by decide +kernel
  intro b c hb hc r he
  obtain ⟨hb₀,hb₁⟩ := digit_bounds hb
  obtain ⟨hc₀,hc₁⟩ := digit_bounds hc
  have hr : -2 ≤ r ∧ r ≤ 2 := by
    constructor
    · by_contra! h
      nlinarith [mul_nonneg_of_nonpos_of_nonpos (show r+3 ≤ 0 by omega) (show r-3 ≤ 0 by omega)]
    · by_contra! h
      nlinarith [mul_nonneg (show 0 ≤ r+3 by omega) (show 0 ≤ r-3 by omega)]
  apply check b hb c hc r _ he
  simp
  omega

/-- Every residue modulo nine occurs as a digit difference. -/
public theorem nineDigits_cover (t : ℤ) :
    ∃ b ∈ nineDigits, ∃ c ∈ nineDigits, ∃ s : ℤ, b - c = t + 9*s := by
  have check : ∀ i : Fin 9, ∃ b ∈ nineDigits, ∃ c ∈ nineDigits,
      (b-c) % 9 = (i.val : ℤ) := by decide +kernel
  let i : Fin 9 := ⟨(t % 9).toNat, by omega⟩
  obtain ⟨b,hb,c,hc,h⟩ := check i
  have hi : (i.val : ℤ) = t % 9 := by dsimp [i]; omega
  exact ⟨b,hb,c,hc,(b-c)/9-t/9,by omega⟩

public theorem nineWords_bounds {n : ℕ} {z : ℤ} (hz : z ∈ nineWords n) :
    0 ≤ z ∧ z < (9 : ℤ)^n := by
  induction n generalizing z with
  | zero =>
    have hz₀ : z = 0 := hz
    simp [hz₀]
  | succ n ih =>
    obtain ⟨b,hb,u,hu,rfl⟩ := hz
    obtain ⟨_,_⟩ := digit_bounds hb
    obtain ⟨_,_⟩ := ih hu
    rw [pow_succ]
    omega

/-- Every class modulo 9^n is represented by a difference of two length-n words. -/
public theorem nineWords_cover_mod (n : ℕ) (t : ℤ) :
    ∃ x ∈ nineWords n, ∃ y ∈ nineWords n, ∃ s : ℤ, x-y = t + (9 : ℤ)^n*s := by
  induction n generalizing t with
  | zero => exact ⟨0,by simp [nineWords],0,by simp [nineWords],-t,by simp⟩
  | succ n ih =>
    obtain ⟨b,hb,c,hc,k,hk⟩ := nineDigits_cover t
    obtain ⟨u,hu,v,hv,s,hs⟩ := ih (-k)
    refine ⟨b+9*u,⟨b,hb,u,hu,rfl⟩,c+9*v,⟨c,hc,v,hv,rfl⟩,s,?_⟩
    rw [pow_succ]
    linear_combination hk + 9*hs

/-- The representatives needed to lift a residue to an ordinary interval differ by at most one carry. -/
public theorem nineWords_cover_carry (n : ℕ) {t : ℤ} (ht₀ : 0 ≤ t) (ht₁ : t < (9 : ℤ)^n) :
    ∃ x ∈ nineWords n, ∃ y ∈ nineWords n, x-y = t ∨ x-y = t-(9 : ℤ)^n := by
  obtain ⟨x,hx,y,hy,s,hs⟩ := nineWords_cover_mod n t
  obtain ⟨hx₀,hx₁⟩ := nineWords_bounds hx
  obtain ⟨hy₀,hy₁⟩ := nineWords_bounds hy
  have hp : 0 ≤ (9 : ℤ)^n := by positivity
  have hlo : -1 ≤ s := by
    by_contra! h
    nlinarith [mul_nonneg hp (show 0 ≤ -2-s by omega)]
  have hhi : s ≤ 0 := by
    by_contra! h
    nlinarith [mul_nonneg hp (show 0 ≤ s-1 by omega)]
  refine ⟨x,hx,y,hy,?_⟩
  rcases (by omega : s = 0 ∨ s = -1) with rfl | rfl
  · exact Or.inl (by simpa only [mul_zero, add_zero] using hs)
  · exact Or.inr (by simpa only [mul_neg_one, sub_eq_add_neg] using hs)

private theorem append_high_digit {n : ℕ} {x b : ℤ} (hx : x ∈ nineWords n) (hb : b ∈ nineDigits) :
    x + b*(9 : ℤ)^n ∈ nineWords (n+1) := by
  induction n generalizing x with
  | zero =>
    have hx₀ : x = 0 := hx
    exact ⟨b,hb,0,by simp [nineWords],by simp [hx₀]⟩
  | succ n ih =>
    obtain ⟨c,hc,u,hu,rfl⟩ := hx
    exact ⟨c,hc,_,ih hu,by rw [pow_succ]; ring⟩

private theorem zero_word (n : ℕ) : (0 : ℤ) ∈ nineWords n := by
  induction n with
  | zero => simp [nineWords]
  | succ n ih => exact ⟨0,by decide,0,ih,by norm_num⟩

/-- Two consecutive high-digit differences lift to a closed interval of genuine integer differences. -/
public theorem nineWords_interval_of_consecutive (n : ℕ) {d t : ℤ}
    (hd : ∃ b ∈ nineDigits, ∃ c ∈ nineDigits, b-c = d)
    (hd' : ∃ b ∈ nineDigits, ∃ c ∈ nineDigits, b-c = d+1)
    (ht₀ : d*(9 : ℤ)^n ≤ t) (ht₁ : t ≤ (d+1)*(9 : ℤ)^n) :
    ∃ x ∈ nineWords (n+1), ∃ y ∈ nineWords (n+1), x-y = t := by
  obtain ⟨b,hb,c,hc,hd⟩ := hd
  obtain ⟨b',hb',c',hc',hd'⟩ := hd'
  by_cases he : t = (d+1)*(9 : ℤ)^n
  · refine ⟨_,append_high_digit (zero_word n) hb',_,append_high_digit (zero_word n) hc',?_⟩
    rw [he, ← hd']
    ring
  have hlt : t-d*(9 : ℤ)^n < (9 : ℤ)^n := by rw [add_mul, one_mul] at ht₁ he; omega
  obtain ⟨u,hu,v,hv,h | h⟩ := nineWords_cover_carry n (by omega : 0 ≤ t-d*(9 : ℤ)^n) hlt
  · refine ⟨_,append_high_digit hu hb,_,append_high_digit hv hc,?_⟩
    linear_combination h + (9 : ℤ)^n*hd
  · refine ⟨_,append_high_digit hu hb',_,append_high_digit hv hc',?_⟩
    linear_combination h + (9 : ℤ)^n*hd'

/-- Every integer from 2·9^n through 3·9^n is a genuine difference, including both endpoints. -/
public theorem nineWords_two_three_interval (n : ℕ) {t : ℤ}
    (ht₀ : 2*(9 : ℤ)^n ≤ t) (ht₁ : t ≤ 3*(9 : ℤ)^n) :
    ∃ x ∈ nineWords (n+1), ∃ y ∈ nineWords (n+1), x-y = t :=
  nineWords_interval_of_consecutive n (d := 2) ⟨2,by decide,0,by decide,by decide⟩
    ⟨5,by decide,2,by decide,by decide⟩ ht₀ ht₁

/-- The consecutive high-digit differences five and six give a second interval. -/
public theorem nineWords_five_six_interval (n : ℕ) {t : ℤ}
    (ht₀ : 5*(9 : ℤ)^n ≤ t) (ht₁ : t ≤ 6*(9 : ℤ)^n) :
    ∃ x ∈ nineWords (n+1), ∃ y ∈ nineWords (n+1), x-y = t :=
  nineWords_interval_of_consecutive n (d := 5) ⟨5,by decide,0,by decide,by decide⟩
    ⟨8,by decide,2,by decide,by decide⟩ ht₀ ht₁

end MathlibResearch.SquareBlocks
