---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.riemann_tr_tr, GeneralRelativity.Metrics.Spherical.riemann_rt_tr, GeneralRelativity.Metrics.Spherical.riemann_rtheta_thetar, GeneralRelativity.Metrics.Spherical.riemann_rphi_phir, GeneralRelativity.Metrics.Spherical.riemann_thetat_ttheta, GeneralRelativity.Metrics.Spherical.riemann_phit_tphi, GeneralRelativity.Metrics.Spherical.riemann_thetaphi_thetaphi, GeneralRelativity.Metrics.Spherical.riemann_ttheta_ttheta
statement: formalized
proof: formalized
---

# Riemann curvature of the static spherical metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.RiemannCurv`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean): 18 declarations, 14 with a docstring.

> Eighteen components of the coordinate Riemann tensor of a static spherically symmetric metric,
> computed from the Christoffel table and its derivatives.

## i. Overview

> The coordinate Riemann tensor is
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`, so each
> component combines two derivatives of the connection with a contraction of connection products.
> For a static spherically symmetric metric the connection is the table `christoffel` and its
> `t`-derivatives vanish, while the `r`-derivatives are the ones computed in
> `Metrics/Spherical/ChristoffelDeriv.lean`.
>
> This module proves the independent components of the coordinate Riemann tensor of such a metric
> and evaluates them in closed form in terms of `f`, `f'` and `f''`. Sections A to G give the seven
> components that enter the Ricci tensor of any metric of the form
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²`, and hence the vacuum equations of the Schwarzschild,
> Kottler and Reissner–Nordström spacetimes. Sections H to R give the remaining eleven, which are the
> same six classes with the first index and the index pair exchanged; a component whose first index
> is `t` or `r` carries an extra factor of the metric, so `R^t_{θtθ} = -r f'/2` while the
> metric-paired `R^θ_{ttθ}` is `-f f'/(2r)`.
>
> The proof rewrites the two derivative terms: the `t`-derivative of a table entry vanishes
> (`SpaceTime.deriv_congr_nhds` with `eventual_christoffel_eq` followed by `simp`), and the
> `r`-derivative is the profile derivative of `Metrics/Spherical/ChristoffelDeriv.lean`,
> differentiated once more with `HasDerivAt.div`. The contraction is expanded with
> `Fintype.sum_sum_type` after the computed symbols are replaced by the table.

## ii. Key results

> - `Metrics.Spherical.riemann_tr_tr` : `R^t_{rtr} = -f''/(2f)`.
> - `Metrics.Spherical.riemann_rt_tr` : `R^r_{ttr} = -d(f f'/2)/dr + f'²/2`.
> - `Metrics.Spherical.riemann_rtheta_thetar` : `R^r_{θθr} = r f'/2`.
> - `Metrics.Spherical.riemann_rphi_phir` : `R^r_{φφr} = r f' sin²θ / 2`.
> - `Metrics.Spherical.riemann_thetat_ttheta` : `R^θ_{ttθ} = -f f'/(2r)`.
> - `Metrics.Spherical.riemann_phit_tphi` : `R^φ_{ttφ} = -f f'/(2r)`.
> - `Metrics.Spherical.riemann_thetaphi_thetaphi` : `R^θ_{φθφ} = (1 - f) sin²θ`.
> - `Metrics.Spherical.riemann_ttheta_ttheta` : `R^t_{θtθ} = -r f'/2`.
> - `Metrics.Spherical.riemann_tphi_tphi` : `R^t_{φtφ} = -r f' sin²θ / 2`.
> - `Metrics.Spherical.riemann_thetar_thetar` : `R^θ_{rθr} = -f'/(2rf)`.
> - `Metrics.Spherical.riemann_phir_phir` : `R^φ_{rφr} = -f'/(2rf)`.
> - `Metrics.Spherical.riemann_phitheta_phitheta` : `R^φ_{θφθ} = 1 - f`, with its twin
>   `riemann_thetaphi_phitheta` giving `R^θ_{φφθ} = (f - 1) sin²θ`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 (Sec. 8.4).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. The component `R^t_{rtr}`

