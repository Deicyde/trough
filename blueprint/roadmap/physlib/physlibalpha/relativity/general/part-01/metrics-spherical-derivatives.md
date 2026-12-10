---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.radius_deriv, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.polar_deriv, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_radius, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_polar, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_sin_polar_sq, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_radius_sq, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_sin_sq, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_radius_sq_sin_sq
statement: formalized
proof: formalized
---

# Coordinate derivatives of a static spherically symmetric metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Derivatives`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean): 18 declarations, 18 with a docstring.

> The coordinate partial derivatives `∂_μ g_{ab}` of the static spherically symmetric metric.

## i. Overview

> The Levi-Civita Christoffel symbols of a coordinate metric are built from the partial derivatives
> `∂_μ g_{ab}` of its covariant components, so the connection and curvature of a static spherically
> symmetric spacetime are read off from how `diag(-f(r), f(r)⁻¹, r², r² sin²θ)` varies along the
> chart. This module computes those derivatives for `StaticSphericalMetric`: the components depend on
> the chart only through the radial coordinate `r` and the polar angle `θ`, so each partial
> derivative is a multiple of the Kronecker deltas `δ_{μr}` and `δ_{μθ}`, and it vanishes on the
> off-diagonal components. The tools are the chain rule `deriv_comp_coord` for a function of a single
> coordinate, its consequences `deriv_radius_sq` and `deriv_sin_sq` for the two profiles that occur,
> the product rule `deriv_mul_at`, and linearity `deriv_neg_at`.

## ii. Key results

> - `StaticSphericalMetric.radius_deriv`, `StaticSphericalMetric.polar_deriv` : derivatives of the
>   radial and polar chart coordinates.
> - `StaticSphericalMetric.deriv_radius_sq`, `StaticSphericalMetric.deriv_sin_sq` : derivatives of
>   the two profiles `r²` and `sin²θ` that the angular metric components contain, and
>   `StaticSphericalMetric.deriv_radius_sq_sin_sq` for their product.
> - `StaticSphericalMetric.deriv_comp_radius` : the chain rule `∂_μ (ψ ∘ r) = ψ'(r) δ_{μr}` along a
>   profile of the radius.
> - `StaticSphericalMetric.deriv_neg_metricFn_radius`, `_inv_metricFn_radius` : derivatives of the
>   two radial profiles `-f ∘ r` and `f⁻¹ ∘ r` of the `tt` and `rr` components.
> - `StaticSphericalMetric.deriv_gComp_tt`, `_rr`, `_thetatheta`, `_phiphi`, `_off` : the complete
>   partial-derivative table of the covariant metric components, with
>   `StaticSphericalMetric.deriv_gComp_phiphi_radial` and `_polar` the two cases of the `φφ` one.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 (Sec. 8.4).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=66). [ref: Carroll1997]

## A. Derivatives of the radial and angular profiles

