module

public import MathlibResearch.Extremal
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.IntervalCases

/-!
# A finite obstruction to lossless multiplication of interval extremizers

The upper bound uses a binary independent-set search. A cheap clique cover
groups consecutive pairs and triples of candidates. The kernel checks both
the search result and its general soundness proof.
-/

namespace MathlibResearch.SquareBlocks

private def smallSquare (d : ℤ) : Bool :=
  [1, 4, 9, 16, 25, 36, 49].contains d

private def clashes (x y : ℤ) : Bool :=
  smallSquare (x - y) || smallSquare (y - x)

private theorem has_root {d : ℤ} (hd : smallSquare d) : ∃ k : ℤ, 0 < k ∧ d = k ^ 2 := by
  simp [smallSquare] at hd
  rcases hd with h | h | h | h | h | h | h <;> subst d
  all_goals first | exact ⟨1, by decide, by decide⟩ | exact ⟨2, by decide, by decide⟩ |
    exact ⟨3, by decide, by decide⟩ | exact ⟨4, by decide, by decide⟩ |
    exact ⟨5, by decide, by decide⟩ | exact ⟨6, by decide, by decide⟩ |
    exact ⟨7, by decide, by decide⟩

private theorem no_clash {A : Finset ℤ} (hs : AvoidsSquares (A : Set ℤ))
    {x y : ℤ} (hx : x ∈ A) (hy : y ∈ A) : clashes x y = false := by
  have H {a b : ℤ} (ha : a ∈ A) (hb : b ∈ A) : smallSquare (a-b) = false := by
    by_contra! h
    obtain ⟨k, hk, he⟩ := has_root (Bool.eq_true_of_not_eq_false h)
    have heq := hs ha hb k he
    rw [heq, sub_self] at he
    nlinarith
  simp [clashes, H hx hy, H hy hx]

private def weight (A : Finset ℤ) (x : ℤ) : ℕ := if x ∈ A then 1 else 0
private def mass (A : Finset ℤ) (xs : List ℤ) : ℕ := (xs.map (weight A)).sum

private theorem mass_cons (A : Finset ℤ) (x : ℤ) (xs : List ℤ) :
    mass A (x :: xs) = weight A x + mass A xs := by simp [mass]

private theorem weight_le (A : Finset ℤ) (x : ℤ) : weight A x ≤ 1 := by
  simp [weight]; split <;> decide

private theorem pair_le {A : Finset ℤ} (hs : AvoidsSquares (A : Set ℤ))
    {x y : ℤ} (h : clashes x y = true) : weight A x + weight A y ≤ 1 := by
  by_cases hx : x ∈ A <;> by_cases hy : y ∈ A
  · simp [no_clash hs hx hy] at h
  all_goals simp [weight, hx, hy]

private def capacity : List ℤ → ℕ
  | [] => 0
  | [_] => 1
  | x :: y :: ys =>
    if clashes x y then
      match ys with
      | [] => 1
      | z :: zs => if clashes x z && clashes y z then 1 + capacity zs else 1 + capacity (z :: zs)
    else 1 + capacity (y :: ys)

private theorem mass_le_capacity {A : Finset ℤ} (hs : AvoidsSquares (A : Set ℤ)) :
    ∀ xs : List ℤ, mass A xs ≤ capacity xs
  | [] => by rfl
  | [x] => by simpa [mass, capacity] using weight_le A x
  | x :: y :: ys => by
    rw [capacity.eq_def]
    by_cases hxy : clashes x y = true
    · simp only [hxy, ↓reduceIte]
      cases ys with
      | nil => simpa [mass] using pair_le hs hxy
      | cons z zs =>
        by_cases h : (clashes x z && clashes y z) = true
        · have h₁ := pair_le hs hxy
          have h₂ := pair_le hs (Bool.and_eq_true_iff.mp h).1
          have h₃ := pair_le hs (Bool.and_eq_true_iff.mp h).2
          have ht := mass_le_capacity hs zs
          simp only [h, ↓reduceIte, mass_cons]
          omega
        · have hp := pair_le hs hxy
          have ht := mass_le_capacity hs (z :: zs)
          simp [h]
          rw [mass_cons, mass_cons]
          omega
    · have hx := weight_le A x
      have ht := mass_le_capacity hs (y :: ys)
      simp [hxy]
      rw [mass_cons]
      omega

private theorem mass_filter {A : Finset ℤ} (hs : AvoidsSquares (A : Set ℤ)) {x : ℤ}
    (hx : x ∈ A) (xs : List ℤ) : mass A (xs.filter fun y ↦ !clashes x y) = mass A xs := by
  induction xs with
  | nil => rfl
  | cons y ys ih =>
    by_cases hy : clashes x y = true
    · have hn : y ∉ A := fun h ↦ by simp [no_clash hs hx h] at hy
      simp [hy, mass_cons, weight, hn, ih]
    · simp [Bool.eq_false_iff.mpr hy, mass_cons, ih]

