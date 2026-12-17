---
declaration: module
origin: cited
lean: SpaceTimeAlgebra.taylorSeriesMatrix, SpaceTimeAlgebra.taylorSeriesMatrix_apply, SpaceTimeAlgebra.mapMatrix_constantCoeff_taylorSeriesMatrix, SpaceTimeAlgebra.derivValueMatrix_taylorSeriesMatrix, SpaceTimeAlgebra.taylorSeriesMatrix_eq_taylorMatrix, SpaceTimeAlgebra.taylorSeriesMatrix_const, SpaceTimeAlgebra.taylorSeriesMatrix_one, SpaceTimeAlgebra.taylorSeriesMatrix_add
statement: formalized
proof: formalized
---

# Taylor series of matrix-valued functions on spacetime

The module `Physlib.SpaceAndTime.SpaceTime.SpaceTimeAlgebra.MatrixTaylorSeries`, [Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean): 11 declarations, 10 with a docstring.

> Taking Taylor series entrywise sends a smooth matrix-valued function to a matrix of jets.

## i. Overview

> Each entry of a matrix-valued function on spacetime has a scalar Taylor series at `x₀`.
> Taking a matrix entry is a continuous linear map, so it commutes with iterated derivatives
> of smooth functions. The Taylor data of the resulting matrix of jets are therefore the
> iterated derivatives of the original function at `x₀`.
>
> For smooth functions this construction preserves matrix multiplication, since each entry
> of a product is a finite sum of products of entries. It also turns spacetime derivatives
> into entrywise formal partial derivatives.

## ii. Key results

> - `SpaceTimeAlgebra.taylorSeriesMatrix` : the entrywise Taylor series at a spacetime point.
> - `SpaceTimeAlgebra.taylorSeriesMatrix_eq_taylorMatrix` : reconstruction from the iterated
>   derivatives of a smooth matrix-valued function at the base point.
> - `SpaceTimeAlgebra.taylorSeriesMatrix_mul` : Taylor series preserve matrix multiplication.
> - `SpaceTimeAlgebra.taylorSeriesMatrix_deriv` : derivatives become formal partial derivatives.

## iv. References

> * None.

## A. Definition and Taylor data

**`SpaceTimeAlgebra.taylorSeriesMatrix`**, a def, [line 61](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L61).

> The entrywise Taylor series at `x₀` of a matrix-valued function on spacetime.

```lean
noncomputable def taylorSeriesMatrix (x₀ : SpaceTime) (f : SpaceTime → Matrix κ κ ℂ) :
    Matrix κ κ SpaceTimeAlgebra
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_apply`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L66).

```lean
lemma taylorSeriesMatrix_apply (x₀ : SpaceTime) (f : SpaceTime → Matrix κ κ ℂ) (i j : κ) :
    taylorSeriesMatrix x₀ f i j = taylorSeries x₀ fun x => f x i j
```

**`SpaceTimeAlgebra.mapMatrix_constantCoeff_taylorSeriesMatrix`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L70).

> Evaluating the entrywise Taylor series at the base point recovers the original matrix.

```lean
lemma mapMatrix_constantCoeff_taylorSeriesMatrix [Fintype κ] [DecidableEq κ] (x₀ : SpaceTime)
    (f : SpaceTime → Matrix κ κ ℂ) :
    (constantCoeff : SpaceTimeAlgebra →+* ℂ).mapMatrix (taylorSeriesMatrix x₀ f) = f x₀
```

**`SpaceTimeAlgebra.derivValueMatrix_taylorSeriesMatrix`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L80).

> The Taylor data of a smooth matrix-valued function are its iterated derivatives at `x₀`.

```lean
lemma derivValueMatrix_taylorSeriesMatrix (x₀ : SpaceTime) (s : Multiset (Fin 1 ⊕ Fin 3))
    {f : SpaceTime → Matrix κ κ ℂ} (hf : ContDiff ℝ ∞ f) :
    derivValueMatrix s (taylorSeriesMatrix x₀ f) = iteratedDeriv s f x₀
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_eq_taylorMatrix`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L91).

> The entrywise Taylor series of a smooth matrix-valued function is the matrix of jets whose
> Taylor data are the iterated derivatives of the function at the base point.

```lean
lemma taylorSeriesMatrix_eq_taylorMatrix (x₀ : SpaceTime) {f : SpaceTime → Matrix κ κ ℂ}
    (hf : ContDiff ℝ ∞ f) :
    taylorSeriesMatrix x₀ f = taylorMatrix fun s => iteratedDeriv s f x₀
```

## B. Algebraic and differential properties

**`SpaceTimeAlgebra.taylorSeriesMatrix_const`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L106).

> The Taylor series of a constant matrix-valued function is a matrix of constant series.

```lean
lemma taylorSeriesMatrix_const [DecidableEq κ] (x₀ : SpaceTime) (M : Matrix κ κ ℂ) :
    taylorSeriesMatrix x₀ (fun _ => M) = (C : ℂ →+* SpaceTimeAlgebra).mapMatrix M
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_one`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L113).

> The Taylor series of the constant identity matrix is the identity matrix.

```lean
lemma taylorSeriesMatrix_one [DecidableEq κ] (x₀ : SpaceTime) :
    taylorSeriesMatrix x₀ (1 : SpaceTime → Matrix κ κ ℂ) = 1
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_add`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L119).

> Taking Taylor series entrywise preserves sums of smooth matrix-valued functions.

```lean
lemma taylorSeriesMatrix_add (x₀ : SpaceTime) {f g : SpaceTime → Matrix κ κ ℂ}
    (hf : ContDiff ℝ ∞ f) (hg : ContDiff ℝ ∞ g) :
    taylorSeriesMatrix x₀ (f + g) = taylorSeriesMatrix x₀ f + taylorSeriesMatrix x₀ g
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_sub`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L129).

> Taking Taylor series entrywise preserves differences of smooth matrix-valued functions.

```lean
lemma taylorSeriesMatrix_sub (x₀ : SpaceTime) {f g : SpaceTime → Matrix κ κ ℂ}
    (hf : ContDiff ℝ ∞ f) (hg : ContDiff ℝ ∞ g) :
    taylorSeriesMatrix x₀ (f - g) = taylorSeriesMatrix x₀ f - taylorSeriesMatrix x₀ g
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_mul`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L139).

> Taking Taylor series entrywise preserves products of smooth matrix-valued functions.

```lean
lemma taylorSeriesMatrix_mul (x₀ : SpaceTime) {f g : SpaceTime → Matrix κ κ ℂ}
    (hf : ContDiff ℝ ∞ f) (hg : ContDiff ℝ ∞ g) :
    taylorSeriesMatrix x₀ (f * g) = taylorSeriesMatrix x₀ f * taylorSeriesMatrix x₀ g
```

**`SpaceTimeAlgebra.taylorSeriesMatrix_deriv`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean#L153).

> A spacetime derivative becomes an entrywise formal partial derivative.

```lean
lemma taylorSeriesMatrix_deriv (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3)
    {f : SpaceTime → Matrix κ κ ℂ} (hf : ContDiff ℝ ∞ f) :
    taylorSeriesMatrix x₀ (∂_ μ f) = (taylorSeriesMatrix x₀ f).map (pderiv μ)
```

## Depends on

- [Matrices over the spacetime algebra](spacetimealgebra-matrix.md)
- [Taylor series of functions on spacetime](spacetimealgebra-taylorseries.md)

## Sources

- [Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/MatrixTaylorSeries.lean)
