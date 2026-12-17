---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.schwarzschild, GeneralRelativity.Metrics.Spherical.schwarzschild_metricFn, GeneralRelativity.Metrics.Spherical.schwarzschild_hasDerivAt, GeneralRelativity.Metrics.Spherical.schwarzschild_differentiableAt, GeneralRelativity.Metrics.Spherical.schwarzschild_deriv, GeneralRelativity.Metrics.Spherical.schwarzschild_deriv_differentiableAt, GeneralRelativity.Metrics.Spherical.schwarzschild_eventually_differentiableAt, GeneralRelativity.Metrics.Spherical.schwarzschild_ricciComp_eq_zero
statement: formalized
proof: formalized
---

# The Schwarzschild metric in the static spherical chart

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Schwarzschild`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean): 13 declarations, 13 with a docstring.

> The Schwarzschild profile `f(r) = 1 - 2M/r` as a member of the chart, with the derivatives that the
> curvature lemmas ask for and the vanishing of its off-diagonal components.

## i. Overview

> The chart of `Metrics/Spherical/Basic.lean` describes every metric of the form
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²` by its radial metric function `f`. The Schwarzschild
> spacetime is the case `f(r) = 1 - 2M/r`, with `M` the mass, and it is the metric every computation
> of the chart is checked against.
>
> The curvature lemmas of the chart take the differentiability of `f` and of `deriv f` at the radius
> as hypotheses, so a caller of those lemmas has to identify `deriv f` as a function before it can use
> them. Section B does that once, for the Schwarzschild profile: it records the derivative
> `f' = 2M/r²` and the differentiability of both `f` and `f'` away from the horizon. Section C then
> applies the off-diagonal vanishing of `Metrics/Spherical/RicciCurv.lean` and
> `Metrics/Spherical/EinsteinCurv.lean` to the Schwarzschild metric, and Section D records one
> regular point, so that the hypotheses of those statements are visibly satisfiable.
>
> The horizon `r = 2M` is excluded automatically, since `regular` asks for `f(r) ≠ 0`.

## ii. Key results

> - `Metrics.Spherical.schwarzschild` : the profile `f(r) = 1 - 2M/r`.
> - `Metrics.Spherical.schwarzschild_deriv` : `f' = 2M/r²` away from the horizon.
> - `Metrics.Spherical.schwarzschild_deriv_differentiableAt` : `f'` is differentiable away from the
>   horizon.
> - `Metrics.Spherical.schwarzschild_ricciComp_eq_zero` : `Ric_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.schwarzschild_einsteinComp_eq_zero` : `G_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.schwarzschild_pointAt_mem_regular` : the point `r = 4M`, `θ = π/2` is regular.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 31 (Sec. 31.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The metric

> The mass enters only through `2M/r`, so the horizon `r = 2M` is where the profile vanishes and the
> chart of `regular` points ends.

**`GeneralRelativity.Metrics.Spherical.schwarzschild`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L82).

> The Schwarzschild metric `ds² = -(1 - 2M/r) dt² + (1 - 2M/r)⁻¹ dr² + r² dΩ²`, as the member
> of the static spherical chart with radial metric function `f(r) = 1 - 2M/r`.

```lean
noncomputable def schwarzschild (M : ℝ) : StaticSphericalMetric
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_metricFn`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L86).

> The radial metric function of the Schwarzschild metric, written as `1 - 2 M r⁻¹`.

```lean
lemma schwarzschild_metricFn (M : ℝ) :
    (schwarzschild M).metricFn = fun r : ℝ => 1 - 2 * M * r⁻¹
```

## B. Derivatives of the radial metric function

> The curvature lemmas ask for `f`, `f'` and the differentiability of both at the radius. The profile
> is a rational function away from `r = 0`, so all three follow from `r ≠ 0` alone.

**`GeneralRelativity.Metrics.Spherical.schwarzschild_hasDerivAt`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L101).

> The Schwarzschild profile has derivative `f' = 2M/r²` away from the horizon.

