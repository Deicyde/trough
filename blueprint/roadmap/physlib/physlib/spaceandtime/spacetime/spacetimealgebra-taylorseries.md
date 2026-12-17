---
declaration: module
origin: cited
lean: SpaceTimeAlgebra.taylorSeries, SpaceTimeAlgebra.coeff_taylorSeries, SpaceTimeAlgebra.constantCoeff_iteratedPDeriv_taylorSeries, SpaceTimeAlgebra.taylorSeries_add, SpaceTimeAlgebra.taylorSeries_const_smul, SpaceTimeAlgebra.taylorSeries_zero, SpaceTimeAlgebra.taylorSeries_neg, SpaceTimeAlgebra.taylorSeries_sub
statement: formalized
proof: formalized
---

# Taylor series of functions on spacetime

The module `Physlib.SpaceAndTime.SpaceTime.SpaceTimeAlgebra.TaylorSeries`, [Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean): 13 declarations, 10 with a docstring.

## i. Overview

> The Taylor series of a complex-valued function `f` on spacetime at a point `x₀` is the element of
> the spacetime algebra whose base-point derivative values are the iterated derivatives of `f` at
> `x₀`. For smooth `f` it is additive and `ℂ`-homogeneous in `f`, and it takes the derivative of `f`
> along a direction to the formal partial derivative of the series along the same direction. It
> also sends constant functions to constant series and products of smooth functions to products of
> series.

## ii. Key results

> - `SpaceTimeAlgebra.taylorSeries` : the Taylor series of a function at a point.
> - `SpaceTimeAlgebra.constantCoeff_iteratedPDeriv_taylorSeries` : derivative values of `f` at `x₀`.
> - `SpaceTimeAlgebra.taylorSeries_deriv` : derivatives become formal partial derivatives.
> - `SpaceTimeAlgebra.taylorSeries_mul` : the Taylor series of a product is the product of the
>   Taylor series.

## iv. References

> * None.

## A. The Taylor series of a function

> The iterated derivatives `iteratedDeriv s f` of a function are indexed by multisets of directions,
> like the iterated formal partial derivatives of a series. The Taylor series of `f` at `x₀` is the
> series `ofDerivValues` built from their values at `x₀`, so that its coefficient of `x^s` is
> `(∂^s f)(x₀)` divided by `s!` and the base point of the spacetime algebra is identified with `x₀`.
> For smooth functions, iterated derivatives distribute over sums and scalar multiples, and so does
> the Taylor series.

**`SpaceTimeAlgebra.taylorSeries`**, a def, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L64).

> The Taylor series at `x₀` of a complex-valued function on spacetime.

```lean
noncomputable def taylorSeries (x₀ : SpaceTime) (f : SpaceTime → ℂ) : SpaceTimeAlgebra
```

**`SpaceTimeAlgebra.coeff_taylorSeries`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L67).

```lean
lemma coeff_taylorSeries (x₀ : SpaceTime) (f : SpaceTime → ℂ) (m : (Fin 1 ⊕ Fin 3) →₀ ℕ) :
    coeff m (taylorSeries x₀ f) =
      ((∏ ν, (m ν).factorial : ℕ) : ℂ)⁻¹ * iteratedDeriv (Finsupp.toMultiset m) f x₀
```

**`SpaceTimeAlgebra.constantCoeff_iteratedPDeriv_taylorSeries`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L73).

> The base-point derivative values of `taylorSeries x₀ f` are the derivatives of `f` at `x₀`.

```lean
lemma constantCoeff_iteratedPDeriv_taylorSeries (x₀ : SpaceTime) (f : SpaceTime → ℂ)
    (s : Multiset (Fin 1 ⊕ Fin 3)) :
    constantCoeff (iteratedPDeriv s (taylorSeries x₀ f)) = iteratedDeriv s f x₀
```

**`SpaceTimeAlgebra.taylorSeries_add`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L81).

```lean
lemma taylorSeries_add (x₀ : SpaceTime) {f g : SpaceTime → ℂ} (hf : ContDiff ℝ ∞ f)
    (hg : ContDiff ℝ ∞ g) :
    taylorSeries x₀ (f + g) = taylorSeries x₀ f + taylorSeries x₀ g
```

**`SpaceTimeAlgebra.taylorSeries_const_smul`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L88).

```lean
lemma taylorSeries_const_smul (x₀ : SpaceTime) (c : ℂ) {f : SpaceTime → ℂ}
    (hf : ContDiff ℝ ∞ f) :
    taylorSeries x₀ (c • f) = c • taylorSeries x₀ f
```

