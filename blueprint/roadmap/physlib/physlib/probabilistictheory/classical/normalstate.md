---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.measurable_state_iff, ProbabilisticTheory.Classical.integrable, ProbabilisticTheory.Classical.ofDistribution, ProbabilisticTheory.Classical.ofDistribution_apply, ProbabilisticTheory.Classical.ofDistribution_indicator, ProbabilisticTheory.Classical.ofDistribution_dirac, ProbabilisticTheory.Classical.isNormal_ofDistribution, ProbabilisticTheory.Classical.approx
statement: formalized
proof: formalized
---

# Normal classical states

The module `Physlib.ProbabilisticTheory.Classical.NormalState`, [Physlib/ProbabilisticTheory/Classical/NormalState.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean): 22 declarations (2 instances with no name), 18 with a docstring.

> The normal states of a classical system are the probability distributions of its configuration.

## i. Overview

> A probability distribution `μ` on the configuration space gives the normal state
> `f ↦ ∫ f dμ`. Every normal state arises this way from a unique distribution.

## ii. Key results

> - `ProbabilisticTheory.Classical.measurable_state_iff` : states carry the measurable structure in
>   which every expectation value depends measurably on the state.
> - `ProbabilisticTheory.Classical.ofDistribution` : the state of a probability distribution.
> - `ProbabilisticTheory.Classical.ext_of_isNormal` : normal states are determined by the
>   probabilities of events.
> - `ProbabilisticTheory.Classical.distribution` : the probability distribution of a normal
>   state.
> - `ProbabilisticTheory.Classical.distributionEquiv` : normal states are probability
>   distributions.

## iv. References

> * None.

## A. States form a measurable space

**An instance with no name**, [line 60](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L60).

> The measurable structure on states in which every expectation value depends measurably on the
> state.

```lean
noncomputable instance : MeasurableSpace (State (measurable X))
```

**`ProbabilisticTheory.Classical.measurable_state_iff`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L65).

> A family of states is measurable exactly when every expectation value depends measurably on
> the parameter.

```lean
lemma measurable_state_iff {g : Y → State (measurable X)} :
    Measurable g ↔ ∀ f : Observables (measurable X), Measurable fun y ↦ g y f
```

## B. States of probability distributions

**`ProbabilisticTheory.Classical.integrable`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L72).

> Every observable is integrable for a finite measure on configurations.

```lean
lemma integrable (f : Observables (measurable X)) (μ : Measure X) [IsFiniteMeasure μ] :
    Integrable f μ
```

**`ProbabilisticTheory.Classical.ofDistribution`**, a def, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L78).

> The state of a probability distribution `μ` assigns each observable its average.

```lean
noncomputable def ofDistribution (μ : Measure X) [IsProbabilityMeasure μ] :
    State (measurable X)
```

**`ProbabilisticTheory.Classical.ofDistribution_apply`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L90).

```lean
lemma ofDistribution_apply (f : Observables (measurable X)) :
    ofDistribution μ f = ∫ x, f x ∂μ
```

**`ProbabilisticTheory.Classical.ofDistribution_indicator`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L94).

> The average of the indicator of an event is the probability of the event.

```lean
lemma ofDistribution_indicator (s : Event X) :
    ofDistribution μ (indicator s) = μ.real s
```

**`ProbabilisticTheory.Classical.ofDistribution_dirac`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L99).

> A distribution concentrated at one configuration gives the Dirac state there.

```lean
lemma ofDistribution_dirac (x : X) :
    ofDistribution (Measure.dirac x) = dirac _ x
```

**`ProbabilisticTheory.Classical.isNormal_ofDistribution`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L105).

> The state of a probability distribution is normal by monotone convergence.

```lean
lemma isNormal_ofDistribution : (ofDistribution μ).IsNormal
```

## C. Normal states are determined by events

**`ProbabilisticTheory.Classical.approx`**, a def, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L119).

> The increasing approximation of an observable by observables with finitely many values.

