---
declaration: module
origin: cited
lean: QFT.Wick.PairingRule, QFT.Wick.PairingRule.allowed, QFT.Wick.PairingRule.select, QFT.Wick.PairingRule.mem_select, QFT.Wick.PairingRule.select_nodup, QFT.Wick.PairingRule.select_normal, QFT.Wick.PairingRule.length_graph
statement: formalized
proof: formalized
---

# Wick contractions within interaction vertices

The module `PhyslibAlpha.QFT.Wick.Interaction`, [PhyslibAlpha/QFT/Wick/Interaction.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean): 7 declarations, 6 with a docstring.

> Select connected contractions at a fixed loop order with optional self-contractions.

## i. Overview

> A pair of different slots at one interaction vertex can form a loop when the
> monomial is not normal ordered. External fields must still attach to vertices.
> The two orientations of every line must pass the field compatibility test.

## ii. Key results

> - `PairingRule.select_normal` recovers the normal-ordered contraction list.
> - `PairingRule.length_graph` proves that graph construction retains every line.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Interaction rules

**`QFT.Wick.PairingRule`**, a structure, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L48).

> Field compatibility and the normal-ordering convention for interaction vertices.

```lean
structure PairingRule (α : Type) where
  /-- Permitted field labels in one orientation of a line. -/
  contracts : α → α → Bool
  /-- Whether two slots at the same interaction vertex may contract. -/
  allowSelf : Bool
```

**`QFT.Wick.PairingRule.allowed`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L57).

> Test one orientation of a line. External fields never contract with one another.

```lean
def allowed (r : PairingRule α) (w : Word α n) (i j : Fin w.length) : Bool
```

**`QFT.Wick.PairingRule.select`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L62).

> Connected contractions at loop order `ℓ`, counting each self-contraction as one line.

```lean
def select (r : PairingRule α) (ℓ : ℕ) (w : Word α n) : List (Partners w)
```

**`QFT.Wick.PairingRule.mem_select`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L68).

> The connected terms are exactly the eligible full pairings at the given loop order.

```lean
lemma mem_select :
    p ∈ r.select ℓ w ↔ (Function.Involutive p ∧ (∀ i, p i ≠ i) ∧
      ∀ i, r.allowed w i (p i) = true) ∧
      (0 < n ∧ (internal w p).length + 1 = n + ℓ) ∧ connected (internal w p) = true
```

**`QFT.Wick.PairingRule.select_nodup`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L75).

```lean
lemma select_nodup (r : PairingRule α) (ℓ : ℕ) (w : Word α n) : (r.select ℓ w).Nodup
```

**`QFT.Wick.PairingRule.select_normal`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L79).

> Normal ordering recovers the original enumeration, including its order.

```lean
lemma select_normal (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n) :
    (PairingRule.mk ok false).select ℓ w = contractions ok ℓ w
```

## B. Counting lines

**`QFT.Wick.PairingRule.length_graph`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean#L95).

> Every selected line has an interaction endpoint, so the graph retains all lines.

```lean
lemma PairingRule.length_graph {r : PairingRule α} {ℓ : ℕ} (h : p ∈ r.select ℓ w) :
    (graph w p).length = (lines w p).length
```

## Depends on

- [Labelled Wick graphs](graph.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Interaction.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Interaction.lean)
