---
declaration: module
origin: cited
lean: QFT.Wick.diagramRepresentatives, QFT.Wick.mem_diagramRepresentatives, QFT.Wick.representative_mem, QFT.Wick.existsUnique_representative, QFT.Wick.biUnion_diagramRepresentatives, QFT.Wick.pairwiseDisjoint_diagramRepresentatives, QFT.Wick.sum_diagram_weights
statement: formalized
proof: formalized
---

# Sums over unlabelled Wick diagrams

The module `PhyslibAlpha.QFT.Wick.DiagramSum`, [PhyslibAlpha/QFT/Wick/DiagramSum.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean): 7 declarations, 4 with a docstring.

> Select one representative per diagram and sum its weight divided by its symmetry factor.

## i. Overview

> A list of labelled contractions, such as the output of `pairings`, fixes the order in
> which we search for representatives. For each diagram we keep the first contraction
> in the list. When all allowed relabellings preserve the list's membership, the diagrams
> partition the set of contractions. Invariant weights can then be evaluated once per diagram.

## ii. Key results

> - `existsUnique_representative` identifies the unique representative of each contraction.
> - `sum_diagram_weights` converts the normalized labelled sum into a sum over diagrams.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Representatives of Wick diagrams

**`QFT.Wick.diagramRepresentatives`**, a def, [line 50](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L50).

> Keep the first labelled contraction encountered in each diagram.

```lean
def diagramRepresentatives : Finset (ι → ι)
```

**`QFT.Wick.mem_diagramRepresentatives`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L53).

```lean
lemma mem_diagramRepresentatives {p : ι → ι} :
    p ∈ diagramRepresentatives ρ xs ↔ xs.find? (fun q => q ∈ diagram ρ p) = some p
```

**`QFT.Wick.representative_mem`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L58).

```lean
lemma representative_mem {p : ι → ι} (hp : p ∈ diagramRepresentatives ρ xs) :
    p ∈ xs
```

**`QFT.Wick.existsUnique_representative`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L63).

> Every listed contraction belongs to exactly one of the represented diagrams.

```lean
lemma existsUnique_representative {p : ι → ι} (hp : p ∈ xs) :
    ∃! q, q ∈ diagramRepresentatives ρ xs ∧ p ∈ diagram ρ q
```

## B. Sum over diagrams

**`QFT.Wick.biUnion_diagramRepresentatives`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L84).

> The represented diagrams partition a family closed under allowed relabellings.

```lean
lemma biUnion_diagramRepresentatives (closed : ∀ p ∈ xs, ∀ g, relabel ρ g p ∈ xs) :
    (diagramRepresentatives ρ xs).biUnion (diagram ρ) = xs.toFinset
```

**`QFT.Wick.pairwiseDisjoint_diagramRepresentatives`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L94).

```lean
lemma pairwiseDisjoint_diagramRepresentatives :
    (diagramRepresentatives ρ xs : Set (ι → ι)).PairwiseDisjoint (diagram ρ)
```

**`QFT.Wick.sum_diagram_weights`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean#L106).

> Divide the labelled Wick sum by the order of the relabelling group, or equivalently
> divide each diagram's weight by its own symmetry factor.

```lean
lemma sum_diagram_weights {K : Type} [Field K] [CharZero K] (weight : (ι → ι) → K)
    (closed : ∀ p ∈ xs, ∀ g, relabel ρ g p ∈ xs)
    (hw : ∀ p ∈ xs, ∀ g, weight (relabel ρ g p) = weight p) :
    (∑ p ∈ xs.toFinset, weight p) / (Fintype.card G : K) =
      ∑ p ∈ diagramRepresentatives ρ xs, weight p / symmetryFactor ρ p
```

## Depends on

- [Symmetry factors of Wick diagrams](symmetry.md)

## Sources

- [PhyslibAlpha/QFT/Wick/DiagramSum.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/DiagramSum.lean)
