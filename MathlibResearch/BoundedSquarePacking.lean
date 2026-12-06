module

public import MathlibResearch.Extremal
public import Mathlib.Combinatorics.SimpleGraph.DegreeSum
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace MathlibResearch.SquareBlocks

/-- A vertex survives a coloring when its owner's color occurs on none of
its forbidden labels. -/
@[expose] public def AvoidsLabelColors {ι V C : Type*} (owner : V → ι)
    (forbidden : V → Finset ι) (c : ι → C) (v : V) : Prop :=
  ∀ j ∈ forbidden v, c j ≠ c (owner v)

private theorem collision_card {ι C : Type*} [Fintype ι] [DecidableEq ι] [Fintype C] [DecidableEq C]
    (i j : ι) (hji : j ≠ i) :
    ((Finset.univ : Finset (ι → C)).filter
      (fun c ↦ c i = c j)).card * Fintype.card C ≤
      Fintype.card (ι → C) := by
  classical
  let S := (Finset.univ : Finset (ι → C)).filter (fun c ↦ c i = c j)
  let recolor (p : S × C) : ι → C := Function.update p.1.val i p.2
  have hinj : Function.Injective recolor := by
    rintro ⟨⟨a, ha⟩, k⟩ ⟨⟨b, hb⟩, l⟩ he
    have hab : a i = a j := (Finset.mem_filter.mp ha).2
    have hbb : b i = b j := (Finset.mem_filter.mp hb).2
    change Function.update a i k = Function.update b i l at he
    have away (t : ι) (ht : t ≠ i) : a t = b t := by
      simpa [Function.update_of_ne ht] using congrFun he t
    have heq : a = b := by
      funext t
      by_cases ht : t = i
      · simpa [ht, hab, hbb] using away j hji
      · exact away t ht
    have hk : k = l := by simpa using congrFun he i
    exact Prod.ext (Subtype.ext heq) hk
  simpa only [Fintype.card_prod, Fintype.card_coe] using
    Fintype.card_le_of_injective recolor hinj

private theorem weighted_good {ι V : Type*} [Fintype ι] [DecidableEq ι]
    (owner : V → ι) (forbidden : V → Finset ι) (v : V) (T : ℕ)
    (hex : owner v ∉ forbidden v) :
    let F := (Finset.univ : Finset (ι → Fin T))
    (T - (forbidden v).card) * F.card ≤ T * (@Finset.filter _ (fun c ↦ AvoidsLabelColors owner forbidden c v)
      (Classical.decPred _) F).card := by
  classical
  let F := (Finset.univ : Finset (ι → Fin T))
  let good (c : ι → Fin T) := AvoidsLabelColors owner forbidden c v
  let hit (j : ι) := F.filter (fun c ↦ c (owner v) = c j)
  have hcover : F.filter (fun c ↦ ¬ good c) ⊆ (forbidden v).biUnion hit := by
    intro c hc
    obtain ⟨hcF, hbad⟩ := Finset.mem_filter.mp hc
    change ¬ ∀ j ∈ forbidden v, c j ≠ c (owner v) at hbad
    push Not at hbad
    obtain ⟨j, hj, h⟩ := hbad
    exact Finset.mem_biUnion.mpr ⟨j, hj, Finset.mem_filter.mpr ⟨hcF, h.symm⟩⟩
  have hbad : (F.filter (fun c ↦ ¬ good c)).card * T ≤ (forbidden v).card * F.card := calc
    _ ≤ ((forbidden v).biUnion hit).card * T :=
      Nat.mul_le_mul_right _ (Finset.card_le_card hcover)
    _ ≤ (∑ j ∈ forbidden v, (hit j).card) * T :=
      Nat.mul_le_mul_right _ Finset.card_biUnion_le
    _ = ∑ j ∈ forbidden v, (hit j).card * T := Finset.sum_mul ..
    _ ≤ ∑ _j ∈ forbidden v, F.card := by
      apply Finset.sum_le_sum
      intro j hj
      have hji : j ≠ owner v := fun e ↦ hex (e ▸ hj)
      simpa [hit, F] using collision_card (C := Fin T) (owner v) j hji
    _ = (forbidden v).card * F.card := by simp
  have hpartition := Finset.card_filter_add_card_filter_not (s := F) good
  change (T - (forbidden v).card) * F.card ≤ T * (F.filter good).card
  rw [Nat.sub_mul, Nat.sub_le_iff_le_add]
  calc
    T * F.card = T * (F.filter good).card + (F.filter (fun c ↦ ¬ good c)).card * T := by
      rw [Nat.mul_comm T (F.filter good).card, ← Nat.add_mul, hpartition, Nat.mul_comm]
    _ ≤ _ := Nat.add_le_add_left hbad _

