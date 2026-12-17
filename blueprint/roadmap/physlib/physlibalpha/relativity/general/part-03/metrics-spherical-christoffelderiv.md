---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.eventual_christoffel_ttr, GeneralRelativity.Metrics.Spherical.eventual_christoffel_rtt, GeneralRelativity.Metrics.Spherical.eventual_christoffel_rrr, GeneralRelativity.Metrics.Spherical.deriv_christoffel_ttr, GeneralRelativity.Metrics.Spherical.deriv_christoffel_rtt, GeneralRelativity.Metrics.Spherical.deriv_christoffel_rrr, GeneralRelativity.Metrics.Spherical.deriv_comp_polar, GeneralRelativity.Metrics.Spherical.eventual_christoffel_rthetatheta
statement: formalized
proof: formalized
---

# Derivatives of the static spherical Christoffel symbols

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.ChristoffelDeriv`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean): 19 declarations, 19 with a docstring.

> The partial derivatives `∂_r Γ^k_{ij}` and `∂_θ Γ^k_{ij}` that the Riemann components contain.

## i. Overview

> The Riemann tensor of a coordinate metric is built from the Christoffel symbols and their
> coordinate derivatives, so the curvature of a static spherically symmetric spacetime needs
> `∂_μ Γ^k_{ij}`. Each symbol of `Metrics/Spherical/Christoffel.lean` is a function of the radial
> coordinate, or of the polar angle alone, and this module differentiates them: on a neighbourhood of
> a regular point the computed Christoffel symbols agree with their closed-form values
> (`eventual_christoffel_*`), and the chain rules `deriv_comp_radius` and `deriv_comp_polar` turn the
> spacetime derivative into the ordinary derivative of the profile. `Γ^r_{φφ}` depends on both
> coordinates and uses the product rule.

## ii. Key results

> - `Metrics.Spherical.eventual_christoffel_*` : each computed symbol agrees with its profile
>   near a regular point.
> - `Metrics.Spherical.deriv_comp_radius`, `_polar` : the chain rules `∂_μ (ψ ∘ r) = ψ' δ_{μr}`
>   and `∂_μ (ψ ∘ θ) = ψ' δ_{μθ}`.
> - `Metrics.Spherical.deriv_christoffel_*` : the radial derivatives `∂_r` of the seven symbols
>   with a radial profile and the polar derivatives `∂_θ` of `Γ^θ_{φφ}` and `Γ^φ_{θφ}`, together
>   with the mixed radial-polar derivative `∂_μ Γ^r_{φφ}`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 (Sec. 8.4).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=66). [ref: Carroll1997]

## A. Derivatives of the Christoffel symbols

> Each symbol is replaced by its closed-form profile on a neighbourhood, and the chain rule then
> gives the derivative in terms of `f`, `f'` and `f''` through the derivative of the profile.

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_ttr`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L71).

> Near a regular point, `Γ^t_{tr}` is the profile `f'/(2f)`.

```lean
lemma eventual_christoffel_ttr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inl 0) (Sum.inl 0) (Sum.inr 0))
      =ᶠ[nhds x] fun y => deriv S.metricFn (radius y) / (2 * S.metricFn (radius y))
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_rtt`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L81).

> Near a regular point, `Γ^r_{tt}` is the profile `f f'/2`.

```lean
lemma eventual_christoffel_rtt (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inl 0) (Sum.inl 0))
      =ᶠ[nhds x] fun y => S.metricFn (radius y) * deriv S.metricFn (radius y) / 2
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_rrr`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L91).

> Near a regular point, `Γ^r_{rr}` is the profile `-f'/(2f)`.

```lean
lemma eventual_christoffel_rrr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 0) (Sum.inr 0))
      =ᶠ[nhds x] fun y => -(deriv S.metricFn (radius y)) / (2 * S.metricFn (radius y))
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_ttr`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L101).

> The radial derivative of `Γ^t_{tr}` is the derivative of its profile `f'/(2f)`.

```lean
lemma deriv_christoffel_ttr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inl 0) (Sum.inl 0) (Sum.inr 0)) x =
      deriv (fun s : ℝ => deriv S.metricFn s / (2 * S.metricFn s)) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_rtt`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L115).

> The radial derivative of `Γ^r_{tt}` is the derivative of its profile `f f'/2`.

```lean
lemma deriv_christoffel_rtt (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x))
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inl 0) (Sum.inl 0)) x =
      deriv (fun s : ℝ => S.metricFn s * deriv S.metricFn s / 2) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_rrr`**, a lemma, [line 131](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L131).

> The radial derivative of `Γ^r_{rr}` is the derivative of its profile `-f'/(2f)`.

```lean
lemma deriv_christoffel_rrr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 0) (Sum.inr 0)) x =
      deriv (fun s : ℝ => -(deriv S.metricFn s) / (2 * S.metricFn s)) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_comp_polar`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L146).

> Chain rule for a profile of the polar angle: `∂_μ (ψ ∘ θ) = ψ'(θ)` in the polar slot and zero
> otherwise.

