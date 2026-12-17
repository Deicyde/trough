---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.StaticSphericalMetric, GeneralRelativity.Metrics.Spherical.radius, GeneralRelativity.Metrics.Spherical.polar, GeneralRelativity.Metrics.Spherical.spatialDiag, GeneralRelativity.Metrics.Spherical.spatialDiagInv, GeneralRelativity.Metrics.Spherical.regular, GeneralRelativity.Metrics.Spherical.components, GeneralRelativity.Metrics.Spherical.gComp
statement: formalized
proof: formalized
---

# Static spherically symmetric metrics

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Basic`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean): 26 declarations, 18 with a docstring.

> The static spherically symmetric metric `diag(-f(r), f(r)⁻¹, r², r² sin²θ)` as a coordinate metric.

## i. Overview

> A static spherically symmetric spacetime in coordinates `(t, r, θ, φ)` is determined by a single
> radial metric function `f(r) = S.metricFn r`, with line element
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dθ² + r² sin²θ dφ²`, so the two radial components satisfy
> `g_tt g_rr = -1`. The metric is nondegenerate away from the origin `r = 0`, the horizons where
> `f(r) = 0`, and the polar axis where `sin θ = 0`; that open chart is `regular S`.
>
> On that chart `toCoordinateMetric S` packages the components as a `CoordinateMetric 3`, so every
> curvature operator of `CoordinateMetric/{Christoffel,Riemann,Ricci,Einstein}.lean` applies to this
> family. The Schwarzschild, Schwarzschild–de Sitter and Reissner–Nordström metrics are its instances
> at particular `f`.

## ii. Key results

> - `StaticSphericalMetric` : a static spherically symmetric metric, parameterized by `metricFn`.
> - `Metrics.Spherical.gComp`, `Metrics.Spherical.ginvComp` : the covariant components
>   `diag(-f, f⁻¹, r², r² sin²θ)` and contravariant components `diag(-f⁻¹, f, r⁻², r⁻² sin⁻²θ)`.
> - `Metrics.Spherical.regular` : the chart `r ≠ 0`, `f(r) ≠ 0`, `sin θ ≠ 0` on which the metric
>   is nondegenerate, and `Metrics.Spherical.eventually_regular`, which shows that a regular
>   point has a regular neighbourhood.
> - `Metrics.Spherical.gComp_symm`, `Metrics.Spherical.sum_gComp_mul_ginvComp` : component
>   symmetry and the Kronecker-delta contraction on the regular chart.
> - `Metrics.Spherical.toCoordinateMetric` : the metric as a `CoordinateMetric 3` on `regular`,
>   with `Metrics.Spherical.toCoordinateMetric_gComp` and
>   `Metrics.Spherical.toCoordinateMetric_ginvComp` reading back the components.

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

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric`**, a structure, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L83).

> A static spherically symmetric four-dimensional metric determined by a single radial metric
> function `f(r)`: the ansatz `g_tt = -f(r)`, `g_rr = f(r)⁻¹`, `g_{θθ} = r²`, `g_{φφ} = r² sin²θ`,
> which automatically satisfies `g_tt g_rr = -1`.

```lean
structure StaticSphericalMetric where
  /-- The radial metric function `f(r)` entering `g_tt = -f(r)` and `g_rr = f(r)⁻¹`. -/
  metricFn : ℝ → ℝ