> Every component of a static spherically symmetric metric depends on the chart only through the
> coordinates `r` and `θ`, so its spacetime derivative is the ordinary derivative of a profile times
> the Kronecker delta of the differentiated slot. The profile derivatives itself come from the chain
> rule `SpaceTime.deriv_comp_coord`.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.radius_deriv`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L82).

> The radial coordinate `r` varies only in its own slot.

```lean
lemma radius_deriv (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => radius y) x = if μ = Sum.inr 0 then 1 else 0
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.polar_deriv`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L89).

> The polar coordinate `θ` varies only in its own slot.

```lean
lemma polar_deriv (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => polar y) x = if μ = Sum.inr 1 then 1 else 0
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_radius`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L96).

> The radius is differentiable everywhere.

```lean
lemma differentiable_radius (x : SpaceTime 3) : DifferentiableAt ℝ (fun y => radius y) x
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_polar`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L102).

> The polar angle is differentiable everywhere.

```lean
lemma differentiable_polar (x : SpaceTime 3) : DifferentiableAt ℝ (fun y => polar y) x
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.differentiable_sin_polar_sq`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L108).

> The squared sine of the polar angle is differentiable everywhere.

```lean
lemma differentiable_sin_polar_sq (x : SpaceTime 3) :
    DifferentiableAt ℝ (fun y => Real.sin (polar y) ^ 2) x
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_radius_sq`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L113).

> The squared radius `r²` has radial derivative `2r`.

```lean
lemma deriv_radius_sq (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => radius y ^ 2) x = (2 * radius x) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_sin_sq`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L123).

> The squared sine of the polar angle has polar derivative `2 sin θ cos θ`.

```lean
lemma deriv_sin_sq (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => Real.sin (polar y) ^ 2) x =
      (2 * Real.sin (polar x) * Real.cos (polar x)) * (if μ = Sum.inr 1 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_radius_sq_sin_sq`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L139).

> The `φφ` profile `r² sin²θ` has radial derivative `2r sin²θ` and polar derivative
> `2 r² sin θ cos θ`.

```lean
lemma deriv_radius_sq_sin_sq (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => radius y ^ 2 * Real.sin (polar y) ^ 2) x =
      (2 * radius x * Real.sin (polar x) ^ 2) * (if μ = Sum.inr 0 then 1 else 0) +
        (radius x ^ 2 * (2 * Real.sin (polar x) * Real.cos (polar x))) *
          (if μ = Sum.inr 1 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_comp_radius`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L152).

> Chain rule for a profile of the radius: `∂_μ (ψ ∘ r) = ψ'(r)` in the radial slot and zero
> otherwise.

```lean
lemma deriv_comp_radius (ψ : ℝ → ℝ) (x : SpaceTime 3)
    (hψ : DifferentiableAt ℝ ψ (radius x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => ψ (radius y)) x = deriv ψ (radius x) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_neg_metricFn_radius`**, a lemma, [line 160](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L160).

> Spacetime derivative of the `g_tt` profile `-f ∘ r`.

```lean
lemma deriv_neg_metricFn_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => -S.metricFn (radius y)) x =
      -(deriv S.metricFn (radius x) * (if μ = Sum.inr 0 then 1 else 0))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_inv_metricFn_radius`**, a lemma, [line 173](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L173).

> Spacetime derivative of the `g_rr` profile `f⁻¹ ∘ r`.

```lean
lemma deriv_inv_metricFn_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => (S.metricFn (radius y))⁻¹) x =
      deriv (fun s : ℝ => (S.metricFn s)⁻¹) (radius x) *
        (if μ = Sum.inr 0 then 1 else 0)
```

## B. Derivatives of the metric components

> The metric is diagonal, so the off-diagonal components have vanishing derivative, and the four
> diagonal components differentiate to the multiples of `δ_{μr}` and `δ_{μθ}` computed here.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_off`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L191).

> Off-diagonal metric components are identically zero, so all their derivatives vanish.

```lean
lemma deriv_gComp_off (S : StaticSphericalMetric) (x : SpaceTime 3)
    {a b : Fin 1 ⊕ Fin 3} (h : a ≠ b) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => S.gComp y a b) x = 0
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_tt`**, a lemma, [line 201](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L201).

> The `tt` component `-f(r)` has radial derivative `-f'(r)`.

```lean
lemma deriv_gComp_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (i : Fin 1)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => S.gComp y (Sum.inl i) (Sum.inl i)) x =
      -(deriv S.metricFn (radius x)) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_rr`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L213).

> The `rr` component `f(r)⁻¹` has radial derivative `(f⁻¹)'`.

```lean
lemma deriv_gComp_rr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => S.gComp y (Sum.inr 0) (Sum.inr 0)) x =
      deriv (fun s : ℝ => (S.metricFn s)⁻¹) (radius x) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_thetatheta`**, a lemma, [line 233](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L233).

> The `θθ` component `r²` has radial derivative `2r`.

```lean
lemma deriv_gComp_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => S.gComp y (Sum.inr 1) (Sum.inr 1)) x =
      (2 * radius x) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_phiphi`**, a lemma, [line 246](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L246).

> The `φφ` component `r² sin²θ` has radial derivative `2r sin²θ` and polar derivative
> `2 r² sin θ cos θ`.

```lean
lemma deriv_gComp_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3)
    (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => S.gComp y (Sum.inr 2) (Sum.inr 2)) x =
      (2 * radius x * Real.sin (polar x) ^ 2) * (if μ = Sum.inr 0 then 1 else 0) +
        (radius x ^ 2 * (2 * Real.sin (polar x) * Real.cos (polar x))) *
          (if μ = Sum.inr 1 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_phiphi_radial`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L259).

> The radial derivative of `g_{φφ} = r² sin²θ` is `2r sin²θ`.

```lean
lemma deriv_gComp_phiphi_radial (S : StaticSphericalMetric) (x : SpaceTime 3) :
    ∂_ (Sum.inr 0) (fun y => S.gComp y (Sum.inr 2) (Sum.inr 2)) x =
      2 * radius x * Real.sin (polar x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_gComp_phiphi_polar`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean#L269).

> The polar derivative of `g_{φφ} = r² sin²θ` is `2r² sin θ cos θ`.

```lean
lemma deriv_gComp_phiphi_polar (S : StaticSphericalMetric) (x : SpaceTime 3) :
    ∂_ (Sum.inr 1) (fun y => S.gComp y (Sum.inr 2) (Sum.inr 2)) x =
      radius x ^ 2 * (2 * Real.sin (polar x) * Real.cos (polar x))
```

## Depends on

- [Derivatives on SpaceTime](../../../../physlib/spaceandtime/spacetime/derivatives.md)
- [Static spherically symmetric metrics](metrics-spherical-basic.md)

## Proof depends on

- [Local spacetime partial derivatives](../../../spaceandtime/spacetime/derivatives.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Derivatives.lean)
