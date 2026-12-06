module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Set.Lattice.Indexed
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Data.Int.GCD
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

private theorem descend_square {q d k : ℤ} (hq : q ≠ 0) (he : q ^ 2 * d = k ^ 2) :
    ∃ s : ℤ, d = s ^ 2 := by
  have hd : q ^ 2 ∣ k ^ 2 := ⟨d, he.symm⟩
  obtain ⟨s, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hd
  refine ⟨s, mul_left_cancel₀ (pow_ne_zero 2 hq) ?_⟩
  linear_combination he

/-- After any common low prefix of length n, a 0 versus a 2 excludes a square
difference for arbitrary higher tails. The opposite difference also has this form. -/
public theorem first_digit_two_mod_four {n : ℕ} (a k : ℤ) :
    (4 : ℤ) ^ n * (4 * a + 2) ≠ k ^ 2 := by
  intro he
  have hpow : (4 : ℤ) ^ n = ((2 : ℤ) ^ n) ^ 2 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul]; norm_num
  rw [hpow] at he
  obtain ⟨s, hs⟩ := descend_square (pow_ne_zero n (by decide : (2 : ℤ) ≠ 0)) he
  have hm := Int.sq_emod_four s
  omega

/-- The head of the list is the least significant digit. False and true
represent the base-four digits 0 and 2, respectively. -/
@[expose] public def wordCode : List Bool → ℤ → ℤ
  | [], x => x
  | b :: bs, x => 4 * wordCode bs x + (if b then 2 else 0)

public theorem wordCode_affine (w : List Bool) (x : ℤ) :
    wordCode w x = wordCode w 0 + (4 : ℤ) ^ w.length * x := by
  induction w with
  | nil => simp [wordCode]
  | cons b bs ih => simp only [wordCode, List.length_cons, pow_succ]; rw [ih]; ring

public theorem wordCode_injective (w : List Bool) : Function.Injective (wordCode w) := by
  intro x y he
  simp only [wordCode_affine w x, wordCode_affine w y, add_right_inj] at he
  exact mul_left_cancel₀ (pow_ne_zero _ (by decide : (4 : ℤ) ≠ 0)) he

/-- A tail in [0,N) gives a codeword below 4^length * N. -/
public theorem wordCode_bounds (w : List Bool) {x N : ℤ} (hx : x ∈ Set.Ico 0 N) :
    wordCode w x ∈ Set.Ico 0 ((4 : ℤ) ^ w.length * N) := by
  obtain ⟨hx₀, hx₁⟩ := hx
  induction w with
  | nil => simpa [wordCode] using And.intro hx₀ hx₁
  | cons b bs ih =>
    obtain ⟨ih₀, ih₁⟩ := ih
    have hstep : wordCode bs x + 1 ≤ (4 : ℤ) ^ bs.length * N := by omega
    cases b <;> simp only [wordCode, List.length_cons, pow_succ, Set.mem_Ico,
      Bool.false_eq_true, ↓reduceIte, add_zero] <;> constructor <;> linarith

/-- Two prefixes differ before either prefix ends. -/
@[expose] public def Diverges : List Bool → List Bool → Prop
  | a :: u, b :: v => a ≠ b ∨ Diverges u v
  | _, _ => False

public theorem wordCode_no_cross_square : ∀ {u v : List Bool}, Diverges u v →
    ∀ x y k : ℤ, wordCode u x - wordCode v y ≠ k ^ 2
  | a :: u, b :: v, huv, x, y, k => by
    intro he
    by_cases hab : a = b
    · subst b
      have htail : Diverges u v := huv.resolve_left (by simp)
      obtain ⟨s, hs⟩ := descend_square (q := 2) (by decide)
        (d := wordCode u x - wordCode v y) (k := k) (by
          simp only [wordCode] at he
          linear_combination he)
      exact wordCode_no_cross_square htail x y s hs
    · cases a <;> cases b <;> simp_all only [wordCode, ↓reduceIte, Bool.false_eq_true,
        not_true_eq_false, Bool.true_eq_false, add_zero]
      · apply first_digit_two_mod_four (n := 0) (wordCode u x - wordCode v y - 1) k
        linear_combination he
      · apply first_digit_two_mod_four (n := 0) (wordCode u x - wordCode v y) k
        linear_combination he