```lean
lemma schwarzschild_hasDerivAt (M : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (schwarzschild M).metricFn (2 * M / r ^ 2) r
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_differentiableAt`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L113).

> The Schwarzschild profile is differentiable away from the horizon.

```lean
lemma schwarzschild_differentiableAt (M : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (schwarzschild M).metricFn r
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_deriv`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L119).

> The derivative of the Schwarzschild profile is `f' = 2M/r²` away from the horizon, so callers
> of the curvature lemmas need not identify `deriv` themselves.

```lean
lemma schwarzschild_deriv (M : ℝ) {r : ℝ} (hr : r ≠ 0) :
    deriv (schwarzschild M).metricFn r = 2 * M / r ^ 2
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_deriv_differentiableAt`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L125).

> The derivative of the Schwarzschild profile is differentiable away from the horizon: this is
> the `hf'` hypothesis of the curvature lemmas, discharged for the profile.

```lean
lemma schwarzschild_deriv_differentiableAt (M : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (deriv (schwarzschild M).metricFn) r
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_eventually_differentiableAt`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L136).

> The Schwarzschild profile is differentiable on a neighbourhood of every point away from the
> horizon.

```lean
lemma schwarzschild_eventually_differentiableAt (M : ℝ) {r : ℝ} (hr : r ≠ 0) :
    ∀ᶠ s in nhds r, DifferentiableAt ℝ (schwarzschild M).metricFn s
```

## C. The off-diagonal components

> The chart is diagonal for every profile, so the vanishing of
> `Metrics.Spherical.ricciComp_eq_zero_of_ne` and of
> `Metrics.Spherical.einsteinComp_eq_zero_of_ne` needs nothing of the Schwarzschild profile beyond
> the differentiability of Section B.

**`GeneralRelativity.Metrics.Spherical.schwarzschild_ricciComp_eq_zero`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L153).

> The off-diagonal Ricci components of the Schwarzschild metric vanish.

```lean
lemma schwarzschild_ricciComp_eq_zero (M : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (schwarzschild M)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (schwarzschild M)).ricciComp x σ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_einsteinComp_eq_zero`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L163).

> The off-diagonal Einstein components of the Schwarzschild metric vanish.

```lean
lemma schwarzschild_einsteinComp_eq_zero (M : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (schwarzschild M)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (schwarzschild M)).einsteinComp x σ ν = 0
```

## D. A regular point

> Section C is vacuous unless the regular chart is inhabited, so the point `r = 4M`, `θ = π/2` is
> recorded. There the profile is `1/2`, away from the horizon.

**`GeneralRelativity.Metrics.Spherical.pointAt`**, a def, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L182).

> The chart point with time `0`, radius `r`, polar angle `θ` and azimuth `0`.

```lean
def pointAt (r θ : ℝ) : SpaceTime 3
```

**`GeneralRelativity.Metrics.Spherical.radius_pointAt`**, a lemma, [line 187](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L187).

> The radial coordinate of `pointAt r θ` is `r`.

```lean
lemma radius_pointAt (r θ : ℝ) : radius (pointAt r θ) = r
```

**`GeneralRelativity.Metrics.Spherical.polar_pointAt`**, a lemma, [line 192](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L192).

> The polar angle of `pointAt r θ` is `θ`.

```lean
lemma polar_pointAt (r θ : ℝ) : polar (pointAt r θ) = θ
```

**`GeneralRelativity.Metrics.Spherical.schwarzschild_pointAt_mem_regular`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean#L197).

> At `r = 4M` and `θ = π/2` the Schwarzschild chart is regular, so the off-diagonal statements of
> Section C are not vacuous.

```lean
lemma schwarzschild_pointAt_mem_regular (M : ℝ) (hM : M ≠ 0) :
    pointAt (4 * M) (Real.pi / 2) ∈ regular (schwarzschild M)
```

## Depends on

- [Einstein tensor of a coordinate metric](../part-01/coordinatemetric-einstein.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Einstein tensor of the static spherical metric](metrics-spherical-einsteincurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean)
