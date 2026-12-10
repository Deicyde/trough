---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_inv_metricFn, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_ttr, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rtt, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rrr, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rthetatheta, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rphiphi, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_thetathetar, GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_thetaphiphi
statement: formalized
proof: formalized
---

# Christoffel symbols of a static spherically symmetric metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Christoffel`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean): 10 declarations, 10 with a docstring.

> The nine nonvanishing Levi-Civita Christoffel symbols of `diag(-f(r), f(r)⁻¹, r², r² sin²θ)`.

## i. Overview

> The Levi-Civita connection of the static spherically symmetric metric is diagonal in the sense that
> `Γ^k_{ij}` is nonzero only when the two lower indices agree with the metric's nonzero entries, and
> `CoordinateMetric.christoffel_diag` reduces each symbol to
> `(1/2) g^{kk} (∂_i g_{jk} + ∂_j g_{ik} - ∂_k g_{ij})` because the inverse metric is diagonal. With
> the component derivatives of `Metrics/Spherical/Derivatives.lean` this gives the nine nonvanishing
> symbols of section A, each with its closed form in its docstring, on the regular chart `r ≠ 0`,
> `f ≠ 0`, `sin θ ≠ 0`. Since the connection is symmetric in its lower indices, these nine determine
> the symbols with the lower indices interchanged.
>
> Curvature computations need the remaining fifty-five entries as well, because they enter the
> connection products of the Riemann tensor as explicit zeros. `Metrics/Spherical/Tables.lean`
> therefore records the whole table as a single closed-form function `christoffel`, and proves that
> the computed Christoffel symbols of `toCoordinateMetric` agree with it at every regular point where
> the radial metric function is differentiable, pointwise and on a neighbourhood.

## ii. Key results

> - `StaticSphericalMetric.deriv_inv_metricFn` : the derivative of `f(r)⁻¹` is `-f'/f²`.
> - `StaticSphericalMetric.christoffel_ttr`, `_rtt`, `_rrr` : the radial symbols `Γ^t_{tr}`,
>   `Γ^r_{tt}` and `Γ^r_{rr}`.
> - `StaticSphericalMetric.christoffel_rthetatheta`, `_rphiphi` : the angular `Γ^r_{θθ}` and
>   `Γ^r_{φφ}`.
> - `StaticSphericalMetric.christoffel_thetathetar`, `_thetaphiphi` : the `Γ^θ_{rθ}` and
>   `Γ^θ_{φφ}`.
> - `StaticSphericalMetric.christoffel_phiphir`, `_phiphitheta` : the `Γ^φ_{rφ}` and `Γ^φ_{θφ}`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 23 (Sec. 23.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The nine nonvanishing symbols

> Every symbol is the diagonal reduction of the Christoffel formula, followed by the component
> derivatives of `Metrics/Spherical/Derivatives.lean` and the diagonal entries of the inverse metric.

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.deriv_inv_metricFn`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L81).

> The derivative of `f(r)⁻¹` is `-f'/f²`.

```lean
lemma deriv_inv_metricFn (S : StaticSphericalMetric) {x : SpaceTime 3}
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    deriv (fun s : ℝ => (S.metricFn s)⁻¹) (radius x) =
      -(deriv S.metricFn (radius x)) / (S.metricFn (radius x)) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_ttr`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L88).

> `Γ^t_{tr} = f'/(2f)`.

```lean
lemma christoffel_ttr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) :
    S.toCoordinateMetric.christoffel x (Sum.inl 0) (Sum.inl 0) (Sum.inr 0) =
      deriv S.metricFn (radius x) / (2 * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rtt`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L105).

> `Γ^r_{tt} = f f'/2`.

```lean
lemma christoffel_rtt (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) :
    S.toCoordinateMetric.christoffel x (Sum.inr 0) (Sum.inl 0) (Sum.inl 0) =
      S.metricFn (radius x) * deriv S.metricFn (radius x) / 2
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rrr`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L121).

> `Γ^r_{rr} = -f'/(2f)`.

```lean
lemma christoffel_rrr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) :
    S.toCoordinateMetric.christoffel x (Sum.inr 0) (Sum.inr 0) (Sum.inr 0) =
      -(deriv S.metricFn (radius x)) / (2 * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rthetatheta`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L137).

> `Γ^r_{θθ} = -r f`.

```lean
lemma christoffel_rthetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular) :
    S.toCoordinateMetric.christoffel x (Sum.inr 0) (Sum.inr 1) (Sum.inr 1) =
      -(radius x * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_rphiphi`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L152).

> `Γ^r_{φφ} = -r f sin²θ`.

```lean
lemma christoffel_rphiphi (S : StaticSphericalMetric) (x : SpaceTime 3) :
    S.toCoordinateMetric.christoffel x (Sum.inr 0) (Sum.inr 2) (Sum.inr 2) =
      -(radius x * S.metricFn (radius x) * Real.sin (polar x) ^ 2)
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_thetathetar`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L165).

> `Γ^θ_{rθ} = 1/r`.

```lean
lemma christoffel_thetathetar (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular) :
    S.toCoordinateMetric.christoffel x (Sum.inr 1) (Sum.inr 0) (Sum.inr 1) =
      1 / radius x
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_thetaphiphi`**, a lemma, [line 180](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L180).

> `Γ^θ_{φφ} = -sin θ cos θ`.

```lean
lemma christoffel_thetaphiphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular) :
    S.toCoordinateMetric.christoffel x (Sum.inr 1) (Sum.inr 2) (Sum.inr 2) =
      -(Real.sin (polar x) * Real.cos (polar x))
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_phiphir`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L194).

> `Γ^φ_{rφ} = 1/r`.

```lean
lemma christoffel_phiphir (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular) :
    S.toCoordinateMetric.christoffel x (Sum.inr 2) (Sum.inr 0) (Sum.inr 2) =
      1 / radius x
```

**`GeneralRelativity.Metrics.Spherical.StaticSphericalMetric.christoffel_phiphitheta`**, a lemma, [line 208](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean#L208).

> `Γ^φ_{θφ} = cos θ / sin θ`.

```lean
lemma christoffel_phiphitheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ S.regular) :
    S.toCoordinateMetric.christoffel x (Sum.inr 2) (Sum.inr 1) (Sum.inr 2) =
      Real.cos (polar x) / Real.sin (polar x)
```

## Depends on

- [Coordinate Christoffel symbols](coordinatemetric-christoffel.md)
- [Static spherically symmetric metrics](metrics-spherical-basic.md)

## Proof depends on

- [Coordinate derivatives of a static spherically symmetric metric](metrics-spherical-derivatives.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Spherical/Christoffel.lean)