> With `ρ = t`, `σ = r`, `μ = t` and `ν = r`, the first derivative term vanishes because the metric
> does not depend on `t`, and the connection products contribute `-2 (f'/(2f))²`.

**`GeneralRelativity.Metrics.Spherical.riemann_tr_tr`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L110).

> `R^t_{rtr} = -f''/(2f)` for a static spherically symmetric metric.

```lean
lemma riemann_tr_tr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).riemannComp x (Sum.inl 0) (Sum.inr 0) (Sum.inl 0) (Sum.inr 0) =
      -(deriv (deriv S.metricFn) (radius x)) / (2 * S.metricFn (radius x))
```

## B. The component `R^r_{ttr}`

> With `ρ = r`, `σ = t`, `μ = t` and `ν = r`, the derivative term is `-d(f f'/2)/dr` and the
> connection products contribute `f'²/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_rt_tr`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L149).

> `R^r_{ttr} = -d(f f'/2)/dr + f'²/2` for a static spherically symmetric metric.

```lean
lemma riemann_rt_tr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 0) (Sum.inl 0) (Sum.inl 0) (Sum.inr 0) =
      -(deriv (fun s : ℝ => S.metricFn s * deriv S.metricFn s / 2) (radius x)) +
        (deriv S.metricFn (radius x)) ^ 2 / 2
```

## C. The component `R^r_{θθr}`

> With `ρ = r`, `σ = θ`, `μ = θ` and `ν = r`, the `θ`-derivative term vanishes and the remaining
> `r`-derivative of `Γ^r_{θθ} = -r f` together with the connection products give `r f'/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_rtheta_thetar`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L183).

> `R^r_{θθr} = r f'/2` for a static spherically symmetric metric.

```lean
lemma riemann_rtheta_thetar (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 0) (Sum.inr 1) (Sum.inr 1) (Sum.inr 0) =
      radius x * deriv S.metricFn (radius x) / 2
```

## D. The component `R^r_{φφr}`

> With `ρ = r`, `σ = φ`, `μ = φ` and `ν = r`, the `φ`-derivative term vanishes and the
> radial derivative of `Γ^r_{φφ} = -r f sin²θ` together with the connection products give
> `r f' sin²θ / 2`.

**`GeneralRelativity.Metrics.Spherical.riemann_rphi_phir`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L230).

```lean
lemma riemann_rphi_phir (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 0) (Sum.inr 2) (Sum.inr 2) (Sum.inr 0) =
      radius x * deriv S.metricFn (radius x) * Real.sin (polar x) ^ 2 / 2
```

## E. The component `R^θ_{ttθ}`

> With `ρ = θ`, `σ = t`, `μ = t` and `ν = θ`, both derivative terms vanish by staticity and
> the connection products give `-f f'/(2r)`.

**`GeneralRelativity.Metrics.Spherical.riemann_thetat_ttheta`**, a lemma, [line 277](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L277).

```lean
lemma riemann_thetat_ttheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 1) (Sum.inl 0) (Sum.inl 0) (Sum.inr 1) =
      -(S.metricFn (radius x) * deriv S.metricFn (radius x)) / (2 * radius x)
```

## F. The component `R^φ_{ttφ}`

> With `ρ = φ`, `σ = t`, `μ = t` and `ν = φ`, the same computation as the `θ` component,
> with the `φ` connection `1/r`, gives `-f f'/(2r)`.

**`GeneralRelativity.Metrics.Spherical.riemann_phit_tphi`**, a lemma, [line 318](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L318).

```lean
lemma riemann_phit_tphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 2) (Sum.inl 0) (Sum.inl 0) (Sum.inr 2) =
      -(S.metricFn (radius x) * deriv S.metricFn (radius x)) / (2 * radius x)
```

## G. The component `R^θ_{φθφ}`

