---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.indicator, ProbabilisticTheory.Classical.coe_indicator, ProbabilisticTheory.Classical.indicator_empty, ProbabilisticTheory.Classical.indicator_top, ProbabilisticTheory.Classical.hasSum_indicator, ProbabilisticTheory.Classical.isLUB_sum_indicator
statement: formalized
proof: formalized
---

# Effects of classical theories

The module `Physlib.ProbabilisticTheory.Classical.Effect`, [Physlib/ProbabilisticTheory/Classical/Effect.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean): 6 declarations, 5 with a docstring.

> The indicator of an event is the effect with value `1` on the event and `0` outside.

## i. Overview

> The effects of a classical theory are the observables with values between `0` and `1`. Each event
> gives such an effect, its indicator. For a sequence of disjoint events the partial sums of the
> indicators increase to the indicator of the union.

## ii. Key results

> - `ProbabilisticTheory.Classical.indicator` : the indicator effect of an event.
> - `ProbabilisticTheory.Classical.isLUB_sum_indicator` : the partial sums of the indicators of
>   disjoint events increase to the indicator of their union.

## iv. References

## A. Indicators of events

**`ProbabilisticTheory.Classical.indicator`**, a def, [line 47](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L47).

> The indicator effect of an event `s`, with value `1` in `s` and `0` outside.

```lean
noncomputable def indicator (s : Event X) : Effect (measurable X)
```

**`ProbabilisticTheory.Classical.coe_indicator`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L53).

```lean
lemma coe_indicator (s : Event X) :
    ⇑(indicator s : Observables (measurable X)) = (s : Set X).indicator 1
```

**`ProbabilisticTheory.Classical.indicator_empty`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L57).

> The impossible event has the impossible effect.

```lean
lemma indicator_empty : indicator (∅ : Event X) = 0
```

**`ProbabilisticTheory.Classical.indicator_top`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L61).

> The certain event has the certain effect.

```lean
lemma indicator_top : indicator (⊤ : Event X) = 1
```

**`ProbabilisticTheory.Classical.hasSum_indicator`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L66).

> In each configuration the indicators of countably many disjoint events sum to the indicator
> of their union.

```lean
lemma hasSum_indicator {ι : Type*} [Countable ι] {s : ι → Event X}
    (hd : Pairwise (Disjoint on fun i ↦ (s i : Set X))) (x : X) :
    HasSum (fun i ↦ (indicator (s i) : Observables (measurable X)) x)
      ((indicator (Event.iUnion s) : Observables (measurable X)) x)
```

**`ProbabilisticTheory.Classical.isLUB_sum_indicator`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean#L76).

> The partial sums of the indicators of disjoint events increase to the indicator of their
> union.

```lean
lemma isLUB_sum_indicator {s : ℕ → Event X} (hd : Pairwise (Disjoint on fun n ↦ (s n : Set X))) :
    IsLUB (range fun N ↦ ∑ n ∈ Finset.range N, (indicator (s n) : Observables (measurable X)))
      (indicator (Event.iUnion s) : Observables (measurable X))
```

## Depends on

- [The measurable classical theory](measurable.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Effect.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Effect.lean)
