---
declaration: module
origin: cited
lean: ProbabilisticTheory.State, ProbabilisticTheory.State.toPositiveLinearMap, ProbabilisticTheory.State.toLinearMap, ProbabilisticTheory.State.toPositiveLinearMap_apply, ProbabilisticTheory.State.comap, ProbabilisticTheory.State.comap_apply, ProbabilisticTheory.State.IsPure
statement: formalized
proof: formalized
---

# States

The module `Physlib.ProbabilisticTheory.State.Basic`, [Physlib/ProbabilisticTheory/State/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean): 8 declarations (1 instance with no name), 5 with a docstring.

## i. Overview

> A state assigns each observable its expectation value. It is a channel into the real numbers:
> positive (`0 ≤ A ⟹ 0 ≤ ω A`) and normalized so the certain outcome reads `ω 1 = 1`. In quantum
> mechanics, `ω A = tr(ρA)` for a density matrix `ρ`.
>
> A state is pure when it is no genuine mixture of two other states.

## ii. Key results

> - `ProbabilisticTheory.State` : normalized real expectation functionals on observables.
> - `ProbabilisticTheory.State.comap` : pull back a state by evaluating observables through a
>   channel.
> - `ProbabilisticTheory.State.IsPure` : a state which is no genuine mixture of two other states.

## iv. References

## A. States

**`ProbabilisticTheory.State`**, an abbrev, [line 47](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L47).

> States assign normalized real expectation values to observables.

```lean
abbrev ProbabilisticTheory.State (P : ProbabilisticTheory)
```

**An instance with no name**, [line 53](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L53).

```lean
instance : FunLike P.State P.Observables ℝ
```

**`ProbabilisticTheory.State.toPositiveLinearMap`**, an abbrev, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L57).

> The real positive functional underlying a state.

```lean
abbrev toPositiveLinearMap (ω : P.State) : P.Observables →ₚ[ℝ] ℝ
```

**`ProbabilisticTheory.State.toLinearMap`**, an abbrev, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L61).

> The real linear functional underlying a state.

```lean
abbrev toLinearMap (ω : P.State) : P.Observables →ₗ[ℝ] ℝ
```

**`ProbabilisticTheory.State.toPositiveLinearMap_apply`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L65).

```lean
lemma toPositiveLinearMap_apply (ω : P.State) (A : P.Observables) :
    ω.toPositiveLinearMap A = ω A
```

## B. Transporting states along channels

**`ProbabilisticTheory.State.comap`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L75).

> Pull back a state by applying the channel before evaluating each observable.

```lean
def comap (ω : Q.State) (f : Channel P Q) : P.State
```

**`ProbabilisticTheory.State.comap_apply`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L78).

```lean
lemma comap_apply (ω : Q.State) (f : Channel P Q) (x : P.Observables) :
    ω.comap f x = ω (f x)
```

## C. Pure states

**`ProbabilisticTheory.State.IsPure`**, an abbrev, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean#L88).

> A state is pure when it is no genuine mixture of two other states.

```lean
abbrev IsPure (ω : P.State) : Prop
```

## Depends on

- [Convex spaces of channels](../channel/convex.md)

## Sources

- [Physlib/ProbabilisticTheory/State/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/State/Basic.lean)
