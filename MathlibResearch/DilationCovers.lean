module

public import MathlibResearch.Extremal
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Tactic.LinearCombination

namespace MathlibResearch.SquareBlocks

/-- A set avoiding every nonzero difference of the form k times an integer square. -/
@[expose] public def AvoidsDilatedSquares (k : ℕ) (A : Set ℤ) : Prop :=
  ∀ ⦃x y⦄, x ∈ A → y ∈ A → ∀ z : ℤ, x-y = k*z^2 → x = y

/-- Every residue class contributes at most D(N) vertices in an interval of length k*N. -/
public theorem card_le_dilated_square_bound {k N : ℕ} (hk : 0 < k) {A : Finset ℤ}
    (hi : (A : Set ℤ) ⊆ Set.Ico 0 ((k : ℤ)*N)) (hs : AvoidsDilatedSquares k (A : Set ℤ)) :
    A.card ≤ k * D N := by
  have hk' : 0 < (k : ℤ) := by exact_mod_cast hk
  let R := Finset.Ico (0 : ℤ) k
  have hr (x : ℤ) (_hx : x ∈ A) : x % k ∈ R :=
    Finset.mem_Ico.mpr ⟨Int.emod_nonneg _ hk'.ne', Int.emod_lt_of_pos _ hk'⟩
  have hf (r : ℤ) : (A.filter (fun x ↦ x % k = r)).card ≤ D N := by
    let F := A.filter (fun x ↦ x % k = r)
    let Q := F.image (fun x ↦ x / (k : ℤ))
    have repr {x : ℤ} (hx : x ∈ F) : r+k*(x/k) = x :=
      (Finset.mem_filter.mp hx).2 ▸ Int.emod_add_mul_ediv x k
    have hcard : Q.card = F.card := by
      apply Finset.card_image_of_injOn
      intro x hx y hy h
      change x/(k : ℤ) = y/k at h
      rw [← repr hx, h, repr hy]
    change F.card ≤ D N
    rw [← hcard]
    apply card_le_D
    · intro w hw
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hw
      obtain ⟨hl,hu⟩ := hi (Finset.mem_filter.mp hx).1
      exact ⟨Int.ediv_nonneg hl hk'.le,
        (Int.ediv_lt_iff_lt_mul hk').mpr (by simpa [mul_comm] using hu)⟩
    · intro w w' hw hw' z he
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hw
      obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp hw'
      have hxy : x-y = k*z^2 := by linear_combination -(repr hx) + repr hy + (k : ℤ)*he
      rw [hs (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hy).1 z hxy]
  calc
    A.card = ∑ r ∈ R, (A.filter (fun x ↦ x % k = r)).card :=
      Finset.card_eq_sum_card_fiberwise (f := fun x : ℤ ↦ x % (k : ℤ)) (by
        intro x hx
        exact hr x hx)
    _ ≤ ∑ _r ∈ R, D N := Finset.sum_le_sum fun r _ ↦ hf r
    _ = k * D N := by simp [R]

/-- Placing the same square-difference-free set in every residue attains k times its size. -/
public theorem exists_dilated_square_lift {k N : ℕ} (hk : 0 < k) {V : Finset ℤ}
    (hi : (V : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hs : AvoidsSquares (V : Set ℤ)) :
    ∃ A : Finset ℤ, (A : Set ℤ) ⊆ Set.Ico 0 ((k : ℤ)*N) ∧
      AvoidsDilatedSquares k (A : Set ℤ) ∧ A.card = k * V.card := by
  have hk' : 0 < (k : ℤ) := by exact_mod_cast hk
  let R := Finset.Ico (0 : ℤ) k
  let A := (R ×ˢ V).image (fun p : ℤ × ℤ ↦ p.1+k*p.2)
  have hR : (R : Set ℤ) ⊆ Set.Ico 0 k := fun _ hr ↦ Finset.mem_Ico.mp hr
  refine ⟨A, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨⟨r,q⟩, h, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hr,hq⟩ := Finset.mem_product.mp h
    obtain ⟨hr₀,hrk⟩ := hR hr
    obtain ⟨hq₀,hqN⟩ := hi hq
    have hmul := mul_le_mul_of_nonneg_left (show q+1 ≤ (N : ℤ) by omega) hk'.le
    change 0 ≤ r+k*q ∧ r+k*q < (k : ℤ)*N
    constructor
    · exact add_nonneg hr₀ (mul_nonneg hk'.le hq₀)
    · nlinarith
  · intro x y hx hy z he
    obtain ⟨⟨r,q⟩, h₁, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨⟨s,t⟩, h₂, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hr,hq⟩ := Finset.mem_product.mp h₁
    obtain ⟨hs',ht⟩ := Finset.mem_product.mp h₂
    change (r+k*q)-(s+k*t) = (k : ℤ)*z^2 at he
    have hsum : r+k*q = (s+k*t)+(k : ℤ)*z^2 := by omega
    have hres := congrArg (fun x : ℤ ↦ x % k) hsum
    simp only [Int.add_mul_emod_self_left, Int.emod_eq_of_lt (hR hr).1 (hR hr).2,
      Int.emod_eq_of_lt (hR hs').1 (hR hs').2] at hres
    subst s
    have hqt : q-t = z^2 := by
      apply mul_left_cancel₀ hk'.ne'
      linear_combination he
    rw [hs hq ht z hqt]
  · have hcode : rankedCode (k : ℤ) 0 (fun _ ↦ 0) = fun p : ℤ × ℤ ↦ p.1+k*p.2 := by
      funext p
      simp [rankedCode]
    simpa [A, rankedBlocks, hcode, R] using
      rankedBlocks_card hk' (0 : ℤ) (fun _ ↦ 0) R V hR

/-- The exact extremal cardinality for the single forbidden class k times all squares. -/
public theorem isGreatest_dilated_square_card {k : ℕ} (hk : 0 < k) (N : ℕ) :
    IsGreatest {m : ℕ | ∃ A : Finset ℤ, (A : Set ℤ) ⊆ Set.Ico 0 ((k : ℤ)*N) ∧
      AvoidsDilatedSquares k (A : Set ℤ) ∧ A.card = m} (k * D N) := by
  constructor
  · obtain ⟨V, hi, hs, hc⟩ := exists_extremizer N
    obtain ⟨A,hA,hA',hcard⟩ := exists_dilated_square_lift hk hi hs
    exact ⟨A,hA,hA',by rwa [hc] at hcard⟩
  · rintro _ ⟨A,hi,hs,rfl⟩
    exact card_le_dilated_square_bound hk hi hs

/-- Some translate of B meets A in at least the mean number of points over T,
whenever T contains every difference between A and B. -/
public theorem exists_translate_overlap_of_sub_mem (A B T : Finset ℤ) (hne : T.Nonempty)
    (hcover : ∀ x ∈ A, ∀ y ∈ B, x-y ∈ T) :
    ∃ t ∈ T, A.card * B.card ≤ T.card * (A.filter fun x ↦ x-t ∈ B).card := by
  have hrow (x : ℤ) (hx : x ∈ A) : (T.filter fun t ↦ x-t ∈ B).card = B.card := by
    have he : (T.filter fun t ↦ x-t ∈ B) = B.image (fun y ↦ x-y) := by
      ext t
      constructor
      · intro ht
        exact Finset.mem_image.mpr ⟨x-t, (Finset.mem_filter.mp ht).2, by omega⟩
      · intro ht
        obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp ht
        exact Finset.mem_filter.mpr ⟨hcover _ hx _ hy, by rwa [show x-(x-y)=y by omega]⟩
    rw [he]
    apply Finset.card_image_of_injOn
    intro u _ v _ heq
    change x-u = x-v at heq
    omega
  have hsum : ∑ t ∈ T, (A.filter fun x ↦ x-t ∈ B).card = A.card * B.card := calc
    _ = ∑ x ∈ A, (T.filter fun t ↦ x-t ∈ B).card :=
      Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow (fun t x ↦ x-t ∈ B)
    _ = ∑ _x ∈ A, B.card := Finset.sum_congr rfl hrow
    _ = _ := by simp
  obtain ⟨t,ht,hmax⟩ := Finset.exists_max_image T (fun s ↦ (A.filter fun x ↦ x-s ∈ B).card) hne
  refine ⟨t,ht,?_⟩
  calc
    A.card * B.card = _ := hsum.symm
    _ ≤ ∑ _s ∈ T, (A.filter fun x ↦ x-t ∈ B).card := Finset.sum_le_sum hmax
    _ = _ := by simp

/-- Two separately forbidden dilates can be avoided simultaneously by intersecting
translates, with the exact count of the possible translations in an interval. -/
public theorem exists_overlap_avoiding_two_dilates {k l N : ℕ} (hN : 0 < N) {A B : Finset ℤ}
    (hA : (A : Set ℤ) ⊆ Set.Ico 0 (N : ℤ)) (hB : (B : Set ℤ) ⊆ Set.Ico 0 (N : ℤ))
    (ha : AvoidsDilatedSquares k (A : Set ℤ)) (hb : AvoidsDilatedSquares l (B : Set ℤ)) :
    ∃ C : Finset ℤ, C ⊆ A ∧ AvoidsDilatedSquares k (C : Set ℤ) ∧
      AvoidsDilatedSquares l (C : Set ℤ) ∧ A.card * B.card ≤ (2*N-1)*C.card := by
  let T := Finset.Ico (1-(N : ℤ)) N
  have hne : T.Nonempty := ⟨0, Finset.mem_Ico.mpr (by omega)⟩
  have hcover (x : ℤ) (hx : x ∈ A) (y : ℤ) (hy : y ∈ B) : x-y ∈ T := by
    obtain ⟨hx₀,hxN⟩ := hA hx
    obtain ⟨hy₀,hyN⟩ := hB hy
    exact Finset.mem_Ico.mpr (by omega)
  obtain ⟨t,_,hc⟩ := exists_translate_overlap_of_sub_mem A B T hne hcover
  let C := A.filter (fun x ↦ x-t ∈ B)
  have hsub : C ⊆ A := Finset.filter_subset ..
  have htcard : T.card = 2*N-1 := by
    rw [show T = Finset.Ico (1-(N : ℤ)) N from rfl, Int.card_Ico]
    omega
  refine ⟨C,hsub,fun _ _ hx hy ↦ ha (hsub hx) (hsub hy),?_,htcard ▸ hc⟩
  intro x y hx hy z hxy
  have he := hb (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2 z
    (show (x-t)-(y-t)=(l : ℤ)*z^2 by omega)
  omega

/-- Starts whose first n transitions under f stay in the finite set, including the start. -/
@[expose] public def orbitRunStarts {α : Type*} [DecidableEq α] (A : Finset α) (f : α → α) :
    ℕ → Finset α
  | 0 => A
  | n+1 => (orbitRunStarts A f n).filter (fun x ↦ (f^[n+1]) x ∈ A)

public theorem mem_orbitRunStarts {α : Type*} [DecidableEq α] {A : Finset α} {f : α → α}
    {x : α} (n : ℕ) : x ∈ orbitRunStarts A f n ↔ ∀ i ≤ n, (f^[i]) x ∈ A := by
  induction n with
  | zero => simp [orbitRunStarts]
  | succ n ih =>
    rw [orbitRunStarts, Finset.mem_filter, ih]
    constructor
    · rintro ⟨h,hlast⟩ i hi
      rcases Nat.lt_or_eq_of_le hi with hlt | rfl
      · exact h i (by omega)
      · exact hlast
    · exact fun h ↦ ⟨fun i hi ↦ h i (by omega), h _ le_rfl⟩

/-- Each additional transition can cost at most the number of one-step exits,
because the preceding iterate of an injective function is injective. -/
public theorem card_le_orbitRunStarts_add_exits {α : Type*} [DecidableEq α]
    (A : Finset α) (f : α → α) (hf : Function.Injective f) (n : ℕ) :
    A.card ≤ (orbitRunStarts A f n).card + n*(A.filter fun x ↦ f x ∉ A).card := by
  induction n with
  | zero => simp [orbitRunStarts]
  | succ n ih =>
    let S := orbitRunStarts A f n
    have hdrop : (S.filter (fun x ↦ (f^[n+1]) x ∉ A)).card ≤
        (A.filter fun x ↦ f x ∉ A).card := by
      apply Finset.card_le_card_of_injOn (f^[n]) _ (hf.iterate n).injOn
      intro x hx
      obtain ⟨hS, he⟩ := Finset.mem_filter.mp hx
      exact Finset.mem_filter.mpr ⟨(mem_orbitRunStarts n).mp hS n le_rfl,
        by simpa only [Function.iterate_succ_apply'] using he⟩
    have hsplit := Finset.card_filter_add_card_filter_not (s := S) (fun x ↦ (f^[n+1]) x ∈ A)
    change A.card ≤ (S.filter (fun x ↦ (f^[n+1]) x ∈ A)).card + (n+1)*_
    change A.card ≤ S.card + n*_ at ih
    rw [Nat.add_mul, one_mul]
    omega

/-- At most (L−1)b candidates fail to start L terms x, ax, ..., where b counts
points of A whose single multiple by a leaves A. The empty run is included. -/
public theorem card_geometric_runs_lower (A : Finset ℕ) {a : ℕ} (ha : 0 < a) (L : ℕ) :
    A.card - (L-1)*(A.filter fun x ↦ a*x ∉ A).card ≤
      (A.filter fun x ↦ ∀ i ∈ Finset.range L, a^i*x ∈ A).card := by
  cases L with
  | zero => simp
  | succ n =>
    let f := fun x : ℕ ↦ a*x
    have hf : Function.Injective f := fun _ _ h ↦ Nat.mul_left_cancel ha h
    have heval (i x : ℕ) : (f^[i]) x = a^i*x := by
      induction i with
      | zero => simp
      | succ i ih =>
        rw [Function.iterate_succ_apply', ih, pow_succ]
        dsimp [f]
        ring
    have heq : (A.filter fun x ↦ ∀ i ∈ Finset.range (n+1), a^i*x ∈ A) = orbitRunStarts A f n := by
      ext x
      rw [Finset.mem_filter, mem_orbitRunStarts]
      simp only [Finset.mem_range, Nat.lt_succ_iff, heval]
      exact ⟨fun h ↦ h.2, fun h ↦ ⟨by simpa using h 0 (Nat.zero_le _), h⟩⟩
    rw [heq, Nat.succ_sub_one]
    exact Nat.sub_le_of_le_add (card_le_orbitRunStarts_add_exits A f hf n)

end MathlibResearch.SquareBlocks
