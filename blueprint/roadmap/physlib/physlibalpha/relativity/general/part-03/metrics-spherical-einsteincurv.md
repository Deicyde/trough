---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.einstein_tt, GeneralRelativity.Metrics.Spherical.einstein_rr, GeneralRelativity.Metrics.Spherical.einstein_thetatheta, GeneralRelativity.Metrics.Spherical.einstein_phiphi, GeneralRelativity.Metrics.Spherical.einsteinComp_eq_zero_of_ne, GeneralRelativity.Metrics.Spherical.einstein_tt_eq_zero_iff, GeneralRelativity.Metrics.Spherical.einstein_thetatheta_eq_zero_iff, GeneralRelativity.Metrics.Spherical.ricciScalar_eq_zero_of_vacuum
statement: formalized
proof: formalized
---

# Einstein tensor of the static spherical metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.EinsteinCurv`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean): 9 declarations, 9 with a docstring.

> The Einstein tensor `G_{σν} = Ric_{σν} - (1/2) R g_{σν}` of `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²`
> and the vacuum equations it satisfies.

## i. Overview

> The Einstein tensor is the trace reversal of the Ricci tensor, so for the static spherical metric it
> is built from the four diagonal Ricci components of `Metrics/Spherical/RicciCurv.lean` and the Ricci
> scalar. Its four diagonal components separate into two kinds: `G_{tt}` and `G_{rr}` depend on `f`
> and `f'` alone, while `G_{θθ}` and `G_{φφ}` carry the second derivative of `f`.
>
> The two kinds are the two vacuum equations. `G_{tt} = 0` is `1 - f - r f' = 0`, whose solutions are
> `f = 1 - 2M/r`; `G_{θθ} = 0` is `r f'' + 2 f' = 0`, which is the derivative of the first equation
> along the same solution. The radial component carries neither, since it vanishes whenever `G_{tt}`
> does, and the azimuthal component repeats `G_{θθ}` up to `sin²θ`. These are the equations solved by
> the Schwarzschild, Kottler and Reissner–Nordström metrics, so the components below are the ones
> those spacetimes are checked against.
>
> The twelve off-diagonal components vanish, since the metric has no cross term and the Ricci tensor
> has none either, so the field equations are four equations in all; `einsteinComp_eq_zero_of_ne`
> records them as one result. The two above are the only
> independent ones: `einstein_eq_zero_of_vacuum` records that they make every diagonal component
> vanish at once.

## ii. Key results

> - `Metrics.Spherical.einstein_tt` : `G_{tt} = f (1 - f - r f') / r²`.
> - `Metrics.Spherical.einstein_rr` : `G_{rr} = (r f' + f - 1) / (r² f)`.
> - `Metrics.Spherical.einstein_thetatheta` : `G_{θθ} = r (r f'' + 2 f') / 2`.
> - `Metrics.Spherical.einstein_phiphi` : `G_{φφ} = r (r f'' + 2 f') sin²θ / 2`.
> - `Metrics.Spherical.einstein_tt_eq_zero_iff` : `G_{tt} = 0 ↔ r f' + f = 1`.
> - `Metrics.Spherical.einstein_thetatheta_eq_zero_iff` : `G_{θθ} = 0 ↔ r f'' + 2 f' = 0`.
> - `Metrics.Spherical.einsteinComp_eq_zero_of_ne` : `G_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.einstein_eq_zero_of_vacuum` : the two vacuum equations make `G_{σσ} = 0`.
> - `Metrics.Spherical.ricciScalar_eq_zero_of_vacuum` : the two vacuum equations force `R = 0`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 23 (Sec. 23.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. The diagonal components

> Each component is `Ric_{σσ} - (1/2) R g_{σσ}`, so the proofs substitute the Ricci component of
> `Metrics/Spherical/RicciCurv.lean`, the Ricci scalar and the metric component, and reduce the result
> to an identity in `f`, `f'`, `f''`, `r` and `sin θ`.

**`GeneralRelativity.Metrics.Spherical.einstein_tt`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L89).

> The time-time component, `G_{tt} = f (1 - f - r f') / r²`. Setting it to zero is the first-order
> vacuum equation `r f' + f = 1`.

```lean
lemma einstein_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inl 0) (Sum.inl 0) =
      S.metricFn (radius x) *
          (1 - S.metricFn (radius x) - radius x * deriv S.metricFn (radius x)) /
        (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.einstein_rr`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L106).

> The radial component, `G_{rr} = (r f' + f - 1) / (r² f)`. It vanishes whenever the time-time
> component does, so it adds no equation of its own.

```lean
lemma einstein_rr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inr 0) (Sum.inr 0) =
      (radius x * deriv S.metricFn (radius x) + S.metricFn (radius x) - 1) /
        ((radius x) ^ 2 * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.einstein_thetatheta`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L122).

