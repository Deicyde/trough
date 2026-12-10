---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.StaticSphericalMetric, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.radius, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.polar, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.spatialDiag, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.spatialDiagInv, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.regular
statement: formalized
proof: formalized
---

# Static spherically symmetric metrics

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Basic`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean): 25 declarations, 17 with a docstring.

> The static spherically symmetric metric `diag(-f(r), f(r)⁻¹, r², r² sin²θ)` as a coordinate metric.

## i. Overview

> A static spherically symmetric spacetime in coordinates `(t, r, θ, φ)` is determined by a single
> radial metric function `f(r) = S.metricFn r`, with line element
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dθ² + r² sin²θ dφ²`, so the two radial components satisfy
> `g_tt g_rr = -1`. The metric is nondegenerate away from the origin `r = 0`, the horizons where
> `f(r) = 0`, and the polar axis where `sin θ = 0`; that open chart is `S.regular`.
>
> On that chart `S.toCoordinateMetric` packages the components as a `CoordinateMetric 3`, so every
> curvature operator of `CoordinateMetric/{Christoffel,Riemann,Ricci,Einstein}.lean` applies to this
> family. The Schwarzschild, Schwarzschild–de Sitter and Reissner–Nordström metrics are its instances
> at particular `f`.

## ii. Key results