public theorem wordCode_avoids {A : Set ℤ} (hA : AvoidsSquares A) (w : List Bool) :
    AvoidsSquares (wordCode w '' A) := by
  induction w with
  | nil => simpa [wordCode] using hA
  | cons b bs ih =>
    rintro _ _ ⟨x, hx, rfl⟩ ⟨y, hy, rfl⟩ k he
    simp only [wordCode] at he ⊢
    obtain ⟨s, hs⟩ := descend_square (q := 2) (by decide)
      (d := wordCode bs x - wordCode bs y) (k := k) (by linear_combination he)
    rw [ih ⟨x, hx, rfl⟩ ⟨y, hy, rfl⟩ s hs]

/-- Packing may use arbitrary (also infinite) sets in the different slices. -/
public theorem avoids_iUnion_of_cross {ι : Type*} {A : ι → Set ℤ}
    (ha : ∀ i, AvoidsSquares (A i))
    (hc : ∀ i j, i ≠ j → ∀ x ∈ A i, ∀ y ∈ A j, ∀ k : ℤ, x-y ≠ k^2) :
    AvoidsSquares (⋃ i, A i) := by
  intro x y hx hy k he
  obtain ⟨i, hx⟩ := Set.mem_iUnion.mp hx
  obtain ⟨j, hy⟩ := Set.mem_iUnion.mp hy
  by_cases hij : i = j
  · subst j; exact ha i hx hy k he
  · exact (hc i j hij x hx y hy k he).elim

public theorem prefix_packing_avoids {ι : Type*} (tags : ι → List Bool)
    (hp : ∀ i j, i ≠ j → Diverges (tags i) (tags j))
    (A : ι → Set ℤ) (hA : ∀ i, AvoidsSquares (A i)) :
    AvoidsSquares (⋃ i, wordCode (tags i) '' A i) := by
  refine avoids_iUnion_of_cross (fun i ↦ wordCode_avoids (hA i) _) ?_
  rintro i j hij _ ⟨x, _, rfl⟩ _ ⟨y, _, rfl⟩ k
  exact wordCode_no_cross_square (hp i j hij) x y k

private theorem diverges_symm : ∀ {u v : List Bool}, Diverges u v → Diverges v u
  | _ :: _, _ :: _, .inl h => .inl h.symm
  | _ :: _, _ :: _, .inr h => .inr (diverges_symm h)

private theorem diverges_same_length : ∀ {u v : List Bool},
    u.length = v.length → u ≠ v → Diverges u v
  | [], [], _, hn => (hn rfl).elim
  | a :: u, b :: v, hh, hn => by
    by_cases hab : a = b
    · subst b
      exact .inr (diverges_same_length (by simpa using hh) (fun he ↦ hn (he ▸ rfl)))
    · exact .inl hab

private theorem pad_common (n : ℕ) {u v : List Bool} (h : Diverges u v) :
    Diverges (List.replicate n false ++ u) (List.replicate n false ++ v) := by
  induction n with
  | zero => simpa using h
  | succ n ih => simpa [List.replicate_succ, Diverges] using ih

private theorem pad_shorter {n m : ℕ} (hn : n < m) (u v : List Bool) :
    Diverges (List.replicate n false ++ true :: u) (List.replicate m false ++ true :: v) := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => omega
    | succ m => simp [List.replicate_succ, Diverges]
  | succ n ih =>
    cases m with
    | zero => omega
    | succ m => simpa [List.replicate_succ, Diverges] using ih (by omega : n < m)

/-- A self-delimiting family indexed by all finite binary words. It supplies
2^k distinct prefixes of length 2*k+1 for each k. -/
@[expose] public def packingTag (w : List Bool) : List Bool :=
  List.replicate w.length false ++ true :: w

public theorem packingTag_length (w : List Bool) : (packingTag w).length = 2 * w.length + 1 := by
  simp [packingTag]; omega

public theorem packingTag_diverges {u v : List Bool} (hn : u ≠ v) :
    Diverges (packingTag u) (packingTag v) := by
  rcases lt_trichotomy u.length v.length with h | h | h
  · exact pad_shorter h u v
  · unfold packingTag
    rw [h]
    exact pad_common _ (.inr (diverges_same_length h hn))
  · exact diverges_symm (pad_shorter h v u)