```

**`GeneralRelativity.Metrics.Spherical.radius`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L88).

> The radial coordinate `r` of a chart point.

```lean
noncomputable def radius (x : SpaceTime 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.polar`**, a def, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L91).

> The polar angle `θ` of a chart point.

```lean
noncomputable def polar (x : SpaceTime 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.spatialDiag`**, a def, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L94).

> Spatial diagonal entries `(f(r)⁻¹, r², r² sin²θ)` of the covariant metric.

```lean
noncomputable def spatialDiag (S : StaticSphericalMetric) (x : SpaceTime 3) : Fin 3 → ℝ
```

**`GeneralRelativity.Metrics.Spherical.spatialDiagInv`**, a def, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L98).

> Spatial diagonal entries `(f(r), r⁻², (r sin θ)⁻²)` of the inverse metric.

```lean
noncomputable def spatialDiagInv (S : StaticSphericalMetric) (x : SpaceTime 3) : Fin 3 → ℝ
```

**`GeneralRelativity.Metrics.Spherical.regular`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L103).

> The regular chart of a static spherically symmetric metric: `r ≠ 0`, `f(r) ≠ 0` and
> `sin θ ≠ 0`, where both the metric and its inverse are defined and nondegenerate.

```lean
def regular (S : StaticSphericalMetric) : Set (SpaceTime 3)
```

**`GeneralRelativity.Metrics.Spherical.components`**, a def, [line 108](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L108).

> The components of the static spherically symmetric metric as a static diagonal chart: the
> diagonal entries `-f(r)`, `f(r)⁻¹`, `r²`, `r² sin²θ`, with their reciprocals on `regular S`.

```lean
noncomputable def components (S : StaticSphericalMetric) : Metrics.StaticDiagonal
```

**`GeneralRelativity.Metrics.Spherical.gComp`**, a def, [line 143](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L143).

> Covariant metric component `g_{μν}` of the ansatz `diag(-f(r), f(r)⁻¹, r², r² sin²θ)`.

```lean
noncomputable def gComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.ginvComp`**, a def, [line 149](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L149).

> Contravariant metric component `g^{μν}` of the inverse ansatz
> `diag(-f(r)⁻¹, f(r), r⁻², r⁻² sin⁻²θ)`.

```lean
noncomputable def ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.eventually_regular`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L154).

> The chart of regular points is open: regularity persists on a neighbourhood.

```lean
lemma eventually_regular (S : StaticSphericalMetric) {x : SpaceTime 3} (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x)) :
    ∀ᶠ y in nhds x, y ∈ regular S
```

**`GeneralRelativity.Metrics.Spherical.gComp_tt`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L171).

```lean
lemma gComp_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (i : Fin 1) :
    gComp S x (Sum.inl i) (Sum.inl i) = -(S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.gComp_rr`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L176).

```lean
lemma gComp_rr (S : StaticSphericalMetric) (x : SpaceTime 3) :
    gComp S x (Sum.inr 0) (Sum.inr 0) = (S.metricFn (radius x))⁻¹
```

**`GeneralRelativity.Metrics.Spherical.gComp_thetatheta`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L181).

```lean
lemma gComp_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) :
    gComp S x (Sum.inr 1) (Sum.inr 1) = (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.gComp_phiphi`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L186).

```lean
lemma gComp_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) :
    gComp S x (Sum.inr 2) (Sum.inr 2) =
      (radius x) ^ 2 * Real.sin (polar x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.ginvComp_tt`**, a lemma, [line 192](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L192).

```lean
lemma ginvComp_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (i : Fin 1) :
    ginvComp S x (Sum.inl i) (Sum.inl i) = -(S.metricFn (radius x))⁻¹
```

**`GeneralRelativity.Metrics.Spherical.ginvComp_rr`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L197).

```lean
lemma ginvComp_rr (S : StaticSphericalMetric) (x : SpaceTime 3) :
    ginvComp S x (Sum.inr 0) (Sum.inr 0) = S.metricFn (radius x)
```

**`GeneralRelativity.Metrics.Spherical.ginvComp_thetatheta`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L202).

```lean
lemma ginvComp_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) :
    ginvComp S x (Sum.inr 1) (Sum.inr 1) = ((radius x) ^ 2)⁻¹
```

**`GeneralRelativity.Metrics.Spherical.ginvComp_phiphi`**, a lemma, [line 207](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L207).

```lean
lemma ginvComp_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) :
    ginvComp S x (Sum.inr 2) (Sum.inr 2) =
      ((radius x) ^ 2 * Real.sin (polar x) ^ 2)⁻¹
```

**`GeneralRelativity.Metrics.Spherical.gComp_off`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L214).

> Off-diagonal metric components vanish, so the metric is diagonal.

```lean
lemma gComp_off (S : StaticSphericalMetric) (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3}
    (h : μ ≠ ν) : gComp S x μ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.ginvComp_off`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L220).

> Off-diagonal inverse metric components vanish, so the inverse metric is diagonal.

```lean
lemma ginvComp_off (S : StaticSphericalMetric) (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3}
    (h : μ ≠ ν) : ginvComp S x μ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.gComp_symm`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L225).

> The static spherically symmetric metric components are symmetric, `g_{μν} = g_{νμ}`.

```lean
lemma gComp_symm (S : StaticSphericalMetric) (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    gComp S x μ ν = gComp S x ν μ
```

**`GeneralRelativity.Metrics.Spherical.sum_gComp_mul_ginvComp`**, a lemma, [line 231](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L231).

> On the regular chart the metric and its inverse contract to the Kronecker delta,
> `∑ ρ, g_{μρ} g^{ρν} = δ_μ^ν`.

```lean
lemma sum_gComp_mul_ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (μ ν : Fin 1 ⊕ Fin 3) :
    (∑ ρ : Fin 1 ⊕ Fin 3, gComp S x μ ρ * ginvComp S x ρ ν) =
      if μ = ν then 1 else 0
```

## B. The coordinate metric on the regular chart

> Both component functions are fed to `CoordinateMetric.ofComponents`, which returns the metric
> together with the certified chart and inverse on it.

**`GeneralRelativity.Metrics.Spherical.toCoordinateMetric`**, a def, [line 247](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L247).

> The static spherically symmetric metric as a `CoordinateMetric 3` on its regular chart.

```lean
noncomputable def toCoordinateMetric (S : StaticSphericalMetric) : CoordinateMetric 3
```

**`GeneralRelativity.Metrics.Spherical.toCoordinateMetric_domain`**, a lemma, [line 252](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L252).

> The regular chart of the packaged coordinate metric is `regular S`.

```lean
lemma toCoordinateMetric_domain (S : StaticSphericalMetric) :
    (toCoordinateMetric S).domain = regular S
```

**`GeneralRelativity.Metrics.Spherical.toCoordinateMetric_gComp`**, a lemma, [line 257](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L257).

> The covariant components of the packaged coordinate metric are `gComp S`.

```lean
lemma toCoordinateMetric_gComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : (toCoordinateMetric S).gComp x μ ν = gComp S x μ ν
```

**`GeneralRelativity.Metrics.Spherical.toCoordinateMetric_ginvComp`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean#L263).

> The contravariant components of the packaged coordinate metric are `ginvComp S`.

```lean
lemma toCoordinateMetric_ginvComp (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) : (toCoordinateMetric S).ginvComp x μ ν = ginvComp S x μ ν
```

## Depends on

- [The common layer of the metric charts](../part-01/metrics-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Basic.lean)
