module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Int.Interval
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- All integral values on the selected positions of the rows. -/
@[expose] public def rowValues {ι : Type*} (A : ι → Set ℤ) (f : ι → ℤ → ℤ) : Set ℤ :=
  {y | ∃ i x, x ∈ A i ∧ f i x = y}

/-- Once the quadratic coefficient and denominator agree, each pair of rows
has an exact square test linear in the input position at every fixed offset. -/
public theorem avoidsSquares_quadraticRows_iff {ι : Type*}
    (A : ι → Set ℤ) (f : ι → ℤ → ℤ) (b c : ι → ℤ) {a d : ℤ} (hd : d ≠ 0)
    (hrow : ∀ i x, x ∈ A i → d * f i x = a * x^2 + b i * x + c i) :
    AvoidsSquares (rowValues A f) ↔
      ∀ i j x h, x ∈ A i → x + h ∈ A j → ∀ r : ℤ,
        (2*a*h + b j - b i)*x + a*h^2 + b j*h + c j - c i = d*r^2 → r = 0 := by
  have diff (i j : ι) (x h : ℤ) (hx : x ∈ A i) (hy : x+h ∈ A j) :
      d * (f j (x+h) - f i x) =
        (2*a*h + b j - b i)*x + a*h^2 + b j*h + c j - c i := by
    rw [mul_sub, hrow j _ hy, hrow i _ hx]
    ring
  constructor
  · intro hs i j x h hx hy r he
    have e := mul_left_cancel₀ hd ((diff i j x h hx hy).trans he)
    have same := hs (x := f j (x+h)) (y := f i x)
      ⟨j, x+h, hy, rfl⟩ ⟨i, x, hx, rfl⟩ r e
    rw [same, sub_self] at e
    exact pow_eq_zero_iff (by decide : 2 ≠ 0) |>.mp e.symm
  · rintro htest _ _ ⟨j, y, hy, rfl⟩ ⟨i, x, hx, rfl⟩ r he
    have hxy : x+(y-x) = y := by ring
    have hy' : x+(y-x) ∈ A j := hxy.symm ▸ hy
    have e := diff i j x (y-x) hx hy'
    rw [hxy, he] at e
    have hr := htest i j x (y-x) hx hy' r e.symm
    simpa [hr, sub_eq_zero] using he

/-- Integral points of a non-affine fractional linear map give signed
divisors of its determinant. -/
public theorem fractionalLinear_factor {a b c d x y : ℤ}
    (h : (c*x+d)*y = a*x+b) : (c*x+d)*(a-c*y) = a*d-b*c := by
  linear_combination -c*h

/-- A nonnegative square distance from a translated triangular row is
equivalent to the indicated representation by two squares, including distance zero. -/
public theorem triangularRow_conflict_iff (z s x r : ℤ) :
    z - (s + x*(x+1)) = r^2 ↔ 4*(z-s)+1 = (2*x+1)^2+(2*r)^2 := by
  constructor
  · intro h
    linear_combination 4*h
  · intro h
    apply mul_left_cancel₀ (by decide : (4 : ℤ) ≠ 0)
    linear_combination h

/-- In one triangular row each square edge gives a factorization of an odd square. -/
public theorem triangularRow_same_row_factor {x y r : ℤ}
    (h : y*(y+1)-x*(x+1) = r^2) :
    (2*y+1-2*r)*(2*y+1+2*r) = (2*x+1)^2 := by
  linear_combination 4*h

/-- The same ten values of x(x+1) in three translated rows. -/
@[expose] public def triangularExample : Finset ℤ :=
  let row : Finset ℤ := {0, 2, 12, 20, 30, 42, 72, 90, 110, 132}
  row ∪ row.image (fun x ↦ 50+x) ∪ row.image (fun x ↦ 125+x)

public theorem triangularExample_card : triangularExample.card = 30 := by decide +kernel

public theorem triangularExample_avoids : AvoidsSquares (triangularExample : Set ℤ) := by
  have bounds : ∀ x ∈ triangularExample, 0 ≤ x ∧ x ≤ 257 := by decide +kernel
  have check : ∀ x ∈ triangularExample, ∀ y ∈ triangularExample,
      ∀ r ∈ Finset.Icc (-16 : ℤ) 16, x-y = r^2 → x=y := by decide +kernel
  intro x y hx hy r h
  obtain ⟨_, hxu⟩ := bounds x hx
  obtain ⟨hyl, _⟩ := bounds y hy
  apply check x hx y hy r _ h
  apply Finset.mem_Icc.mpr
  constructor
  · by_contra! hr
    have : r ≤ -17 := by omega
    nlinarith [sq_nonneg (r+17)]
  · by_contra! hr
    have : 17 ≤ r := by omega
    nlinarith [sq_nonneg (r-17)]

end MathlibResearch.SquareBlocks