public theorem countable_packing_avoids (A : List Bool → Set ℤ)
    (ha : ∀ w, AvoidsSquares (A w)) :
    AvoidsSquares (⋃ w, wordCode (packingTag w) '' A w) :=
  prefix_packing_avoids packingTag (fun _ _ ↦ packingTag_diverges) A ha

/-- Double counting bad pairs finds a translation preserving at least half
the new points whenever each point loses at most half the translations. -/
public theorem exists_translate_half {α β : Type*} (T : Finset α) (B : Finset β)
    (Bad : α → β → Prop) [DecidableRel Bad] {K : ℕ} (hne : T.Nonempty)
    (hnum : 2 * K ≤ T.card) (hbad : ∀ b ∈ B, (T.filter fun t ↦ Bad t b).card ≤ K) :
    ∃ t ∈ T, B.card ≤ 2 * (B.filter fun b ↦ ¬ Bad t b).card := by
  have htotal : ∑ t ∈ T, (B.filter (Bad t)).card ≤ B.card * K := calc
    _ = ∑ b ∈ B, (T.filter fun t ↦ Bad t b).card :=
      Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow Bad
    _ ≤ ∑ _b ∈ B, K := Finset.sum_le_sum hbad
    _ = _ := by simp
  by_contra! hfail
  have hpoint (t : α) (ht : t ∈ T) : B.card < 2 * (B.filter (Bad t)).card := by
    have hx := Finset.card_filter_add_card_filter_not (s := B) (Bad t)
    have hy := hfail t ht
    omega
  have hlt := Finset.sum_lt_sum_of_nonempty hne hpoint
  simp only [Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum] at hlt
  have hle := Nat.mul_le_mul_left 2 htotal
  have hbound := Nat.mul_le_mul_right B.card hnum
  rw [mul_comm B.card K, ← mul_assoc] at hle
  exact (not_lt_of_ge (hle.trans hbound)) (by simpa using hlt)

/-- For a fixed new point b and old point s each positive root r gives at
most one translation. The general averaging lemma then supplies the subset. -/
public theorem exists_translate_avoiding_old_squares (T B S : Finset ℤ) (z H : ℤ) (R : ℕ)
    (hH : 0 < H) (hne : T.Nonempty) (hsize : 2 * (S.card * R) ≤ T.card) :
    ∃ t ∈ T, ∃ B' ⊆ B, B.card ≤ 2 * B'.card ∧ ∀ b ∈ B', ∀ s ∈ S,
      ∀ r : ℕ, 0 < r → r ≤ R → z + H * (t + b) - s ≠ (r : ℤ) ^ 2 := by
  classical
  let roots := Finset.Icc 1 R
  let Bad (t b : ℤ) := ∃ s ∈ S, ∃ r ∈ roots, z + H * (t + b) - s = (r : ℤ) ^ 2
  have hbad (b : ℤ) : (T.filter fun t ↦ Bad t b).card ≤ S.card * R := by
    let offsets (s : ℤ) := roots.image (fun r : ℕ => ((r : ℤ) ^ 2 + s - z) / H - b)
    have hcover : (T.filter fun t ↦ Bad t b) ⊆ S.biUnion offsets := by
      intro t ht
      obtain ⟨s, hs, r, hr, he⟩ := (Finset.mem_filter.mp ht).2
      refine Finset.mem_biUnion.mpr ⟨s, hs, Finset.mem_image.mpr ⟨r, hr, ?_⟩⟩
      have heq : (r : ℤ) ^ 2 + s - z = H * (t+b) := by linarith
      simp [heq, hH.ne']
    apply (Finset.card_le_card hcover).trans (Finset.card_biUnion_le_card_mul _ _ R ?_)
    intro s _
    exact Finset.card_image_le.trans (by simp [roots])
  obtain ⟨t, ht, hmany⟩ := exists_translate_half T B Bad hne hsize (fun b _ ↦ hbad b)
  refine ⟨t, ht, _, Finset.filter_subset (fun b ↦ ¬ Bad t b) B, hmany, ?_⟩
  intro b hb s hs r hr₀ hr₁ he
  exact (Finset.mem_filter.mp hb).2 ⟨s, hs, r, Finset.mem_Icc.mpr ⟨hr₀, hr₁⟩, he⟩

end MathlibResearch.SquareBlocks
