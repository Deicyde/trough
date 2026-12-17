---
declaration: module
origin: cited
lean: ProbabilisticTheory.Measurement.distribution, ProbabilisticTheory.Measurement.measureReal_distribution, ProbabilisticTheory.Measurement.integral_distribution
statement: formalized
proof: formalized
---

# Outcome distributions

The module `Physlib.ProbabilisticTheory.Measurement.Distribution`, [Physlib/ProbabilisticTheory/Measurement/Distribution.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Distribution.lean): 3 declarations, 3 with a docstring.

> In a normal state a measurement has a probability distribution of outcomes.

## i. Overview

> The probability of an event is the expectation value of its effect.

## ii. Key results

> - `ProbabilisticTheory.Measurement.distribution` : the distribution of outcomes.
> - `ProbabilisticTheory.Measurement.measureReal_distribution` : the probability of an event is the
>   expectation value of its effect.

## iv. References

> * None.

## A. The distribution of outcomes

**`ProbabilisticTheory.Measurement.distribution`**, a def, [line 47](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Distribution.lean#L47).

> The distribution of outcomes of `M` in the normal state `ω`.

```lean
noncomputable def distribution : ProbabilityMeasure X
```

**`ProbabilisticTheory.Measurement.measureReal_distribution`**, a lemma, [line 51](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Distribution.lean#L51).

> The probability of an event is the expectation value of its effect.

```lean
lemma measureReal_distribution (s : Event X) :
    (M.distribution ω hω : Measure X).real s = ω (M.effect s)
```

**`ProbabilisticTheory.Measurement.integral_distribution`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Distribution.lean#L56).

> The average of a function of the outcome is the expectation value of its observable.

```lean
lemma integral_distribution (f : Observables (measurable X)) :
    ∫ x, f x ∂(M.distribution ω hω : Measure X) = ω (M.toChannel f)
```

## Depends on

- [Normal classical states](../classical/normalstate.md)
- [Measurements (Physlib)](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Measurement/Distribution.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Distribution.lean)
