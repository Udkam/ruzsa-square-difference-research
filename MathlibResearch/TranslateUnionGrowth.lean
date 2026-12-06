module

public import MathlibResearch.DilationCovers
public import Mathlib.Algebra.Order.Floor.Div
import MathlibResearch.GrowthExponent
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- The points present after adjoining one translate. -/
@[expose] public def translateUnion (B : Finset ℤ) (h : ℤ) : Finset ℤ :=
  B ∪ B.image (fun x ↦ x + h)

/-- If no two endpoints are separated by `L*h`, every run contributes at most
`L` points per new point in the translated union. -/
public theorem card_le_translateUnion_gain_of_gap (B : Finset ℤ) (h : ℤ) (L : ℕ)
    (hgap : ∀ x ∈ B, x + (L : ℤ)*h ∉ B) :
    B.card ≤ L * ((translateUnion B h).card - B.card) := by
  let f : ℤ → ℤ := fun x ↦ x + h
  have hf : Function.Injective f := fun _ _ e ↦ add_right_cancel e
  have heval (i : ℕ) (x : ℤ) : (f^[i]) x = x + (i : ℤ)*h := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [Function.iterate_succ_apply', ih]
      dsimp [f]
      ring
  have hempty : orbitRunStarts B f L = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro x hx
    have hall := (mem_orbitRunStarts L).mp hx
    exact hgap x (by simpa using hall 0 (Nat.zero_le _)) (heval L x ▸ hall L le_rfl)
  have himage : (B.filter (fun x ↦ f x ∉ B)).image f = translateUnion B h \ B := by
    ext y
    simp [translateUnion, f]
  have hcard := congrArg Finset.card himage
  rw [Finset.card_image_of_injective _ hf, Finset.card_sdiff_of_subset
    (show B ⊆ translateUnion B h from Finset.subset_union_left)] at hcard
  have hruns := card_le_orbitRunStarts_add_exits B f hf L
  simpa [hempty, hcard] using hruns

/-- Adjoining any positive step to a subset of an interval of length `n`
creates at least one new point for every ceiling `n/h` original points. -/
public theorem card_le_ceilDiv_mul_translateUnion_gain (B : Finset ℤ) {n h : ℕ} (hh : 0 < h)
    (hB : (B : Set ℤ) ⊆ Set.Ico 0 (n : ℤ)) :
    B.card ≤ (n ⌈/⌉ h) * ((translateUnion B h).card - B.card) := by
  apply card_le_translateUnion_gain_of_gap
  intro x hx hy
  have hlen : n ≤ h * (n ⌈/⌉ h) := (ceilDiv_le_iff_le_mul hh).mp le_rfl
  have hlen' : (n : ℤ) ≤ (n ⌈/⌉ h : ℕ) * (h : ℤ) := by
    rw [mul_comm]
    exact_mod_cast hlen
  have hx' := (hB hx).1
  have hy' := (hB hy).2
  linarith

/-- If the union avoids square differences and `c*h` is a positive square,
a run of `c` points would put its start and the next translated endpoint
at square distance. Hence at most `c-1` original points are charged per new point. -/
public theorem card_le_square_mul_translateUnion_gain (B : Finset ℤ) {h r : ℤ} {c : ℕ}
    (hc : 0 < c) (hr : r ≠ 0) (hsq : (c : ℤ)*h = r^2)
    (hsafe : AvoidsSquares (translateUnion B h : Set ℤ)) :
    B.card ≤ (c-1) * ((translateUnion B h).card - B.card) := by
  obtain ⟨L, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hc.ne'
  simp only [Nat.succ_sub_one]
  apply card_le_translateUnion_gain_of_gap
  intro x hx hy
  have hstart : x ∈ translateUnion B h := Finset.mem_union_left _ hx
  have hend : (x + (L : ℤ)*h) + h ∈ translateUnion B h :=
    Finset.mem_union_right _ (Finset.mem_image.mpr ⟨_, hy, rfl⟩)
  have hdiff : ((x + (L : ℤ)*h) + h) - x = r^2 := by
    rw [← hsq]
    push_cast
    ring
  have heq := hsafe hend hstart r hdiff
  rw [heq, sub_self] at hdiff
  exact hr (sq_eq_zero_iff.mp hdiff.symm)

/-- For a step in the squareclass of `c`, each exit accounts for at most `c-1` points. -/
public theorem card_le_squareclass_translateUnion_gain (B : Finset ℤ) {c : ℕ} {u : ℤ}
    (hc : 0 < c) (hu : u ≠ 0)
    (hsafe : AvoidsSquares (translateUnion B ((c : ℤ)*u^2) : Set ℤ)) :
    B.card ≤ (c-1) * ((translateUnion B ((c : ℤ)*u^2)).card - B.card) := by
  apply card_le_square_mul_translateUnion_gain B (r := (c : ℤ)*u) hc _ _ hsafe
  · exact mul_ne_zero (by exact_mod_cast hc.ne') hu
  · ring

/-- The extremal bound also holds in an interval beginning at an arbitrary integer. -/
public theorem card_le_D_of_translated_Ico {N : ℕ} {a : ℤ} {B : Finset ℤ}
    (hB : (B : Set ℤ) ⊆ Set.Ico a (a + N)) (hs : AvoidsSquares (B : Set ℤ)) :
    B.card ≤ D N := by
  let shift : ℤ ↪ ℤ := ⟨fun x ↦ x - a, fun _ _ h ↦ sub_left_inj.mp h⟩
  rw [← Finset.card_map shift (s := B)]
  apply card_le_D
  · intro z hz
    obtain ⟨x, hx, rfl⟩ := Finset.mem_map.mp hz
    obtain ⟨hl, hu⟩ := hB hx
    change 0 ≤ x - a ∧ x - a < N
    omega
  · intro x y hx hy k he
    obtain ⟨u, hu, rfl⟩ := Finset.mem_map.mp hx
    obtain ⟨v, hv, rfl⟩ := Finset.mem_map.mp hy
    change (u-a) - (v-a) = k^2 at he
    rw [hs hu hv k (by omega)]

/-- For sets in two windows, count the union inside their span and the
intersection inside the overlap. Natural subtraction includes disjoint windows. -/
public theorem two_window_card_le_D {m n h : ℕ} {A B : Finset ℤ}
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 (m : ℤ))
    (hB : (B : Set ℤ) ⊆ Set.Ico (h : ℤ) ((h : ℤ) + n))
    (hs : AvoidsSquares ((A ∪ B : Finset ℤ) : Set ℤ)) :
    A.card + B.card ≤ D (max m (h+n)) + D (min n (m-h)) := by
  rw [← Finset.card_union_add_card_inter]
  apply Nat.add_le_add
  · apply card_le_D _ hs
    intro x hx
    rcases Finset.mem_union.mp hx with ha | hb
    · obtain ⟨hl, hu⟩ := hA ha
      exact ⟨hl, hu.trans_le (by exact_mod_cast Nat.le_max_left m (h+n))⟩
    · obtain ⟨hl, hu⟩ := hB hb
      have hright : (h : ℤ) + n ≤ (max m (h+n) : ℕ) := by
        exact_mod_cast Nat.le_max_right m (h+n)
      exact ⟨by omega, hu.trans_le hright⟩
  · apply card_le_D_of_translated_Ico (a := (h : ℤ))
    · intro x hx
      obtain ⟨ha, hb⟩ := Finset.mem_inter.mp hx
      obtain ⟨_, hua⟩ := hA ha
      obtain ⟨hl, hub⟩ := hB hb
      exact ⟨hl, by omega⟩
    · intro x y hx hy
      exact hs (Finset.mem_union_left _ (Finset.mem_inter.mp hx).1)
        (Finset.mem_union_left _ (Finset.mem_inter.mp hy).1)

/-- A set and a square-difference-free translate union obey the equal-window bound. -/
public theorem two_mul_card_le_D_add_D_of_translateUnion {n h : ℕ} {B : Finset ℤ}
    (hB : (B : Set ℤ) ⊆ Set.Ico 0 (n : ℤ))
    (hs : AvoidsSquares (translateUnion B h : Set ℤ)) :
    2*B.card ≤ D (n+h) + D (n-h) := by
  have htranslate : (B.image (fun x ↦ x + (h : ℤ)) : Set ℤ) ⊆ Set.Ico (h : ℤ) ((h : ℤ)+n) := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hl, hu⟩ := hB hx
    constructor <;> omega
  have hinj : Function.Injective (fun x : ℤ ↦ x + (h : ℤ)) := fun _ _ e ↦ add_right_cancel e
  have bound := two_window_card_le_D hB htranslate hs
  simpa only [Finset.card_image_of_injective _ hinj, max_eq_right (by omega : n ≤ n+h),
    min_eq_right (Nat.sub_le n h), Nat.add_comm h n, two_mul] using bound

/-- The actual points of a finite set in a half-open integer window. -/
@[expose] public def windowSlice (E : Finset ℤ) (a : ℤ) (n : ℕ) : Finset ℤ :=
  E ∩ Finset.Ico a (a+n)

private theorem mem_windowSlice {E : Finset ℤ} {a x : ℤ} {n : ℕ} :
    x ∈ windowSlice E a n ↔ x ∈ E ∧ a ≤ x ∧ x < a+n := by simp [windowSlice]

/-- The exact correction in the two-window count is the overlap minus the gap. -/
public theorem endpoint_window_count_identity {E : Finset ℤ} {n h : ℕ}
    (hE : (E : Set ℤ) ⊆ Set.Ico 0 ((n+h : ℕ) : ℤ)) :
    (windowSlice E 0 n).card + (windowSlice E h n).card + (windowSlice E n (h-n)).card =
      E.card + (windowSlice E h (n-h)).card := by
  let A := windowSlice E 0 n
  let B := windowSlice E h n
  have hsub : A ∪ B ⊆ E := Finset.union_subset Finset.inter_subset_left Finset.inter_subset_left
  have hinter : A ∩ B = windowSlice E h (n-h) := by
    ext x
    simp only [A, B, Finset.mem_inter, mem_windowSlice, zero_add]
    constructor
    · rintro ⟨⟨hx, _, hxn⟩, ⟨_, hhx, _⟩⟩
      exact ⟨hx, hhx, by omega⟩
    · rintro ⟨hx, hhx, hxn⟩
      obtain ⟨hl, hu⟩ := hE hx
      exact ⟨⟨hx, hl, by omega⟩, hx, hhx, by omega⟩
  have hgap : E \ (A ∪ B) = windowSlice E n (h-n) := by
    ext x
    simp only [A, B, Finset.mem_sdiff, Finset.mem_union, mem_windowSlice, zero_add]
    constructor
    · rintro ⟨hx, hout⟩
      obtain ⟨hl, hu⟩ := hE hx
      have hn : ¬x < (n : ℤ) := fun hx' ↦ hout (.inl ⟨hx, hl, hx'⟩)
      have hh : ¬(h : ℤ) ≤ x := fun hx' ↦ hout (.inr ⟨hx, hx', by omega⟩)
      exact ⟨hx, by omega, by omega⟩
    · rintro ⟨hx, hnx, hxh⟩
      refine ⟨hx, ?_⟩
      rintro (⟨_, _, hxn⟩ | ⟨_, hhx, _⟩) <;> omega
  have H := Finset.card_union_add_card_inter A B
  have G := Finset.card_sdiff_add_card_eq_card hsub
  rw [hinter] at H
  rw [hgap] at G
  change A.card + B.card + _ = _
  omega

