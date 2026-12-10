---
declaration: module
origin: cited
lean: ProbabilisticTheory.State.covariance, ProbabilisticTheory.State.covarianceMatrix, ProbabilisticTheory.State.variance, ProbabilisticTheory.State.covariance_comm, ProbabilisticTheory.State.posSemidef_covarianceMatrix, ProbabilisticTheory.State.coe_variance, ProbabilisticTheory.State.variance_eq_covariance, ProbabilisticTheory.State.variance_nonneg
statement: formalized
proof: formalized
---

# Statistics of states

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Statistics`, [Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean): 9 declarations, 9 with a docstring.

> The covariance and the variance of observables in a state of a C⋆-algebra.

## i. Overview

> The covariance of two observables `a` and `b` in a state `ω` is the real part of
> `ω ((a - ω a) (b - ω b))`. For a family of observables the covariances form the covariance matrix,
> which is positive semidefinite. The variance of an observable is its second central moment.

## ii. Key results

> - `ProbabilisticTheory.State.covariance` : the covariance of two observables.
> - `ProbabilisticTheory.State.posSemidef_covarianceMatrix` : the covariance matrix of a family of
>   observables is positive semidefinite.
> - `ProbabilisticTheory.State.variance` : the variance of an observable.
> - `ProbabilisticTheory.State.variance_nonneg` : the variance is nonnegative.
> - `ProbabilisticTheory.State.variance_eq_sub` : the variance is the second moment minus the square
>   of the first moment.

## iv. References

> * None.

## A. Covariance and variance

**`ProbabilisticTheory.State.covariance`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L54).

> The covariance of two observables in the state `ω`.

```lean
noncomputable def covariance (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) : ℝ
```

**`ProbabilisticTheory.State.covarianceMatrix`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L58).

> The covariance matrix of a family of observables.

```lean
noncomputable def covarianceMatrix (ω : (ofCStarAlgebra 𝒜).State) {ι : Type*}
    (a : ι → selfAdjoint 𝒜) : Matrix ι ι ℝ
```

**`ProbabilisticTheory.State.variance`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L63).

> The variance of an observable, its second central moment.

```lean
noncomputable def variance (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) : ℝ
```

## B. Symmetry and positivity of covariance

**`ProbabilisticTheory.State.covariance_comm`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L69).

> The covariance is symmetric.

```lean
lemma covariance_comm (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) :
    ω.covariance a b = ω.covariance b a
```

**`ProbabilisticTheory.State.posSemidef_covarianceMatrix`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L74).

> The covariance matrix of a family of observables is positive semidefinite.

```lean
lemma posSemidef_covarianceMatrix (ω : (ofCStarAlgebra 𝒜).State) {ι : Type*}
    (a : ι → selfAdjoint 𝒜) : (ω.covarianceMatrix a).PosSemidef
```

## C. Properties of variance

**`ProbabilisticTheory.State.coe_variance`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L88).

> The variance is the value of `ω` on the square of the centered observable.

```lean
lemma coe_variance (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) :
    (ω.variance a : ℂ) = ω.extend ((ω.centered a : 𝒜) * ω.centered a)
```

**`ProbabilisticTheory.State.variance_eq_covariance`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L93).

> The variance is the covariance of an observable with itself.

```lean
lemma variance_eq_covariance (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) :
    ω.variance a = ω.covariance a a
```

**`ProbabilisticTheory.State.variance_nonneg`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L98).

> The variance is nonnegative.

```lean
lemma variance_nonneg (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) : 0 ≤ ω.variance a
```

**`ProbabilisticTheory.State.variance_eq_sub`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean#L102).

> The variance is the second moment minus the square of the first moment.

```lean
lemma variance_eq_sub (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) :
    ω.variance a = ω.moment a 2 - ω.moment a 1 ^ 2
```

## Depends on

- [Moments of observables](moment.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Statistics.lean)