> The polar component, `G_{θθ} = r (r f'' + 2 f') / 2`. Setting it to zero is the second vacuum
> equation `r f'' + 2 f' = 0`, the derivative of the first.

```lean
lemma einstein_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inr 1) (Sum.inr 1) =
      radius x * (radius x * deriv (deriv S.metricFn) (radius x) +
          2 * deriv S.metricFn (radius x)) /
        2
```

**`GeneralRelativity.Metrics.Spherical.einstein_phiphi`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L139).

> The azimuthal component, `G_{φφ} = r (r f'' + 2 f') sin²θ / 2`: the polar component scaled by
> the azimuthal scale `sin²θ` of the chart.

```lean
lemma einstein_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inr 2) (Sum.inr 2) =
      radius x * (radius x * deriv (deriv S.metricFn) (radius x) +
          2 * deriv S.metricFn (radius x)) *
          Real.sin (polar x) ^ 2 /
        2
```

## B. The off-diagonal components

> For `σ ≠ ν` the metric has no cross term, so the trace reversal term of `G_{σν}` carries the metric
> component itself and vanishes, leaving the Ricci component, which vanishes by
> `Metrics.Spherical.ricciComp_eq_zero_of_ne`.

**`GeneralRelativity.Metrics.Spherical.einsteinComp_eq_zero_of_ne`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L167).

> Every off-diagonal Einstein component vanishes, `G_{σν} = 0` for distinct `σ` and `ν`: the
> trace reversal term carries the vanishing metric component, so only the Ricci component is left.

```lean
lemma einsteinComp_eq_zero_of_ne (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric S).einsteinComp x σ ν = 0
```

## C. The vacuum equations

> The two kinds of component give the two vacuum equations of the ansatz. The time component is the
> first-order equation `r f' + f = 1`; the polar component is its derivative, `r f'' + 2 f' = 0`.

**`GeneralRelativity.Metrics.Spherical.einstein_tt_eq_zero_iff`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L189).

> The time component vanishes exactly when `r f' + f = 1`, the first-order vacuum equation of the
> static spherically symmetric ansatz.

```lean
lemma einstein_tt_eq_zero_iff (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inl 0) (Sum.inl 0) = 0 ↔
      radius x * deriv S.metricFn (radius x) + S.metricFn (radius x) = 1
```

**`GeneralRelativity.Metrics.Spherical.einstein_thetatheta_eq_zero_iff`**, a lemma, [line 209](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L209).

> The polar component vanishes exactly when `r f'' + 2 f' = 0`.

```lean
lemma einstein_thetatheta_eq_zero_iff (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).einsteinComp x (Sum.inr 1) (Sum.inr 1) = 0 ↔
      radius x * deriv (deriv S.metricFn) (radius x) + 2 * deriv S.metricFn (radius x) = 0
```

**`GeneralRelativity.Metrics.Spherical.ricciScalar_eq_zero_of_vacuum`**, a lemma, [line 231](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L231).

> In vacuum the Ricci scalar vanishes: the two vacuum equations make
> `R = (-r² f'' - 4 r f' - 2 f + 2) / r² = -2 (r f' + f - 1) / r² - (r f'' + 2 f') / r`, whose two
> terms are zero.

```lean
lemma ricciScalar_eq_zero_of_vacuum (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    (h1 : radius x * deriv S.metricFn (radius x) + S.metricFn (radius x) = 1)
    (h2 : radius x * deriv (deriv S.metricFn) (radius x) + 2 * deriv S.metricFn (radius x) = 0) :
    (toCoordinateMetric S).ricciScalar x = 0
```

**`GeneralRelativity.Metrics.Spherical.einstein_eq_zero_of_vacuum`**, a lemma, [line 252](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean#L252).

> The two vacuum equations make every diagonal component of the Einstein tensor vanish, so the
> chart is a vacuum solution: the time and radial components vanish by `r f' + f = 1`, and the polar
> and azimuthal ones by `r f'' + 2 f' = 0`.

```lean
lemma einstein_eq_zero_of_vacuum (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    (h1 : radius x * deriv S.metricFn (radius x) + S.metricFn (radius x) = 1)
    (h2 : radius x * deriv (deriv S.metricFn) (radius x) + 2 * deriv S.metricFn (radius x) = 0) :
    (toCoordinateMetric S).einsteinComp x (Sum.inl 0) (Sum.inl 0) = 0 ∧
      (toCoordinateMetric S).einsteinComp x (Sum.inr 0) (Sum.inr 0) = 0 ∧
      (toCoordinateMetric S).einsteinComp x (Sum.inr 1) (Sum.inr 1) = 0 ∧
      (toCoordinateMetric S).einsteinComp x (Sum.inr 2) (Sum.inr 2) = 0
```

## Depends on

- [Einstein tensor of a coordinate metric](../part-01/coordinatemetric-einstein.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Ricci curvature of the static spherical metric](metrics-spherical-riccicurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/EinsteinCurv.lean)