private def search : ℕ → ℕ → List ℤ → Bool
  | fuel, k, xs =>
    if capacity xs ≤ k then true else
      match fuel, k, xs with
      | t + 1, b + 1, x :: tail =>
        search t (b + 1) tail && search t b (tail.filter fun y ↦ !clashes x y)
      | _, _, _ => false

private theorem search_sound {A : Finset ℤ} (hs : AvoidsSquares (A : Set ℤ)) :
    ∀ (fuel k : ℕ) (xs : List ℤ), search fuel k xs = true → mass A xs ≤ k := by
  intro fuel
  induction fuel with
  | zero =>
    intro k xs h
    simp [search] at h
    exact (mass_le_capacity hs xs).trans h
  | succ fuel ih =>
    intro k xs h
    by_cases hcap : capacity xs ≤ k
    · exact (mass_le_capacity hs xs).trans hcap
    · rw [search.eq_def] at h
      simp only [hcap, ite_false] at h
      cases k with
      | zero => simp at h
      | succ b =>
        cases xs with
        | nil => simp at h
        | cons x tail =>
          obtain ⟨hskip, htake⟩ := Bool.and_eq_true_iff.mp h
          by_cases hx : x ∈ A
          · have ht := ih b _ htake
            rw [mass_filter hs hx] at ht
            simp [mass_cons, weight, hx]; omega
          · simpa [mass_cons, weight, hx] using ih (b+1) _ hskip

-- An ordering of [0,54) that puts many small cliques next to each other.
private def vertices : List ℤ :=
  [3,4,15,14,28,53,37,11,36,35,10,26,27,52,43,13,12,48,23,39,30,5,21,46,47,22,6,31,
   16,7,32,50,41,25,40,24,49,29,45,20,42,38,8,17,33,19,44,9,18,34,2,51,0,1]

set_option maxRecDepth 32768 in
set_option maxHeartbeats 0 in
private theorem search54 : search 54 15 vertices = true := by decide +kernel

private theorem mass_length (A : Finset ℤ) (xs : List ℤ) :
    (xs.filter (fun x => decide (x ∈ A))).length = mass A xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases hx : x ∈ A <;> simp [hx, mass_cons, weight, ih, Nat.add_comm]

private theorem support_upper {k fuel : ℕ} {xs : List ℤ} {A : Finset ℤ}
    (hcover : A ⊆ xs.toFinset) (hs : AvoidsSquares (A : Set ℤ))
    (hcheck : search fuel k xs = true) : A.card ≤ k := by
  have hsub : A ⊆ (xs.filter (fun x => decide (x ∈ A))).toFinset := by
    intro x hx
    apply List.mem_toFinset.mpr
    exact List.mem_filter.mpr ⟨List.mem_toFinset.mp (hcover hx), by simpa⟩
  calc
    A.card ≤ _ := Finset.card_le_card hsub
    _ ≤ _ := List.toFinset_card_le _
    _ = _ := mass_length A xs
    _ ≤ k := search_sound hs fuel k xs hcheck

private theorem interval_upper {N k fuel : ℕ} {xs : List ℤ}
    (hcover : Finset.Ico (0 : ℤ) N ⊆ xs.toFinset) (hcheck : search fuel k xs = true) :
    D N ≤ k := by
  obtain ⟨A, ha, hs, hc⟩ := exists_extremizer N
  rw [← hc]
  exact support_upper (fun _ hx ↦ hcover (Finset.mem_Ico.mpr (ha hx))) hs hcheck

private theorem interval_lower {N : ℕ} (hN : N ≤ 54) (A : Finset ℤ)
    (ha : ∀ x ∈ A, 0 ≤ x ∧ x < (N : ℤ))
    (hc : ∀ x ∈ A, ∀ y ∈ A, ∀ k ∈ Finset.Icc (-7 : ℤ) 7, x-y = k ^ 2 → x=y) :
    A.card ≤ D N := by
  apply card_le_D (fun x hx ↦ ha x hx)
  intro x y hx hy k he
  have hx' := ha x hx
  have hy' := ha y hy
  have hcast : (N : ℤ) ≤ 54 := by exact_mod_cast hN
  apply hc x hx y hy k _ he
  apply Finset.mem_Icc.mpr
  constructor
  · by_contra! hk
    have hle : k ≤ -8 := by omega
    nlinarith [mul_nonneg_of_nonpos_of_nonpos (show k + 8 ≤ 0 by omega) (show k ≤ 0 by omega)]
  · by_contra! hk
    have hle : 8 ≤ k := by omega
    nlinarith [mul_nonneg (show 0 ≤ k - 8 by omega) (show 0 ≤ k by omega)]

