module

public import MathlibResearch.Extremal
public import MathlibResearch.ModularSix
public import MathlibResearch.SquareDifferenceModular
public import Mathlib.Algebra.Squarefree.Basic
import all MathlibResearch.ModularSix
import all MathlibResearch.SquareDifferenceModular
import MathlibResearch.SquareSumMasks
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Nat.Squarefree

/-!
# The correlated alphabet modulo 145

The coordinates modulo five and modulo twenty-nine come from two pentagon
codes. The modular certificate allows an unrestricted second digit and then
transfers to any ordinary square-difference-free high alphabet.
-/

namespace MathlibResearch.SquareDifference

/-- The ten correlated residues modulo `5 * 29`. -/
@[expose] public def residues145 : Finset (ZMod 145) :=
  {0, 18, 31, 44, 62, 75, 88, 106, 119, 132}

public theorem residues145_card : residues145.card = 10 := by decide +kernel

-- Bit i records whether i is a square residue modulo 145.
private def squareBit145 (r : ZMod 145) : Bool :=
  (0x139022318e01148430483084a201c63110273 : ℕ).testBit r.val

private theorem squareBit145_of_square : ∀ r : ZMod 145, squareBit145 (r * r) = true := by
  decide +kernel

private theorem squareBit145_of_difference :
    ∀ a ∈ residues145, ∀ b ∈ residues145, a ≠ b → squareBit145 (a - b) = false := by
  decide +kernel

/-- Every directed difference of distinct members, in either order, is a nonsquare. -/
public theorem residues145_modularSDF : ModularSDF residues145 := by
  intro a ha b hb hn r he
  have hd := squareBit145_of_difference a ha b hb hn
  rw [he, squareBit145_of_square] at hd
  contradiction

private def nonSquares29 : Finset (ZMod 29) :=
  {2, 3, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21, 26, 27}

private def squareBit29 (x : ZMod 29) : Bool := (332473075 : ℕ).testBit x.val

private theorem squareBit29_has_root :
    ∀ x : ZMod 29, squareBit29 x = true → ∃ r : ZMod 29, x = r * r := by
  decide +kernel

private theorem squareBit29_false_mem :
    ∀ x : ZMod 29, squareBit29 x = false → x ∈ nonSquares29 := by
  decide +kernel

private theorem nonSquares29_normalize :
    ∀ d ∈ nonSquares29, ∃ c : ZMod 29, c * d = 1 ∧
      ∀ z ∈ nonSquares29, squareBit29 (c * z) = true := by
  decide +kernel

private def commonNeighbors29 : Finset (ZMod 29) := {5, 6, 7, 23, 24, 25}

private theorem commonNeighbors29_of_squares : ∀ z : ZMod 29, z ≠ 0 → z ≠ 1 →
    squareBit29 z = true → squareBit29 (z - 1) = true → z ∈ commonNeighbors29 := by
  decide +kernel

private theorem commonNeighbors29_no_triangle :
    ∀ x ∈ commonNeighbors29, ∀ y ∈ commonNeighbors29, ∀ z ∈ commonNeighbors29,
      x ≠ y → x ≠ z → y ≠ z →
      ¬ (squareBit29 (x - y) = true ∧ squareBit29 (x - z) = true ∧
        squareBit29 (y - z) = true) := by
  decide +kernel

