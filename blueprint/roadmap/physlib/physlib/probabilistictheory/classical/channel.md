---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.apply_approxObservables_eq, ProbabilisticTheory.Classical.ext_of_isNormal
statement: formalized
proof: formalized
---

# Channels of classical systems

The module `Physlib.ProbabilisticTheory.Classical.Channel`, [Physlib/ProbabilisticTheory/Classical/Channel.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Channel.lean): 2 declarations, 2 with a docstring.

> A normal channel from a classical system is determined by the indicators of events.

## i. Overview

> Every positive observable is the supremum of an increasing sequence of finite combinations of
> indicators. A normal channel preserves this supremum, so it is determined by the indicators.

## ii. Key results

> - `ProbabilisticTheory.Classical.ext_of_isNormal` : normal channels that agree on the indicators of
>   events are equal.

## iv. References

> * None.

## A. Normal channels are determined by events

**`ProbabilisticTheory.Classical.apply_approxObservables_eq`**, a lemma, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Channel.lean#L48).

> Channels that agree on the indicators of events agree on the approximations of an
> observable, which are finite combinations of indicators.

```lean
lemma apply_approxObservables_eq {φ ψ : Channel (measurable X) Q}
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s))
    (f : Observables (measurable X)) (n : ℕ) :
    φ (approxObservables f n) = ψ (approxObservables f n)
```

**`ProbabilisticTheory.Classical.ext_of_isNormal`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Channel.lean#L62).

> Normal channels that agree on the indicators of all events are equal.

```lean
lemma ext_of_isNormal {φ ψ : Channel (measurable X) Q} (hφ : φ.IsNormal) (hψ : ψ.IsNormal)
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s)) : φ = ψ
```

## Depends on

- [Approximation of classical observables](approxobservables.md)
- [Effects of classical theories](effect.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Channel.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Channel.lean)
