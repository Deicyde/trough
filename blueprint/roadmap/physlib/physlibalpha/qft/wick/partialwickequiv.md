---
declaration: module
origin: cited
lean: QFT.Wick.contractionOfPartners, QFT.Wick.contractionOfPartners_eq_fromInvolution, QFT.Wick.toInvolution_mem_partialPairings_iff, QFT.Wick.partialWickEquiv, QFT.Wick.partialWickEquiv_symm_val, QFT.Wick.partialWickEquiv_toInvolution, QFT.Wick.partialWickEquiv_of_toInvolution, QFT.Wick.mem_uncontracted_iff
statement: formalized
proof: formalized
---

# Partial partner maps and native Wick contractions

The module `PhyslibAlpha.QFT.Wick.PartialWickEquiv`, [PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean): 8 declarations, 4 with a docstring; 1 private, not shown.

> Identify the enumerated partner maps with Physlib Wick contractions satisfying the pairing rule.

## i. Overview

> A fixed position represents an uncontracted field. The translation to disjoint
> pairs respects the eligibility test in both directions. Reading the partner of
> each slot avoids searching all subsets of slots for contracted pairs.

## ii. Key results

> - `contractionOfPartners` constructs the pairs directly from the nonfixed positions.
> - `partialWickEquiv` identifies the two descriptions.
> - `mem_uncontracted_iff` identifies the normal-ordered remainder.

## iv. References

> - Physlib, `WickContraction.equivInvolution`.

## A. Partial contractions

**`QFT.Wick.contractionOfPartners`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L62).

> Read off the unordered pairs of a partner map. The image identifies the two
> orientations of each pair, and fixed positions contribute nothing.

```lean
def contractionOfPartners (f : {p : Fin n → Fin n // Function.Involutive p}) :
    WickContraction n
```

**`QFT.Wick.contractionOfPartners_eq_fromInvolution`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L68).

```lean
lemma contractionOfPartners_eq_fromInvolution
    (f : {p : Fin n → Fin n // Function.Involutive p}) :
    contractionOfPartners f = fromInvolution f
```

**`QFT.Wick.toInvolution_mem_partialPairings_iff`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L73).

```lean
lemma toInvolution_mem_partialPairings_iff (ok : Fin n → Fin n → Bool) (c : WickContraction n) :
    c.toInvolution.val ∈ partialPairings ok ↔ ∀ i j, {i, j} ∈ c.val → ok i j = true
```

**`QFT.Wick.partialWickEquiv`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L88).

> Partner maps correspond to Wick contractions whose pairs satisfy the rule in both directions.

```lean
def partialWickEquiv (ok : Fin n → Fin n → Bool) :
    {p // p ∈ partialPairings ok} ≃
      {c : WickContraction n // ∀ i j, {i, j} ∈ c.val → ok i j = true}
```

**`QFT.Wick.partialWickEquiv_symm_val`**, a lemma, [line 109](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L109).

```lean
lemma partialWickEquiv_symm_val
    (c : {c : WickContraction n // ∀ i j, {i, j} ∈ c.val → ok i j = true}) :
    ((partialWickEquiv ok).symm c).val = c.val.toInvolution.val
```

**`QFT.Wick.partialWickEquiv_toInvolution`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L113).

```lean
lemma partialWickEquiv_toInvolution (p : {p // p ∈ partialPairings ok}) :
    (partialWickEquiv ok p).val.toInvolution.val = p.val
```

**`QFT.Wick.partialWickEquiv_of_toInvolution`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L118).

> Reconstruct a native contraction from its eligible partner map.

```lean
lemma partialWickEquiv_of_toInvolution (c : WickContraction n)
    (h : c.toInvolution.val ∈ partialPairings ok) :
    (partialWickEquiv ok ⟨c.toInvolution.val, h⟩).val = c
```

**`QFT.Wick.mem_uncontracted_iff`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean#L125).

> The normal-ordered remainder keeps exactly the fixed positions.

```lean
lemma mem_uncontracted_iff (p : {p // p ∈ partialPairings ok})
    (i : Fin n) : i ∈ (partialWickEquiv ok p).val.uncontracted ↔ p.val i = i
```

## Depends on

- [Involution associated with a contraction](../../../physlib/qft/perturbationtheory/part-03/wickcontraction-involutions.md)
- [Uncontracted elements](../../../physlib/qft/perturbationtheory/part-03/wickcontraction-uncontracted.md)
- [Partial Wick contractions](partial.md)

## Sources

- [PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/PartialWickEquiv.lean)