/-- Each vertex contributes its missing load. Finite recoloring and the
union bound control the total by the square of the number of colors times
the capacity of a monochromatic surviving set. -/
public theorem sum_deficit_le_load_sq_mul_capacity {ι V : Type*} [Fintype ι]
    (U : Finset V) (owner : V → ι) (forbidden : V → Finset ι) (T D : ℕ)
    (hT : 0 < T) (hex : ∀ v ∈ U, owner v ∉ forbidden v)
    (hcapacity : ∀ (c : ι → Fin T) (k : Fin T) (S : Finset V),
      S ⊆ U → (∀ v ∈ S, c (owner v) = k ∧ AvoidsLabelColors owner forbidden c v) →
      S.card ≤ D) :
    ∑ v ∈ U, (T - (forbidden v).card) ≤ T ^ 2 * D := by
  classical
  let F := (Finset.univ : Finset (ι → Fin T))
  let good (c : ι → Fin T) (v : V) := AvoidsLabelColors owner forbidden c v
  have hmono (c : ι → Fin T) :
      (U.filter (good c)).card ≤ T * D := by
    let S := U.filter (good c)
    calc
      S.card = ∑ k : Fin T, (S.filter (fun v ↦ c (owner v) = k)).card :=
        Finset.card_eq_sum_card_fiberwise (fun _ _ ↦ Finset.mem_univ _)
      _ ≤ ∑ _k : Fin T, D := by
        apply Finset.sum_le_sum
        intro k _
        apply hcapacity c k
        · exact (Finset.filter_subset _ _).trans (Finset.filter_subset _ _)
        · intro v hv
          obtain ⟨hm, hk⟩ := Finset.mem_filter.mp hv
          exact ⟨hk, (Finset.mem_filter.mp hm).2⟩
      _ = T * D := by simp
  have hsum : (∑ v ∈ U, (T - (forbidden v).card)) * F.card ≤ T * (F.card * (T * D)) := calc
    _ = ∑ v ∈ U, (T - (forbidden v).card) * F.card := Finset.sum_mul ..
    _ ≤ ∑ v ∈ U, T * (F.filter (fun c ↦ good c v)).card := by
      apply Finset.sum_le_sum
      intro v hv
      exact weighted_good owner forbidden v T (hex v hv)
    _ = T * (∑ c ∈ F, (U.filter (good c)).card) := by
      rw [← Finset.mul_sum]
      simp only [Finset.card_filter]
      rw [Finset.sum_comm]
    _ ≤ T * (F.card * (T * D)) := by
      apply Nat.mul_le_mul_left
      simpa using (Finset.sum_le_sum (s := F) (fun c _ ↦ hmono c))
  have hpos : 0 < F.card :=
    Finset.card_pos.mpr ⟨fun _ ↦ ⟨0, by omega⟩, Finset.mem_univ _⟩
  apply Nat.le_of_mul_le_mul_right _ hpos
  calc
    (∑ v ∈ U, (T - (forbidden v).card)) * F.card ≤ T * (F.card * (T * D)) := hsum
    _ = (T ^ 2 * D) * F.card := by ring

