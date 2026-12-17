---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.approxObservables, ProbabilisticTheory.Classical.monotone_approxObservables, ProbabilisticTheory.Classical.isLUB_approxObservables
statement: formalized
proof: formalized
---

# Approximation of classical observables

The module `Physlib.ProbabilisticTheory.Classical.ApproxObservables`, [Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean): 3 declarations, 2 with a docstring.

> Positive classical observables admit increasing approximations with finitely many values.

## i. Overview

> Every positive observable is the supremum of an increasing sequence of observables with finitely
> many values.

## ii. Key results

> - `ProbabilisticTheory.Classical.approxObservables` : increasing approximations with finitely
>   many values.
> - `ProbabilisticTheory.Classical.isLUB_approxObservables` : a positive observable is their supremum.

## iv. References

> * None.

## A. Increasing approximations

**`ProbabilisticTheory.Classical.approxObservables`**, a def, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean#L48).

> The increasing approximation of an observable by observables with finitely many values.

```lean
noncomputable def approxObservables (f : Observables (measurable X)) (n : ℕ) :
    Observables (measurable X)
```

**`ProbabilisticTheory.Classical.monotone_approxObservables`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean#L53).

```lean
lemma monotone_approxObservables (f : Observables (measurable X)) :
    Monotone (approxObservables f)
```

**`ProbabilisticTheory.Classical.isLUB_approxObservables`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean#L59).

> A positive observable is the supremum of its increasing approximations.

```lean
lemma isLUB_approxObservables {f : Observables (measurable X)} (hf : 0 ≤ f) :
    IsLUB (Set.range (approxObservables f)) f
```

## Depends on

- [Real simple approximations](../../mathematics/formathlib/part-02/simplefunc.md)
- [The measurable classical theory](measurable.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/ApproxObservables.lean)
