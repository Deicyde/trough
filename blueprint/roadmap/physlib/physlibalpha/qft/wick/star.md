---
declaration: module
origin: cited
lean: QFT.Wick.star, QFT.Wick.graphs_star
statement: formalized
proof: formalized
---

# Contact trees with identical fields at each site

The module `PhyslibAlpha.QFT.Wick.Star`, [PhyslibAlpha/QFT/Wick/Star.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Star.lean): 2 declarations, 2 with a docstring; 20 private, not shown.

> Count all labelled contractions of a single normal-ordered interaction.

## i. Overview

> For one normal-ordered vertex, each external slot must pair with a vertex slot.
> A permutation specifies all these choices. Forgetting the vertex slot labels
> leaves the same graph in external index order.

## ii. Key results

> - `graphs_star` gives the full graph list at arbitrary valence.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

**`QFT.Wick.star`**, a def, [line 46](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Star.lean#L46).

> The contact graph from external fields `f` to vertex fields `g`, in external index order.

```lean
def star (m : ℕ) (f g : α) : Graph α 1
```

## A. The two blocks of positions

## B. A permutation for each tree

## C. Multiplicity of the contact graph

**`QFT.Wick.graphs_star`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Star.lean#L212).

> For a single normal-ordered vertex, each permutation of the vertex slots
> contributes one copy of the same ordered star.

```lean
lemma graphs_star (ok : α → α → Bool) (m : ℕ) (f g : α)
    (hfg : ok f g = true) (hgf : ok g f = true) :
    graphs ok (word (List.replicate m f) (fun _ : Fin 1 => List.replicate m g)) =
      List.replicate m.factorial (star m f g)
```

## Depends on

- [Labelled Wick graphs](graph.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Star.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Star.lean)
