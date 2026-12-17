---
declaration: module
origin: cited
lean: QFT.Wick.Edge, QFT.Wick.Edge.boundary, QFT.Wick.Edge.bulk, QFT.Wick.Graph, QFT.Wick.graph, QFT.Wick.loopGraphs, QFT.Wick.graphs, QFT.Wick.length_graphs
statement: formalized
proof: formalized
---

# Labelled Wick graphs

The module `PhyslibAlpha.QFT.Wick.Graph`, [PhyslibAlpha/QFT/Wick/Graph.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean): 10 declarations, 8 with a docstring.

> Turn a pairing into a list of lines and retain the multiplicity of each graph.

## i. Overview

> Forgetting the original slot numbers can produce repeated edge lists.
> They contribute the multiplicity of a diagram. Evaluate permutation signs
> before dropping the slot numbers.

## ii. Key results

> - `graph` records both endpoint labels on every interaction line.
> - `weighted_eq_map_loopGraphs` recovers the graph list for weights independent of slot numbers.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Labelled graphs

**`QFT.Wick.Edge`**, a structure, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L48).

> Every line ends at a local vertex and starts either at an external
> insertion or another local vertex.

```lean
structure Edge (α : Type) (n : ℕ) where
  /-- External index or first local vertex. -/
  source : Sum ℕ (Fin n)
  /-- Vertex at the other endpoint. -/
  target : Fin n
  /-- Field at the first endpoint. -/
  left : α
  /-- Field at the second endpoint. -/
  right : α
  deriving DecidableEq, Repr
```

**`QFT.Wick.Edge.boundary`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L60).

> An external leg from insertion i to vertex v.

```lean
def Edge.boundary (i : ℕ) (v : Fin n) (f g : α) : Edge α n
```

**`QFT.Wick.Edge.bulk`**, a def, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L64).

> An internal line between two local vertices.

```lean
def Edge.bulk (v w : Fin n) (f g : α) : Edge α n
```

**`QFT.Wick.Graph`**, an abbrev, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L68).

> A list of lines. Repeated lists retain the multiplicity of Wick labellings.

```lean
abbrev Graph (α : Type) (n : ℕ)
```

**`QFT.Wick.graph`**, a def, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L71).

> Forget port numbers at each vertex, keeping both endpoint labels.

```lean
def graph (w : Word α n) (p : Partners w) : Graph α n
```

**`QFT.Wick.loopGraphs`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L82).

> The connected graph list including the multiplicity of each labelling.

```lean
def loopGraphs (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n)
```

**`QFT.Wick.graphs`**, a def, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L86).

> All connected tree terms of a given Wick word.

```lean
def graphs (ok : α → α → Bool) (w : Word α n)
```

**`QFT.Wick.length_graphs`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L88).

```lean
lemma length_graphs (ok : α → α → Bool) (w : Word α n) :
    (graphs ok w).length = (trees ok w).length
```

**`QFT.Wick.weighted`**, a def, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L94).

> Keep the original partner map until the diagram weight, e.g. a Wick sign,
> has been evaluated. The label-only graph can forget the order of identical slots.

```lean
def weighted {β : Type} (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n)
    (f : Partners w → Graph α n → β)
```

**`QFT.Wick.weighted_eq_map_loopGraphs`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean#L98).

```lean
lemma weighted_eq_map_loopGraphs {β : Type} (ok : α → α → Bool) (ℓ : ℕ) (w : Word α n)
    (f : Graph α n → β) :
    weighted ok ℓ w (fun _ => f) = (loopGraphs ok ℓ w).map f
```

## Depends on

- [Connected contractions at fixed loop order](contractions.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Graph.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Graph.lean)