```lean
noncomputable def approx (f : Observables (measurable X)) (n : ℕ) : Observables (measurable X)
```

**`ProbabilisticTheory.Classical.monotone_approx`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L123).

```lean
lemma monotone_approx (f : Observables (measurable X)) : Monotone (approx f)
```

**`ProbabilisticTheory.Classical.isLUB_approx`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L128).

> A positive observable is the supremum of its increasing approximations.

```lean
lemma isLUB_approx {f : Observables (measurable X)} (hf : 0 ≤ f) :
    IsLUB (Set.range (approx f)) f
```

**`ProbabilisticTheory.Classical.apply_approx_eq`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L139).

> States with the same probabilities of events agree on the approximations of an observable,
> which are finite combinations of indicators.

```lean
lemma apply_approx_eq {φ ψ : State (measurable X)}
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s))
    (f : Observables (measurable X)) (n : ℕ) :
    φ (approx f n) = ψ (approx f n)
```

**`ProbabilisticTheory.Classical.ext_of_isNormal`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L153).

> Normal states that assign the same probabilities to all events are equal.

```lean
lemma ext_of_isNormal {φ ψ : State (measurable X)} (hφ : φ.IsNormal) (hψ : ψ.IsNormal)
    (h : ∀ s : Event X, φ (indicator s) = ψ (indicator s)) : φ = ψ
```

## D. Probability distributions of normal states

**`ProbabilisticTheory.Classical.ofReal_apply_indicator_iUnion`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L169).

> A normal state assigns countably additive probabilities to disjoint events.

```lean
lemma ofReal_apply_indicator_iUnion {s : ℕ → Event X}
    (hd : Pairwise (Function.onFun Disjoint (Subtype.val ∘ s))) :
    ENNReal.ofReal (ω (indicator (Event.iUnion s))) =
      ∑' n, ENNReal.ofReal (ω (indicator (s n)))
```

**`ProbabilisticTheory.Classical.distribution`**, a def, [line 183](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L183).

> The probability distribution of a normal state gives each event its probability in the
> state.

```lean
noncomputable def distribution : Measure X
```

**`ProbabilisticTheory.Classical.distribution_apply`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L190).

```lean
lemma distribution_apply (s : Event X) :
    distribution ω hω s = ENNReal.ofReal (ω (indicator s))
```

**An instance with no name**, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L194).

```lean
instance : IsProbabilityMeasure (distribution ω hω)
```

**`ProbabilisticTheory.Classical.measureReal_distribution`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L199).

> The probability of an event in the distribution of a normal state is its probability in the
> state.

```lean
lemma measureReal_distribution (s : Event X) :
    (distribution ω hω).real s = ω (indicator s)
```

## E. Normal states are probability distributions

**`ProbabilisticTheory.Classical.ofDistribution_distribution`**, a lemma, [line 207](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L207).

> A normal state is the average over its distribution.

```lean
lemma ofDistribution_distribution : ofDistribution (distribution ω hω) = ω
```

**`ProbabilisticTheory.Classical.distribution_ofDistribution`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L213).

> The distribution of the state of a probability distribution is the distribution itself.

```lean
lemma distribution_ofDistribution :
    distribution (ofDistribution μ) (isNormal_ofDistribution μ) = μ
```

**`ProbabilisticTheory.Classical.distributionEquiv`**, a def, [line 221](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L221).

> The normal states of a classical system are the probability distributions of its
> configuration. Every normal state is the mixture `f ↦ ∫ f(x) dμ(x)` of Dirac states with
> exactly one probability distribution `μ`.

```lean
noncomputable def distributionEquiv :
    {ω : State (measurable X) // ω.IsNormal} ≃ ProbabilityMeasure X
```

**`ProbabilisticTheory.Classical.ofDistribution_injective`**, a lemma, [line 229](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean#L229).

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

- [Physlib/ProbabilisticTheory/Classical/NormalState.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalState.lean)
