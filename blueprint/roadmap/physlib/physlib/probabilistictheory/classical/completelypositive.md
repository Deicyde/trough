---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.isCompletelyPositive_of_target, ProbabilisticTheory.Classical.isCompletelyPositive_of_source
statement: formalized
proof: formalized
---

# Complete positivity of classical channels (Physlib)

The module `Physlib.ProbabilisticTheory.Classical.CompletelyPositive`, [Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean): 2 declarations, 2 with a docstring.

> A channel with a classical source or target is completely positive.

## i. Overview

> The observables of a classical system form a commutative C⋆-algebra. A positive map into or out of
> a commutative C⋆-algebra is completely positive. So every channel into or out of a classical system
> is completely positive.

## ii. Key results

> - `ProbabilisticTheory.Classical.isCompletelyPositive_of_target` : every channel into a classical
>   system is completely positive.
> - `ProbabilisticTheory.Classical.isCompletelyPositive_of_source` : every channel out of a classical
>   system is completely positive.

## iv. References

> * None.

## A. Channels with a classical source or target

**`ProbabilisticTheory.Classical.isCompletelyPositive_of_target`**, a lemma, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean#L52).

> Every channel into a classical system is completely positive.

```lean
lemma isCompletelyPositive_of_target (Φ : Channel (ofCStarAlgebra 𝒜) (classical S)) :
    Φ.IsCompletelyPositive
```

**`ProbabilisticTheory.Classical.isCompletelyPositive_of_source`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean#L57).

> Every channel out of a classical system is completely positive.

```lean
lemma isCompletelyPositive_of_source (Φ : Channel (classical S) (ofCStarAlgebra 𝒜)) :
    Φ.IsCompletelyPositive
```

## Depends on

- [Classical probabilistic theories](basic.md)
- [Completely positive channels](../cstaralgebra/completelypositive.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/CompletelyPositive.lean)
