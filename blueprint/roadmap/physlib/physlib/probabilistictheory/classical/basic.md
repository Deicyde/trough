---
declaration: module
origin: cited
lean: ProbabilisticTheory.classical, ProbabilisticTheory.Classical.toSelfAdjoint, ProbabilisticTheory.Classical.instFunLike, ProbabilisticTheory.Classical.ofReal_apply, ProbabilisticTheory.Classical.le_def, ProbabilisticTheory.Classical.mem_effect_iff, ProbabilisticTheory.Classical.sq_nonneg', ProbabilisticTheory.Classical.isLUB_range_of_apply
statement: formalized
proof: formalized
---

# Classical probabilistic theories

The module `Physlib.ProbabilisticTheory.Classical.Basic`, [Physlib/ProbabilisticTheory/Classical/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean): 21 declarations (13 instances with no name), 10 with a docstring.

> In a classical system every observable has a definite value in each configuration.

## i. Overview

> An observable of a classical system with configurations `X` is a bounded real function on `X`.
> A closed algebra `S` of bounded functions fixes which functions count as observables. On a
> measurable space these are the bounded measurable functions.
>
> The observables in `S` form the probabilistic theory `classical S`. Observables add, multiply and
> compare value by value. Their algebra is commutative, which is characteristic of classical
> systems.

## ii. Key results

> - `ProbabilisticTheory.classical` : the classical theory of a closed algebra of bounded functions.
> - `ProbabilisticTheory.Classical.instFunLike` : the value of an observable in a configuration.
> - `ProbabilisticTheory.Classical.le_def` : observables are ordered by their values.
> - `ProbabilisticTheory.Classical.mem_effect_iff` : effects are observables with values between `0`
>   and `1`.
> - `ProbabilisticTheory.Classical.isLUB_range_of_apply` : the pointwise supremum of a family of
>   observables is their least upper bound.

## iv. References

## A. The classical theory

**`ProbabilisticTheory.classical`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L57).

> The classical theory whose observables are the real functions in a closed algebra `S` of
> bounded functions.

```lean
noncomputable def classical {X : Type*} (S : StarSubalgebra ℂ (lp (fun _ : X ↦ ℂ) ∞))
    [IsClosed (S : Set (lp (fun _ : X ↦ ℂ) ∞))] : ProbabilisticTheory
```

## B. Values of observables

**`ProbabilisticTheory.Classical.toSelfAdjoint`**, a def, [line 71](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L71).

> An observable as a real function in `S`.

```lean
def toSelfAdjoint : Observables (classical S) ≃ selfAdjoint S
```

**An instance with no name**, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L75).

> Observables multiply value by value.

```lean
noncomputable instance : CommRing (Observables (classical S))
```

**`ProbabilisticTheory.Classical.instFunLike`**, an instance, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L82).

> The value of an observable in a configuration.

```lean
noncomputable instance instFunLike : FunLike (Observables (classical S)) X ℝ
```

**`ProbabilisticTheory.Classical.ofReal_apply`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L91).

> The function of an observable takes real values.

```lean
lemma ofReal_apply (f : Observables (classical S)) (x : X) :
    (f x : ℂ) = ((toSelfAdjoint f).1 : lp (fun _ : X ↦ ℂ) ∞) x
```

**An instance with no name**, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L95).

```lean
instance : IsZeroApply (Observables (classical S))
```

**An instance with no name**, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L97).

```lean
instance : IsOneApply (Observables (classical S))
```

**An instance with no name**, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L99).

```lean
instance : IsAddApply (Observables (classical S))
```

**An instance with no name**, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L101).

```lean
instance : IsSubApply (Observables (classical S))
```

**An instance with no name**, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L103).

```lean
instance : IsNegApply (Observables (classical S))
```

**An instance with no name**, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L105).

```lean
instance : IsSMulApply ℝ (Observables (classical S))
```

**An instance with no name**, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L108).

```lean
instance : IsMulApply (Observables (classical S))
```

**An instance with no name**, [line 112](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L112).

```lean
instance : IsScalarTower ℝ (Observables (classical S)) (Observables (classical S))
```

**An instance with no name**, [line 115](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L115).

```lean
instance : SMulCommClass ℝ (Observables (classical S)) (Observables (classical S))
```

**An instance with no name**, [line 118](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L118).

```lean
instance : IsPowApply ℕ (Observables (classical S))
```

**`ProbabilisticTheory.Classical.le_def`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L122).

> Observables are ordered by their values.

```lean
lemma le_def {f g : Observables (classical S)} : f ≤ g ↔ ∀ x, f x ≤ g x
```

**An instance with no name**, [line 125](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L125).

```lean
instance : ZeroLEOneClass (Observables (classical S))
```

**An instance with no name**, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L132).

> The product of positive observables is positive.

```lean
instance : IsOrderedRing (Observables (classical S))
```

**`ProbabilisticTheory.Classical.mem_effect_iff`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L140).

> The effects of a classical theory are the observables with values between `0` and `1`.

```lean
lemma mem_effect_iff {f : Observables (classical S)} :
    f ∈ Effect (classical S) ↔ ∀ x, f x ∈ Icc 0 1
```

**`ProbabilisticTheory.Classical.sq_nonneg'`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L145).

> The square of an observable is positive.

```lean
lemma sq_nonneg' (f : Observables (classical S)) : 0 ≤ f ^ 2
```

**`ProbabilisticTheory.Classical.isLUB_range_of_apply`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean#L149).

> The pointwise supremum of a family of observables is their least upper bound.

```lean
lemma isLUB_range_of_apply {ι : Type*} {f : ι → Observables (classical S)}
    {g : Observables (classical S)}
    (h : ∀ x, IsLUB (range (f · x)) (g x)) : IsLUB (range f) g
```

## Depends on

- [The pointwise star order on bounded functions](../../mathematics/formathlib/part-01/lpstarorder.md)
- [The observables of a C⋆-algebra (Physlib)](../cstaralgebra/basic.md)
- [Effects (Physlib)](../effect/basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Basic.lean)
