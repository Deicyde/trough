---
declaration: module
origin: cited
lean: QFT.Wick.link, QFT.Wick.link_left, QFT.Wick.link_right, QFT.Wick.link_of_ne, QFT.Wick.nodup_flatMap_link, QFT.Wick.enumerate, QFT.Wick.Covers, QFT.Wick.enumerate_fixed_of_not_mem
statement: formalized
proof: formalized
---

# Complete Wick pairings

The module `PhyslibAlpha.QFT.Wick.Pairing`, [PhyslibAlpha/QFT/Wick/Pairing.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean): 16 declarations, 8 with a docstring.

> Pair every field occurrence with one other occurrence allowed by the contraction rule.

## i. Overview

> The first unused position chooses a partner. Recursion only visits the remaining
> positions. A filter at each step can rule out contractions between different
> species before expanding further. Labelling each occurrence preserves the
> multiplicity of contractions that give the same propagator product.
> The partner of the first position distinguishes the branches. Each recursive
> map fixes the removed positions, so inserting their pair loses no information.
> The same enumeration works before choosing a time contour.

## ii. Key results

> - `enumerate` pairs the remaining positions, and `pairings` starts with all labelled slots.
> - `mem_pairings` proves soundness and completeness for a prescribed pairing rule.
> - `pairings_nodup` counts labelled contractions only once.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Pairing unused positions

**`QFT.Wick.link`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L54).

> Insert a pair at the two positions just removed from the work list.

```lean
def link (x y : α) (f : α → α) (i : α) : α
```

**`QFT.Wick.link_left`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L57).

```lean
lemma link_left (x y : α) (f : α → α) : link x y f x = y
```

**`QFT.Wick.link_right`**, a lemma, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L60).

```lean
lemma link_right (x y : α) (f : α → α) : link x y f y = x
```

**`QFT.Wick.link_of_ne`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L63).

```lean
lemma link_of_ne {i x y : α} (f : α → α) (hx : i ≠ x) (hy : i ≠ y) :
    link x y f i = f i
```

**`QFT.Wick.nodup_flatMap_link`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L69).

> Distinct partners give disjoint branches. Within each branch the recursive
> maps can be recovered because they fix both endpoints.

```lean
lemma nodup_flatMap_link (x : α) {ys : List α} (hy : ys.Nodup)
    (choices : α → List (α → α)) (hn : ∀ y ∈ ys, (choices y).Nodup)
    (hf : ∀ y ∈ ys, ∀ f ∈ choices y, f x = x ∧ f y = y) :
    (ys.flatMap fun y => (choices y).map (link x y)).Nodup
```

**`QFT.Wick.enumerate`**, a def, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L91).

> Choose a partner for the first remaining field, allowing at most k pairs.

```lean
def enumerate (ok : α → α → Bool) : ℕ → List α → List (α → α)
```

**`QFT.Wick.Covers`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L99).

> The partner map restricts to a permitted full contraction on the list.

```lean
def Covers (ok : α → α → Bool) (xs : List α) (f : α → α) : Prop
```

**`QFT.Wick.enumerate_fixed_of_not_mem`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L105).

> A partner map leaves every position outside the work list unchanged.

```lean
lemma enumerate_fixed_of_not_mem (h : f ∈ enumerate ok k xs) {i : α} (hi : i ∉ xs) :
    f i = i
```

**`QFT.Wick.enumerate_nodup`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L124).

> The recursive enumeration generates each labelled contraction at most once,
> even when the recursion budget is smaller than the list length.

```lean
lemma enumerate_nodup (ok : α → α → Bool) (k : ℕ) (hn : xs.Nodup) :
    (enumerate ok k xs).Nodup
```

**`QFT.Wick.covers_of_mem`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L139).

```lean
lemma covers_of_mem (hn : xs.Nodup) (h : f ∈ enumerate ok k xs) : Covers ok xs f
```

**`QFT.Wick.Covers.remove`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L165).

> Removing a field and its partner leaves a complete contraction on the remaining slots.

```lean
lemma Covers.remove {x : α} (h : Covers ok (x :: xs) f) (hx : x ∉ xs) (hn : xs.Nodup) :
    Covers ok (xs.erase (f x)) f
```

**`QFT.Wick.exists_mem_of_covers`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L178).

```lean
lemma exists_mem_of_covers (hn : xs.Nodup) (hk : xs.length ≤ k)
    (h : Covers ok xs f) : ∃ g ∈ enumerate ok k xs, ∀ i ∈ xs, g i = f i
```

## B. Full contractions

**`QFT.Wick.pairings`**, a def, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L214).

> All labelled contractions of n slots allowed in both orientations.

```lean
def pairings (ok : Fin n → Fin n → Bool) : List (Fin n → Fin n)
```

**`QFT.Wick.pairings_nodup`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L217).

```lean
lemma pairings_nodup (ok : Fin n → Fin n → Bool) : (pairings ok).Nodup
```

**`QFT.Wick.dedup_pairings`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L220).

```lean
lemma dedup_pairings (ok : Fin n → Fin n → Bool) : (pairings ok).dedup = pairings ok
```

**`QFT.Wick.mem_pairings`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean#L223).

```lean
lemma mem_pairings {ok : Fin n → Fin n → Bool} {p : Fin n → Fin n} :
    p ∈ pairings ok ↔ Function.Involutive p ∧ (∀ i, p i ≠ i) ∧ ∀ i, ok i (p i) = true
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/QFT/Wick/Pairing.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Pairing.lean)
