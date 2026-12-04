---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.cond_eq_of_isPure, ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure, ProbabilisticTheory.Classical.exists_dirac_eq_of_isPure, ProbabilisticTheory.Classical.configurationEquiv
statement: formalized
proof: formalized
---

# Pure classical states

The module `Physlib.ProbabilisticTheory.Classical.PureState`, [Physlib/ProbabilisticTheory/Classical/PureState.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean): 4 declarations, 4 with a docstring.

> The probability distributions of pure classical states.

## i. Overview

> Pure classical states are the Dirac states, the distributions whose probability mass is
> concentrated at a single point.

## ii. Key results

> - `ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure` : the distribution of a pure normal
>   state only takes the values `0` and `1`.
> - `ProbabilisticTheory.Classical.configurationEquiv` : on a standard Borel space the configurations
>   are the pure normal states.

## iv. References

## A. Conditioning

**`ProbabilisticTheory.Classical.cond_eq_of_isPure`**, a lemma, [line 47](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean#L47).

> The conditioned distribution of a pure state equals the original distribution.

```lean
lemma cond_eq_of_isPure (h : (ofDistribution μ).IsPure) {s : Set X} (hs : MeasurableSet s)
    (h0 : μ s ≠ 0) (h1 : μ sᶜ ≠ 0) : μ[|s] = μ
```

**`ProbabilisticTheory.Classical.isZeroOneMeasure_of_isPure`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean#L65).

> The distribution of a pure state only takes the values `0` and `1`.

```lean
lemma isZeroOneMeasure_of_isPure (h : (ofDistribution μ).IsPure) : IsZeroOneMeasure μ
```

## B. Configurations are the pure normal states

**`ProbabilisticTheory.Classical.exists_dirac_eq_of_isPure`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean#L79).

> On a standard Borel space every pure normal state is a Dirac state.

```lean
lemma exists_dirac_eq_of_isPure {ω : State (measurable X)}
    (hω : ω.IsNormal) (h : ω.IsPure) : ∃ x, dirac _ x = ω
```

**`ProbabilisticTheory.Classical.configurationEquiv`**, a def, [line 91](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean#L91).

> On a standard Borel configuration space the configurations of a classical system are its
> pure normal states.

```lean
noncomputable def configurationEquiv :
    X ≃ {ω : State (measurable X) // ω.IsNormal ∧ ω.IsPure}
```

## Depends on

- [Normal classical states](normalstate.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/PureState.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/PureState.lean)
