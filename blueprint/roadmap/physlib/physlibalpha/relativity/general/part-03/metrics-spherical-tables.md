---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.christoffel, GeneralRelativity.Metrics.Spherical.christoffel_eq, GeneralRelativity.Metrics.Spherical.eventual_christoffel_eq
statement: formalized
proof: formalized
---

# The Christoffel table of a static spherically symmetric metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.Tables`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean): 3 declarations, 3 with a docstring.

> All sixty-four Levi-Civita Christoffel symbols of `diag(-f(r), f(r)⁻¹, r², r² sin²θ)` as one
> closed-form function, with agreement against the computed symbols.

## i. Overview

> Curvature computations need every Christoffel symbol, including the fifty-five entries that vanish,
> because they enter the connection products of the Riemann tensor as explicit zeros. This module
> therefore records the whole table as a single closed-form function `christoffel`, and proves that
> the Christoffel symbols of `toCoordinateMetric` agree with it at every regular point where the
> radial metric function is differentiable, pointwise and on a neighbourhood. The entries are read off
> the diagonal reduction of `Metrics/Spherical/Christoffel.lean`, and the agreement proof clears the
> denominators with `r ≠ 0`, `f(r) ≠ 0` and `sin θ ≠ 0` from the regularity hypothesis.

## ii. Key results

> - `Metrics.Spherical.christoffel` : the closed-form table of all sixty-four symbols.
> - `Metrics.Spherical.christoffel_eq` : agreement of the computed symbols with the table at a
>   regular point.
> - `Metrics.Spherical.eventual_christoffel_eq` : the same agreement on a neighbourhood.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 23 (Sec. 23.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The complete Christoffel table

> The nine nonvanishing symbols of `Metrics/Spherical/Christoffel.lean` together with the fifty-five
> vanishing ones, as a single closed-form function. The entries are read off the diagonal formula of
> that module, and the agreement proof clears the denominators with `r ≠ 0`, `f(r) ≠ 0` and
> `sin θ ≠ 0` from the regularity hypothesis.

**`GeneralRelativity.Metrics.Spherical.christoffel`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean#L72).

> Closed-form table of all sixty-four Christoffel symbols of a static spherically symmetric metric
> `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²`.

```lean
noncomputable def christoffel (S : StaticSphericalMetric) (x : SpaceTime 3)
    (k i j : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.christoffel_eq`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean#L97).

> Every coordinate Christoffel symbol of the static spherical metric agrees with the closed-form
> table at a regular point where the radial metric function is differentiable.

```lean
lemma christoffel_eq (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (k i j : Fin 1 ⊕ Fin 3) :
    (toCoordinateMetric S).christoffel x k i j = christoffel S x k i j
```

**`GeneralRelativity.Metrics.Spherical.eventual_christoffel_eq`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean#L122).

> Neighbourhood equality between the computed Christoffel symbols and the closed-form table,
> around any regular point at which the radial metric function is differentiable on a neighbourhood.

```lean
lemma eventual_christoffel_eq (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s) (k i j : Fin 1 ⊕ Fin 3) :
    (fun y => (toCoordinateMetric S).christoffel y k i j)
      =ᶠ[nhds x] fun y => christoffel S y k i j
```

## Depends on

- [Coordinate Christoffel symbols](../part-01/coordinatemetric-christoffel.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Christoffel symbols of a static spherically symmetric metric](metrics-spherical-christoffel.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/Tables.lean)
