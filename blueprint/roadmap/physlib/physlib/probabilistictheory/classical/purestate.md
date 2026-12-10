---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.cond_eq_of_isPure, ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure, ProbabilisticTheory.Classical.exists_eq_dirac_of_isPure, ProbabilisticTheory.Classical.configurationEquiv, ProbabilisticTheory.Classical.apply_configurationEquiv_symm, ProbabilisticTheory.Classical.mixtureEquiv, ProbabilisticTheory.Classical.mixtureEquiv_apply
statement: formalized
proof: formalized
---

# Classical states decompose uniquely into pure states

The module `Physlib.ProbabilisticTheory.Classical.PureState`, [Physlib/ProbabilisticTheory/Classical/PureState.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean): 7 declarations, 7 with a docstring.

> Every normal classical state is a mixture of pure states in exactly one way.

## i. Overview

> Pure classical states are the Dirac states, the distributions whose probability mass is
> concentrated at a single point
>
> A normal state is a probability distribution over configurations. When countably many events tell
> configurations apart the configurations are exactly the pure normal states. So a normal state is a
> probability distribution over pure states. Its
> expectation value of an observable is the average of the expectation values in these pure states.

## ii. Key results

> - `ProbabilisticTheory.Classical.mixtureEquiv` : every normal state is the mixture of exactly one
>   probability distribution on the pure normal states.
> - `ProbabilisticTheory.Classical.mixtureEquiv_apply` : the mixture of `ν` assigns each observable
>   the average `∫ ω(f) dν(ω)` of its expectation values.
> - `ProbabilisticTheory.Classical.configurationEquiv` : when countably many events tell the
>   configurations apart the pure normal states are the configurations, as measurable spaces.
> - `ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure` : the distribution of a pure normal
>   state only takes the values `0` and `1`.

## iv. References

> * None.

## A. Conditioning cannot split a pure state

**`ProbabilisticTheory.Classical.cond_eq_of_isPure`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L61).

> Conditioning the distribution of a pure state on an event of probability strictly between `0`
> and `1` does not change it.

```lean
lemma cond_eq_of_isPure (h : (ofDistribution μ).IsPure) {s : Set X} (hs : MeasurableSet s)
    (h0 : μ s ≠ 0) (h1 : μ sᶜ ≠ 0) : μ[|s] = μ
```

**`ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L79).

> The distribution of a pure state only takes the values `0` and `1`.

```lean
lemma isZeroOneMeasure_of_isPure (h : (ofDistribution μ).IsPure) : IsZeroOneMeasure μ
```

## B. The pure normal states are the configurations

**`ProbabilisticTheory.Classical.exists_eq_dirac_of_isPure`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L94).

> When countably many events tell the configurations apart every pure normal state is a Dirac
> state.

```lean
lemma exists_eq_dirac_of_isPure {ω : State (measurable X)} (hn : ω.IsNormal) (hp : ω.IsPure) :
    ∃ x, ω = dirac _ x
```

**`ProbabilisticTheory.Classical.configurationEquiv`**, a def, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L105).

> When countably many events tell the configurations apart the configurations of a classical
> system are its pure normal states, as measurable spaces.

```lean
noncomputable def configurationEquiv :
    X ≃ᵐ {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure}
```

**`ProbabilisticTheory.Classical.apply_configurationEquiv_symm`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L125).

> In the configuration of a pure normal state every observable takes its expectation value.

```lean
lemma apply_configurationEquiv_symm (ω : {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure})
    (f : Observables (measurable X)) :
    f (configurationEquiv.symm ω) = ω.1 f
```

## C. Every normal state is the mixture of exactly one distribution of pure states

**`ProbabilisticTheory.Classical.mixtureEquiv`**, a def, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L134).

> Every normal state decomposes uniquely into pure normal states. It is the mixture of exactly
> one probability distribution on the pure normal states.

```lean
noncomputable def mixtureEquiv :
    ProbabilityMeasure {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure} ≃
      {ω : State (measurable X) // ω.IsNormal}
```

**`ProbabilisticTheory.Classical.mixtureEquiv_apply`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean#L149).

> The mixture of `ν` assigns each observable the average of its expectation values in the pure
> normal states.

```lean
lemma mixtureEquiv_apply
    (ν : ProbabilityMeasure {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure})
    (f : Observables (measurable X)) :
    (mixtureEquiv ν).1 f = ∫ ω : {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure}, ω.1 f ∂ν
```

## Depends on

- [Normal classical states](normalstate.md)

## Proof depends on

- [Countably separated measurable spaces](../../mathematics/formathlib/part-01/countablyseparated.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/PureState.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/PureState.lean)
