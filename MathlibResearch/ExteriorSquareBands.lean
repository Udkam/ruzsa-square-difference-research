module

public import MathlibResearch.ExteriorExchange
import Mathlib.Tactic.Linarith

namespace MathlibResearch.SquareBlocks

/-- A divisor of twice the center removes the linear term of the square. -/
public theorem square_root_offset_mod {g R k : ℤ} (hg : g ∣ 2 * R) :
    (R + k) ^ 2 - R ^ 2 ≡ k ^ 2 [ZMOD g] := by
  obtain ⟨q, hq⟩ := hg
  apply Int.modEq_iff_dvd.mpr
  refine ⟨-q * k, ?_⟩
  calc
    k ^ 2 - ((R + k) ^ 2 - R ^ 2) = -(2 * R) * k := by ring
    _ = g * (-q * k) := by rw [hq]; ring

/-- Any two distinct nonnegative roots above a cutoff have separated squares. -/
public theorem square_band_gap {r s R : ℤ} (hR : 0 ≤ R)
    (hr : R ≤ r) (hrs : r < s) : 2 * R + 1 ≤ s ^ 2 - r ^ 2 := by
  have hsep : 0 ≤ s - r - 1 := by omega
  have hsum : 0 ≤ s + r := by omega
  have hsum' : 2 * R + 1 ≤ s + r := by omega
  nlinarith only [mul_nonneg hsep hsum, hsum']

/-- A short band admits a single long root. If the gap and that square have
a common square divisor at least as large as the band radius, they agree. -/
public theorem aligned_divisible_square_band {d H R q r s : ℤ}
    (hR : 0 ≤ R) (hr : R ≤ r) (hs : R ≤ s) (hsep : 2 * H ≤ 2 * R + 1)
    (hrBand : |d - r ^ 2| < H) (hsBand : |d - s ^ 2| < H)
    (hwidth : H ≤ q ^ 2) (hgapDiv : q ^ 2 ∣ d) (hrootDiv : q ∣ r) :
    r = s ∧ d = r ^ 2 := by
  have hrBounds := abs_lt.mp hrBand
  have hsBounds := abs_lt.mp hsBand
  have sameRoot : r = s := by
    rcases lt_trichotomy r s with h | h | h
    · have gap := square_band_gap hR hr h
      linarith only [gap, hsep, hrBounds.2, hsBounds.1]
    · exact h
    · have gap := square_band_gap hR hs h
      linarith only [gap, hsep, hrBounds.1, hsBounds.2]
  have squareDiv : q ^ 2 ∣ r ^ 2 := pow_dvd_pow_of_dvd hrootDiv 2
  have residualZero := Int.eq_zero_of_abs_lt_dvd (dvd_sub hgapDiv squareDiv)
    (hrBand.trans_le hwidth)
  exact ⟨sameRoot, sub_eq_zero.mp residualZero⟩

/-- Two kept edges at the same left label have a positive difference of
squared roots in a short window determined by the adjusted right labels. -/
public theorem calibrated_root_difference_bounds
    {x y z x' y' z' r s phase H K : ℤ}
    (hsep : 2 * H < z - y)
    (first : |y - x - r ^ 2 - phase| < H)
    (second : |z - x - s ^ 2 - phase| < H)
    (firstAdjusted : |y' - x' - r ^ 2 - phase| ≤ K)
    (secondAdjusted : |z' - x' - s ^ 2 - phase| ≤ K) :
    0 < s ^ 2 - r ^ 2 ∧ |(s ^ 2 - r ^ 2) - (z' - y')| ≤ 2 * K := by
  have hf := abs_lt.mp first
  have hs := abs_lt.mp second
  have hfa := abs_le.mp firstAdjusted
  have hsa := abs_le.mp secondAdjusted
  refine ⟨?_, abs_le.mpr ⟨?_, ?_⟩⟩
  · linarith only [hsep, hf.1, hs.2]
  · linarith only [hfa.1, hsa.2]
  · linarith only [hfa.2, hsa.1]

/-- Two source points seen from the same two targets cannot reuse just one
of the roots when the residual windows are shorter than a square gap. -/
public theorem shared_root_forces_second_target_root
    {x x' y z r s s' R H : ℤ}
    (hR : 0 ≤ R) (hs : R ≤ s) (hs' : R ≤ s') (hspacing : 4 * H ≤ 2 * R + 1)
    (hy : |y - x - r ^ 2| < H) (hy' : |y - x' - r ^ 2| < H)
    (hz : |z - x - s ^ 2| < H) (hz' : |z - x' - s' ^ 2| < H) : s = s' := by
  have hyBounds := abs_lt.mp hy
  have hy'Bounds := abs_lt.mp hy'
  have hzBounds := abs_lt.mp hz
  have hz'Bounds := abs_lt.mp hz'
  rcases lt_trichotomy s s' with h | h | h
  · have gap := square_band_gap hR hs h
    linarith only [gap, hspacing, hyBounds.1, hy'Bounds.2, hzBounds.2, hz'Bounds.1]
  · exact h
  · have gap := square_band_gap hR hs' h
    linarith only [gap, hspacing, hyBounds.2, hy'Bounds.1, hzBounds.1, hz'Bounds.2]

/-- A deep interior point has at most one square neighbour in a short
interval on its right. Roots of either sign give the same result. -/
public theorem unique_right_square_neighbour {x a H R y z r s : ℤ}
    (hR : 0 ≤ R) (hH : H ≤ 2 * R + 1) (hd : R ^ 2 ≤ a - x)
    (hy : a ≤ y ∧ y < a + H) (hz : a ≤ z ∧ z < a + H)
    (hxy : y - x = r ^ 2) (hxz : z - x = s ^ 2) : y = z := by
  have abs_square (k : ℤ) : |k| ^ 2 = k ^ 2 := by
    by_cases hk : 0 ≤ k
    · rw [abs_of_nonneg hk]
    · rw [abs_of_neg (lt_of_not_ge hk)]
      ring
  have lower_root (k w : ℤ) (hw : a ≤ w) (hk : w - x = k ^ 2) : R ≤ |k| := by
    by_contra! ht
    have hp : 0 < (R - |k|) * (R + |k|) :=
      mul_pos (sub_pos.mpr ht) (by linarith [abs_nonneg k])
    have hk' := abs_square k
    nlinarith only [hp, hk', hk, hw, hd]
  have hr := lower_root r y hy.1 hxy
  have hs := lower_root s z hz.1 hxz
  obtain h | h | h := lt_trichotomy |r| |s|
  · have hg := square_band_gap hR hr h
    linarith only [hg, abs_square r, abs_square s, hxy, hxz, hy.1, hz.2, hH]
  · have he := congrArg (fun k : ℤ ↦ k ^ 2) h
    linarith only [he, abs_square r, abs_square s, hxy, hxz]
  · have hg := square_band_gap hR hs h
    linarith only [hg, abs_square r, abs_square s, hxy, hxz, hz.1, hy.2, hH]

/-- The left-window version follows by reflecting all positions. -/
public theorem unique_left_square_neighbour {x a H R y z r s : ℤ}
    (hR : 0 ≤ R) (hH : H ≤ 2 * R + 1) (hd : R ^ 2 ≤ x - (a + H - 1))
    (hy : a ≤ y ∧ y < a + H) (hz : a ≤ z ∧ z < a + H)
    (hxy : x - y = r ^ 2) (hxz : x - z = s ^ 2) : y = z := by
  have h := unique_right_square_neighbour (x := -x) (a := -(a + H - 1))
    (H := H) (R := R) (y := -y) (z := -z) (r := r) (s := s) hR hH
    (by omega) (by omega) (by omega) (by omega) (by omega)
  omega

/-- A shared interior blocker imposes a sum of two squares on the two
outward positions. -/
public theorem exterior_distance_sum_squares {x y z r s : ℤ}
    (hl : x - y = r ^ 2) (hr : z - x = s ^ 2) : z - y = r ^ 2 + s ^ 2 := by
  linarith

/-- Two individually available translated states can lock one another
around a common exterior point. -/
public theorem exterior_phase_lock {r s u t y : ℤ} (hu : r ^ 2 - s ^ 2 = u ^ 2 + 2 * t) :
    let x := y - r ^ 2
    let z := y - t - s ^ 2
    y - x = r ^ 2 ∧ y - (z + t) = s ^ 2 ∧
      z - (x + t) = u ^ 2 ∧ z - x = u ^ 2 + t := by
  dsimp only
  constructor
  · ring
  constructor
  · ring
  constructor <;> linarith only [hu]

/-- The only way to see two square residues separated by four modulo
sixteen determines the orientation of a blocked pair. -/
public theorem squared_residues_shift_four {a e : ℤ} (he : e = 1 ∨ e = -1)
    (ha : a % 16 = 0 ∨ a % 16 = 1 ∨ a % 16 = 4 ∨ a % 16 = 9)
    (hb : (a - 4 * e) % 16 = 0 ∨ (a - 4 * e) % 16 = 1 ∨
      (a - 4 * e) % 16 = 4 ∨ (a - 4 * e) % 16 = 9) :
    (a % 16 = 4 ∧ e = 1) ∨ (a % 16 = 0 ∧ e = -1) := by
  rcases he with rfl | rfl
  · omega
  · omega

/-- Two different positive squares cannot differ by four. -/
public theorem positive_squares_ne_add_four {r s : ℤ}
    (hr : 0 < r) (hs : 0 < s) : s ^ 2 - r ^ 2 ≠ 4 := by
  intro h
  have hrs : r < s := by
    by_contra! hle
    nlinarith only [mul_nonneg (sub_nonneg.mpr hle) (show 0 ≤ r+s by omega), h]
  by_cases hlarge : 2 ≤ r
  · have hg := square_band_gap (R := 2) (by norm_num) hlarge hrs
    omega
  · have hr1 : r = 1 := by omega
    subst r
    by_cases hs2 : s = 2
    · norm_num [hs2] at h
    · have hs3 : 0 ≤ s - 3 := by omega
      nlinarith only [h, mul_nonneg hs3 (show 0 ≤ s + 3 by omega)]

/-- Allowing an integer correction of size at most H, each signed root
contributes a translated window with the true capacity bound. -/
public theorem short_root_window_card {A C : Finset ℤ} (hA : AvoidsSquares (A : Set ℤ))
    (hC : C ⊆ A) (x : ℤ) (H R : ℕ)
    (hit : ∀ y ∈ C, ∃ r : ℕ, r ≤ R ∧
      (|y - (x + (r : ℤ) ^ 2)| ≤ (H : ℤ) ∨ |y - (x - (r : ℤ) ^ 2)| ≤ (H : ℤ))) :
    C.card ≤ 2 * (R + 1) * D (2 * H + 1) := by
  let band (c : ℤ) := A.filter (fun y ↦ |y - c| ≤ (H : ℤ))
  have hband (c : ℤ) : (band c).card ≤ D (2 * H + 1) := by
    let shift : ℤ ↪ ℤ := ⟨fun y ↦ c + (H : ℤ) - y, by intro y z h; dsimp at h; omega⟩
    let indices := (band c).map shift
    have hi : (indices : Set ℤ) ⊆ Set.Ico 0 ((2 * H + 1 : ℕ) : ℤ) := by
      intro t ht
      obtain ⟨y, hy, rfl⟩ := Finset.mem_map.mp ht
      have hr := abs_le.mp (Finset.mem_filter.mp hy).2
      change 0 ≤ c + (H : ℤ) - y ∧ c + (H : ℤ) - y < ((2 * H + 1 : ℕ) : ℤ)
      push_cast
      omega
    have hhit : ∀ t ∈ indices, c + (H : ℤ) - (1 : ℤ) ^ 2 * t ∈ (A : Set ℤ) := by
      intro t ht
      obtain ⟨y, hy, rfl⟩ := Finset.mem_map.mp ht
      have he : c + (H : ℤ) - (1 : ℤ) ^ 2 * shift y = y := by
        change c + (H : ℤ) - (1 : ℤ) ^ 2 * (c + (H : ℤ) - y) = y
        ring
      rw [he]
      exact (Finset.mem_filter.mp hy).1
    simpa [indices] using
      square_shift_hit_indices_le_D indices (by decide : (1 : ℤ) ≠ 0) hA hi hhit
  let plus := (Finset.range (R + 1)).biUnion (fun r ↦ band (x + (r : ℤ) ^ 2))
  let minus := (Finset.range (R + 1)).biUnion (fun r ↦ band (x - (r : ℤ) ^ 2))
  have hsub : C ⊆ plus ∪ minus := by
    intro y hy
    obtain ⟨r, hr, hp | hm⟩ := hit y hy
    · apply Finset.mem_union_left
      exact Finset.mem_biUnion.mpr ⟨r, Finset.mem_range.mpr (by omega),
        Finset.mem_filter.mpr ⟨hC hy, hp⟩⟩
    · apply Finset.mem_union_right
      exact Finset.mem_biUnion.mpr ⟨r, Finset.mem_range.mpr (by omega),
        Finset.mem_filter.mpr ⟨hC hy, hm⟩⟩
  have hp : plus.card ≤ (R + 1) * D (2 * H + 1) := by
    simpa [plus] using Finset.card_biUnion_le_card_mul (Finset.range (R + 1))
      (fun r ↦ band (x + (r : ℤ) ^ 2)) (D (2 * H + 1)) (fun r _ ↦ hband _)
  have hm : minus.card ≤ (R + 1) * D (2 * H + 1) := by
    simpa [minus] using Finset.card_biUnion_le_card_mul (Finset.range (R + 1))
      (fun r ↦ band (x - (r : ℤ) ^ 2)) (D (2 * H + 1)) (fun r _ ↦ hband _)
  calc
    C.card ≤ plus.card + minus.card :=
      (Finset.card_le_card hsub).trans (Finset.card_union_le plus minus)
    _ ≤ (R + 1) * D (2 * H + 1) + (R + 1) * D (2 * H + 1) := Nat.add_le_add hp hm
    _ = 2 * (R + 1) * D (2 * H + 1) := by ring

/-- A family of small blocked sets cannot contain a full group whose union
exceeds the sum of the individual cardinality bounds. -/
public theorem card_lt_of_large_phase_unions {ι α : Type*}
    [DecidableEq ι] [DecidableEq α] (phases : Finset ι) (blocked : ι → Finset α)
    (k d : ℕ) (hsmall : ∀ c ∈ phases, (blocked c).card ≤ d)
    (hcover : ∀ C ⊆ phases, C.card = k → k * d < (C.biUnion blocked).card) :
    phases.card < k := by
  by_contra! h
  obtain ⟨C, hC, hcard⟩ := Finset.exists_subset_card_eq h
  have hbound := Finset.card_biUnion_le_card_mul C blocked d (fun c hc ↦ hsmall c (hC hc))
  rw [hcard] at hbound
  exact (not_lt_of_ge hbound) (hcover C hC hcard)

/-- Every nonempty set of blocked labels has more chosen neighbors than
its own size when the chosen set is inclusion-minimal for a positive gain. -/
public theorem strict_hall_of_minimal_gain {V A : Type*}
    [DecidableEq V] [DecidableEq A] (X : Finset V) (blocked : V → Finset A)
    (g : ℕ) (hgain : (X.biUnion blocked).card + g = X.card)
    (hmin : ∀ Y ⊆ X, Y ≠ X → Y.card < (Y.biUnion blocked).card + g)
    (S : Finset A) (hS : S ⊆ X.biUnion blocked) (hne : S.Nonempty) :
    S.card < (X.filter fun x ↦ (S ∩ blocked x).Nonempty).card := by
  let hit := X.filter fun x ↦ (S ∩ blocked x).Nonempty
  let Y := X \ hit
  have hhit : hit ⊆ X := Finset.filter_subset _ _
  have hY : Y ⊆ X := Finset.sdiff_subset
  obtain ⟨a, ha⟩ := hne
  obtain ⟨x, hx, hax⟩ := Finset.mem_biUnion.mp (hS ha)
  have hxhit : x ∈ hit := Finset.mem_filter.mpr ⟨hx, a, Finset.mem_inter.mpr ⟨ha, hax⟩⟩
  have hproper : Y ≠ X := by
    intro he
    exact (Finset.mem_sdiff.mp (he.symm ▸ hx)).2 hxhit
  have hdis : Disjoint S (Y.biUnion blocked) := by
    refine Finset.disjoint_left.mpr ?_
    intro b hb hbY
    obtain ⟨y, hy, hby⟩ := Finset.mem_biUnion.mp hbY
    obtain ⟨hyX, hyn⟩ := Finset.mem_sdiff.mp hy
    exact hyn (Finset.mem_filter.mpr ⟨hyX, b, Finset.mem_inter.mpr ⟨hb, hby⟩⟩)
  have hunion : S ∪ Y.biUnion blocked ⊆ X.biUnion blocked :=
    Finset.union_subset hS (Finset.biUnion_subset_biUnion_of_subset_left blocked hY)
  have hcount := Finset.card_le_card hunion
  rw [Finset.card_union_of_disjoint hdis] at hcount
  have hsplit : Y.card + hit.card = X.card := Finset.card_sdiff_add_card_eq_card hhit
  have hless := hmin Y hY hproper
  change S.card < hit.card
  omega

#print axioms unique_right_square_neighbour
#print axioms unique_left_square_neighbour
#print axioms exterior_distance_sum_squares
#print axioms exterior_phase_lock
#print axioms squared_residues_shift_four
#print axioms positive_squares_ne_add_four
#print axioms card_lt_of_large_phase_unions
#print axioms strict_hall_of_minimal_gain

/-- For an upward probe of size twice a reference root plus one,
the smaller root in any realization is at most the reference root. -/
public theorem smaller_root_le_of_probe_gap {r u v : ℤ}
    (hu : 0 ≤ u) (huv : u < v) (hgap : v ^ 2 - u ^ 2 = 2 * r + 1) :
    u ≤ r := by
  have hs := mul_nonneg (show 0 ≤ v - u - 1 by omega)
    (show 0 ≤ v + u + 1 by omega)
  nlinarith only [hs, hgap]

/-- For a downward probe of size twice a reference root minus one,
the larger root in any realization is at most the reference root. -/
public theorem larger_root_le_of_probe_gap {r u v : ℤ}
    (hu : 0 ≤ u) (huv : u < v) (hgap : v ^ 2 - u ^ 2 = 2 * r - 1) :
    v ≤ r := by
  have hs := mul_nonneg (show 0 ≤ v - 1 - u by omega)
    (show 0 ≤ v - 1 + u by omega)
  nlinarith only [hs, hgap]

#print axioms smaller_root_le_of_probe_gap
#print axioms larger_root_le_of_probe_gap

/-- Removing the first endpoint of each listed conflict produces a feasible
subset and loses at most one unit of gain per listed conflict. -/
public theorem card_le_budget_of_listed_conflicts {V A : Type*}
    [DecidableEq V] [DecidableEq A] (X : Finset V) (blocked : V → Finset A)
    (conflict : V → V → Prop) (edges : Finset (V × V)) (g : ℕ)
    (hcover : ∀ x ∈ X, ∀ y ∈ X, conflict x y → (x, y) ∈ edges ∨ (y, x) ∈ edges)
    (hgain : ∀ Y ⊆ X, (∀ x ∈ Y, ∀ y ∈ Y, ¬ conflict x y) →
      Y.card ≤ (Y.biUnion blocked).card + g) :
    X.card ≤ (X.biUnion blocked).card + g + edges.card := by
  let hit := (edges.image Prod.fst) ∩ X
  let Y := X \ hit
  have hhit : hit ⊆ X := Finset.inter_subset_right
  have hY : Y ⊆ X := Finset.sdiff_subset
  have hfree : ∀ x ∈ Y, ∀ y ∈ Y, ¬ conflict x y := by
    intro x hx y hy hxy
    obtain h | h := hcover x (hY hx) y (hY hy) hxy
    · exact (Finset.mem_sdiff.mp hx).2
        (Finset.mem_inter.mpr ⟨Finset.mem_image.mpr ⟨(x, y), h, rfl⟩, hY hx⟩)
    · exact (Finset.mem_sdiff.mp hy).2
        (Finset.mem_inter.mpr ⟨Finset.mem_image.mpr ⟨(y, x), h, rfl⟩, hY hy⟩)
  have hcount := hgain Y hY hfree
  have hblocked := Finset.card_le_card (Finset.biUnion_subset_biUnion_of_subset_left blocked hY)
  have hsplit : Y.card + hit.card = X.card := Finset.card_sdiff_add_card_eq_card hhit
  have himage : hit ⊆ edges.image Prod.fst := Finset.inter_subset_left
  have hsize : hit.card ≤ edges.card :=
    (Finset.card_le_card himage).trans Finset.card_image_le
  omega

#print axioms card_le_budget_of_listed_conflicts

/-- When each component has two choices, the least joint deficit is the sum
of the cheaper component deficits. The chosen deficit is at most half the
sum of the deficits of the two uniform choices. -/
public theorem exists_optimal_component_compromise {ι : Type*} [DecidableEq ι]
    (components : Finset ι) (a b : ι → ℕ) :
    ∃ chosen ⊆ components,
      (∑ i ∈ components, (if i ∈ chosen then a i else b i)) =
        (∑ i ∈ components, min (a i) (b i)) ∧
      (∀ other : Finset ι,
        (∑ i ∈ components, min (a i) (b i)) ≤
          ∑ i ∈ components, (if i ∈ other then a i else b i)) ∧
      2 * (∑ i ∈ components, min (a i) (b i)) ≤ ∑ i ∈ components, (a i + b i) := by
  refine ⟨components.filter (fun i ↦ a i ≤ b i), Finset.filter_subset _ _, ?_, ?_, ?_⟩
  · apply Finset.sum_congr rfl
    intro i hi
    by_cases h : a i ≤ b i
    · simp [hi, h]
    · simp [hi, h, min_eq_right (Nat.le_of_not_ge h)]
  · intro other
    apply Finset.sum_le_sum
    intro i _
    split
    · exact min_le_left _ _
    · exact min_le_right _ _
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    have ha := min_le_left (a i) (b i)
    have hb := min_le_right (a i) (b i)
    omega

#print axioms exists_optimal_component_compromise

/-- If the total mass is below the next integral number of full fibres even
after allowing all fibre slacks, the current remainder stays uncovered. -/
public theorem remainder_le_uncovered_fibre_mass
    (total capacity slack fibreCount richCount quotient remainder covered : ℕ)
    (hslack : slack ≤ capacity) (hrich : richCount ≤ fibreCount)
    (hmin : richCount * (capacity - slack) ≤ total)
    (hgap : total + fibreCount * slack < (quotient + 1) * capacity)
    (hmax : covered ≤ richCount * capacity)
    (hdecomp : total = quotient * capacity + remainder) :
    covered + remainder ≤ total := by
  have hsum : richCount * (capacity - slack) + richCount * slack = richCount * capacity := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hslack]
  have hslackTotal := Nat.mul_le_mul_right slack hrich
  have hcount : richCount ≤ quotient := by
    by_contra! hn
    have hlarge : (quotient + 1) * capacity ≤ richCount * capacity :=
      Nat.mul_le_mul_right capacity (by omega)
    omega
  have hcoverBound := hmax.trans (Nat.mul_le_mul_right capacity hcount)
  omega

#print axioms remainder_le_uncovered_fibre_mass

end MathlibResearch.SquareBlocks
