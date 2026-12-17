---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.reissnerNordstrom, GeneralRelativity.Metrics.Spherical.reissnerNordstrom_ricciComp_eq_zero, GeneralRelativity.Metrics.Spherical.reissnerNordstrom_einsteinComp_eq_zero, GeneralRelativity.Metrics.Spherical.reissnerNordstrom_pointAt_mem_regular
statement: formalized
proof: formalized
---

# The Reissner–Nordström metric in the static spherical chart

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.ReissnerNordstrom`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean): 4 declarations, 4 with a docstring.

> The profile `f(r) = 1 - 2M/r + Q²/r²` as a member of the chart, with the vanishing of its
> off-diagonal components.

## i. Overview

> The Reissner–Nordström spacetime describes a charged mass: the static spherical chart with radial
> metric function `f(r) = 1 - 2M/r + Q²/r²`, where `M` is the mass and `Q` the electric charge in
> geometric units. Setting `Q = 0` recovers the Schwarzschild profile of
> `Metrics/Spherical/Schwarzschild.lean`, and the term `Q²/r²` is the only difference in the
> curvature.
>
> The derivative `f' = 2M/r² - 2Q²/r³` and the differentiability of `f` and of `f'` are proved once
> for the family in `Metrics/ReissnerNordstrom.lean`, so a chart only has to supply its profile to
> the curvature lemmas. Section B applies the off-diagonal vanishing of
> `Metrics/Spherical/RicciCurv.lean` and `Metrics/Spherical/EinsteinCurv.lean`, and Section C records
> one regular point.
>
> The horizons are the roots of `r² - 2Mr + Q² = 0`, which the chart excludes automatically through
> `f(r) ≠ 0`.

## ii. Key results

> - `Metrics.Spherical.reissnerNordstrom` : the profile `f(r) = 1 - 2M/r + Q²/r²`.
> - `Metrics.reissnerNordstromFn_deriv` : `f' = 2M/r² - 2Q²/r³` away from `r = 0`, shared by every
>   chart of the family.
> - `Metrics.reissnerNordstromFn_deriv_differentiableAt` : `f'` is differentiable away from `r = 0`.
> - `Metrics.Spherical.reissnerNordstrom_ricciComp_eq_zero` : `Ric_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.reissnerNordstrom_einsteinComp_eq_zero` : `G_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.reissnerNordstrom_pointAt_mem_regular` : `r = 4M` and `θ = π/2` is regular.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 31 (Sec. 31.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The metric

> The charge enters through `Q²/r²`, so the profile agrees with Schwarzschild exactly when `Q = 0`.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstrom`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean#L84).

> The Reissner–Nordström metric
> `ds² = -(1 - 2M/r + Q²/r²) dt² + (1 - 2M/r + Q²/r²)⁻¹ dr² + r² dΩ²`, as the member of the static
> spherical chart with radial metric function `f(r) = 1 - 2M/r + Q²/r²`.

```lean
noncomputable def reissnerNordstrom (M Q : ℝ) : StaticSphericalMetric
```

## B. The off-diagonal components

> The vanishing holds for every profile, so the Reissner–Nordström case needs no hypothesis beyond
> regularity.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstrom_ricciComp_eq_zero`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean#L97).

> The off-diagonal Ricci components of the Reissner–Nordström metric vanish.

```lean
lemma reissnerNordstrom_ricciComp_eq_zero (M Q : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstrom M Q)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (reissnerNordstrom M Q)).ricciComp x σ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstrom_einsteinComp_eq_zero`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean#L107).

> The off-diagonal Einstein components of the Reissner–Nordström metric vanish.

```lean
lemma reissnerNordstrom_einsteinComp_eq_zero (M Q : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstrom M Q)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (reissnerNordstrom M Q)).einsteinComp x σ ν = 0
```

## C. A regular point

> The point `r = 4M`, `θ = π/2` is outside the outer horizon, where the profile is
> `1/2 + Q²/(16M²)`, so the statements of Section B are not vacuous.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstrom_pointAt_mem_regular`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean#L127).

> At `r = 4M` and `θ = π/2` the Reissner–Nordström chart is regular, so the off-diagonal
> statements of Section B are not vacuous.

```lean
lemma reissnerNordstrom_pointAt_mem_regular (M Q : ℝ) (hM : M ≠ 0) :
    pointAt (4 * M) (Real.pi / 2) ∈ regular (reissnerNordstrom M Q)
```

## Depends on

- [The Schwarzschild metric in the static spherical chart](metrics-spherical-schwarzschild.md)

## Proof depends on

- [The Reissner–Nordström radial profile](../part-02/metrics-reissnernordstrom.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstrom.lean)
