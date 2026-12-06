module

public import MathlibResearch.SquareBlocks
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Int.Interval
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.Squarefree.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Tactic.Linarith

namespace MathlibResearch.PlantedRows

/-- The independently chosen residues of the first and second coordinates. -/
@[expose] public def residuePair (m m' : ℕ) (p : ℤ × ℤ) : ZMod m × ZMod m' :=
  ((p.1 : ZMod m), (p.2 : ZMod m'))

public theorem mem_image_residuePair {m m' : ℕ} {S : Finset (ℤ × ℤ)}
    {r : ZMod m × ZMod m'} :
    r ∈ S.image (residuePair m m') ↔
      ∃ p ∈ S, (p.1 : ZMod m) = r.1 ∧ (p.2 : ZMod m') = r.2 := by
  simp only [Finset.mem_image, residuePair, Prod.ext_iff]

/-- The two residue coordinates determine a point on a diagonal or an antidiagonal
if the first coordinate ranges over an interval no wider than the product of the moduli. -/
public theorem residuePair_injOn_of_unit_slope {m m' N : ℕ} {a : ℤ}
    (hcop : m.Coprime m') (hwidth : N ≤ m * m') {S : Set (ℤ × ℤ)}
    (hfirst : ∀ ⦃p⦄, p ∈ S → p.1 ∈ Set.Ico a (a + (N : ℤ)))
    (hslope : ∀ ⦃p q⦄, p ∈ S → q ∈ S →
      q.2 - p.2 = q.1 - p.1 ∨ q.2 - p.2 = -(q.1 - p.1)) :
    Set.InjOn (residuePair m m') S := by
  intro p hp q hq he
  have h₁ : p.1 ≡ q.1 [ZMOD (m : ℤ)] :=
    (ZMod.intCast_eq_intCast_iff p.1 q.1 m).mp (congrArg Prod.fst he)
  have h₂ : (m' : ℤ) ∣ q.2 - p.2 :=
    (ZMod.intCast_eq_intCast_iff_dvd_sub p.2 q.2 m').mp (congrArg Prod.snd he)
  have h₂' : p.1 ≡ q.1 [ZMOD (m' : ℤ)] := by
    apply Int.modEq_iff_dvd.mpr
    rcases hslope hp hq with h | h
    · rwa [h] at h₂
    · rwa [h, Int.dvd_neg] at h₂
  have hm : (m : ℤ).natAbs.Coprime (m' : ℤ).natAbs := by simpa using hcop
  have hdiv := ((Int.modEq_and_modEq_iff_modEq_mul hm).mp ⟨h₁, h₂'⟩).dvd
  have hdvd : m * m' ∣ (q.1 - p.1).natAbs := by
    simpa only [Int.natAbs_mul, Int.natAbs_natCast] using Int.natAbs_dvd_natAbs.mpr hdiv
  obtain ⟨hp₀, hp₁⟩ := hfirst hp
  obtain ⟨hq₀, hq₁⟩ := hfirst hq
  have hsmall : (q.1 - p.1).natAbs < N := by omega
  have hzero := Nat.eq_zero_of_dvd_of_lt hdvd (hsmall.trans_le hwidth)
  have hxy : p.1 = q.1 := by omega
  apply Prod.ext hxy
  rcases hslope hp hq with h | h <;> omega

/-- All ordered pairs in the square interval with second coordinate minus first equal to d. -/
@[expose] public def differencePairs (N : ℕ) (d : ℤ) : Finset (ℤ × ℤ) :=
  ((Finset.Ico 0 (N : ℤ)) ×ˢ Finset.Ico 0 (N : ℤ)).filter (fun p ↦ p.2 - p.1 = d)

/-- All ordered pairs in the square interval with the indicated sum. -/
@[expose] public def sumPairs (N : ℕ) (s : ℤ) : Finset (ℤ × ℤ) :=
  ((Finset.Ico 0 (N : ℤ)) ×ˢ Finset.Ico 0 (N : ℤ)).filter (fun p ↦ p.1 + p.2 = s)

public theorem mem_differencePairs {N : ℕ} {d : ℤ} {p : ℤ × ℤ} :
    p ∈ differencePairs N d ↔
      p.1 ∈ Set.Ico 0 (N : ℤ) ∧ p.2 ∈ Set.Ico 0 (N : ℤ) ∧ p.2 - p.1 = d := by
  simp [differencePairs, and_assoc]

public theorem mem_sumPairs {N : ℕ} {s : ℤ} {p : ℤ × ℤ} :
    p ∈ sumPairs N s ↔
      p.1 ∈ Set.Ico 0 (N : ℤ) ∧ p.2 ∈ Set.Ico 0 (N : ℤ) ∧ p.1 + p.2 = s := by
  simp [sumPairs, and_assoc]

public theorem residuePair_injOn_differencePairs {m m' N : ℕ} (d : ℤ)
    (hcop : m.Coprime m') (hwidth : N ≤ m * m') :
    Set.InjOn (residuePair m m') (differencePairs N d : Set (ℤ × ℤ)) := by
  apply residuePair_injOn_of_unit_slope (a := 0) hcop hwidth
  · intro p hp
    simpa using (mem_differencePairs.mp hp).1
  · intro p q hp hq
    left
    have hp' := (mem_differencePairs.mp hp).2.2
    have hq' := (mem_differencePairs.mp hq).2.2
    omega

public theorem residuePair_injOn_sumPairs {m m' N : ℕ} (s : ℤ)
    (hcop : m.Coprime m') (hwidth : N ≤ m * m') :
    Set.InjOn (residuePair m m') (sumPairs N s : Set (ℤ × ℤ)) := by
  apply residuePair_injOn_of_unit_slope (a := 0) hcop hwidth
  · intro p hp
    simpa using (mem_sumPairs.mp hp).1
  · intro p q hp hq
    right
    have hp' := (mem_sumPairs.mp hp).2.2
    have hq' := (mem_sumPairs.mp hq).2.2
    omega

public theorem differencePairs_card (N : ℕ) (d : ℤ) :
    (differencePairs N d).card = N - d.natAbs := by
  have hline : differencePairs N d =
      (Finset.Ico (max 0 (-d)) (min (N : ℤ) ((N : ℤ) - d))).image
        (fun x : ℤ ↦ (x, x + d)) := by
    ext ⟨x, y⟩
    simp only [mem_differencePairs, Set.mem_Ico, Finset.mem_image, Finset.mem_Ico,
      Prod.mk.injEq, lt_min_iff]
    constructor
    · intro h
      exact ⟨x, by omega, rfl, by omega⟩
    · rintro ⟨z, hz, rfl, rfl⟩
      omega
  rw [hline, Finset.card_image_of_injective _ (fun _ _ h ↦ congrArg Prod.fst h), Int.card_Ico]
  omega

public theorem sumPairs_card (N : ℕ) (s : ℤ) :
    (sumPairs N s).card = N - (s - ((N : ℤ) - 1)).natAbs := by
  have hline : sumPairs N s =
      (Finset.Ico (max 0 (s + 1 - (N : ℤ))) (min (N : ℤ) (s + 1))).image
        (fun x : ℤ ↦ (x, s - x)) := by
    ext ⟨x, y⟩
    simp only [mem_sumPairs, Set.mem_Ico, Finset.mem_image, Finset.mem_Ico,
      Prod.mk.injEq, lt_min_iff]
    constructor
    · intro h
      exact ⟨x, by omega, rfl, by omega⟩
    · rintro ⟨z, hz, rfl, rfl⟩
      omega
  rw [hline, Finset.card_image_of_injective _ (fun _ _ h ↦ congrArg Prod.fst h), Int.card_Ico]
  omega

/-- The successful ordered residue choices for a prescribed difference, counted exactly. -/
public theorem differenceResidues_card {m m' N : ℕ} (d : ℤ)
    (hcop : m.Coprime m') (hwidth : N ≤ m * m') :
    ((differencePairs N d).image (residuePair m m')).card = N - d.natAbs :=
  (Finset.card_image_iff.mpr (residuePair_injOn_differencePairs d hcop hwidth)).trans
    (differencePairs_card N d)

/-- The successful ordered residue choices for a prescribed sum, counted exactly. -/
public theorem sumResidues_card {m m' N : ℕ} (s : ℤ)
    (hcop : m.Coprime m') (hwidth : N ≤ m * m') :
    ((sumPairs N s).image (residuePair m m')).card = N - (s - ((N : ℤ) - 1)).natAbs :=
  (Finset.card_image_iff.mpr (residuePair_injOn_sumPairs s hcop hwidth)).trans
    (sumPairs_card N s)

/-- The cardinality of the space from which the two residues are chosen. -/
public theorem residueChoice_card (m m' : ℕ) [NeZero m] [NeZero m'] :
    Fintype.card (ZMod m × ZMod m') = m * m' := by
  rw [Fintype.card_prod, ZMod.card, ZMod.card]

/-- The complete row of residue r in a half-open interval of width N. -/
@[expose] public def residueRow {m : ℕ} (N : ℕ) (a : ℤ) (r : ZMod m) : Finset ℤ :=
  (Finset.Ico a (a + (N : ℤ))).filter (fun x ↦ (x : ZMod m) = r)

public theorem mem_residueRow {m N : ℕ} {a x : ℤ} {r : ZMod m} :
    x ∈ residueRow N a r ↔ x ∈ Set.Ico a (a + (N : ℤ)) ∧ (x : ZMod m) = r := by
  simp [residueRow]

/-- Count a complete row, including the final incomplete period of the interval. -/
public theorem residueRow_card {m : ℕ} [NeZero m] (N : ℕ) (a : ℤ) (r : ZMod m) :
    (residueRow N a r).card =
      N / m + if (r - (a : ZMod m)).val < N % m then 1 else 0 := by
  let t : ZMod m := r - (a : ZMod m)
  let shift : ℕ ↪ ℤ :=
    ⟨fun i ↦ a + (i : ℤ), by
      intro i j hij
      change a + (i : ℤ) = a + (j : ℤ) at hij
      omega⟩
  have hcast (i : ℕ) : ((a + (i : ℤ) : ℤ) : ZMod m) = r ↔ i ≡ t.val [MOD m] := by
    rw [← ZMod.natCast_eq_natCast_iff, ZMod.natCast_zmod_val, Int.cast_add, Int.cast_natCast,
      add_comm, ← eq_sub_iff_add_eq]
  have hrow : residueRow N a r =
      ((Finset.range N).filter (fun i ↦ i ≡ t.val [MOD m])).map shift := by
    ext x
    constructor
    · intro hx
      obtain ⟨⟨hlo, hhi⟩, hr⟩ := mem_residueRow.mp hx
      let i := (x - a).toNat
      have hshift : a + (i : ℤ) = x := by dsimp [i]; omega
      apply Finset.mem_map.mpr
      refine ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), ?_⟩, hshift⟩
      exact (hcast i).mp (by rwa [hshift])
    · intro hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨hir, him⟩ := Finset.mem_filter.mp hi
      have hin := Finset.mem_range.mp hir
      apply mem_residueRow.mpr
      change (a ≤ a + (i : ℤ) ∧ a + (i : ℤ) < a + (N : ℤ)) ∧
        ((a + (i : ℤ) : ℤ) : ZMod m) = r
      exact ⟨⟨by omega, by omega⟩, (hcast i).mpr him⟩
  rw [hrow, Finset.card_map, ← Nat.count_eq_card_filter_range,
    Nat.count_modEq_card _ (NeZero.pos m), Nat.mod_eq_of_lt (ZMod.val_lt t)]

public theorem residueRow_card_le {m : ℕ} [NeZero m] (N : ℕ) (a : ℤ) (r : ZMod m) :
    (residueRow N a r).card ≤ N / m + 1 := by
  rw [residueRow_card]
  split <;> omega

/-- A complete residue row modulo a squarefree number avoids nonzero square differences
in any integer interval whose width is at most the square of the modulus. -/
public theorem avoidsSquares_residue_row {N m : ℕ} (a : ℤ) (r : ZMod m)
    (hsq : Squarefree m) (hwidth : N ≤ m ^ 2) :
    SquareBlocks.AvoidsSquares
      {x : ℤ | x ∈ Set.Ico a (a + (N : ℤ)) ∧ (x : ZMod m) = r} := by
  intro x y hx hy k he
  obtain ⟨⟨hx₀, hx₁⟩, hxr⟩ := hx
  obtain ⟨⟨hy₀, hy₁⟩, hyr⟩ := hy
  have hdiv : (m : ℤ) ∣ x - y :=
    (ZMod.intCast_eq_intCast_iff_dvd_sub y x m).mp (hyr.trans hxr.symm)
  have hk : (m : ℤ) ∣ k :=
    ((Int.squarefree_natCast.mpr hsq).dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp (he ▸ hdiv)
  have hpow : (m : ℤ) ^ 2 ∣ x - y := he.symm ▸ pow_dvd_pow_of_dvd hk 2
  have hdvd : m ^ 2 ∣ (x - y).natAbs := by
    simpa using Int.natAbs_dvd_natAbs.mpr hpow
  have hsmall : (x - y).natAbs < N := by omega
  have hzero := Nat.eq_zero_of_dvd_of_lt hdvd (hsmall.trans_le hwidth)
  omega

public theorem residueRow_avoidsSquares {N m : ℕ} (a : ℤ) (r : ZMod m)
    (hsq : Squarefree m) (hwidth : N ≤ m ^ 2) :
    SquareBlocks.AvoidsSquares (residueRow N a r : Set ℤ) := by
  intro x y hx hy k he
  exact avoidsSquares_residue_row a r hsq hwidth
    (mem_residueRow.mp hx) (mem_residueRow.mp hy) k he

/-- An integer between consecutive squares has a positive square within \(4q+4\)
whose absolute difference is a nonsquare. -/
public theorem exists_near_square_with_nonsquare_gap {q U : ℤ} (hq : 2 ≤ q)
    (hlo : q ^ 2 ≤ U) (hhi : U < (q + 1) ^ 2) :
    ∃ r : ℤ, 0 < r ∧ 0 < |r ^ 2 - U| ∧ |r ^ 2 - U| ≤ 4 * q + 4 ∧
      ∀ s : ℤ, |r ^ 2 - U| ≠ s ^ 2 := by
  have square_le (a b : ℤ) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ 2 ≤ b ^ 2 := by
    have hmul := mul_nonneg (show 0 ≤ b - a by omega) (show 0 ≤ b + a by omega)
    nlinarith only [hmul]
  have finish (r : ℤ) (hr₁ : q - 1 ≤ r) (hr₂ : r ≤ q + 2)
      (hmod : |r ^ 2 - U| % 4 = 2 ∨ |r ^ 2 - U| % 4 = 3) :
      ∃ r : ℤ, 0 < r ∧ 0 < |r ^ 2 - U| ∧ |r ^ 2 - U| ≤ 4 * q + 4 ∧
        ∀ s : ℤ, |r ^ 2 - U| ≠ s ^ 2 := by
    have hl := square_le (q - 1) r (by omega) hr₁
    have hu := square_le r (q + 2) (by omega) hr₂
    have hbound : |r ^ 2 - U| ≤ 4 * q + 4 :=
      abs_le.mpr ⟨by nlinarith only [hl, hhi], by nlinarith only [hu, hlo]⟩
    have hpos : 0 < |r ^ 2 - U| := by
      have hnonneg : 0 ≤ |r ^ 2 - U| := abs_nonneg _
      omega
    refine ⟨r, by omega, hpos, hbound, fun s hs ↦ ?_⟩
    rw [hs, Int.sq_emod_four] at hmod
    omega
  by_cases hU : U % 4 = 0 ∨ U % 4 = 3
  -- Take the last odd root below the threshold.
  · let r := q - (q + 1) % 2
    have hr₁ : q - 1 ≤ r := by dsimp [r]; omega
    have hr₂ : r ≤ q := by dsimp [r]; omega
    have hparity : r % 2 = 1 := by dsimp [r]; omega
    have hrU : r ^ 2 ≤ U := (square_le r q (by omega) hr₂).trans hlo
    apply finish r hr₁ (by omega)
    rw [abs_of_nonpos (sub_nonpos.mpr hrU), neg_sub, Int.sub_emod, Int.sq_emod_four, hparity]
    omega
  -- Take an even root above for residue 1, and an odd root above for residue 2.
  · let r := q + 1 + (q + U % 4) % 2
    have hr₁ : q + 1 ≤ r := by dsimp [r]; omega
    have hr₂ : r ≤ q + 2 := by dsimp [r]; omega
    have hparity : r % 2 = U % 4 - 1 := by dsimp [r]; omega
    have hrU : U ≤ r ^ 2 := hhi.le.trans (square_le (q + 1) r (by omega) hr₁)
    apply finish r (by omega) hr₂
    rw [abs_of_nonneg (sub_nonneg.mpr hrU), Int.sub_emod, Int.sq_emod_four, hparity]
    omega

/-- If the low alphabet realizes every positive nonsquare difference up to the
gap bound, the two given high coordinates can be completed to an actual square edge. -/
public theorem square_edge_of_complete_low_differences {B : Set ℤ} {P a a' q L : ℤ}
    (hq : 2 ≤ q) (hlo : q ^ 2 ≤ P * (a' - a)) (hhi : P * (a' - a) < (q + 1) ^ 2)
    (hwidth : 4 * q + 4 ≤ L)
    (hcomplete : ∀ d : ℤ, 0 < d → d ≤ L → (∀ s : ℤ, d ≠ s ^ 2) →
      ∃ x ∈ B, ∃ y ∈ B, y - x = d) :
    ∃ x ∈ B, ∃ y ∈ B, ∃ r : ℤ, 0 < r ∧ (y + P * a') - (x + P * a) = r ^ 2 := by
  obtain ⟨r, hr, hpos, hgap, hnonSquare⟩ := exists_near_square_with_nonsquare_gap hq hlo hhi
  obtain ⟨x, hx, y, hy, hxy⟩ := hcomplete _ hpos (hgap.trans hwidth) hnonSquare
  by_cases hsign : 0 ≤ r ^ 2 - P * (a' - a)
  · rw [abs_of_nonneg hsign] at hxy
    exact ⟨x, hx, y, hy, r, hr, by nlinarith only [hxy]⟩
  · rw [abs_of_neg (lt_of_not_ge hsign)] at hxy
    exact ⟨y, hy, x, hx, r, hr, by nlinarith only [hxy]⟩

end MathlibResearch.PlantedRows