> With `ρ = θ`, `σ = φ`, `μ = θ` and `ν = φ`, the polar derivative of `Γ^θ_{φφ}` and the
> connection products combine to `(1 - f) sin²θ`.

**`GeneralRelativity.Metrics.Spherical.riemann_thetaphi_thetaphi`**, a lemma, [line 359](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L359).

```lean
lemma riemann_thetaphi_thetaphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 1) (Sum.inr 2) (Sum.inr 1) (Sum.inr 2) =
      (1 - S.metricFn (radius x)) * Real.sin (polar x) ^ 2
```

## H. The component `R^t_{θtθ}`

> With `ρ = t`, `σ = θ`, `μ = t` and `ν = θ`, both derivative terms vanish and the single
> surviving product `Γ^t_{tr} Γ^r_{θθ}` gives `-r f'/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_ttheta_ttheta`**, a lemma, [line 397](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L397).

> `R^t_{θtθ} = -r f'/2` for a static spherically symmetric metric.

```lean
lemma riemann_ttheta_ttheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inl 0) (Sum.inr 1) (Sum.inl 0) (Sum.inr 1) =
      -(radius x * deriv S.metricFn (radius x)) / 2
```

## I. The component `R^t_{θθt}`

> Antisymmetry in the last pair turns `R^t_{θtθ} = -r f'/2` into `R^t_{θθt} = r f'/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_ttheta_thetat`**, a lemma, [line 438](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L438).

> `R^t_{θθt} = r f'/2` for a static spherically symmetric metric.

```lean
lemma riemann_ttheta_thetat (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inl 0) (Sum.inr 1) (Sum.inr 1) (Sum.inl 0) =
      radius x * deriv S.metricFn (radius x) / 2
```

## J. The component `R^t_{φtφ}`

> With `ρ = t`, `σ = φ`, `μ = t` and `ν = φ`, the same product as `R^t_{θtθ}` picks up the
> `sin²θ` of the `φ` direction and gives `-r f' sin²θ/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_tphi_tphi`**, a lemma, [line 457](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L457).

> `R^t_{φtφ} = -r f' sin²θ/2` for a static spherically symmetric metric.

```lean
lemma riemann_tphi_tphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inl 0) (Sum.inr 2) (Sum.inl 0) (Sum.inr 2) =
      -(radius x * deriv S.metricFn (radius x) * Real.sin (polar x) ^ 2) / 2
```

## K. The component `R^t_{φφt}`

> Antisymmetry in the last pair turns `R^t_{φtφ} = -r f' sin²θ/2` into `r f' sin²θ/2`.

**`GeneralRelativity.Metrics.Spherical.riemann_tphi_phit`**, a lemma, [line 498](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L498).

> `R^t_{φφt} = r f' sin²θ/2` for a static spherically symmetric metric.

```lean
lemma riemann_tphi_phit (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inl 0) (Sum.inr 2) (Sum.inr 2) (Sum.inl 0) =
      radius x * deriv S.metricFn (radius x) * Real.sin (polar x) ^ 2 / 2
```

## L. The component `R^θ_{rθr}`

> With `ρ = θ`, `σ = r`, `μ = θ` and `ν = r`, the polar derivative vanishes and the radial
> derivative of `Γ^θ_{θr} = 1/r` cancels against `Γ^θ_{rθ} Γ^θ_{θr}`, leaving `-f'/(2rf)`.

**`GeneralRelativity.Metrics.Spherical.riemann_thetar_thetar`**, a lemma, [line 517](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L517).

> `R^θ_{rθr} = -f'/(2rf)` for a static spherically symmetric metric.

```lean
lemma riemann_thetar_thetar (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 1) (Sum.inr 0) (Sum.inr 1) (Sum.inr 0) =
      -(deriv S.metricFn (radius x)) / (2 * radius x * S.metricFn (radius x))
```

## M. The component `R^θ_{rrθ}`

> Antisymmetry in the last pair turns `R^θ_{rθr} = -f'/(2rf)` into `f'/(2rf)`.

**`GeneralRelativity.Metrics.Spherical.riemann_thetar_rtheta`**, a lemma, [line 562](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L562).

