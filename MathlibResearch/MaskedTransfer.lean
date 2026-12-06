module

public import MathlibResearch.Extremal
public import Mathlib.Data.ZMod.Basic
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Int.GCD
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MathlibResearch.SquareBlocks

/-- A square difference modulo P*m between two permitted residue pairs
forces equality of the low digits. -/
@[expose] public def MaskedSeparated {m : ℕ} (P : ℤ) (B : Finset ℤ) (C : ℤ → Finset (ZMod m)) :
    Prop := ∀ b ∈ B, ∀ d ∈ B, ∀ u v : ℤ, (u : ZMod m) ∈ C b → (v : ZMod m) ∈ C d →
      ∀ k : ℤ, P * m ∣ k ^ 2 - ((b + P*u) - (d + P*v)) → b = d

@[expose] public def maskedPairs {m : ℕ} (B U : Finset ℤ) (C : ℤ → Finset (ZMod m))
    (a : ZMod m) : Finset (ℤ × ℤ) :=
  (B ×ˢ U).filter (fun p ↦ (p.2 : ZMod m) + a ∈ C p.1)

/-- The phase rotates the masks. The emitted integers use the unchanged
high digits u and the usual low radix P. -/
@[expose] public def maskedBlocks {m : ℕ} (P : ℤ) (B U : Finset ℤ)
    (C : ℤ → Finset (ZMod m)) (a : ZMod m) : Finset ℤ :=
  (maskedPairs B U C a).image (fun p ↦ p.1 + P*p.2)