/-- Normalize two points to zero and one by a nonsquare multiplier.
Their common square-neighbor set has no triangle. -/
public theorem modularSDF29_card_le_four {A : Finset (ZMod 29)} (hA : ModularSDF A) :
    A.card ≤ 4 := by
  by_contra! hsize
  obtain ⟨a, ha⟩ := Finset.card_pos.mp (by omega : 0 < A.card)
  obtain ⟨b, hb⟩ := Finset.card_pos.mp (show 0 < (A.erase a).card from by
    rw [Finset.card_erase_of_mem ha]
    omega)
  obtain ⟨hba, hbA⟩ := Finset.mem_erase.mp hb
  have hnon {x y : ZMod 29} (hx : x ∈ A) (hy : y ∈ A) (hne : x ≠ y) :
      x - y ∈ nonSquares29 := by
    apply squareBit29_false_mem
    by_contra hn
    obtain ⟨r, hr⟩ := squareBit29_has_root _ (Bool.eq_true_of_not_eq_false hn)
    exact hA x hx y hy hne r hr
  obtain ⟨c, hcb, hscale⟩ := nonSquares29_normalize (b - a) (hnon hbA ha hba)
  let f (x : ZMod 29) := c * (x - a)
  have hf : Function.Injective f := by
    intro x y h
    have h' := congrArg (fun z : ZMod 29 ↦ (b - a) * z) h
    have hbc : (b - a) * c = 1 := (mul_comm _ _).trans hcb
    have hxy : x - a = y - a := by simpa only [f, ← mul_assoc, hbc, one_mul] using h'
    exact add_right_cancel (by simpa only [sub_eq_add_neg] using hxy)
  have hfa : f a = 0 := by simp [f]
  have hfb : f b = 1 := hcb
  let C := (A.erase a).erase b
  have hcount : 2 < C.card := by
    change 2 < ((A.erase a).erase b).card
    rw [Finset.card_erase_of_mem hb, Finset.card_erase_of_mem ha]
    omega
  obtain ⟨x, y, z, hx, hy, hz, hxy, hxz, hyz⟩ := Finset.two_lt_card_iff.mp hcount
  have hCA : C ⊆ A := fun _ h ↦ Finset.mem_of_mem_erase (Finset.mem_of_mem_erase h)
  have hcommon {w : ZMod 29} (hw : w ∈ C) : f w ∈ commonNeighbors29 := by
    obtain ⟨hwb, hwa⟩ := Finset.mem_erase.mp hw
    obtain ⟨hwa', hwA⟩ := Finset.mem_erase.mp hwa
    apply commonNeighbors29_of_squares
    · exact fun he ↦ hwa' (hf (he.trans hfa.symm))
    · exact fun he ↦ hwb (hf (he.trans hfb.symm))
    · exact hscale _ (hnon hwA ha hwa')
    · have he : f w - 1 = c * (w - b) := by
        rw [← hcb]
        dsimp [f]
        ring
      rw [he]
      exact hscale _ (hnon hwA hbA hwb)
  have hpair {u v : ZMod 29} (hu : u ∈ C) (hv : v ∈ C) (hn : u ≠ v) :
      squareBit29 (f u - f v) = true := by
    have he : f u - f v = c * (u - v) := by dsimp [f]; ring
    rw [he]
    exact hscale _ (hnon (hCA hu) (hCA hv) hn)
  exact commonNeighbors29_no_triangle (f x) (hcommon hx) (f y) (hcommon hy) (f z) (hcommon hz)
    (fun h ↦ hxy (hf h)) (fun h ↦ hxz (hf h)) (fun h ↦ hyz (hf h))
    ⟨hpair hx hy hxy, hpair hx hz hxz, hpair hy hz hyz⟩

private theorem adjacent_rows5_square :
    ∀ i x y : ZMod 5, (x = i ∨ x = i + 1) → (y = i ∨ y = i + 1) →
      ∃ r : ZMod 5, x - y = r * r := by
  decide +kernel

private theorem adjacent_rows5_count :
    ∀ x : ZMod 5, (Finset.univ.filter (fun i ↦ x = i ∨ x = i + 1)).card = 2 := by
  decide +kernel

/-- The projection of any two consecutive CRT rows modulo five gives at most
four points modulo twenty-nine. Every original point belongs to two row pairs. -/
public theorem modularSDF145_card_le_ten {A : Finset (ZMod 145)} (hA : ModularSDF A) :
    A.card ≤ 10 := by
  let e := ZMod.chineseRemainder (m := 5) (n := 29) (by decide)
  let high (x : ZMod 145) := (e x).2
  let R (i : ZMod 5) (x : ZMod 145) := (e x).1 = i ∨ (e x).1 = i + 1
  let _ (i : ZMod 5) (x : ZMod 145) : Decidable (R i x) := by unfold R; infer_instance
  have hrow (i : ZMod 5) : (A.filter (R i)).card ≤ 4 := by
    have hpair {x y : ZMod 145} (hx : x ∈ A.filter (R i)) (hy : y ∈ A.filter (R i))
        (r : ZMod 29) (hr : high x - high y = r * r) : x = y := by
      by_contra hn
      obtain ⟨hxA, hxR⟩ := Finset.mem_filter.mp hx
      obtain ⟨hyA, hyR⟩ := Finset.mem_filter.mp hy
      obtain ⟨s, hs⟩ := adjacent_rows5_square i _ _ hxR hyR
      apply hA x hxA y hyA hn (e.symm (s, r))
      apply e.injective
      rw [map_sub, map_mul, e.apply_symm_apply]
      exact Prod.ext hs hr
    have hinj : Set.InjOn high (A.filter (R i) : Set (ZMod 145)) := by
      intro x hx y hy hxy
      exact hpair hx hy 0 (by rw [hxy, sub_self, zero_mul])
    have hsafe : ModularSDF ((A.filter (R i)).image high) := by
      intro x hx y hy hn r hr
      obtain ⟨u, hu, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
      exact hn (congrArg high (hpair hu hv r hr))
    have hcount := modularSDF29_card_le_four hsafe
    rwa [Finset.card_image_of_injOn hinj] at hcount
  have hcol (x : ZMod 145) : (Finset.univ.filter (fun i ↦ R i x)).card = 2 :=
    adjacent_rows5_count (e x).1
  have hcount : 2 * A.card ≤ 5 * 4 := calc
    _ = ∑ x ∈ A, (Finset.univ.filter (fun i ↦ R i x)).card := by
      simp [hcol, Nat.mul_comm]
    _ = ∑ i : ZMod 5, (A.filter (R i)).card :=
      (Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow R).symm
    _ ≤ ∑ _ : ZMod 5, 4 := Finset.sum_le_sum (fun i _ ↦ hrow i)
    _ = _ := by simp
  omega

private theorem modularIndependenceNumber_eq_of_bounds {m k : ℕ} [NeZero m]
    {A : Finset (ZMod m)} (hA : ModularSDF A) (hcard : A.card = k)
    (hupper : ∀ {B : Finset (ZMod m)}, ModularSDF B → B.card ≤ k) :
    modularIndependenceNumber m = k := by
  classical
  unfold modularIndependenceNumber
  apply le_antisymm
  · exact Finset.sup_le (fun _ hB ↦ hupper (Finset.mem_filter.mp hB).2)
  · rw [← hcard]
    exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hA⟩)

