---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.measurable_state_iff, ProbabilisticTheory.Classical.integrable, ProbabilisticTheory.Classical.ofDistribution, ProbabilisticTheory.Classical.ofDistribution_apply, ProbabilisticTheory.Classical.ofDistribution_indicator, ProbabilisticTheory.Classical.ofDistribution_dirac, ProbabilisticTheory.Classical.isNormal_ofDistribution, ProbabilisticTheory.Classical.ofReal_apply_indicator_iUnion
statement: formalized
proof: formalized
---

# Normal classical states

The module `Physlib.ProbabilisticTheory.Classical.NormalState`, [Physlib/ProbabilisticTheory/Classical/NormalState.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean): 17 declarations (2 instances with no name), 14 with a docstring.

> The normal states of a classical system are the probability distributions of its configuration.

## i. Overview

> A probability distribution `μ` on the configuration space gives the normal state
> `f ↦ ∫ f dμ`. Every normal state arises this way from a unique distribution.

## ii. Key results

> - `ProbabilisticTheory.Classical.measurable_state_iff` : states carry the measurable structure in
>   which every expectation value depends measurably on the state.
> - `ProbabilisticTheory.Classical.ofDistribution` : the state of a probability distribution.
> - `ProbabilisticTheory.Classical.distribution` : the probability distribution of a normal
>   state.
> - `ProbabilisticTheory.Classical.distributionEquiv` : normal states are probability
>   distributions.

## iv. References

> * None.

## A. States form a measurable space

**An instance with no name**, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L57).

> The measurable structure on states in which every expectation value depends measurably on the
> state.

```lean
noncomputable instance : MeasurableSpace (State (measurable X))
```

**`ProbabilisticTheory.Classical.measurable_state_iff`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L62).

> A family of states is measurable exactly when every expectation value depends measurably on
> the parameter.

```lean
lemma measurable_state_iff {g : Y → State (measurable X)} :
    Measurable g ↔ ∀ f : Observables (measurable X), Measurable fun y ↦ g y f
```

## B. States of probability distributions

**`ProbabilisticTheory.Classical.integrable`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L69).

> Every observable is integrable for a finite measure on configurations.

```lean
lemma integrable (f : Observables (measurable X)) (μ : Measure X) [IsFiniteMeasure μ] :
    Integrable f μ
```

**`ProbabilisticTheory.Classical.ofDistribution`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L75).

> The state of a probability distribution `μ` assigns each observable its average.

```lean
noncomputable def ofDistribution (μ : Measure X) [IsProbabilityMeasure μ] :
    State (measurable X)
```

**`ProbabilisticTheory.Classical.ofDistribution_apply`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L87).

```lean
lemma ofDistribution_apply (f : Observables (measurable X)) :
    ofDistribution μ f = ∫ x, f x ∂μ
```

**`ProbabilisticTheory.Classical.ofDistribution_indicator`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L91).

> The average of the indicator of an event is the probability of the event.

```lean
lemma ofDistribution_indicator (s : Event X) :
    ofDistribution μ (indicator s) = μ.real s
```

**`ProbabilisticTheory.Classical.ofDistribution_dirac`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L96).

> A distribution concentrated at one configuration gives the Dirac state there.

```lean
lemma ofDistribution_dirac (x : X) :
    ofDistribution (Measure.dirac x) = dirac _ x
```

**`ProbabilisticTheory.Classical.isNormal_ofDistribution`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L102).

> The state of a probability distribution is normal by monotone convergence.

```lean
lemma isNormal_ofDistribution : (ofDistribution μ).IsNormal
```

## C. Probability distributions of normal states

**`ProbabilisticTheory.Classical.ofReal_apply_indicator_iUnion`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L119).

> A normal state assigns countably additive probabilities to disjoint events.

```lean
lemma ofReal_apply_indicator_iUnion {s : ℕ → Event X}
    (hd : Pairwise (Function.onFun Disjoint (Subtype.val ∘ s))) :
    ENNReal.ofReal (ω (indicator (Event.iUnion s))) =
      ∑' n, ENNReal.ofReal (ω (indicator (s n)))
```

**`ProbabilisticTheory.Classical.distribution`**, a def, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L133).

> The probability distribution of a normal state gives each event its probability in the
> state.

```lean
noncomputable def distribution : Measure X
```

**`ProbabilisticTheory.Classical.distribution_apply`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L140).

```lean
lemma distribution_apply (s : Event X) :
    distribution ω hω s = ENNReal.ofReal (ω (indicator s))
```

**An instance with no name**, [line 144](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L144).

```lean
instance : IsProbabilityMeasure (distribution ω hω)
```

**`ProbabilisticTheory.Classical.measureReal_distribution`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L149).

> The probability of an event in the distribution of a normal state is its probability in the
> state.

```lean
lemma measureReal_distribution (s : Event X) :
    (distribution ω hω).real s = ω (indicator s)
```

## D. Normal states are probability distributions

**`ProbabilisticTheory.Classical.ofDistribution_distribution`**, a lemma, [line 157](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L157).

> A normal state is the average over its distribution.

```lean
lemma ofDistribution_distribution : ofDistribution (distribution ω hω) = ω
```

**`ProbabilisticTheory.Classical.distribution_ofDistribution`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L163).

> The distribution of the state of a probability distribution is the distribution itself.

```lean
lemma distribution_ofDistribution :
    distribution (ofDistribution μ) (isNormal_ofDistribution μ) = μ
```

**`ProbabilisticTheory.Classical.distributionEquiv`**, a def, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L171).

> The normal states of a classical system are the probability distributions of its
> configuration. Every normal state is the mixture `f ↦ ∫ f(x) dμ(x)` of Dirac states with
> exactly one probability distribution `μ`.

```lean
noncomputable def distributionEquiv :
    {ω : State (measurable X) // ω.IsNormal} ≃ ProbabilityMeasure X
```

**`ProbabilisticTheory.Classical.ofDistribution_injective`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L179).

> Different probability distributions give different states.

```lean
lemma ofDistribution_injective {ν : Measure X} [IsProbabilityMeasure ν]
    (h : ofDistribution μ = ofDistribution ν) : μ = ν
```

## Depends on

- [Dirac states](dirac.md)
- [Effects of classical theories](effect.md)

## Proof depends on

- [Channels of classical systems](channel.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/NormalState.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalState.lean)
