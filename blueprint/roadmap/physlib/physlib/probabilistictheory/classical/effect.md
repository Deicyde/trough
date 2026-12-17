---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.indicator, ProbabilisticTheory.Classical.coe_indicator, ProbabilisticTheory.Classical.coe_indicator_effect, ProbabilisticTheory.Classical.indicator_empty, ProbabilisticTheory.Classical.indicator_top, ProbabilisticTheory.Classical.indicator_union, ProbabilisticTheory.Classical.monotone_indicator, ProbabilisticTheory.Classical.isLUB_indicator_iUnion
statement: formalized
proof: formalized
---

# Effects of classical theories

The module `Physlib.ProbabilisticTheory.Classical.Effect`, [Physlib/ProbabilisticTheory/Classical/Effect.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean): 15 declarations, 12 with a docstring.

> The indicator of an event is the effect with value `1` on the event and `0` outside.

## i. Overview

> The effects of a classical theory are the observables with values between `0` and `1`. Each event
> gives such an effect, its indicator. For a sequence of disjoint events the partial sums of the
> indicators increase to the indicator of the union. Every indicator is a sharp effect.
>
> The sharp effects are exactly the indicators. A sharp effect only takes the values `0` and `1`,
> so it is the indicator of the event on which it is `1`.

## ii. Key results

> - `ProbabilisticTheory.Classical.indicator` : the indicator effect of an event.
> - `ProbabilisticTheory.Classical.isLUB_sum_indicator` : the partial sums of the indicators of
>   disjoint events increase to the indicator of their union.
> - `ProbabilisticTheory.Classical.sharpEffectOrderIso` : the sharp effects are exactly the events.

## iv. References

## A. Indicators of events

**`ProbabilisticTheory.Classical.indicator`**, a def, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L53).

> The indicator effect of an event `s`, with value `1` in `s` and `0` outside.

```lean
noncomputable def indicator (s : Event X) : Effect (measurable X)
```

**`ProbabilisticTheory.Classical.coe_indicator`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L59).

```lean
lemma coe_indicator (s : Event X) :
    ⇑(indicator s : Observables (measurable X)) = (s : Set X).indicator 1
```

**`ProbabilisticTheory.Classical.coe_indicator_effect`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L62).

```lean
lemma coe_indicator_effect (s : Event X) :
    ⇑(indicator s) = (s : Set X).indicator 1
```

**`ProbabilisticTheory.Classical.indicator_empty`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L66).

> The impossible event has the impossible effect.

```lean
lemma indicator_empty : indicator (∅ : Event X) = 0
```

**`ProbabilisticTheory.Classical.indicator_top`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L70).

> The certain event has the certain effect.

```lean
lemma indicator_top : indicator (⊤ : Event X) = 1
```

**`ProbabilisticTheory.Classical.indicator_union`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L74).

> The indicators of disjoint events add up to the indicator of their union.

```lean
lemma indicator_union {s t : Event X} (h : Disjoint (s : Set X) t) :
    (indicator (s ∪ t) : Observables (measurable X)) = indicator s + indicator t
```

**`ProbabilisticTheory.Classical.monotone_indicator`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L79).

> A larger event has a larger indicator.

```lean
lemma monotone_indicator : Monotone (indicator : Event X → Effect (measurable X))
```

**`ProbabilisticTheory.Classical.isLUB_indicator_iUnion`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L84).

> The indicators of increasing events increase to the indicator of their union.

```lean
lemma isLUB_indicator_iUnion {s : ℕ → Event X} (hs : Monotone s) :
    IsLUB (range (Subtype.val ∘ indicator ∘ s)) (indicator (Event.iUnion s) : Observables _)
```

**`ProbabilisticTheory.Classical.hasSum_indicator`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L97).

> In each configuration the indicators of countably many disjoint events sum to the indicator
> of their union.

```lean
lemma hasSum_indicator {ι : Type*} [Countable ι] {s : ι → Event X}
    (hd : Pairwise (Disjoint on fun i ↦ (s i : Set X))) (x : X) :
    HasSum (fun i ↦ (indicator (s i) : Observables (measurable X)) x)
      ((indicator (Event.iUnion s) : Observables (measurable X)) x)
```

**`ProbabilisticTheory.Classical.isLUB_sum_indicator`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L107).

> The partial sums of the indicators of disjoint events increase to the indicator of their
> union.

```lean
lemma isLUB_sum_indicator {s : ℕ → Event X} (hd : Pairwise (Disjoint on fun n ↦ (s n : Set X))) :
    IsLUB (range fun N ↦ ∑ n ∈ Finset.range N, (indicator (s n) : Observables (measurable X)))
      (indicator (Event.iUnion s) : Observables (measurable X))
```

**`ProbabilisticTheory.Classical.indicator_le_indicator_iff`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L117).

> The indicators are ordered like their events.

```lean
lemma indicator_le_indicator_iff {s t : Event X} : indicator s ≤ indicator t ↔ s ≤ t
```

## B. Sharp effects are events

**`ProbabilisticTheory.Classical.isSharp_iff_forall_apply_eq_zero_or_one`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L129).

> A classical effect is sharp exactly when it only takes the values `0` and `1`.

```lean
lemma isSharp_iff_forall_apply_eq_zero_or_one {e : Effect (measurable X)} :
    IsSharp e ↔ ∀ x, e x = 0 ∨ e x = 1
```

**`ProbabilisticTheory.Classical.isSharp_indicator`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L142).

> The indicator of an event is sharp.

```lean
lemma isSharp_indicator (s : Event X) : IsSharp (indicator s)
```

**`ProbabilisticTheory.Classical.sharpEffectOrderIso`**, a def, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L147).

> The sharp effects of a classical system are exactly its events.

```lean
noncomputable def sharpEffectOrderIso : Event X ≃o {e : Effect (measurable X) // IsSharp e}
```

**`ProbabilisticTheory.Classical.coe_sharpEffectOrderIso_apply`**, a lemma, [line 157](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean#L157).

```lean
lemma coe_sharpEffectOrderIso_apply (s : Event X) :
    (sharpEffectOrderIso s : Effect (measurable X)) = indicator s
```

## Depends on

- [The measurable classical theory](measurable.md)
- [Sharp effects (Physlib)](../effect/sharp.md)

## Proof depends on

- [Effects of a C⋆-algebra](../cstaralgebra/effect.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Effect.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Effect.lean)