/-- A bounded list of conflicting high labels gives a packing bound.
For each coloring of the labels with `2 * T` colors, assume that any
monochromatic set of surviving vertices has capacity `D`. Each vertex
has at most `T` forbidden labels distinct from its owner. -/
public theorem card_le_four_mul_load_mul_capacity {ι V : Type*} [Fintype ι]
    (U : Finset V) (owner : V → ι) (forbidden : V → Finset ι) (T D : ℕ)
    (hT : 0 < T) (hex : ∀ v ∈ U, owner v ∉ forbidden v)
    (hsize : ∀ v ∈ U, (forbidden v).card ≤ T)
    (hcapacity : ∀ (c : ι → Fin (2 * T)) (k : Fin (2 * T)) (S : Finset V),
      S ⊆ U → (∀ v ∈ S, c (owner v) = k ∧ AvoidsLabelColors owner forbidden c v) →
      S.card ≤ D) :
    U.card ≤ 4 * T * D := by
  classical
  have hb := sum_deficit_le_load_sq_mul_capacity U owner forbidden (2 * T) D
    (by omega) hex hcapacity
  apply Nat.le_of_mul_le_mul_left _ hT
  calc
    T * U.card = ∑ _v ∈ U, T := by simp [Nat.mul_comm]
    _ ≤ ∑ v ∈ U, (2 * T - (forbidden v).card) := by
      apply Finset.sum_le_sum
      intro v hv
      have := hsize v hv
      omega
    _ ≤ (2 * T) ^ 2 * D := hb
    _ = T * (4 * T * D) := by ring

private theorem square_class_card_le_D {ι V C : Type*}
    (U : Finset V) (owner : V → ι) (forbidden : V → Finset ι)
    (place : V → ℤ) (N : ℕ)
    (inside : ∀ v ∈ U, place v ∈ Set.Ico 0 (N : ℤ))
    (cover : ∀ v ∈ U, ∀ w ∈ U, v ≠ w → ∀ r : ℤ, place v - place w = r ^ 2 →
      owner w ∈ forbidden v ∨ owner v ∈ forbidden w)
    (c : ι → C) (k : C) (S : Finset V) (hsub : S ⊆ U)
    (hcol : ∀ v ∈ S, c (owner v) = k ∧ AvoidsLabelColors owner forbidden c v) :
    S.card ≤ D N := by
  classical
  have separate {v w : V} (hv : v ∈ S) (hw : w ∈ S)
      (r : ℤ) (hc : place v - place w = r ^ 2) : v = w := by
    by_contra hne
    have hvw := (hcol v hv).1.trans (hcol w hw).1.symm
    rcases cover v (hsub hv) w (hsub hw) hne r hc with h | h
    · exact (hcol v hv).2 _ h hvw.symm
    · exact (hcol w hw).2 _ h hvw
  have hinj : Set.InjOn place (S : Set V) := by
    intro v hv w hw he
    exact separate hv hw 0 (by simp [he])
  rw [← Finset.card_image_of_injOn hinj]
  apply card_le_D
  · intro z hz
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hz
    exact inside v (hsub hv)
  · intro x y hx hy r hr
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp hy
    exact congrArg place (separate hv hw r hr)

/-- Total missing load on the unsaturated grid, for lists covering actual
integer square contacts. Zero square also handles collisions in the grid. -/
public theorem sum_deficit_le_load_sq_mul_D {ι V : Type*} [Fintype ι]
    (U : Finset V) (owner : V → ι) (forbidden : V → Finset ι)
    (place : V → ℤ) (T N : ℕ) (hT : 0 < T)
    (inside : ∀ v ∈ U, place v ∈ Set.Ico 0 (N : ℤ))
    (hex : ∀ v ∈ U, owner v ∉ forbidden v)
    (cover : ∀ v ∈ U, ∀ w ∈ U, v ≠ w → ∀ r : ℤ, place v - place w = r ^ 2 →
      owner w ∈ forbidden v ∨ owner v ∈ forbidden w) :
    ∑ v ∈ U, (T - (forbidden v).card) ≤ T ^ 2 * D N := by
  exact sum_deficit_le_load_sq_mul_capacity U owner forbidden T (D N) hT hex
    (square_class_card_le_D U owner forbidden place N inside cover)

