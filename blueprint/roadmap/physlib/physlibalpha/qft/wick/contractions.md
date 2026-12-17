---
declaration: module
origin: cited
lean: QFT.Wick.lines, QFT.Wick.line_once, QFT.Wick.lines_append_partners_perm, QFT.Wick.two_mul_length_lines, QFT.Wick.internal, QFT.Wick.connected, QFT.Wick.connected_iff, QFT.Wick.atLoopOrder
statement: formalized
proof: formalized
---

# Connected contractions at fixed loop order

The module `PhyslibAlpha.QFT.Wick.Contractions`, [PhyslibAlpha/QFT/Wick/Contractions.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean): 14 declarations, 7 with a docstring.

> Select connected pairings by the number of internal lines and interaction vertices.

## i. Overview

> An internal line joins two interaction sites. A connected graph crosses
> every nontrivial cut. Counting the internal lines then determines the loop order.

## ii. Key results

> - `mem_contractions` characterizes all selected partner maps.
> - `trees_nodup` rules out repeated labelled trees.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Lines and cuts

**`QFT.Wick.lines`**, a def, [line 49](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L49).

> Pick the earlier slot in the word to represent each unoriented line once.

```lean
def lines (w : Word α n) (p : Partners w)
```

**`QFT.Wick.line_once`**, a lemma, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L52).

```lean
lemma line_once {w : Word α n} {p : Partners w} (hi : Function.Involutive p)
    (hf : ∀ i, p i ≠ i) (i : Fin w.length) :
    p i ∈ lines w p ↔ i ∉ lines w p
```

**`QFT.Wick.lines_append_partners_perm`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L62).

> The earlier endpoints and their partners partition the positions of the Wick word.

```lean
lemma lines_append_partners_perm (hi : Function.Involutive p) (hf : ∀ i, p i ≠ i) :
    ((lines w p) ++ (lines w p).map p).Perm (List.finRange w.length)
```

**`QFT.Wick.two_mul_length_lines`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L76).

```lean
lemma two_mul_length_lines (hi : Function.Involutive p) (hf : ∀ i, p i ≠ i) :
    2 * (lines w p).length = w.length
```

**`QFT.Wick.internal`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L83).

> Internal vertex pairs, with repeated edges counted separately.

```lean
def internal (w : Word α n) (p : Partners w) : List (Fin n × Fin n)
```

**`QFT.Wick.connected`**, a def, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L90).

> No proper nonempty subset of vertices is isolated.

```lean
def connected (edges : List (Fin n × Fin n)) : Bool
```

**`QFT.Wick.connected_iff`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L95).

```lean
lemma connected_iff (es : List (Fin n × Fin n)) :
    connected es = true ↔ ∀ s, List.Sublist s (List.finRange n) →
      s ≠ [] → s.length ≠ n → ∃ e ∈ es, decide (e.1 ∈ s) ≠ decide (e.2 ∈ s)
```

## B. Loop order and tree selection

**`QFT.Wick.atLoopOrder`**, a def, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L107).

> Check connectivity and count independent loops, excluding the empty vacuum.

```lean
def atLoopOrder (ℓ : ℕ) (w : Word α n) (p : Partners w) : Bool
```

**`QFT.Wick.contractions`**, a def, [line 112](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L112).

> Connected Wick contractions at loop order ℓ. The vacuum without insertions
> is excluded even if the edge-count equality happens to hold.

```lean
def contractions (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n) : List (Partners w)
```

**`QFT.Wick.mem_contractions`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L115).

```lean
lemma mem_contractions {ok : α → α → Bool} {w : Word α n} {p : Partners w} {ℓ : ℕ} :
    p ∈ contractions ok ℓ w ↔ (Function.Involutive p ∧ (∀ i, p i ≠ i) ∧
      ∀ i, compatible ok w i (p i) = true) ∧
      (0 < n ∧ (internal w p).length + 1 = n + ℓ) ∧ connected (internal w p) = true
```

**`QFT.Wick.contractions_nodup`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L122).

```lean
lemma contractions_nodup (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n) : (contractions ok ℓ w).Nodup
```

**`QFT.Wick.trees`**, a def, [line 126](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L126).

> Connected labelled Wick contractions contributing to the tree sector.

```lean
def trees (ok : α → α → Bool) (w : Word α n)
```

**`QFT.Wick.mem_trees`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L128).

```lean
lemma mem_trees {ok : α → α → Bool} {w : Word α n} {p : Partners w} :
    p ∈ trees ok w ↔ (Function.Involutive p ∧ (∀ i, p i ≠ i) ∧
      ∀ i, compatible ok w i (p i) = true) ∧
      (internal w p).length + 1 = n ∧ connected (internal w p) = true
```

**`QFT.Wick.trees_nodup`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean#L135).

```lean
lemma trees_nodup (ok : α → α → Bool) (w : Word α n) : (trees ok w).Nodup
```

## Depends on

- [Complete Wick pairings](pairing.md)
- [Ordered fields of a Wick expansion](word.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Contractions.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Contractions.lean)