> - `StaticSphericalMetric` : a static spherically symmetric metric, parameterized by `metricFn`.
> - `StaticSphericalMetric.gComp`, `StaticSphericalMetric.ginvComp` : the covariant components
>   `diag(-f, f⁻¹, r², r² sin²θ)` and contravariant components `diag(-f⁻¹, f, r⁻², r⁻² sin⁻²θ)`.
> - `StaticSphericalMetric.regular` : the chart `r ≠ 0`, `f(r) ≠ 0`, `sin θ ≠ 0` on which the metric
>   is nondegenerate, and `StaticSphericalMetric.eventually_regular`, which shows that a regular
>   point has a regular neighbourhood.
> - `StaticSphericalMetric.gComp_symm`, `StaticSphericalMetric.sum_gComp_mul_ginvComp` : component
>   symmetry and the Kronecker-delta contraction on the regular chart.
> - `StaticSphericalMetric.toCoordinateMetric` : the metric as a `CoordinateMetric 3` on `regular`,
>   with `StaticSphericalMetric.toCoordinateMetric_gComp` and
>   `StaticSphericalMetric.toCoordinateMetric_ginvComp` reading back the components.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 23 (Sec. 23.2).
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 13.
>   [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The metric and its inverse components

> The chart carries the radial coordinate in slot `1` and the polar angle in slot `2` of
> `SpaceTime 3 = Fin 1 ⊕ Fin 3`, namely through `Sum.inr 0` and `Sum.inr 1`, and the time coordinate
> is the single slot `Sum.inl 0`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric`**, a structure, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L82).

> A static spherically symmetric four-dimensional metric determined by a single radial metric
> function `f(r)`: the ansatz `g_tt = -f(r)`, `g_rr = f(r)⁻¹`, `g_{θθ} = r²`, `g_{φφ} = r² sin²θ`,
> which automatically satisfies `g_tt g_rr = -1`.

```lean
structure StaticSphericalMetric where
  /-- The radial metric function `f(r)` entering `g_tt = -f(r)` and `g_rr = f(r)⁻¹`. -/
  metricFn : ℝ → ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.radius`**, a def, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L89).

> The radial coordinate `r` of a chart point.

```lean
noncomputable def radius (x : SpaceTime 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.polar`**, a def, [line 92](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L92).

> The polar angle `θ` of a chart point.

```lean
noncomputable def polar (x : SpaceTime 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.spatialDiag`**, a def, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L95).

> Spatial diagonal entries `(f(r)⁻¹, r², r² sin²θ)` of the covariant metric.

```lean
noncomputable def spatialDiag (S : StaticSphericalMetric) (x : SpaceTime 3) : Fin 3 → ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.spatialDiagInv`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L99).

> Spatial diagonal entries `(f(r), r⁻², (r sin θ)⁻²)` of the inverse metric.

```lean
noncomputable def spatialDiagInv (S : StaticSphericalMetric) (x : SpaceTime 3) : Fin 3 → ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L103).

> Covariant metric component `g_{μν}` of the ansatz `diag(-f(r), f(r)⁻¹, r², r² sin²θ)`.

```lean
noncomputable def gComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L110).

> Contravariant metric component `g^{μν}` of the inverse ansatz
> `diag(-f(r)⁻¹, f(r), r⁻², r⁻² sin⁻²θ)`.

```lean
noncomputable def ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.regular`**, a def, [line 118](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L118).

> The regular chart of a static spherically symmetric metric: `r ≠ 0`, `f(r) ≠ 0` and
> `sin θ ≠ 0`, where both the metric and its inverse are defined and nondegenerate.

```lean
def regular (S : StaticSphericalMetric) : Set (SpaceTime 3)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.eventually_regular`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L122).

> The chart of regular points is open: regularity persists on a neighbourhood.

```lean
lemma eventually_regular (S : StaticSphericalMetric) {x : SpaceTime 3} (hx : x ∈ S.regular)
    (hcont : ContinuousAt S.metricFn (radius x)) :
    ∀ᶠ y in nhds x, y ∈ S.regular
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_tt`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L134).

```lean
lemma gComp_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (i : Fin 1) :
    S.gComp x (Sum.inl i) (Sum.inl i) = -(S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_rr`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L139).

```lean
lemma gComp_rr (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.gComp x (Sum.inr 0) (Sum.inr 0) = (S.metricFn (radius x))⁻¹
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_thetatheta`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L144).

```lean
lemma gComp_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.gComp x (Sum.inr 1) (Sum.inr 1) = (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_phiphi`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L149).

```lean
lemma gComp_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.gComp x (Sum.inr 2) (Sum.inr 2) =
      (radius x) ^ 2 * Real.sin (polar x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp_tt`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L155).

```lean
lemma ginvComp_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (i : Fin 1) :
    S.ginvComp x (Sum.inl i) (Sum.inl i) = -(S.metricFn (radius x))⁻¹
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp_rr`**, a lemma, [line 160](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L160).

```lean
lemma ginvComp_rr (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.ginvComp x (Sum.inr 0) (Sum.inr 0) = S.metricFn (radius x)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp_thetatheta`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L165).

```lean
lemma ginvComp_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.ginvComp x (Sum.inr 1) (Sum.inr 1) = ((radius x) ^ 2)⁻¹
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp_phiphi`**, a lemma, [line 170](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L170).

```lean
lemma ginvComp_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.ginvComp x (Sum.inr 2) (Sum.inr 2) =
      ((radius x) ^ 2 * Real.sin (polar x) ^ 2)⁻¹
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_off`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L177).

> Off-diagonal metric components vanish, so the metric is diagonal.

```lean
lemma gComp_off (S : StaticSphericalMetric) (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3}
    (h : μ ≠ ν) : S.gComp x μ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.ginvComp_off`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L183).

> Off-diagonal inverse metric components vanish, so the inverse metric is diagonal.

```lean
lemma ginvComp_off (S : StaticSphericalMetric) (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3}
    (h : μ ≠ ν) : S.ginvComp x μ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.gComp_symm`**, a lemma, [line 188](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L188).

> The static spherically symmetric metric components are symmetric, `g_{μν} = g_{νμ}`.

```lean
lemma gComp_symm (S : StaticSphericalMetric) (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    S.gComp x μ ν = S.gComp x ν μ
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.sum_gComp_mul_ginvComp`**, a lemma, [line 196](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L196).

> On the regular chart the metric and its inverse contract to the Kronecker delta,
> `∑ ρ, g_{μρ} g^{ρν} = δ_μ^ν`.

```lean
lemma sum_gComp_mul_ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ S.regular) (μ ν : Fin 1 ⊕ Fin 3) :
    (∑ ρ : Fin 1 ⊕ Fin 3, S.gComp x μ ρ * S.ginvComp x ρ ν) =
      if μ = ν then 1 else 0
```

## B. The coordinate metric on the regular chart

> Both component functions are fed to `CoordinateMetric.ofComponents`, which returns the metric
> together with the certified chart and inverse on it.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.toCoordinateMetric`**, a def, [line 239](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L239).

> The static spherically symmetric metric as a `CoordinateMetric 3` on its regular chart.

```lean
noncomputable def toCoordinateMetric (S : StaticSphericalMetric) : CoordinateMetric 3
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.toCoordinateMetric_domain`**, a lemma, [line 245](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L245).

> The regular chart of the packaged coordinate metric is `S.regular`.

```lean
lemma toCoordinateMetric_domain (S : StaticSphericalMetric) :
    S.toCoordinateMetric.domain = S.regular
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.toCoordinateMetric_gComp`**, a lemma, [line 250](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L250).

> The covariant components of the packaged coordinate metric are `S.gComp`.

```lean
lemma toCoordinateMetric_gComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : S.toCoordinateMetric.gComp x μ ν = S.gComp x μ ν
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.toCoordinateMetric_ginvComp`**, a lemma, [line 256](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L256).

> The contravariant components of the packaged coordinate metric are `S.ginvComp`.

```lean
lemma toCoordinateMetric_ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : S.toCoordinateMetric.ginvComp x μ ν = S.ginvComp x μ ν
```

## Depends on

- [Coordinate metric fields](coordinatemetric-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean)