> `R^θ_{rrθ} = f'/(2rf)` for a static spherically symmetric metric.

```lean
lemma riemann_thetar_rtheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 1) (Sum.inr 0) (Sum.inr 0) (Sum.inr 1) =
      (deriv S.metricFn (radius x)) / (2 * radius x * S.metricFn (radius x))
```

## N. The component `R^φ_{rφr}`

> With `ρ = φ`, `σ = r`, `μ = φ` and `ν = r`, the same cancellation as `R^θ_{rθr}` gives
> `-f'/(2rf)`.

**`GeneralRelativity.Metrics.Spherical.riemann_phir_phir`**, a lemma, [line 581](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L581).

> `R^φ_{rφr} = -f'/(2rf)` for a static spherically symmetric metric.

```lean
lemma riemann_phir_phir (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 2) (Sum.inr 0) (Sum.inr 2) (Sum.inr 0) =
      -(deriv S.metricFn (radius x)) / (2 * radius x * S.metricFn (radius x))
```

## O. The component `R^φ_{rrφ}`

> Antisymmetry in the last pair turns `R^φ_{rφr} = -f'/(2rf)` into `f'/(2rf)`.

**`GeneralRelativity.Metrics.Spherical.riemann_phir_rphi`**, a lemma, [line 626](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L626).

> `R^φ_{rrφ} = f'/(2rf)` for a static spherically symmetric metric.

```lean
lemma riemann_phir_rphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 2) (Sum.inr 0) (Sum.inr 0) (Sum.inr 2) =
      (deriv S.metricFn (radius x)) / (2 * radius x * S.metricFn (radius x))
```

## P. The component `R^φ_{θφθ}`

> With `ρ = φ`, `σ = θ`, `μ = φ` and `ν = θ`, the azimuthal derivative vanishes, the polar
> derivative of `Γ^φ_{φθ} = cot θ` and the product `Γ^φ_{φr} Γ^r_{θθ} = -f` combine to `1 - f`.

**`GeneralRelativity.Metrics.Spherical.riemann_phitheta_phitheta`**, a lemma, [line 645](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L645).

> `R^φ_{θφθ} = 1 - f` for a static spherically symmetric metric.

```lean
lemma riemann_phitheta_phitheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 2) (Sum.inr 1) (Sum.inr 2) (Sum.inr 1) =
      1 - S.metricFn (radius x)
```

## Q. The component `R^φ_{θθφ}`

> Antisymmetry in the last pair turns `R^φ_{θφθ} = 1 - f` into `f - 1`.

**`GeneralRelativity.Metrics.Spherical.riemann_phitheta_thetaphi`**, a lemma, [line 699](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L699).

> `R^φ_{θθφ} = f - 1` for a static spherically symmetric metric.

```lean
lemma riemann_phitheta_thetaphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 2) (Sum.inr 1) (Sum.inr 1) (Sum.inr 2) =
      S.metricFn (radius x) - 1
```

## R. The component `R^θ_{φφθ}`

> Antisymmetry in the last pair turns `R^θ_{φθφ} = (1 - f) sin²θ` into `(f - 1) sin²θ`.

**`GeneralRelativity.Metrics.Spherical.riemann_thetaphi_phitheta`**, a lemma, [line 718](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean#L718).

> `R^θ_{φφθ} = (f - 1) sin²θ` for a static spherically symmetric metric.

```lean
lemma riemann_thetaphi_phitheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).riemannComp x (Sum.inr 1) (Sum.inr 2) (Sum.inr 2) (Sum.inr 1) =
      (S.metricFn (radius x) - 1) * Real.sin (polar x) ^ 2
```

## Depends on

- [Coordinate Riemann curvature](../part-01/coordinatemetric-riemann.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Derivatives of the static spherical Christoffel symbols](metrics-spherical-christoffelderiv.md)
- [The Christoffel table of a static spherically symmetric metric](metrics-spherical-tables.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RiemannCurv.lean)
