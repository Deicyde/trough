---
declaration: module
origin: cited
lean: ProbabilisticTheory.commutatorObservable, ProbabilisticTheory.coe_commutatorObservable, ProbabilisticTheory.commutatorObservable_swap, ProbabilisticTheory.commutatorObservable_self, ProbabilisticTheory.State.commutatorMatrix, ProbabilisticTheory.State.commutatorObservable_centered, ProbabilisticTheory.State.im_extend_mul
statement: formalized
proof: formalized
---

# Commutators of observables

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Commutator`, [Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean): 7 declarations, 7 with a docstring.

> The commutator observable and its expectation in a state.

## i. Overview

> The commutator of two observables is skew-adjoint, so `-i ⁅a, b⁆` is again an observable.
> Half its expectation is the imaginary part of the expectation of `a b`.

## ii. Key results

> - `ProbabilisticTheory.commutatorObservable` : the observable `-i ⁅a, b⁆`.
> - `ProbabilisticTheory.State.commutatorMatrix` : the matrix of half the commutator expectations.

## iv. References

## A. The commutator observable

**`ProbabilisticTheory.commutatorObservable`**, a def, [line 43](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L43).

> The observable `-i ⁅a, b⁆` of two observables `a` and `b`.

```lean
noncomputable def commutatorObservable (a b : (ofCStarAlgebra 𝒜).Observables) :
    (ofCStarAlgebra 𝒜).Observables
```

**`ProbabilisticTheory.coe_commutatorObservable`**, a lemma, [line 51](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L51).

> The commutator observable as an operator.

```lean
lemma coe_commutatorObservable (a b : (ofCStarAlgebra 𝒜).Observables) :
    (commutatorObservable a b : 𝒜) = -(Complex.I • ⁅(a : 𝒜), (b : 𝒜)⁆)
```

**`ProbabilisticTheory.commutatorObservable_swap`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L56).

> Swapping the observables changes the sign of the commutator observable.

```lean
lemma commutatorObservable_swap (a b : (ofCStarAlgebra 𝒜).Observables) :
    commutatorObservable b a = -commutatorObservable a b
```

**`ProbabilisticTheory.commutatorObservable_self`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L64).

> An observable commutes with itself.

```lean
lemma commutatorObservable_self (a : (ofCStarAlgebra 𝒜).Observables) :
    commutatorObservable a a = 0
```

## B. Commutators in a state

**`ProbabilisticTheory.State.commutatorMatrix`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L74).

> The commutator matrix of a family of observables with entries `ω ⁅aᵢ, aⱼ⁆ / 2i`.

```lean
noncomputable def commutatorMatrix (ω : (ofCStarAlgebra 𝒜).State) {ι : Type*}
    (a : ι → selfAdjoint 𝒜) : Matrix ι ι ℝ
```

**`ProbabilisticTheory.State.commutatorObservable_centered`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L79).

> Centering does not change the commutator observable.

```lean
lemma commutatorObservable_centered (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) :
    commutatorObservable (ω.centered a) (ω.centered b) = commutatorObservable a b
```

**`ProbabilisticTheory.State.im_extend_mul`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean#L88).

> The imaginary part of the value of `ω` on a product of observables is half the value on the
> commutator observable `-i ⁅a, b⁆`.

```lean
lemma im_extend_mul (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) :
    (ω.extend ((a : 𝒜) * b)).im = ω (commutatorObservable a b) / 2
```

## Depends on

- [Centered observables](centered.md)
- [States of a C⋆-algebra](state.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Commutator.lean)