public theorem D_three : D 3 = 2 := by
  apply le_antisymm
  · exact interval_upper (xs := [0,1,2]) (fuel := 3) (by decide) (by decide)
  · let A : Finset ℤ := {0,2}
    exact (by decide : 2 ≤ A.card).trans (interval_lower (by decide) A (by decide) (by decide))

public theorem D_eighteen : D 18 = 8 := by
  apply le_antisymm
  · exact interval_upper (xs := (List.range 18).map Int.ofNat) (fuel := 18) (by decide) (by decide +kernel)
  · let A : Finset ℤ := {0,2,5,7,10,12,15,17}
    exact (by decide : 8 ≤ A.card).trans (interval_lower (by decide) A (by decide) (by decide +kernel))

public theorem D_fifty_four : D 54 = 15 := by
  apply le_antisymm
  · exact interval_upper (by decide) search54
  · let A : Finset ℤ := {0,2,5,7,10,13,15,20,34,37,39,42,44,47,52}
    exact (by decide : 15 ≤ A.card).trans (interval_lower (by decide) A (by decide) (by decide +kernel))

/-- Even on positive interval lengths, D(NM) may fall strictly below D(N)D(M). -/
public theorem lossless_multiplication_fails : D (3 * 18) < D 3 * D 18 := by
  change D 54 < D 3 * D 18
  rw [D_fifty_four, D_three, D_eighteen]
  decide

private def prefix23 : List ℤ := [0,2,5,7,10,12,15,17,20,22]
private def intsBelow (n : ℕ) := (List.range n).map Int.ofNat
private def extensionSupport := prefix23 ++ (intsBelow 38).filter (fun z ↦ 23 ≤ z)

public theorem D_twenty_three : D 23 = 10 := by
  apply le_antisymm
  · exact interval_upper (xs := intsBelow 23) (fuel := 23) (by decide) (by decide +kernel)
  · exact (by decide : 10 ≤ prefix23.toFinset.card).trans
      (interval_lower (by decide) prefix23.toFinset (by decide) (by decide +kernel))

set_option maxRecDepth 32768 in
set_option maxHeartbeats 0 in
public theorem D_thirty_eight : D 38 = 12 := by
  apply le_antisymm
  · exact interval_upper (xs := intsBelow 38) (fuel := 38) (by decide) (by decide +kernel)
  · let A : Finset ℤ := {0,3,5,10,15,17,20,22,27,32,34,37}
    exact (by decide : 12 ≤ A.card).trans (interval_lower (by decide) A (by decide) (by decide +kernel))

private theorem conditioned_prefix_checks :
    ∀ z ∈ intsBelow 23, z ∉ prefix23 →
      search 23 9 ((intsBelow 23).filter (fun x ↦ !clashes z x)) = true := by
  decide +kernel

/-- Even allowing arbitrary deletions from an exact interior maximizer,
its union with the whole exterior cannot attain the combined optimum. -/
public theorem exact_prefix_cannot_extend {A E : Finset ℤ}
    (hA : A ⊆ Finset.Ico (0 : ℤ) 23) (freeA : AvoidsSquares (A : Set ℤ))
    (hcard : A.card = D 23) (hE : E ⊆ A ∪ Finset.Ico 23 38)
    (freeE : AvoidsSquares (E : Set ℤ)) : E.card ≤ 11 ∧ E.card < D 38 := by
  have inList : Finset.Ico (0 : ℤ) 23 ⊆ (intsBelow 23).toFinset := by decide
  have exactSupport : A ⊆ prefix23.toFinset := by
    intro z hz
    by_contra hn
    have chk := conditioned_prefix_checks z (List.mem_toFinset.mp (inList (hA hz)))
      (fun h ↦ hn (List.mem_toFinset.mpr h))
    have covered : A ⊆ ((intsBelow 23).filter (fun x ↦ !clashes z x)).toFinset := by
      intro x hx
      exact List.mem_toFinset.mpr (List.mem_filter.mpr
        ⟨List.mem_toFinset.mp (inList (hA hx)), by simp [no_clash freeA hz hx]⟩)
    have hsmall := support_upper covered freeA chk
    rw [D_twenty_three] at hcard
    omega
  have inc : prefix23.toFinset ∪ Finset.Ico (23 : ℤ) 38 ⊆ extensionSupport.toFinset := by decide
  have covered : E ⊆ extensionSupport.toFinset := by
    intro x hx
    exact inc (Finset.mem_union.mpr ((Finset.mem_union.mp (hE hx)).imp_left (fun hz ↦ exactSupport hz)))
  have h := support_upper covered freeE (by decide +kernel : search 38 11 extensionSupport = true)
  exact ⟨h, D_thirty_eight ▸ (by omega : E.card < 12)⟩

#print axioms exact_prefix_cannot_extend

end MathlibResearch.SquareBlocks