/-- Modulus zero on the high digits means ordinary integer square avoidance.
Positive L divisible by m gives a modular conclusion that can be iterated. -/
public theorem maskedBlocks_separated {m : ℕ} [NeZero m] {q L : ℤ} (hq : 0 < q)
    (hm : (m : ℤ) ∣ L) {B U : Finset ℤ} {C : ℤ → Finset (ZMod m)}
    (hcross : MaskedSeparated (q^2) B C) (hU : SeparatedMod L (U : Set ℤ)) (a : ZMod m) :
    SeparatedMod (q^2 * L) (maskedBlocks (q^2) B U C a : Set ℤ) := by
  intro _ _ hx hy k hk
  obtain ⟨⟨b,u⟩, hbu, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨⟨d,v⟩, hdv, rfl⟩ := Finset.mem_image.mp hy
  obtain ⟨hbu, huc⟩ := Finset.mem_filter.mp hbu
  obtain ⟨hdv, hvc⟩ := Finset.mem_filter.mp hdv
  obtain ⟨hb, hu⟩ := Finset.mem_product.mp hbu
  obtain ⟨hd, hv⟩ := Finset.mem_product.mp hdv
  change q^2 * L ∣ k^2 - ((b + q^2*u) - (d + q^2*v)) at hk
  have hbd : b = d := by
    apply hcross b hb d hd (u + a.val) (v + a.val) (by simpa using huc) (by simpa using hvc) k
    have hh := (mul_dvd_mul_left (q^2) hm).trans hk
    convert hh using 1
    ring
  subst d
  obtain ⟨w, hw⟩ := hk
  have hdiv : q^2 ∣ k^2 := ⟨u-v+L*w, by linear_combination hw⟩
  obtain ⟨s, rfl⟩ := (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hdiv
  have hscaled : q^2 * (s^2 - (u-v)) = q^2 * (L*w) := by linear_combination hw
  have huv : u = v := hU hu hv s ⟨w, mul_left_cancel₀ (pow_ne_zero 2 hq.ne') hscaled⟩
  rw [huv]

public theorem maskedBlocks_avoid {m : ℕ} [NeZero m] {q : ℤ} (hq : 0 < q)
    {B U : Finset ℤ} {C : ℤ → Finset (ZMod m)}
    (hc : MaskedSeparated (q^2) B C) (hu : AvoidsSquares (U : Set ℤ)) (a : ZMod m) :
    AvoidsSquares (maskedBlocks (q^2) B U C a : Set ℤ) := by
  have hU : SeparatedMod 0 (U : Set ℤ) := by
    intro x y hx hy k hk
    exact hu hx hy k (by linarith only [zero_dvd_iff.mp hk])
  have hs := maskedBlocks_separated hq (dvd_zero (m : ℤ)) hc hU a
  intro x y hx hy k hk
  exact hs hx hy k (by simp [hk])

public theorem maskedBlocks_card {m : ℕ} {P : ℤ} (hP : 0 < P) (B U : Finset ℤ)
    (C : ℤ → Finset (ZMod m)) (a : ZMod m) (hB : (B : Set ℤ) ⊆ Set.Ico 0 P) :
    (maskedBlocks P B U C a).card = (maskedPairs B U C a).card := by
  apply Finset.card_image_of_injOn
  rintro ⟨b,u⟩ hp ⟨d,v⟩ hw he
  have hb := hB (Finset.mem_product.mp (Finset.mem_filter.mp hp).1).1
  have hd := hB (Finset.mem_product.mp (Finset.mem_filter.mp hw).1).1
  change b + P*u = d + P*v at he
  have hrem := congrArg (fun z : ℤ ↦ z % P) he
  change (b + P*u) % P = (d + P*v) % P at hrem
  rw [Int.add_mul_emod_self_left, Int.add_mul_emod_self_left,
    Int.emod_eq_of_lt hb.1 hb.2, Int.emod_eq_of_lt hd.1 hd.2] at hrem
  change b = d at hrem
  subst d
  exact Prod.ext rfl (mul_left_cancel₀ hP.ne' (add_left_cancel he))

private theorem phase_count {m : ℕ} [NeZero m] (u : ZMod m) (S : Finset (ZMod m)) :
    (Finset.univ.filter fun a ↦ u+a ∈ S).card = S.card := by
  have he : (Finset.univ.filter fun a ↦ u+a ∈ S) = S.map (Equiv.addLeft u).symm.toEmbedding := by
    ext a; simp [Finset.mem_map_equiv]
  simp [he]

public theorem sum_maskedPairs_card {m : ℕ} [NeZero m] (B U : Finset ℤ)
    (C : ℤ → Finset (ZMod m)) :
    ∑ a : ZMod m, (maskedPairs B U C a).card = U.card * ∑ b ∈ B, (C b).card := by
  let R (a : ZMod m) (p : ℤ × ℤ) := (p.2 : ZMod m) + a ∈ C p.1
  calc
    _ = ∑ p ∈ B ×ˢ U, (Finset.univ.filter (fun a ↦ R a p)).card :=
      Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow R
    _ = ∑ p ∈ B ×ˢ U, (C p.1).card :=
      Finset.sum_congr rfl fun p _ ↦ phase_count _ _
    _ = _ := by simp [Finset.sum_product, Finset.mul_sum]

public theorem exists_mask_phase {m : ℕ} [NeZero m] (B U : Finset ℤ)
    (C : ℤ → Finset (ZMod m)) : ∃ a : ZMod m,
    U.card * (∑ b ∈ B, (C b).card) ≤ m * (maskedPairs B U C a).card := by
  by_contra! h
  have hlt := Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty : (Finset.univ : Finset (ZMod m)).Nonempty)
    (fun a _ ↦ h a)
  simp only [Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum, sum_maskedPairs_card,
    Finset.card_univ, ZMod.card, Nat.cast_id] at hlt
  exact (lt_irrefl _) hlt

public theorem maskedBlocks_subset {m : ℕ} {P L : ℤ} (hP : 0 < P) {B U : Finset ℤ}
    (hB : (B : Set ℤ) ⊆ Set.Ico 0 P) (hi : (U : Set ℤ) ⊆ Set.Ico 0 L)
    (C : ℤ → Finset (ZMod m)) (a : ZMod m) :
    (maskedBlocks P B U C a : Set ℤ) ⊆ Set.Ico 0 (P * L) := by
  intro z hz
  obtain ⟨⟨b,u⟩, hp, rfl⟩ := Finset.mem_image.mp hz
  obtain ⟨hb,hu⟩ := Finset.mem_product.mp (Finset.mem_filter.mp hp).1
  obtain ⟨hb₀,hb₁⟩ := hB hb
  obtain ⟨hu₀,hu₁⟩ := hi hu
  change 0 ≤ b + P*u ∧ b + P*u < P*L
  constructor
  · exact add_nonneg hb₀ (mul_nonneg hP.le hu₀)
  · have hh := mul_le_mul_of_nonneg_left (show u+1 ≤ L by omega) hP.le
    linarith

/-- Repeatedly choosing a phase from the exact average gives a modular alphabet
at every depth, with the rational gain expressed without rounding. -/
public theorem exists_masked_power {m : ℕ} [NeZero m] {q : ℤ} (hq : 0 < q)
    {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 (q^2)) (C : ℤ → Finset (ZMod m))
    (hc : MaskedSeparated (q^2) B C) (j : ℕ) : ∃ U : Finset ℤ,
    (U : Set ℤ) ⊆ Set.Ico 0 ((q^2)^j * m) ∧ SeparatedMod ((q^2)^j * m) (U : Set ℤ) ∧
    (∑ b ∈ B, (C b).card)^j ≤ m^j * U.card := by
  induction j with
  | zero =>
    refine ⟨{0}, ?_, ?_, by simp⟩
    · simp only [pow_zero, one_mul, Finset.coe_singleton, Set.singleton_subset_iff, Set.mem_Ico]
      exact ⟨le_rfl, by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne m)⟩
    · intro x y hx hy _ _
      simpa using (Finset.mem_singleton.mp hx).trans (Finset.mem_singleton.mp hy).symm
  | succ j ih =>
    obtain ⟨U, hi, hs, hm⟩ := ih
    obtain ⟨a, ha⟩ := exists_mask_phase B U C
    have hP := sq_pos_of_pos hq
    have hd : (m : ℤ) ∣ (q^2)^j * m := dvd_mul_left _ _
    refine ⟨maskedBlocks (q^2) B U C a, ?_, ?_, ?_⟩
    · simpa [pow_succ', mul_assoc] using maskedBlocks_subset hP hB hi C a
    · simpa [pow_succ', mul_assoc] using maskedBlocks_separated hq hd hc hs a
    · rw [maskedBlocks_card hP B U C a hB, pow_succ, pow_succ]
      calc
        _ ≤ (m^j * U.card) * (∑ b ∈ B, (C b).card) := Nat.mul_le_mul_right _ hm
        _ = m^j * (U.card * (∑ b ∈ B, (C b).card)) := Nat.mul_assoc ..
        _ ≤ m^j * (m * _) := Nat.mul_le_mul_left _ ha
        _ = _ := (Nat.mul_assoc ..).symm

public theorem masked_growth {m q M : ℕ} [NeZero m] (hq : 0 < q)
    {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 ((q : ℤ)^2)) (C : ℤ → Finset (ZMod m))
    (hc : MaskedSeparated ((q : ℤ)^2) B C) :
    D M * (∑ b ∈ B, (C b).card) ≤ m * D (q^2*M) := by
  obtain ⟨U, hi, hs, hcard⟩ := exists_extremizer M
  obtain ⟨a, hcount⟩ := exists_mask_phase B U C
  rw [← hcard]
  apply hcount.trans
  apply Nat.mul_le_mul_left
  have hq' : (0 : ℤ) < q := by exact_mod_cast hq
  have hP : 0 < (q : ℤ)^2 := sq_pos_of_pos hq'
  rw [← maskedBlocks_card hP B U C a hB]
  apply card_le_D _ (maskedBlocks_avoid hq' hc hs a)
  simpa using maskedBlocks_subset hP hB hi C a

/-- A square residue across distinct low digits lifts to an actual square whose
high-digit difference is positive, nonsquare, and has the prescribed residue. -/
private theorem lift_masked_collision {P q m e d k : ℤ} (hP : P = q^2) (hP₀ : 0 < P)
    (hm : 0 < m) (hd₁ : -P < d) (hd₂ : d < P) (hd₀ : d ≠ 0)
    (hk : P * m ∣ k^2 - (d + P*e)) :
    ∃ t r w : ℤ, t = e + m*w ∧ 0 < t ∧ (∀ s : ℤ, t ≠ s^2) ∧ P*t + d = r^2 := by
  obtain ⟨v,hv⟩ := hk
  let r := |k| + P*m
  let w := v + 2*|k| + P*m
  let t := e + m*w
  have he : P*t + d = r^2 := by
    dsimp [t,w,r]
    have hh := sq_abs k
    linear_combination -hv - hh
  have hrP : P ≤ r := by
    have hm₁ : 1 ≤ m := by omega
    dsimp [r]
    nlinarith [mul_nonneg hP₀.le (sub_nonneg.mpr hm₁), abs_nonneg k]
  have hr : 0 < r := lt_of_lt_of_le hP₀ hrP
  have ht : 0 < t := by
    by_contra! ht
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hP₀.le ht,
      mul_nonneg (show 0 ≤ r - 1 by omega) hr.le]
  refine ⟨t, r, w, rfl, ht, ?_, he⟩
  intro s hs
  have heq : r^2 - d = |q*s|^2 := by
    rw [sq_abs]
    rw [hP, hs] at he
    linear_combination -he
  rcases lt_trichotomy |q*s| r with h | h | h
  · have hh := (sq_le_sq₀ (abs_nonneg (q*s)) (show 0 ≤ r-1 by omega)).mpr (show |q*s| ≤ r-1 by omega)
    nlinarith
  · rw [h] at heq
    omega
  · have hh := (sq_le_sq₀ (show 0 ≤ r+1 by omega) (abs_nonneg (q*s))).mpr (show r+1 ≤ |q*s| by omega)
    nlinarith

/-- For each specified phase, preserving all finite nonnegative high alphabets
is equivalent to the modular cross-digit condition. A violation already has a
two-point nonnegative high-alphabet witness. -/
public theorem universal_masked_phase_iff {m : ℕ} [NeZero m] {q : ℤ} (hq : 0 < q)
    {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 (q^2)) (C : ℤ → Finset (ZMod m))
    (a : ZMod m) : MaskedSeparated (q^2) B C ↔
      ∀ U : Finset ℤ, (U : Set ℤ) ⊆ Set.Ici 0 → AvoidsSquares (U : Set ℤ) →
        AvoidsSquares (maskedBlocks (q^2) B U C a : Set ℤ) := by
  refine ⟨fun hc _ _ hU ↦ maskedBlocks_avoid hq hc hU a, ?_⟩
  intro hall b hb d hd u v hu hv k hk
  by_contra hne
  obtain ⟨hb₀,hb₁⟩ := hB hb
  obtain ⟨hd₀,hd₁⟩ := hB hd
  obtain ⟨t,r,w,hte,ht,hn,he⟩ := lift_masked_collision (q := q) rfl
    (sq_pos_of_pos hq) (show (0 : ℤ) < m by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne m))
    (d := b-d) (by omega) (by omega) (sub_ne_zero.mpr hne) (e := u-v) (k := k)
    (by convert hk using 1; ring)
  let z : ℤ := ((v : ZMod m)-a).val
  let U : Finset ℤ := {z, z+t}
  have hz : 0 ≤ z := Int.natCast_nonneg _
  have hU : AvoidsSquares (U : Set ℤ) := by
    intro x y hx hy s hs
    simp only [U, Finset.mem_coe, Finset.mem_insert, Finset.mem_singleton] at hx hy
    rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
    · rfl
    · nlinarith [sq_nonneg s]
    · exact (hn s (by linarith)).elim
    · rfl
  have hi : (U : Set ℤ) ⊆ Set.Ici 0 := by
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact hz
    · rw [Finset.mem_singleton.mp hx]
      exact add_nonneg hz ht.le
  have hzv : (z : ZMod m) + a = v := by simp [z]
  have hzu : ((z+t : ℤ) : ZMod m) + a = u := by
    rw [hte]
    push_cast
    simp only [ZMod.natCast_self, zero_mul, add_zero]
    linear_combination hzv
  have hfirst : b + q^2*(z+t) ∈ maskedBlocks (q^2) B U C a := by
    apply Finset.mem_image.mpr
    refine ⟨(b,z+t), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hb, by simp [U]⟩, ?_⟩, rfl⟩
    exact hzu.symm ▸ hu
  have hsecond : d + q^2*z ∈ maskedBlocks (q^2) B U C a := by
    apply Finset.mem_image.mpr
    refine ⟨(d,z), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hd, by simp [U]⟩, ?_⟩, rfl⟩
    exact hzv.symm ▸ hv
  have heq := hall U hi hU hfirst hsecond r (by linear_combination he)
  have hzero : r^2 = 0 := by linear_combination -he + heq
  have hmul : q^2 ≤ q^2*t := by nlinarith [mul_nonneg (sq_nonneg q) (show 0 ≤ t-1 by omega)]
  nlinarith

/-- Two finite nonnegative square-difference-free sets can be joined after a
period-preserving translation of the second. All new cross differences lie
strictly between the same consecutive squares. -/
public theorem exists_periodic_gluing {m : ℕ} [NeZero m] {S V : Finset ℤ}
    (hs : (S : Set ℤ) ⊆ Set.Ici 0) (hv : (V : Set ℤ) ⊆ Set.Ici 0)
    (hS : AvoidsSquares (S : Set ℤ)) (hV : AvoidsSquares (V : Set ℤ)) :
    ∃ T : ℤ, 0 ≤ T ∧ (m : ℤ) ∣ T ∧
      AvoidsSquares ((S ∪ V.image (fun v ↦ T+v) : Finset ℤ) : Set ℤ) := by
  obtain ⟨D,hD⟩ := (S ∪ V).bddAbove
  let K := (m : ℤ) * (|D|+1)
  have hm : (1 : ℤ) ≤ m := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne m)
  have hK : |D|+1 ≤ K := by
    dsimp [K]
    nlinarith [mul_nonneg (show (0 : ℤ) ≤ m-1 by omega) (show 0 ≤ |D|+1 by positivity)]
  have hK₀ : 0 < K := by linarith [abs_nonneg D]
  let T := K^2 + K
  refine ⟨T, by dsimp [T]; positivity, ?_, ?_⟩
  · exact ⟨(|D|+1)*(K+1), by dsimp [T,K]; ring⟩
  have hgap (v) (hv' : v ∈ V) (s) (hs' : s ∈ S) :
      K^2 < T+v-s ∧ T+v-s < (K+1)^2 := by
    have hdv : v ≤ D := hD (Finset.mem_union_right _ hv')
    have hds : s ≤ D := hD (Finset.mem_union_left _ hs')
    have h₁ : 0 ≤ v := hv hv'
    have h₂ : 0 ≤ s := hs hs'
    dsimp [T]
    constructor <;> nlinarith [le_abs_self D]
  intro x y hx hy r he
  rcases Finset.mem_union.mp hx with hx | hx <;> rcases Finset.mem_union.mp hy with hy | hy
  · exact hS hx hy r he
  · obtain ⟨v,hv',rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hh,_⟩ := hgap v hv' x hx
    nlinarith [sq_nonneg K, sq_nonneg r]
  · obtain ⟨v,hv',rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hl,hr⟩ := hgap v hv' y hy
    by_cases ha : |r| ≤ K
    · have hh := (sq_le_sq₀ (abs_nonneg r) hK₀.le).mpr ha
      rw [sq_abs] at hh
      omega
    · have hh := (sq_le_sq₀ (show 0 ≤ K+1 by omega) (abs_nonneg r)).mpr (show K+1 ≤ |r| by omega)
      rw [sq_abs] at hh
      omega
  · obtain ⟨v,hv',rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨w,hw',rfl⟩ := Finset.mem_image.mp hy
    rw [hV hv' hw' r (by linarith only [he])]

private theorem maskedBlocks_transfer_bad {m : ℕ} {P T : ℤ} {B V S : Finset ℤ}
    {C : ℤ → Finset (ZMod m)} {a : ZMod m} (hT : (m : ℤ) ∣ T)
    (hVS : ∀ v ∈ V, T+v ∈ S)
    (hbad : ¬ AvoidsSquares (maskedBlocks P B V C a : Set ℤ)) :
    ¬ AvoidsSquares (maskedBlocks P B S C a : Set ℤ) := by
  intro hgood
  have hT₀ : (T : ZMod m) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd T m).mpr hT
  have hh (x : ℤ) (hx : x ∈ maskedBlocks P B V C a) : P*T+x ∈ maskedBlocks P B S C a := by
    obtain ⟨⟨b,u⟩,hbu,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hpair,hmask⟩ := Finset.mem_filter.mp hbu
    obtain ⟨hb,hu⟩ := Finset.mem_product.mp hpair
    apply Finset.mem_image.mpr
    refine ⟨(b,T+u), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hb, hVS u hu⟩, ?_⟩, ?_⟩
    · simpa [Int.cast_add,hT₀] using hmask
    · change b + P*(T+u) = P*T + (b+P*u)
      ring
  apply hbad
  intro x y hx hy k he
  have hh' := hgood (hh x hx) (hh y hy) k (by linarith only [he])
  linarith only [hh']

/-- Even allowing a different common phase for every input alphabet does not
enlarge the class of universally valid periodic masks. -/
public theorem adaptive_masked_phase_iff {m : ℕ} [NeZero m] {q : ℤ} (hq : 0 < q)
    {B : Finset ℤ} (hB : (B : Set ℤ) ⊆ Set.Ico 0 (q^2)) (C : ℤ → Finset (ZMod m)) :
    MaskedSeparated (q^2) B C ↔
      ∀ U : Finset ℤ, (U : Set ℤ) ⊆ Set.Ici 0 → AvoidsSquares (U : Set ℤ) →
        ∃ a : ZMod m, AvoidsSquares (maskedBlocks (q^2) B U C a : Set ℤ) := by
  refine ⟨fun hc _ _ hU ↦ ⟨0, maskedBlocks_avoid hq hc hU 0⟩, ?_⟩
  intro hall
  by_contra hcross
  have pack (A : Finset (ZMod m)) : ∃ U : Finset ℤ, (U : Set ℤ) ⊆ Set.Ici 0 ∧
      AvoidsSquares (U : Set ℤ) ∧ ∀ a ∈ A, ¬ AvoidsSquares (maskedBlocks (q^2) B U C a : Set ℤ) := by
    induction A using Finset.induction_on with
    | empty => exact ⟨∅, by simp, by simp [AvoidsSquares], by simp⟩
    | insert a A _ ih =>
      obtain ⟨S,hs,hS,hbad⟩ := ih
      have hv := (universal_masked_phase_iff hq hB C a).not.mp hcross
      push Not at hv
      obtain ⟨V,hv,hV,ha⟩ := hv
      obtain ⟨T,hT₀,hT,hgood⟩ := exists_periodic_gluing (m := m) hs hv hS hV
      refine ⟨S ∪ V.image (fun v ↦ T+v), ?_, hgood, ?_⟩
      · intro x hx
        rcases Finset.mem_union.mp hx with hx | hx
        · exact hs hx
        · obtain ⟨v,hv',rfl⟩ := Finset.mem_image.mp hx
          exact add_nonneg hT₀ (hv hv')
      · intro c hc
        rcases Finset.mem_insert.mp hc with rfl | hc
        · exact maskedBlocks_transfer_bad hT (fun v h ↦ Finset.mem_union_right _ (Finset.mem_image_of_mem _ h)) ha
        · exact maskedBlocks_transfer_bad (T := 0) (dvd_zero _) (fun v h ↦ by simpa using (Finset.mem_union_left (V.image (fun v ↦ T+v)) h)) (hbad c hc)
  obtain ⟨U,hi,hU,hbad⟩ := pack Finset.univ
  obtain ⟨a,ha⟩ := hall U hi hU
  exact hbad a (Finset.mem_univ _) ha

end MathlibResearch.SquareBlocks
