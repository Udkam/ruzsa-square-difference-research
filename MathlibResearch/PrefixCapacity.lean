module

public import MathlibResearch.OrderedDigits
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Finset.Prod
import all MathlibResearch.OrderedDigits
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Counting prefixes of a prescribed base-four width

The letters are the six actual branches of `OrderedDigits.mixed`, in the
same order. Branches 2 and 3 use one base-four place, the others use two.
-/

namespace MathlibResearch.PrefixCapacity

open MathlibResearch.OrderedDigits

private def short : Finset (Fin 6) := {2, 3}
private def long : Finset (Fin 6) := {0, 1, 4, 5}

private theorem mem_long (i : Fin 6) : i ∈ long ↔ i ∉ short :=
  (by decide : ∀ j : Fin 6, j ∈ long ↔ j ∉ short) i

/-- Number of base-four places occupied by one branch. -/
public def width (i : Fin 6) : ℕ := if i ∈ short then 1 else 2

public theorem mixed_period (i : Fin 6) : (mixed i).period = 4 ^ width i :=
  (by decide : ∀ j : Fin 6, (mixed j).period = 4 ^ width j) i

/-- Total base-four width, reading a prefix from its lowest digit. -/
public def wordWidth : List (Fin 6) → ℕ
  | [] => 0
  | i :: w => width i + wordWidth w

public theorem word_period (w : List (Fin 6)) :
    (w.map (fun i ↦ (mixed i).period)).prod = 4 ^ wordWidth w := by
  induction w with
  | nil => simp [wordWidth]
  | cons i w ih =>
    rw [List.map_cons, List.prod_cons, ih, mixed_period, wordWidth, pow_add]

private def consEmbedding : (Fin 6 × List (Fin 6)) ↪ List (Fin 6) where
  toFun p := p.1 :: p.2
  inj' := by rintro ⟨i, u⟩ ⟨j, v⟩ h; simpa using h

private def prepend (heads : Finset (Fin 6)) (tails : Finset (List (Fin 6))) :=
  (heads ×ˢ tails).map consEmbedding

private theorem cons_mem {i : Fin 6} {w : List (Fin 6)} {s t} :
    i :: w ∈ prepend s t ↔ i ∈ s ∧ w ∈ t := by
  constructor
  · intro h
    obtain ⟨⟨a, v⟩, hav, he⟩ := Finset.mem_map.mp h
    change a :: v = i :: w at he
    cases he
    exact Finset.mem_product.mp hav
  · intro h
    exact Finset.mem_map.mpr ⟨(i, w), Finset.mem_product.mpr h, rfl⟩

private theorem nil_not_mem (s t) : [] ∉ prepend s t := by
  simp [prepend, consEmbedding]

private theorem disjoint_heads (s t : Finset (List (Fin 6))) :
    Disjoint (prepend short s) (prepend long t) := by
  rw [Finset.disjoint_left]
  intro w hs hl
  cases w with
  | nil => exact nil_not_mem _ _ hs
  | cons i w => exact (mem_long i).mp (cons_mem.mp hl).1 (cons_mem.mp hs).1

/-- The finite set of actual lists of six-letter digits having width d. -/
public def words : ℕ → Finset (List (Fin 6))
  | 0 => {[]}
  | 1 => prepend short {[]}
  | d + 2 => prepend short (words (d + 1)) ∪ prepend long (words d)

public theorem mem_words_iff (d : ℕ) (w : List (Fin 6)) :
    w ∈ words d ↔ wordWidth w = d := by
  induction d using Nat.twoStepInduction generalizing w with
  | zero =>
    cases w with
    | nil => simp [words, wordWidth]
    | cons i w => by_cases h : i ∈ short <;> simp [words, wordWidth, width, h]
  | one =>
    cases w with
    | nil => simp [words, nil_not_mem, wordWidth]
    | cons i w =>
      cases w with
      | nil => by_cases h : i ∈ short <;> simp [words, cons_mem, wordWidth, width, h]
      | cons j w =>
        by_cases hi : i ∈ short <;> by_cases hj : j ∈ short <;>
          simp [words, cons_mem, wordWidth, width, hi, hj] <;> omega
  | more d ih₀ ih₁ =>
    cases w with
    | nil => simp [words, nil_not_mem, wordWidth]
    | cons i w =>
      simp only [words, Finset.mem_union, cons_mem, ih₀, ih₁, mem_long, wordWidth]
      by_cases hi : i ∈ short <;> simp [width, hi] <;> omega

public theorem wordWidth_append (u v : List (Fin 6)) :
    wordWidth (u ++ v) = wordWidth u + wordWidth v := by
  induction u with
  | nil => simp [wordWidth]
  | cons i u ih => simp [wordWidth, ih, Nat.add_assoc]

/-- Within one width class, one word extends another only if they coincide. -/
public theorem eq_of_prefix {d : ℕ} {u v : List (Fin 6)}
    (hu : u ∈ words d) (hv : v ∈ words d) (hp : u <+: v) : u = v := by
  obtain ⟨t, rfl⟩ := hp
  have h₁ := (mem_words_iff _ _).mp hu
  have h₂ := (mem_words_iff _ _).mp hv
  rw [wordWidth_append, h₁] at h₂
  have ht := (mem_words_iff 0 t).mpr (by omega)
  have he : t = [] := by simpa [words] using ht
  simp [he]

/-- The count is the cardinality of distinct lists, independent of ordering. -/
public def count (d : ℕ) : ℕ := (words d).card

public theorem count_zero : count 0 = 1 := by decide
public theorem count_one : count 1 = 2 := by decide

public theorem count_succ_succ (d : ℕ) :
    count (d + 2) = 2 * count (d + 1) + 4 * count d := by
  have hs : short.card = 2 := by decide
  have hl : long.card = 4 := by decide
  unfold count
  rw [words, Finset.card_union_of_disjoint (disjoint_heads _ _)]
  simp only [prepend, Finset.card_map, Finset.card_product, hs, hl]

/-- The positive root of the characteristic equation r² = 2r + 4. -/
public noncomputable def growth : ℝ := 1 + Real.sqrt 5

private theorem growth_sq : growth ^ 2 = 2 * growth + 4 := by
  have h := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)
  unfold growth
  nlinarith

/-- Explicit two-sided bounds at the exact exponential rate. -/
public theorem count_bounds (d : ℕ) :
    growth ^ d ≤ 2 * (count d : ℝ) ∧ (count d : ℝ) ≤ growth ^ d := by
  induction d using Nat.twoStepInduction with
  | zero => norm_num [count_zero]
  | one =>
    have h := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)
    have hpos := Real.sqrt_nonneg (5 : ℝ)
    rw [count_one, pow_one]
    unfold growth
    constructor <;> norm_num <;> nlinarith
  | more d ih₀ ih₁ =>
    have hpow : growth ^ (d + 2) = 2 * growth ^ (d + 1) + 4 * growth ^ d := by
      rw [pow_add, growth_sq, pow_succ growth d]
      ring
    rw [hpow, count_succ_succ]
    push_cast
    constructor <;> linarith [ih₀.1, ih₀.2, ih₁.1, ih₁.2]

end MathlibResearch.PrefixCapacity
