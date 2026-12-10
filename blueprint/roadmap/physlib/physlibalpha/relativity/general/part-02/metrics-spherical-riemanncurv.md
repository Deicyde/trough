---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_ttrtr, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rttr, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rthetathetar, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rphiphiphir, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_thetathetat, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_phiphit, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_thetaphiphitheta
statement: formalized
proof: formalized
---

# Riemann curvature of the static spherical metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.RiemannCurv`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean): 7 declarations, 3 with a docstring.

> Two components of the coordinate Riemann tensor of a static spherically symmetric metric, computed
> from the Christoffel table and its derivatives.

## i. Overview

> The coordinate Riemann tensor is
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`, so each
> component combines two derivatives of the connection with a contraction of connection products.
> For a static spherically symmetric metric the connection is the table `christoffel` and its
> `t`-derivatives vanish, while the `r`-derivatives are the ones computed in
> `Metrics/Spherical/ChristoffelDeriv.lean`.
>
> This module proves seven of the independent components of the coordinate Riemann tensor of such a
> metric, `R^t_{rtr}`, `R^r_{ttr}`, `R^r_{θθr}`, `R^r_{φφr}`, `R^θ_{tθt}`, `R^φ_{tφt}` and
> `R^θ_{φθφ}`, and evaluates them in closed form in terms of `f`, `f'` and `f''`. Together they are
> the components entering the Ricci tensor of any metric of the form
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²`, and hence the vacuum equations of the Schwarzschild,
> Kottler and Reissner–Nordström spacetimes.
>
> The proof rewrites the two derivative terms: the `t`-derivative of a table entry vanishes
> (`SpaceTime.deriv_congr_nhds` with `eventual_christoffel_eq` followed by `simp`), and the
> `r`-derivative is the profile derivative of `Metrics/Spherical/ChristoffelDeriv.lean`,
> differentiated once more with `HasDerivAt.div`. The contraction is expanded with
> `Fintype.sum_sum_type` after the computed symbols are replaced by the table.

## ii. Key results

> - `StaticSphericalMetric.riemann_ttrtr` : `R^t_{rtr} = -f''/(2f)`.
> - `StaticSphericalMetric.riemann_rttr` : `R^r_{ttr} = -d(f f'/2)/dr + f'²/2`.
> - `StaticSphericalMetric.riemann_rthetathetar` : `R^r_{θθr} = r f'/2`.
> - `StaticSphericalMetric.riemann_rphiphiphir` : `R^r_{φφr} = r f' sin²θ / 2`.
> - `StaticSphericalMetric.riemann_thetathetat` : `R^θ_{tθt} = -f f'/(2r)`.
> - `StaticSphericalMetric.riemann_phiphit` : `R^φ_{tφt} = -f f'/(2r)`.
> - `StaticSphericalMetric.riemann_thetaphiphitheta` : `R^θ_{φθφ} = (1 - f) sin²θ`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 (Sec. 8.4).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. The component `R^t_{rtr}`

> With `ρ = t`, `σ = r`, `μ = t` and `ν = r`, the first derivative term vanishes because the metric
> does not depend on `t`, and the connection products contribute `-2 (f'/(2f))²`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_ttrtr`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L93).

> `R^t_{rtr} = -f''/(2f)` for a static spherically symmetric metric.

```lean
lemma riemann_ttrtr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    S.toCoordinateMetric.riemannComp x (Sum.inl 0) (Sum.inr 0) (Sum.inl 0) (Sum.inr 0) =
      -(deriv (deriv S.metricFn) (radius x)) / (2 * S.metricFn (radius x))
```

## B. The component `R^r_{ttr}`

> With `ρ = r`, `σ = t`, `μ = t` and `ν = r`, the derivative term is `-d(f f'/2)/dr` and the
> connection products contribute `f'²/2`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rttr`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L132).

> `R^r_{ttr} = -d(f f'/2)/dr + f'²/2` for a static spherically symmetric metric.

```lean
lemma riemann_rttr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 0) (Sum.inl 0) (Sum.inl 0) (Sum.inr 0) =
      -(deriv (fun s : ℝ => S.metricFn s * deriv S.metricFn s / 2) (radius x)) +
        (deriv S.metricFn (radius x)) ^ 2 / 2
```

## C. The component `R^r_{θθr}`

> With `ρ = r`, `σ = θ`, `μ = θ` and `ν = r`, the `θ`-derivative term vanishes and the remaining
> `r`-derivative of `Γ^r_{θθ} = -r f` together with the connection products give `r f'/2`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rthetathetar`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L166).

> `R^r_{θθr} = r f'/2` for a static spherically symmetric metric.

```lean
lemma riemann_rthetathetar (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 0) (Sum.inr 1) (Sum.inr 1) (Sum.inr 0) =
      radius x * deriv S.metricFn (radius x) / 2
```

## D. The component `R^r_{φφr}`

> With `ρ = r`, `σ = φ`, `μ = φ` and `ν = r`, the `φ`-derivative term vanishes and the
> radial derivative of `Γ^r_{φφ} = -r f sin²θ` together with the connection products give
> `r f' sin²θ / 2`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_rphiphiphir`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L213).

```lean
lemma riemann_rphiphiphir (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 0) (Sum.inr 2) (Sum.inr 2) (Sum.inr 0) =
      radius x * deriv S.metricFn (radius x) * Real.sin (polar x) ^ 2 / 2
```

## E. The component `R^θ_{tθt}`

> With `ρ = θ`, `σ = t`, `μ = t` and `ν = θ`, both derivative terms vanish by staticity and
> the connection products give `-f f'/(2r)`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_thetathetat`**, a lemma, [line 260](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L260).

```lean
lemma riemann_thetathetat (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 1) (Sum.inl 0) (Sum.inl 0) (Sum.inr 1) =
      -(S.metricFn (radius x) * deriv S.metricFn (radius x)) / (2 * radius x)
```

## F. The component `R^φ_{tφt}`

> With `ρ = φ`, `σ = t`, `μ = t` and `ν = φ`, the same computation as the `θ` component,
> with the `φ` connection `1/r`, gives `-f f'/(2r)`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_phiphit`**, a lemma, [line 301](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L301).

```lean
lemma riemann_phiphit (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 2) (Sum.inl 0) (Sum.inl 0) (Sum.inr 2) =
      -(S.metricFn (radius x) * deriv S.metricFn (radius x)) / (2 * radius x)
```

## G. The component `R^θ_{φθφ}`

> With `ρ = θ`, `σ = φ`, `μ = θ` and `ν = φ`, the polar derivative of `Γ^θ_{φφ}` and the
> connection products combine to `(1 - f) sin²θ`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.riemann_thetaphiphitheta`**, a lemma, [line 342](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L342).

```lean
lemma riemann_thetaphiphitheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    S.toCoordinateMetric.riemannComp x (Sum.inr 1) (Sum.inr 2) (Sum.inr 1) (Sum.inr 2) =
      (1 - S.metricFn (radius x)) * Real.sin (polar x) ^ 2
```

## Depends on

- [Coordinate Riemann curvature](../part-01/coordinatemetric-riemann.md)
- [Static spherically symmetric metrics](../part-01/metrics-spherical-basic.md)

## Proof depends on

- [Derivatives of the static spherical Christoffel symbols](../part-01/metrics-spherical-christoffelderiv.md)
- [The Christoffel table of a static spherically symmetric metric](metrics-spherical-tables.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean)