/-- The second Paley factor has independence number four. -/
public theorem modularIndependenceNumber_29 : modularIndependenceNumber 29 = 4 := by
  have hw := MathlibResearch.SquareSumMasks.mask29_avoids_square_difference
  refine modularIndependenceNumber_eq_of_bounds ?_ hw.1 modularSDF29_card_le_four
  intro x hx y hy hn r hr
  exact hw.2 x hx y hy hn
    (MathlibResearch.SquareSumMasks.mem_modularSquares.mpr ⟨r, by simpa only [pow_two] using hr.symm⟩)

/-- Ten is the exact capacity of the whole alphabet modulo 145. -/
public theorem modularIndependenceNumber_145 : modularIndependenceNumber 145 = 10 :=
  modularIndependenceNumber_eq_of_bounds residues145_modularSDF residues145_card
    modularSDF145_card_le_ten

end MathlibResearch.SquareDifference

namespace MathlibResearch.SquareBlocks

open MathlibResearch.SquareDifference

/-- Free second digits lift a modular code at a squarefree modulus to a
rank-zero square block. In particular the transfer is uniform in the high alphabet. -/
public theorem squarefree_modular_growth {q M : ℕ} (hq : 2 ≤ q) (hfree : Squarefree q)
    {A : Finset (ZMod q)} (hA : ModularSDF A) (hM : 0 < M) :
    q * A.card * D M ≤ D (q ^ 2 * M) := by
  have hqN : q ≠ 0 := by omega
  let _ : NeZero q := ⟨hqN⟩
  have hqZ : (q : ℤ) ≠ 0 := by exact_mod_cast hqN
  let digit (z : ZMod q × ℕ) : ℤ := (z.1.val : ℤ) + (q : ℤ) * z.2
  let block : Finset ℤ := (A ×ˢ Finset.range q).image digit
  have hresidue (z : ZMod q × ℕ) : (digit z : ZMod q) = z.1 := by
    simp [digit, Int.cast_add, Int.cast_mul]
  have hinj : Function.Injective digit := by
    rintro ⟨a, i⟩ ⟨b, j⟩ he
    have hab : a = b := (hresidue (a, i)).symm.trans
      ((congrArg (fun x : ℤ ↦ (x : ZMod q)) he).trans (hresidue (b, j)))
    subst b
    change (a.val : ℤ) + q * i = (a.val : ℤ) + q * j at he
    have hij := mul_left_cancel₀ hqZ (add_left_cancel he)
    exact congrArg (Prod.mk a) (by exact_mod_cast hij)
  have hcard : block.card = A.card * q := by
    simp [block, Finset.card_image_of_injective _ hinj]
  have hblock {x : ℤ} (hx : x ∈ block) :
      x ∈ Set.Ico 0 ((q : ℤ) ^ 2) ∧ (x : ZMod q) ∈ A := by
    obtain ⟨⟨a, i⟩, hai, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨ha, hi⟩ := Finset.mem_product.mp hai
    refine ⟨⟨by dsimp [digit]; positivity, ?_⟩, (hresidue (a, i)).symm ▸ ha⟩
    have hiq : (i : ℤ) + 1 ≤ (q : ℤ) := by
      exact_mod_cast Nat.succ_le_of_lt (Finset.mem_range.mp hi)
    have hal : (a.val : ℤ) < (q : ℤ) := by exact_mod_cast a.val_lt
    change (a.val : ℤ) + (q : ℤ) * i < (q : ℤ) ^ 2
    calc
      _ < (q : ℤ) + (q : ℤ) * i := by omega
      _ = (q : ℤ) * ((i : ℤ) + 1) := by ring
      _ ≤ (q : ℤ) ^ 2 := by
        simpa only [pow_two] using mul_le_mul_of_nonneg_left hiq (by positivity : 0 ≤ (q : ℤ))
  have hrank : RanksSquareDifferences ((q : ℤ) ^ 2) (fun _ ↦ 0) block := by
    intro x hx y hy hne k hdiv
    obtain ⟨hxI, hxS⟩ := hblock hx
    obtain ⟨hyI, hyS⟩ := hblock hy
    have hred : (q : ℤ) ∣ k ^ 2 - (x - y) :=
      (dvd_pow_self _ (by decide : 2 ≠ 0)).trans hdiv
    have hxy : (x : ZMod q) = (y : ZMod q) := by
      by_contra hn
      have he := (ZMod.intCast_eq_intCast_iff_dvd_sub (x - y) (k ^ 2) q).2 hred
      exact hA _ hxS _ hyS hn (k : ZMod q)
        (by simpa only [Int.cast_sub, Int.cast_mul, pow_two] using he)
    have hd : (q : ℤ) ∣ x - y :=
      (ZMod.intCast_eq_intCast_iff_dvd_sub y x q).1 hxy.symm
    have hk := ((Int.squarefree_natCast.mpr hfree).dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp
      ((dvd_sub_left hd).mp hred)
    have hbig : (q : ℤ) ^ 2 ∣ x - y :=
      (dvd_sub_right (pow_dvd_pow_of_dvd hk 2)).mp hdiv
    have hmod : y ≡ x [ZMOD ((q : ℤ) ^ 2)] := Int.modEq_of_dvd hbig
    exact (hne (by
      simpa only [Int.emod_eq_of_lt hxI.1 hxI.2, Int.emod_eq_of_lt hyI.1 hyI.2] using
        hmod.symm.eq)).elim
  have ht := ranked_growth (q := q) (H := 1) hq hM (fun _ hx ↦ (hblock hx).1)
    hrank (fun _ _ ↦ by decide)
  rw [hcard] at ht
  simpa only [Nat.mul_comm A.card q, Nat.mul_one] using ht

/-- The ten-word code gives 1450 square-separated digits in the square radix 21025. -/
public theorem transfer145 {M : ℕ} (hM : 0 < M) : 1450 * D M ≤ D (21025 * M) := by
  have hs : Squarefree (145 : ℕ) :=
    (Nat.squarefree_mul (by decide : Nat.Coprime 5 29)).mpr
      ⟨(Nat.prime_iff.mp (by decide : Nat.Prime 5)).squarefree,
        (Nat.prime_iff.mp (by decide : Nat.Prime 29)).squarefree⟩
  have ht := squarefree_modular_growth (by decide : 2 ≤ 145) hs residues145_modularSDF hM
  rw [residues145_card] at ht
  exact ht

/-- Repeating the same square radix gives a geometric amplification. -/
public theorem transfer145_iterate {M : ℕ} (hM : 0 < M) (j : ℕ) :
    1450 ^ j * D M ≤ D (21025 ^ j * M) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hlarge := Nat.mul_pos (pow_pos (by decide : 0 < (21025 : ℕ)) j) hM
    simpa only [pow_succ', mul_assoc] using
      (Nat.mul_le_mul_left 1450 ih).trans (transfer145 hlarge)

end MathlibResearch.SquareBlocks