private theorem card_sub_D_le_of_complement_in_window {E J : Finset ℤ} {a : ℤ} {k : ℕ}
    (hs : AvoidsSquares (E : Set ℤ)) (hc : ((E \ J : Finset ℤ) : Set ℤ) ⊆ Set.Ico a (a+k)) :
    E.card - D k ≤ J.card := by
  have h := card_le_D_of_translated_Ico hc (by
    intro x y hx hy
    exact hs (Finset.mem_sdiff.mp hx).1 (Finset.mem_sdiff.mp hy).1)
  have := Finset.card_le_card_sdiff_add_card (s := E) (t := J)
  omega

/-- Both endpoint windows of length `n` omit at most `D h` points each.
Their total count omits at most the middle gap and double counts at most the overlap. -/
public theorem endpoint_window_bounds {E : Finset ℤ} {n h : ℕ}
    (hE : (E : Set ℤ) ⊆ Set.Ico 0 ((n+h : ℕ) : ℤ)) (hs : AvoidsSquares (E : Set ℤ)) :
    E.card - D h ≤ min (windowSlice E 0 n).card (windowSlice E h n).card ∧
    E.card - D (h-n) ≤ (windowSlice E 0 n).card + (windowSlice E h n).card ∧
    (windowSlice E 0 n).card + (windowSlice E h n).card ≤ D (n+h) + D (n-h) := by
  let A := windowSlice E 0 n
  let B := windowSlice E h n
  have missA : E.card - D h ≤ A.card := by
    apply card_sub_D_le_of_complement_in_window (a := (n : ℤ)) hs
    intro x hx
    obtain ⟨he, ha⟩ := Finset.mem_sdiff.mp hx
    obtain ⟨hl, hu⟩ := hE he
    have hnot : ¬x < (n : ℤ) := by
      intro hn
      exact ha (mem_windowSlice.mpr ⟨he, hl, by simpa using hn⟩)
    exact ⟨by omega, by omega⟩
  have missB : E.card - D h ≤ B.card := by
    apply card_sub_D_le_of_complement_in_window (a := 0) hs
    intro x hx
    obtain ⟨he, hb⟩ := Finset.mem_sdiff.mp hx
    obtain ⟨hl, hu⟩ := hE he
    have hnot : ¬(h : ℤ) ≤ x := by
      intro hh
      exact hb (mem_windowSlice.mpr ⟨he, hh, by omega⟩)
    exact ⟨hl, by omega⟩
  have hgap : (windowSlice E n (h-n)).card ≤ D (h-n) :=
    card_le_D_of_translated_Ico (fun _ hx ↦ (mem_windowSlice.mp hx).2)
      (fun _ _ hx hy ↦ hs (mem_windowSlice.mp hx).1 (mem_windowSlice.mp hy).1)
  have count := endpoint_window_count_identity hE
  change A.card + B.card + _ = _ at count
  have htotal : E.card - D (h-n) ≤ A.card + B.card := by omega
  refine ⟨le_min missA missB, htotal, ?_⟩
  have hA : (A : Set ℤ) ⊆ Set.Ico 0 (n : ℤ) := fun _ hx ↦ by
    simpa using (mem_windowSlice.mp hx).2
  have hB : (B : Set ℤ) ⊆ Set.Ico (h : ℤ) ((h : ℤ)+n) := fun _ hx ↦ (mem_windowSlice.mp hx).2
  have hsub : A ∪ B ⊆ E := Finset.union_subset Finset.inter_subset_left Finset.inter_subset_left
  have hhi := two_window_card_le_D hA hB (fun _ _ hx hy ↦ hs (hsub hx) (hsub hy))
  simpa only [Nat.add_comm h n, max_eq_right (Nat.le_add_right n h), min_eq_right (Nat.sub_le n h)] using hhi

/-- One nonempty extremizer realizes the endpoint bounds simultaneously for
every choice of window length and displacement in a fixed positive interval. -/
public theorem exists_extremizer_all_endpoint_windows {N : ℕ} (hN : 0 < N) :
    ∃ E : Finset ℤ, E.Nonempty ∧ (E : Set ℤ) ⊆ Set.Ico 0 (N : ℤ) ∧
      AvoidsSquares (E : Set ℤ) ∧ E.card = D N ∧ ∀ n h : ℕ, n+h=N →
      D N - D h ≤ min (windowSlice E 0 n).card (windowSlice E h n).card ∧
      D N - D (h-n) ≤ (windowSlice E 0 n).card + (windowSlice E h n).card ∧
      (windowSlice E 0 n).card + (windowSlice E h n).card ≤ D N + D (n-h) := by
  obtain ⟨E, hE, hs, hc⟩ := exists_extremizer N
  have hne : 0 < E.card := hc ▸ one_le_D hN
  refine ⟨E, Finset.card_pos.mp hne, hE, hs, hc, ?_⟩
  rintro n h rfl
  simpa only [hc] using endpoint_window_bounds hE hs

end MathlibResearch.SquareBlocks
