---
declaration: module
origin: cited
lean: ProbabilisticTheory.State.moment, ProbabilisticTheory.State.centralMoment, ProbabilisticTheory.State.coe_moment, ProbabilisticTheory.State.moment_one, ProbabilisticTheory.State.centralMoment_one, ProbabilisticTheory.State.charFun, ProbabilisticTheory.State.iteratedDeriv_charFun_zero
statement: formalized
proof: formalized
---

# Moments of observables

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Moment`, [Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean): 7 declarations, 7 with a docstring.

> The moments of an observable in a state, and the characteristic function they come from.

## i. Overview

> A state `ω` gives each observable `a` its moments `ω (aⁿ)`. The first moment is the mean `ω a`.
> The central moments are the moments of the centered observable `a - ω a`.
>
> Every observable `a` generates the unitary one-parameter group `t ↦ exp (i t a)`. The
> characteristic function of `a` in `ω` is `t ↦ ω (exp (i t a))`. Its `n`-th derivative at `0` is
> `iⁿ` times the `n`-th moment.

## ii. Key results

> - `ProbabilisticTheory.State.moment`, `ProbabilisticTheory.State.centralMoment` : the moments and
>   the central moments of an observable.
> - `ProbabilisticTheory.State.charFun` : the characteristic function of an observable.
> - `ProbabilisticTheory.State.iteratedDeriv_charFun_zero` : the derivatives of the characteristic
>   function at `0` are the moments.

## iv. References

> * None.

## A. Moments

**`ProbabilisticTheory.State.moment`**, a def, [line 56](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L56).

> The `n`-th moment of an observable, the value of `ω` on its `n`-th power.

```lean
noncomputable def moment (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) (n : ℕ) : ℝ
```

**`ProbabilisticTheory.State.centralMoment`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L60).

> The `n`-th central moment of an observable, the moment of its centered observable.

```lean
noncomputable def centralMoment (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) (n : ℕ) :
    ℝ
```

**`ProbabilisticTheory.State.coe_moment`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L65).

> The moments are the values of `ω` on the powers of the observable.

```lean
lemma coe_moment (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) (n : ℕ) :
    (ω.moment a n : ℂ) = ω.extend ((a : 𝒜) ^ n)
```

**`ProbabilisticTheory.State.moment_one`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L71).

> The first moment is the mean.

```lean
lemma moment_one (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) : ω.moment a 1 = ω a
```

**`ProbabilisticTheory.State.centralMoment_one`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L76).

> The first central moment vanishes.

```lean
lemma centralMoment_one (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) :
    ω.centralMoment a 1 = 0
```

## B. The characteristic function

**`ProbabilisticTheory.State.charFun`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L83).

> The characteristic function `t ↦ ω (exp (i t a))` of an observable `a` in the state `ω`.

```lean
noncomputable def charFun (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) (t : ℝ) : ℂ
```

**`ProbabilisticTheory.State.iteratedDeriv_charFun_zero`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean#L88).

> The `n`-th derivative of the characteristic function at `0` is `iⁿ` times the `n`-th
> moment.

```lean
lemma iteratedDeriv_charFun_zero (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) (n : ℕ) :
    iteratedDeriv n (ω.charFun a) 0 = Complex.I ^ n * ω.moment a n
```

## Depends on

- [Centered observables](centered.md)
- [States of a C⋆-algebra](state.md)

## Proof depends on

- [Derivatives of the exponential in a Banach algebra](../../mathematics/formathlib/part-01/exponential.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Moment.lean)