**`SpaceTimeAlgebra.taylorSeries_zero`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L97).

> The Taylor series of the zero function is zero.

```lean
lemma taylorSeries_zero (x₀ : SpaceTime) :
    taylorSeries x₀ (0 : SpaceTime → ℂ) = 0
```

**`SpaceTimeAlgebra.taylorSeries_neg`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L104).

> The Taylor series of the negation of a smooth function is the negation of its Taylor
> series.

```lean
lemma taylorSeries_neg (x₀ : SpaceTime) {f : SpaceTime → ℂ} (hf : ContDiff ℝ ∞ f) :
    taylorSeries x₀ (-f) = -taylorSeries x₀ f
```

**`SpaceTimeAlgebra.taylorSeries_sub`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L111).

> The Taylor series of a difference of smooth functions is the difference of their Taylor
> series.

```lean
lemma taylorSeries_sub (x₀ : SpaceTime) {f g : SpaceTime → ℂ} (hf : ContDiff ℝ ∞ f)
    (hg : ContDiff ℝ ∞ g) :
    taylorSeries x₀ (f - g) = taylorSeries x₀ f - taylorSeries x₀ g
```

**`SpaceTimeAlgebra.taylorSeries_sum`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L119).

> The Taylor series of a finite sum of smooth functions is the sum of their Taylor series.

```lean
lemma taylorSeries_sum {ι : Type*} (x₀ : SpaceTime) (t : Finset ι) {f : ι → SpaceTime → ℂ}
    (hf : ∀ i ∈ t, ContDiff ℝ ∞ (f i)) :
    taylorSeries x₀ (∑ i ∈ t, f i) = ∑ i ∈ t, taylorSeries x₀ (f i)
```

## B. Taylor series of derivatives

> Applying `∂^s` after `∂_μ` is the same as applying `∂^(μ ::ₘ s)`, both for smooth functions and
> for series. Hence the Taylor series of `∂_μ f` and the formal partial derivative `pderiv μ` of the
> Taylor series of `f` have the same base-point derivative values, namely `(∂^(μ ::ₘ s) f)(x₀)` at
> each `s`. A series is determined by its base-point derivative values, so the two are equal.

**`SpaceTimeAlgebra.taylorSeries_deriv`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L146).

> The Taylor series of a derivative is the formal partial derivative of the Taylor series.

```lean
lemma taylorSeries_deriv (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3) {f : SpaceTime → ℂ}
    (hf : ContDiff ℝ ∞ f) :
    taylorSeries x₀ (∂_ μ f) = pderiv μ (taylorSeries x₀ f)
```

## C. Taylor series of constants and products

> A constant function has vanishing derivatives, so its Taylor series has vanishing formal partial
> derivatives and is the constant series with the same base-point value. For a product of smooth
> functions, the Leibniz rule `SpaceTime.iteratedDeriv_mul` for iterated derivatives matches the
> Leibniz rule `iteratedPDeriv_mul` for series, so the Taylor series of `f g` and the product of the
> Taylor series have the same base-point derivative values. Together with additivity, this makes the
> Taylor series a ring homomorphism on smooth functions.

**`SpaceTimeAlgebra.taylorSeries_const`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L168).

> The Taylor series of a constant function is the constant series.

```lean
lemma taylorSeries_const (x₀ : SpaceTime) (c : ℂ) :
    taylorSeries x₀ (fun _ => c) = C c
```

**`SpaceTimeAlgebra.taylorSeries_one`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L176).

> The Taylor series of the constant function `1` is `1`.

```lean
lemma taylorSeries_one (x₀ : SpaceTime) :
    taylorSeries x₀ (1 : SpaceTime → ℂ) = 1
```

**`SpaceTimeAlgebra.taylorSeries_mul`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean#L182).

> The Taylor series of a product of smooth functions is the product of their Taylor series.

```lean
lemma taylorSeries_mul (x₀ : SpaceTime) {f g : SpaceTime → ℂ} (hf : ContDiff ℝ ∞ f)
    (hg : ContDiff ℝ ∞ g) :
    taylorSeries x₀ (f * g) = taylorSeries x₀ f * taylorSeries x₀ g
```

## Depends on

- [Derivatives on SpaceTime](derivatives.md)
- [The spacetime algebra](spacetimealgebra-basic.md)

## Sources

- [Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/SpaceTimeAlgebra/TaylorSeries.lean)
