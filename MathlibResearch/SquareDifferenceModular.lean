module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Prod

/-!
# Modular certificates for square-difference-free sets

The modulus 205 example is due to Beigel and Gasarch, Theorem 3.7 of
[Square-Difference-Free Sets of Size Ω(n^0.7334…)](https://arxiv.org/abs/0804.4892).
-/

namespace MathlibResearch.SquareDifference

/-- The difference of any two distinct residues in the alphabet avoids all squares.
Both orderings are tested. -/
public def ModularSDF {q : ℕ} (s : Finset (ZMod q)) : Prop :=
  ∀ a ∈ s, ∀ b ∈ s, a ≠ b → ∀ r : ZMod q, a - b ≠ r * r

/-- Any integer square difference between lifts of the alphabet lies within one residue class. -/
public theorem same_residue_of_square_difference {q : ℕ} {s : Finset (ZMod q)}
    (hs : ModularSDF s) {x y r : ℤ} (hx : (x : ZMod q) ∈ s) (hy : (y : ZMod q) ∈ s)
    (h : x - y = r * r) : (x : ZMod q) = (y : ZMod q) := by
  by_contra hne
  exact hs _ hx _ hy hne r (by simpa using congrArg (Int.castRingHom (ZMod q)) h)

/-- Combine two alphabets via the Chinese remainder equivalence. -/
public def crtAlphabet {m n : ℕ} (h : m.Coprime n) (s : Finset (ZMod m))
    (t : Finset (ZMod n)) : Finset (ZMod (m * n)) :=
  (s ×ˢ t).map (ZMod.chineseRemainder h).symm.toEquiv.toEmbedding

public theorem crtAlphabet_card {m n : ℕ} (h : m.Coprime n) (s : Finset (ZMod m))
    (t : Finset (ZMod n)) : (crtAlphabet h s t).card = s.card * t.card := by
  simp [crtAlphabet]

/-- A CRT product contains exactly the residues supported by both of its projections. -/
public theorem mem_crtAlphabet {m n : ℕ} (h : m.Coprime n) {s : Finset (ZMod m)}
    {t : Finset (ZMod n)} {a : ZMod (m * n)} :
    a ∈ crtAlphabet h s t ↔
      ((ZMod.chineseRemainder h) a).1 ∈ s ∧ ((ZMod.chineseRemainder h) a).2 ∈ t := by
  constructor
  · rintro ha
    obtain ⟨u, hu, rfl⟩ := Finset.mem_map.mp ha
    simpa using Finset.mem_product.mp hu
  · intro ha
    apply Finset.mem_map.mpr
    exact ⟨_, Finset.mem_product.mpr ha, (ZMod.chineseRemainder h).symm_apply_apply a⟩

public theorem crtAlphabet_modularSDF {m n : ℕ} (h : m.Coprime n)
    {s : Finset (ZMod m)} {t : Finset (ZMod n)} (hs : ModularSDF s) (ht : ModularSDF t) :
    ModularSDF (crtAlphabet h s t) := by
  intro a ha b hb hne r he
  obtain ⟨u, hu, rfl⟩ := Finset.mem_map.mp ha
  obtain ⟨v, hv, rfl⟩ := Finset.mem_map.mp hb
  let e := ZMod.chineseRemainder h
  change e.symm u - e.symm v = r * r at he
  have he' : u - v = e r * e r := by simpa using congrArg e he
  obtain ⟨hus, hut⟩ := Finset.mem_product.mp hu
  obtain ⟨hvs, hvt⟩ := Finset.mem_product.mp hv
  have h₁ : u.1 = v.1 := by
    by_contra hn
    exact hs _ hus _ hvs hn (e r).1 (congrArg Prod.fst he')
  have h₂ : u.2 = v.2 := by
    by_contra hn
    exact ht _ hut _ hvt hn (e r).2 (congrArg Prod.snd he')
  exact hne (congrArg e.symm (Prod.ext h₁ h₂))

/-- The twelve residue classes in the modulus 205 construction of Beigel and Gasarch. -/
public def residues205 : Finset (ZMod 205) :=
  {0, 2, 8, 14, 77, 79, 85, 96, 103, 109, 111, 181}

public theorem residues205_card : residues205.card = 12 := by decide

-- Bit i marks i as a quadratic residue. Splitting the check avoids enumerating
-- all 205 roots separately for each of the 132 ordered differences.
private def squareBit205 (r : ZMod 205) : Bool :=
  (30683333037428093404191460865235639261384762456715841460307507 : ℕ).testBit r.val

set_option maxRecDepth 4096 in
private theorem squareBit205_of_square : ∀ r : ZMod 205, squareBit205 (r * r) = true := by
  decide +kernel

set_option maxRecDepth 4096 in
private theorem squareBit205_of_difference :
    ∀ a ∈ residues205, ∀ b ∈ residues205, a ≠ b → squareBit205 (a - b) = false := by
  decide +kernel

public theorem residues205_modularSDF : ModularSDF residues205 := by
  intro a ha b hb hn r he
  have hd := squareBit205_of_difference a ha b hb hn
  rw [he, squareBit205_of_square] at hd
  contradiction

/-- The witness correlates its prime coordinates. Its projections contain the
coordinates of 125 (taken from 0 and 2), although 125 is missing. -/
public theorem residues205_not_crtAlphabet (s : Finset (ZMod 5)) (t : Finset (ZMod 41)) :
    residues205 ≠ crtAlphabet (m := 5) (n := 41) (by decide) s t := by
  intro hst
  let h : Nat.Coprime 5 41 := by decide
  have hz : (0 : ZMod 205) ∈ crtAlphabet h s t := by rw [← hst]; decide
  have ht : (2 : ZMod 205) ∈ crtAlphabet h s t := by rw [← hst]; decide
  have hf : ((ZMod.chineseRemainder h) (125 : ZMod 205)).1 =
      ((ZMod.chineseRemainder h) 0).1 := by decide
  have hg : ((ZMod.chineseRemainder h) (125 : ZMod 205)).2 =
      ((ZMod.chineseRemainder h) 2).2 := by decide
  have hm : (125 : ZMod 205) ∈ crtAlphabet h s t :=
    (mem_crtAlphabet h).mpr ⟨hf ▸ ((mem_crtAlphabet h).mp hz).1,
      hg ▸ ((mem_crtAlphabet h).mp ht).2⟩
  rw [← hst] at hm
  exact (by decide : (125 : ZMod 205) ∉ residues205) hm

end MathlibResearch.SquareDifference
