---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.measurable, ProbabilisticTheory.Classical.Event, ProbabilisticTheory.Classical.Event.iUnion, ProbabilisticTheory.Classical.Event.coe_iUnion, ProbabilisticTheory.Classical.measurable_coe, ProbabilisticTheory.Classical.exists_abs_le, ProbabilisticTheory.Classical.ofFun, ProbabilisticTheory.Classical.coe_ofFun
statement: formalized
proof: formalized
---

# The measurable classical theory

The module `Physlib.ProbabilisticTheory.Classical.Measurable`, [Physlib/ProbabilisticTheory/Classical/Measurable.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean): 10 declarations, 8 with a docstring.

> The observables of a classical system on a measurable space are its bounded measurable functions.

## i. Overview

> On a measurable space `X` of configurations the observables are the bounded measurable real
> functions. They form the classical theory `measurable X`. Its events are the measurable sets of
> configurations.
>
> Countably many observables bounded above have a pointwise supremum, which is again an
> observable. Their least upper bound is exactly this pointwise supremum.

## ii. Key results

> - `ProbabilisticTheory.Classical.measurable` : the classical theory of bounded measurable
>   observables.
> - `ProbabilisticTheory.Classical.Event` : the events, measurable sets of configurations.
> - `ProbabilisticTheory.Classical.Event.iUnion` : the union of countably many events.
> - `ProbabilisticTheory.Classical.ofFun` : a bounded measurable real function as an observable.
> - `ProbabilisticTheory.Classical.isLUB_range_apply` : the least upper bound of countably many
>   observables is their pointwise supremum.

## iv. References

## A. Observables of a measurable space

**`ProbabilisticTheory.Classical.measurable`**, an abbrev, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L54).

> The classical theory whose observables are the bounded measurable functions of the
> configuration.

```lean
noncomputable abbrev measurable (X : Type*) [MeasurableSpace X] : ProbabilisticTheory
```

**`ProbabilisticTheory.Classical.Event`**, an abbrev, [line 58](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L58).

> An event is a measurable set of configurations.

```lean
abbrev Event (X : Type*) [MeasurableSpace X] : Type _
```

**`ProbabilisticTheory.Classical.Event.iUnion`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L63).

> The union of countably many events.

```lean
def Event.iUnion {ι : Sort*} [Countable ι] (s : ι → Event X) : Event X
```

**`ProbabilisticTheory.Classical.Event.coe_iUnion`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L66).

```lean
lemma Event.coe_iUnion {ι : Sort*} [Countable ι] (s : ι → Event X) :
    (Event.iUnion s : Set X) = ⋃ i, (s i : Set X)
```

**`ProbabilisticTheory.Classical.measurable_coe`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L70).

> The value of an observable depends measurably on the configuration.

```lean
lemma measurable_coe (f : Observables (measurable X)) : Measurable f
```

**`ProbabilisticTheory.Classical.exists_abs_le`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L74).

> The values of an observable are bounded.

```lean
lemma exists_abs_le (f : Observables (measurable X)) : ∃ C, ∀ x, |f x| ≤ C
```

**`ProbabilisticTheory.Classical.ofFun`**, a def, [line 79](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L79).

> A bounded measurable real function as an observable.

```lean
noncomputable def ofFun (f : X → ℝ) (hf : Measurable f) (hb : ∃ C, ∀ x, |f x| ≤ C) :
    Observables (measurable X)
```

**`ProbabilisticTheory.Classical.coe_ofFun`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L86).

```lean
lemma coe_ofFun (f : X → ℝ) (hf : Measurable f) (hb) : ⇑(ofFun f hf hb) = f
```

## B. Suprema of countable families

**`ProbabilisticTheory.Classical.exists_isLUB_range_apply`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L93).

> The pointwise supremum of countably many observables bounded above is again an observable.

```lean
lemma exists_isLUB_range_apply {f : ι → Observables (measurable X)} {g : Observables (measurable X)}
    (hfg : ∀ i, f i ≤ g) : ∃ s : Observables (measurable X), ∀ x, IsLUB (range (f · x)) (s x)
```

**`ProbabilisticTheory.Classical.isLUB_range_apply`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean#L104).

> The least upper bound of countably many observables is their pointwise supremum.

```lean
lemma isLUB_range_apply {f : ι → Observables (measurable X)} {g : Observables (measurable X)}
    (h : IsLUB (range f) g) (x : X) : IsLUB (range (f · x)) (g x)
```

## Depends on

- [Classical probabilistic theories](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Measurable.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/Measurable.lean)
