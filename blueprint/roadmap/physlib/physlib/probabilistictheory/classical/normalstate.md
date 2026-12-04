---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.integrable, ProbabilisticTheory.Classical.ofDistribution, ProbabilisticTheory.Classical.ofDistribution_apply, ProbabilisticTheory.Classical.ofDistribution_indicator, ProbabilisticTheory.Classical.ofDistribution_dirac, ProbabilisticTheory.Classical.isNormal_ofDistribution, ProbabilisticTheory.Classical.approx, ProbabilisticTheory.Classical.monotone_approx
statement: formalized
proof: formalized
---

# Normal classical states

The module `Physlib.ProbabilisticTheory.Classical.NormalState`, [Physlib/ProbabilisticTheory/Classical/NormalState.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean): 20 declarations (1 instance with no name), 16 with a docstring.

> The normal states of a classical system are the probability distributions of its configuration.

## i. Overview

> A probability distribution `μ` on the configuration space gives the normal state
> `f ↦ ∫ f dμ`. Every normal state arises this way from a unique distribution.

## ii. Key results

> - `ProbabilisticTheory.Classical.ofDistribution` : the state of a probability distribution.
> - `ProbabilisticTheory.Classical.ext_of_isNormal` : normal states are determined by the
>   probabilities of events.
> - `ProbabilisticTheory.Classical.distribution` : the probability distribution of a normal
>   state.
> - `ProbabilisticTheory.Classical.distributionEquiv` : normal states are probability
>   distributions.

## iv. References

## A. States of probability distributions

**`ProbabilisticTheory.Classical.integrable`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L54).

> Every observable is integrable for a finite measure on configurations.

```lean
lemma integrable (f : Observables (measurable X)) (μ : Measure X) [IsFiniteMeasure μ] :
    Integrable f μ
```

**`ProbabilisticTheory.Classical.ofDistribution`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L60).

> The state of a probability distribution `μ` assigns each observable its average.

```lean
noncomputable def ofDistribution (μ : Measure X) [IsProbabilityMeasure μ] :
    State (measurable X)
```

**`ProbabilisticTheory.Classical.ofDistribution_apply`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L72).

```lean
lemma ofDistribution_apply (f : Observables (measurable X)) :
    ofDistribution μ f = ∫ x, f x ∂μ
```

**`ProbabilisticTheory.Classical.ofDistribution_indicator`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L76).

> The average of the indicator of an event is the probability of the event.

```lean
lemma ofDistribution_indicator (s : Event X) :
    ofDistribution μ (indicator s) = μ.real s
```

**`ProbabilisticTheory.Classical.ofDistribution_dirac`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L81).

> A distribution concentrated at one configuration gives the Dirac state there.

```lean
lemma ofDistribution_dirac (x : X) :
    ofDistribution (Measure.dirac x) = dirac _ x
```

**`ProbabilisticTheory.Classical.isNormal_ofDistribution`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L87).

> The state of a probability distribution is normal by monotone convergence.

```lean
lemma isNormal_ofDistribution : (ofDistribution μ).IsNormal
```

## B. Normal states are determined by events

**`ProbabilisticTheory.Classical.approx`**, a def, [line 101](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L101).

> The increasing approximation of an observable by observables with finitely many values.

```lean
noncomputable def approx (f : Observables (measurable X)) (n : ℕ) : Observables (measurable X)
```

**`ProbabilisticTheory.Classical.monotone_approx`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L105).

```lean
lemma monotone_approx (f : Observables (measurable X)) : Monotone (approx f)
```

**`ProbabilisticTheory.Classical.isLUB_approx`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L110).

> A positive observable is the supremum of its increasing approximations.

```lean
lemma isLUB_approx {f : Observables (measurable X)} (hf : 0 ≤ f) :
    IsLUB (Set.range (approx f)) f
```

**`ProbabilisticTheory.Classical.apply_approx_eq`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L121).

> States with the same probabilities of events agree on the approximations of an observable,
> which are finite combinations of indicators.

```lean
lemma apply_approx_eq {φ ψ : State (measurable X)}
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s))
    (f : Observables (measurable X)) (n : ℕ) :
    φ (approx f n) = ψ (approx f n)
```

**`ProbabilisticTheory.Classical.ext_of_isNormal`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L135).

> Normal states that assign the same probabilities to all events are equal.

```lean
lemma ext_of_isNormal {φ ψ : State (measurable X)} (hφ : φ.IsNormal) (hψ : ψ.IsNormal)
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s)) : φ = ψ
```

## C. Probability distributions of normal states

**`ProbabilisticTheory.Classical.ofReal_apply_indicator_iUnion`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L151).

> A normal state assigns countably additive probabilities to disjoint events.

```lean
lemma ofReal_apply_indicator_iUnion {s : ℕ → Event X}
    (hd : Pairwise (Function.onFun Disjoint (Subtype.val ∘ s))) :
    ENNReal.ofReal (ω (indicator (Event.iUnion s))) =
      ∑' n, ENNReal.ofReal (ω (indicator (s n)))
```

**`ProbabilisticTheory.Classical.distribution`**, a def, [line 165](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L165).

> The probability distribution of a normal state gives each event its probability in the
> state.

```lean
noncomputable def distribution : Measure X
```

**`ProbabilisticTheory.Classical.distribution_apply`**, a lemma, [line 172](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L172).

```lean
lemma distribution_apply (s : Event X) :
    distribution ω hω s = ENNReal.ofReal (ω (indicator s))
```

**An instance with no name**, [line 176](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L176).

```lean
instance : IsProbabilityMeasure (distribution ω hω)
```

**`ProbabilisticTheory.Classical.measureReal_distribution`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L181).

> The probability of an event in the distribution of a normal state is its probability in the
> state.

```lean
lemma measureReal_distribution (s : Event X) :
    (distribution ω hω).real s = ω (indicator s)
```

## D. Normal states are probability distributions

**`ProbabilisticTheory.Classical.ofDistribution_distribution`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L189).

> A normal state is the average over its distribution.

```lean
lemma ofDistribution_distribution : ofDistribution (distribution ω hω) = ω
```

**`ProbabilisticTheory.Classical.distribution_ofDistribution`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L195).

> The distribution of the state of a probability distribution is the distribution itself.

```lean
lemma distribution_ofDistribution :
    distribution (ofDistribution μ) (isNormal_ofDistribution μ) = μ
```

**`ProbabilisticTheory.Classical.distributionEquiv`**, a def, [line 203](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L203).

> The normal states of a classical system are the probability distributions of its
> configuration. Every normal state is the mixture `f ↦ ∫ f(x) dμ(x)` of Dirac states with
> exactly one probability distribution `μ`.

```lean
noncomputable def distributionEquiv :
    {ω : State (measurable X) // ω.IsNormal} ≃ ProbabilityMeasure X
```

**`ProbabilisticTheory.Classical.ofDistribution_injective`**, a lemma, [line 211](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L211).

> Different probability distributions give different states.

```lean
lemma ofDistribution_injective {ν : Measure X} [IsProbabilityMeasure ν]
    (h : ofDistribution μ = ofDistribution ν) : μ = ν
```

## Depends on

- [Real simple approximations](../../mathematics/formathlib/part-02/simplefunc.md)
- [Dirac states](dirac.md)
- [Effects of classical theories](effect.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/NormalState.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalState.lean)