```lean
lemma deriv_comp_polar (ψ : ℝ → ℝ) (x : SpaceTime 3)
    (hψ : DifferentiableAt ℝ ψ (polar x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => ψ (polar y)) x = deriv ψ (polar x) * (if μ = Sum.inr 1 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_rthetatheta`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L154).

> Near a regular point, `Γ^r_{θθ}` is the profile `-r f`.

```lean
lemma eventual_christoffel_rthetatheta (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 1) (Sum.inr 1))
      =ᶠ[nhds x] fun y => -(radius y * S.metricFn (radius y))
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_rphiphi`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L162).

> Near a regular point, `Γ^r_{φφ}` is the profile `-r f sin²θ`.

```lean
lemma eventual_christoffel_rphiphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 2) (Sum.inr 2))
      =ᶠ[nhds x] fun y => -(radius y * S.metricFn (radius y)) * Real.sin (polar y) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_thetathetar`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L174).

> Near a regular point, `Γ^θ_{rθ}` is the profile `1/r`.

```lean
lemma eventual_christoffel_thetathetar (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 1) (Sum.inr 0) (Sum.inr 1))
      =ᶠ[nhds x] fun y => 1 / radius y
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_thetaphiphi`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L182).

> Near a regular point, `Γ^θ_{φφ}` is the profile `-sin θ cos θ`.

```lean
lemma eventual_christoffel_thetaphiphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 1) (Sum.inr 2) (Sum.inr 2))
      =ᶠ[nhds x] fun y => -(Real.sin (polar y) * Real.cos (polar y))
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_phiphir`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L190).

> Near a regular point, `Γ^φ_{rφ}` is the profile `1/r`.

```lean
lemma eventual_christoffel_phiphir (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 2) (Sum.inr 0) (Sum.inr 2))
      =ᶠ[nhds x] fun y => 1 / radius y
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_phiphitheta`**, a lemma, [line 198](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L198).

> Near a regular point, `Γ^φ_{θφ}` is the profile `cos θ / sin θ`.

```lean
lemma eventual_christoffel_phiphitheta (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 2) (Sum.inr 1) (Sum.inr 2))
      =ᶠ[nhds x] fun y => Real.cos (polar y) / Real.sin (polar y)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_rthetatheta`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L206).

> Radial derivative of `Γ^r_{θθ}`, from the profile `-r f`.

```lean
lemma deriv_christoffel_rthetatheta (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 1) (Sum.inr 1)) x =
      deriv (fun s : ℝ => -(s * S.metricFn s)) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_thetathetar`**, a lemma, [line 219](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L219).

> Radial derivative of `Γ^θ_{rθ}`, from the profile `1/r`.

```lean
lemma deriv_christoffel_thetathetar (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 1) (Sum.inr 0) (Sum.inr 1)) x =
      deriv (fun s : ℝ => 1 / s) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_phiphir`**, a lemma, [line 231](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L231).

> Radial derivative of `Γ^φ_{rφ}`, from the profile `1/r`.

```lean
lemma deriv_christoffel_phiphir (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    ∂_ (Sum.inr 0) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 2) (Sum.inr 0) (Sum.inr 2)) x =
      deriv (fun s : ℝ => 1 / s) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_thetaphiphi`**, a lemma, [line 243](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L243).

> Polar derivative of `Γ^θ_{φφ}`, from the profile `-sin θ cos θ`.

```lean
lemma deriv_christoffel_thetaphiphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    ∂_ (Sum.inr 1) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 1) (Sum.inr 2) (Sum.inr 2)) x =
      deriv (fun s : ℝ => -(Real.sin s * Real.cos s)) (polar x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_phiphitheta`**, a lemma, [line 255](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L255).

> Polar derivative of `Γ^φ_{θφ}`, from the profile `cos θ / sin θ`.

```lean
lemma deriv_christoffel_phiphitheta (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x)) :
    ∂_ (Sum.inr 1) (fun y =>
        (toCoordinateMetric S).christoffel y (Sum.inr 2) (Sum.inr 1) (Sum.inr 2)) x =
      deriv (fun s : ℝ => Real.cos s / Real.sin s) (polar x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_rphiphi`**, a lemma, [line 267](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean#L267).

> Derivative of `Γ^r_{φφ}`, from the profile `-r f sin²θ`: radial and polar parts.

```lean
lemma deriv_christoffel_rphiphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 2) (Sum.inr 2)) x =
      deriv (fun s : ℝ => -(s * S.metricFn s)) (radius x) * Real.sin (polar x) ^ 2 *
          (if μ = Sum.inr 0 then 1 else 0) +
        -(radius x * S.metricFn (radius x)) *
          deriv (fun s : ℝ => Real.sin s ^ 2) (polar x) * (if μ = Sum.inr 1 then 1 else 0)
```

## Depends on

- [Coordinate Christoffel symbols](../part-01/coordinatemetric-christoffel.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Christoffel symbols of a static spherically symmetric metric](metrics-spherical-christoffel.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ChristoffelDeriv.lean)