/-- If the lists cover every equality or square contact between distinct grid
vertices in an interval of length `N`, its integer capacity bounds the grid. -/
public theorem card_le_four_mul_load_mul_D {ι V : Type*} [Fintype ι]
    (U : Finset V) (owner : V → ι) (forbidden : V → Finset ι)
    (place : V → ℤ) (T N : ℕ) (hT : 0 < T)
    (inside : ∀ v ∈ U, place v ∈ Set.Ico 0 (N : ℤ))
    (hex : ∀ v ∈ U, owner v ∉ forbidden v)
    (hsize : ∀ v ∈ U, (forbidden v).card ≤ T)
    (cover : ∀ v ∈ U, ∀ w ∈ U, v ≠ w → ∀ r : ℤ, place v - place w = r ^ 2 →
      owner w ∈ forbidden v ∨ owner v ∈ forbidden w) :
    U.card ≤ 4 * T * D N := by
  exact card_le_four_mul_load_mul_capacity U owner forbidden T (D N) hT hex hsize
    (square_class_card_le_D U owner forbidden place N inside cover)

/-- Edge-count form for a bounded-degree packing graph. The maximality
certificate says that every true square contact between unsaturated vertices
already uses the opposite high label at one endpoint. -/
public theorem edge_deficit_le_load_sq_mul_D {ι V : Type*} [Fintype ι] [Fintype V]
    [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (owner : V → ι) (place : V → ℤ) (T N : ℕ) (hT : 0 < T)
    (inside : ∀ v, place v ∈ Set.Ico 0 (N : ℤ))
    (bound : ∀ v, G.degree v ≤ T)
    (cross : ∀ v w, G.Adj v w → owner v ≠ owner w)
    (blocked : ∀ v w, G.degree v < T → G.degree w < T → v ≠ w →
      ∀ r : ℤ, place v - place w = r ^ 2 →
        (∃ z, G.Adj v z ∧ owner z = owner w) ∨
        (∃ z, G.Adj w z ∧ owner z = owner v)) :
    T * Fintype.card V - 2 * G.edgeFinset.card ≤ T ^ 2 * D N := by
  classical
  let U := Finset.univ.filter (fun v ↦ G.degree v < T)
  let labels (v : V) := (G.neighborFinset v).image owner
  have hlist (v : V) : (labels v).card ≤ G.degree v :=
    Finset.card_image_le.trans_eq (G.card_neighborFinset_eq_degree v)
  have hav : ∀ v ∈ U, owner v ∉ labels v := by
    intro v _ h
    obtain ⟨w, hw, he⟩ := Finset.mem_image.mp h
    exact cross v w ((G.mem_neighborFinset v w).mp hw) he.symm
  have hcover : ∀ v ∈ U, ∀ w ∈ U, v ≠ w → ∀ r : ℤ, place v - place w = r ^ 2 →
      owner w ∈ labels v ∨ owner v ∈ labels w := by
    intro v hv w hw hne r h
    rcases blocked v w (Finset.mem_filter.mp hv).2 (Finset.mem_filter.mp hw).2 hne r h with
      ⟨z, hz, he⟩ | ⟨z, hz, he⟩
    · exact Or.inl (Finset.mem_image.mpr ⟨z, (G.mem_neighborFinset v z).mpr hz, he⟩)
    · exact Or.inr (Finset.mem_image.mpr ⟨z, (G.mem_neighborFinset w z).mpr hz, he⟩)
  calc
    T * Fintype.card V - 2 * G.edgeFinset.card = ∑ v, (T - G.degree v) := by
      rw [Finset.sum_tsub_distrib Finset.univ (fun v _ ↦ bound v),
        G.sum_degrees_eq_twice_card_edges]
      simp [Nat.mul_comm]
    _ = ∑ v ∈ U, (T - G.degree v) := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro v _ h
      have hn : ¬ G.degree v < T := fun hv ↦ h (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hv⟩)
      omega
    _ ≤ ∑ v ∈ U, (T - (labels v).card) := by
      exact Finset.sum_le_sum (fun v _ ↦ Nat.sub_le_sub_left (hlist v) T)
    _ ≤ T ^ 2 * D N :=
      sum_deficit_le_load_sq_mul_D U owner labels place T N hT (fun v _ ↦ inside v) hav hcover

#print axioms edge_deficit_le_load_sq_mul_D
#print axioms sum_deficit_le_load_sq_mul_capacity
#print axioms sum_deficit_le_load_sq_mul_D
#print axioms card_le_four_mul_load_mul_capacity
#print axioms card_le_four_mul_load_mul_D

end MathlibResearch.SquareBlocks
