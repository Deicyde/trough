# Riemann-Lebesgue lemma (Analysis)

Riemann-Lebesgue lemma for functions on a real inner-product space: the integral
`∫ v, exp (-2 * π * ⟪w, v⟫ * I) • f v` tends to 0 as `w → ∞`.

```lean
tendsto_integral_exp_inner_smul_cocompact.{u_1, u_2} {E : Type u_1} {V : Type u_2}
  [NormedAddCommGroup E] [NormedSpace ℂ E] (f : V → E) [NormedAddCommGroup V] [MeasurableSpace V]
  [BorelSpace V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V] :
  Filter.Tendsto (FourierTransform.fourier f) (Filter.cocompact V) (nhds 0)
```

## Depends on

- [Borel sigma-algebra](../measures-and-integral-calculus/part-01/borel-sigma-algebra.md)
- [Compactness in terms of filters](../../topology/general-topology/part-01/compactness-in-terms-of-filters.md)
- [Complex number](../../general-algebra/numbers/complex-number.md)
- [Finite-dimensionality](../../linear-algebra/finite-dimensional-vector-spaces/finite-dimensionality.md)
- [Inner product space, over $R$ or $C$](../hilbert-spaces/inner-product-space-over-r-or-c.md)

## Proof depends on

- [Fourier transform as an integral](fourier-transform-as-an-integral.md)
- [Fourier transforms](../../../undergraduate/distribution-calculus/tempered-distributions/fourier-transforms.md)
- [Hausdorff space](../../topology/general-topology/part-01/hausdorff-space.md)
- [Kernel of a linear map](../../../undergraduate/linear-algebra/fundamentals/kernel-of-a-linear-map.md)
- [Quotient space (Fundamentals)](../../linear-algebra/fundamentals/quotient-space.md)
- [Range of a linear map](../../../undergraduate/linear-algebra/fundamentals/range-of-a-linear-map.md)
- [Schwartz space](../distribution-theory/schwartz-space.md)
- [Topological module](../../topology/topological-algebra/topological-module.md)
- [Topology on a normed vector space](../normed-vector-spaces-banach-spaces/topology-on-a-normed-vector-space.md)

## Sources

- [Mathlib documentation: `tendsto_integral_exp_inner_smul_cocompact`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Fourier/RiemannLebesgueLemma.html#tendsto_integral_exp_inner_smul_cocompact)
- [Source of `tendsto_integral_exp_inner_smul_cocompact` in Mathlib/Analysis/Fourier/RiemannLebesgueLemma.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Analysis/Fourier/RiemannLebesgueLemma.lean#L96)
- [Mathlib overview: Analysis › Fourier analysis](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L387)
