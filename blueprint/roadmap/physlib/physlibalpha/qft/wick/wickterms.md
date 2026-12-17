---
declaration: module
origin: cited
lean: QFT.Wick.sameStatistic, QFT.Wick.mem_partialPairings_sameStatistic, QFT.Wick.wickTerms, QFT.Wick.wickTerms_sum
statement: formalized
proof: formalized
---

# Time-ordered products of labelled fields

The module `PhyslibAlpha.QFT.Wick.WickTerms`, [PhyslibAlpha/QFT/Wick/WickTerms.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean): 4 declarations, 3 with a docstring.

> Recover the time-ordered product by summing Wick terms with matching field statistics.

## i. Overview

> The enumerator checks field statistics before recursing. Physlib’s
> time contraction vanishes for a mixed pair, so this pruning preserves the sum.

## ii. Key results

> - `wickTerms` lists the signed Wick terms for all statistically compatible partial pairings.
> - `wickTerms_sum` evaluates the statistically filtered list in the Wick algebra.

## iv. References

> - Physlib, `FieldSpecification.wicks_theorem` and
>   `WickContraction.timeContract_of_not_gradingCompliant`.

## A. Time ordering

**`QFT.Wick.sameStatistic`**, a def, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean#L48).

> Allow two operators to contract when their field statistics agree.

```lean
def sameStatistic (i j : Fin φs.length) : Bool
```

**`QFT.Wick.mem_partialPairings_sameStatistic`**, a lemma, [line 51](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean#L51).

```lean
lemma mem_partialPairings_sameStatistic (c : WickContraction φs.length) :
    c.toInvolution.val ∈ partialPairings (sameStatistic φs) ↔ GradingCompliant φs c
```

**`QFT.Wick.wickTerms`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean#L72).

> Each native Wick term includes the contraction sign, the product of time contractions
> and the normal-ordered word of uncontracted fields.

```lean
noncomputable def wickTerms : List 𝓕.WickAlgebra
```

**`QFT.Wick.wickTerms_sum`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean#L77).

> Summing over the generated partner maps gives the time-ordered product.

```lean
lemma wickTerms_sum : (wickTerms φs).sum = 𝓣(ofFieldOpList φs)
```

## Depends on

- [Wick term](../../../physlib/qft/perturbationtheory/part-02/wickalgebra-wickterm.md)
- [Partial partner maps and native Wick contractions](partialwickequiv.md)

## Proof depends on

- [Wick's theorem](../../../physlib/qft/perturbationtheory/part-02/wickalgebra-wickstheorem.md)

## Sources

- [PhyslibAlpha/QFT/Wick/WickTerms.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickTerms.lean)
