---
declaration: module
origin: cited
lean: QFT.Wick.relabel, QFT.Wick.relabel_one, QFT.Wick.relabel_mul, QFT.Wick.relabel_eq_self_iff, QFT.Wick.relabelAction, QFT.Wick.diagram, QFT.Wick.mem_diagram, QFT.Wick.diagram_eq_iff
statement: formalized
proof: formalized
---

# Symmetry factors of Wick diagrams

The module `PhyslibAlpha.QFT.Wick.Symmetry`, [PhyslibAlpha/QFT/Wick/Symmetry.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean): 14 declarations, 9 with a docstring.

> Compute the relabellings of a partner map and count those preserving the set of pairs.

## i. Overview

> Take the allowed permutations of slots, for example interchanges of identical insertions
> and of equal fields within each insertion, keeping named external legs fixed. Their action
> on a partner map is conjugation. Its orbit represents the unlabelled diagram.
> For a faithful permutation representation the stabilizer counts diagram automorphisms.
> The formulas also apply to actions with a kernel, counting group elements with multiplicity.
> For a Wick word `w`, use `Fin w.length` as the type of slots and `Partners w` for the map.
>
> For a full pairing, forgetting positions gives the multiset of unordered field pairs
> described in Physlib's `QFT/PerturbationTheory/FeynmanDiagrams/API-map.md`.
> Field-preserving relabellings preserve that multiset. Fixing external legs and moving
> vertices as units can distinguish diagrams with the same multiset.

## ii. Key results

> - `card_diagram_mul_symmetryFactor` counts all allowed relabellings.
> - `diagram_weight` reduces a normalized sum of invariant weights to one representative.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Relabelling slots

**`QFT.Wick.relabel`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L58).

> Relabel both ends of each line by the same permutation.

```lean
def relabel (g : G) (p : ι → ι) (i : ι)
```

**`QFT.Wick.relabel_one`**, a lemma, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L60).

```lean
lemma relabel_one (p : ι → ι) : relabel ρ 1 p = p
```

**`QFT.Wick.relabel_mul`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L64).

```lean
lemma relabel_mul (g h : G) (p : ι → ι) :
    relabel ρ (g * h) p = relabel ρ g (relabel ρ h p)
```

**`QFT.Wick.relabel_eq_self_iff`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L70).

> A relabelling preserves a pairing exactly when it commutes with its partner map.

```lean
lemma relabel_eq_self_iff (g : G) (p : ι → ι) :
    relabel ρ g p = p ↔ ∀ i, ρ g (p i) = p (ρ g i)
```

**`QFT.Wick.relabelAction`**, a def, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L80).

> Conjugation on partner maps, local to the choice of allowed relabellings.

```lean
def relabelAction : MulAction G (ι → ι)
```

**`QFT.Wick.diagram`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L88).

> All distinct labellings of one diagram.

```lean
def diagram
```

**`QFT.Wick.mem_diagram`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L90).

```lean
lemma mem_diagram (q : ι → ι) : q ∈ diagram ρ p ↔ ∃ g, relabel ρ g p = q
```

**`QFT.Wick.diagram_eq_iff`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L94).

> Two representatives give the same diagram exactly when related by a relabelling.

```lean
lemma diagram_eq_iff (q : ι → ι) : diagram ρ q = diagram ρ p ↔ q ∈ diagram ρ p
```

## B. Symmetry factors and weights

**`QFT.Wick.symmetryFactor`**, a def, [line 111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L111).

> Number of allowed group elements preserving the contraction.

```lean
def symmetryFactor
```

**`QFT.Wick.card_diagram_mul_symmetryFactor`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L114).

> Orbit size times stabilizer order equals the order of the relabelling group.

```lean
lemma card_diagram_mul_symmetryFactor :
    (diagram ρ p).card * symmetryFactor ρ p = Fintype.card G
```

**`QFT.Wick.card_diagram_pos`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L127).

```lean
lemma card_diagram_pos : 0 < (diagram ρ p).card
```

**`QFT.Wick.symmetryFactor_pos`**, a lemma, [line 131](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L131).

```lean
lemma symmetryFactor_pos : 0 < symmetryFactor ρ p
```

**`QFT.Wick.symmetryFactor_eq_of_mem`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L136).

> The symmetry factor depends only on the unlabelled diagram.

```lean
lemma symmetryFactor_eq_of_mem {q : ι → ι} (hq : q ∈ diagram ρ p) :
    symmetryFactor ρ q = symmetryFactor ρ p
```

**`QFT.Wick.diagram_weight`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean#L143).

> The normalized contribution of an orbit with invariant weight.

```lean
lemma diagram_weight {K : Type} [Field K] [CharZero K] (weight : (ι → ι) → K)
    (hw : ∀ g, weight (relabel ρ g p) = weight p) :
    (∑ q ∈ diagram ρ p, weight q) / (Fintype.card G : K) = weight p / symmetryFactor ρ p
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/QFT/Wick/Symmetry.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Symmetry.lean)
