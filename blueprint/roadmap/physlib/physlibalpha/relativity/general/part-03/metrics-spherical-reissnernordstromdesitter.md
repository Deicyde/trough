---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter, GeneralRelativity.Metrics.Spherical.schwarzschildDeSitter, GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_metricFn, GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_charge_zero, GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_lambda_zero, GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_flat_uncharged, GeneralRelativity.Metrics.Spherical.schwarzschildDeSitter_lambda_zero, GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_hasDerivAt
statement: formalized
proof: formalized
---

# The Reissner–Nordström–de Sitter metric in the static spherical chart

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.ReissnerNordstromDeSitter`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean): 28 declarations, 28 with a docstring.

> One profile carrying mass, charge and cosmological constant, of which Schwarzschild,
> Schwarzschild–de Sitter and Reissner–Nordström are slices.

## i. Overview

> The static spherical chart takes one radial metric function. The spacetime carrying mass, charge
> and a cosmological constant is the Reissner–Nordström–de Sitter (charged Kottler) metric, and the
> three spacetimes that the chart's curvature files name — Schwarzschild, Schwarzschild–de Sitter and
> Reissner–Nordström — are all slices of the same function
>
> `f(r) = 1 - 2M/r + Q²/r² - Λr²/3`,
>
> with `M` the mass, `Q` the charge and `Λ` the cosmological constant. This file states that profile
> once and records the slices: setting `Q = 0` gives Schwarzschild–de Sitter, setting `Λ = 0` gives
> Reissner–Nordström, and setting both gives Schwarzschild. Stating them as slices keeps one
> derivative computation and one set of off-diagonal statements rather than three, and makes the sign
> conventions comparable at a glance.
>
> Section B records the derivative `f' = 2M/r² - 2Q²/r³ - 2Λr/3` and the differentiability of `f` and
> of `f'` away from `r = 0`. Section C applies the off-diagonal vanishing of the chart, and Section D
> records a regular point for nonpositive `Λ`, where the profile stays positive. Section E checks the
> field equations: the mixed components are `G^t_t = G^r_r = -(Λ + Q²/r⁴)` and
> `G^θ_θ = G^φ_φ = -Λ + Q²/r⁴`, a cosmological constant together with the stress-energy of a radial
> electric field, so at `Q = 0` every component reduces to `G + Λg = 0`.

## ii. Key results

> - `Metrics.Spherical.reissnerNordstromDeSitter` : `f(r) = 1 - 2M/r + Q²/r² - Λr²/3`.
> - `Metrics.Spherical.schwarzschildDeSitter` : the slice `Q = 0`, `f(r) = 1 - 2M/r - Λr²/3`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_charge_zero` : the slice `Q = 0` is
>   Schwarzschild–de Sitter.
> - `Metrics.Spherical.reissnerNordstromDeSitter_lambda_zero` : the slice `Λ = 0` is
>   Reissner–Nordström.
> - `Metrics.Spherical.reissnerNordstromDeSitter_flat_uncharged` : the slice `Q = Λ = 0` is
>   Schwarzschild.
> - `Metrics.Spherical.reissnerNordstromDeSitter_deriv` : `f' = 2M/r² - 2Q²/r³ - 2Λr/3`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_einsteinComp_eq_zero` : `G_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_deriv_deriv` : `f'' = -4M/r³ + 6Q²/r⁴ - 2Λ/3`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_einstein_tt`, `_rr` :
>   `G = -(Λ + Q²/r⁴) g` in the `t` and `r` components.
> - `Metrics.Spherical.reissnerNordstromDeSitter_einstein_thetatheta`, `_phiphi` :
>   `G = (-Λ + Q²/r⁴) g` in the two angular components; at `Q = 0` all four are `G + Λg = 0`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_*` : the same in mixed components,
>   `G^t_t = G^r_r = -(Λ + Q²/r⁴)` and `G^θ_θ = G^φ_φ = -Λ + Q²/r⁴`.
> - `Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_*_lambda_zero`, `_flat_uncharged` :
>   `G^t_t = -Q²/r⁴`, `G^θ_θ = Q²/r⁴` on the Reissner–Nordström slice and `0` on the Schwarzschild
>   one.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 31 (Sec. 31.2).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 7
>   (https://arxiv.org/pdf/gr-qc/9712019#page=168). [ref: Carroll1997]

## A. The metric and its slices

> Each parameter enters through one term, so each slice is a matter of setting a parameter to zero.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter`**, a def, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L101).

> The Reissner–Nordström–de Sitter metric
> `ds² = -f dt² + f⁻¹ dr² + r² dΩ²` with `f(r) = 1 - 2M/r + Q²/r² - Λr²/3`, the static spherical
> metric carrying mass `M`, charge `Q` and cosmological constant `Λ`.

```lean
noncomputable def reissnerNordstromDeSitter (M Q Λ : ℝ) : StaticSphericalMetric
```

**`GeneralRelativity.Metrics.Spherical.schwarzschildDeSitter`**, a def, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L107).

> The Schwarzschild–de Sitter (Kottler) metric
> `ds² = -f dt² + f⁻¹ dr² + r² dΩ²` with `f(r) = 1 - 2M/r - Λr²/3`, the uncharged slice of the
> Reissner–Nordström–de Sitter profile.

```lean
noncomputable def schwarzschildDeSitter (M Λ : ℝ) : StaticSphericalMetric
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_metricFn`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L112).

> The radial metric function of the Reissner–Nordström–de Sitter metric, written with inverse
> powers of the radius and the cosmological term in the same form.

```lean
lemma reissnerNordstromDeSitter_metricFn (M Q Λ : ℝ) :
    (reissnerNordstromDeSitter M Q Λ).metricFn =
      fun r : ℝ => 1 - 2 * M * r⁻¹ + Q ^ 2 * (r ^ 2)⁻¹ - Λ * r ^ 2 * 3⁻¹
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_charge_zero`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L119).

> Setting the charge to zero leaves the Schwarzschild–de Sitter profile.

```lean
lemma reissnerNordstromDeSitter_charge_zero (M Λ : ℝ) :
    (reissnerNordstromDeSitter M 0 Λ).metricFn = (schwarzschildDeSitter M Λ).metricFn
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_lambda_zero`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L125).

> Setting the cosmological constant to zero leaves the Reissner–Nordström profile.

```lean
lemma reissnerNordstromDeSitter_lambda_zero (M Q : ℝ) :
    (reissnerNordstromDeSitter M Q 0).metricFn = (reissnerNordstrom M Q).metricFn
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_flat_uncharged`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L132).

> Setting both the charge and the cosmological constant to zero leaves the Schwarzschild
> profile.

```lean
lemma reissnerNordstromDeSitter_flat_uncharged (M : ℝ) :
    (reissnerNordstromDeSitter M 0 0).metricFn = (schwarzschild M).metricFn
```

**`GeneralRelativity.Metrics.Spherical.schwarzschildDeSitter_lambda_zero`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L139).

> Setting the cosmological constant to zero in the uncharged slice leaves the Schwarzschild
> profile.

```lean
lemma schwarzschildDeSitter_lambda_zero (M : ℝ) :
    (schwarzschildDeSitter M 0).metricFn = (schwarzschild M).metricFn
```

## B. Derivatives of the radial metric function

> The profile is a sum of inverse powers of the radius and one square, so `f`, `f'` and the
> differentiability of both follow from `r ≠ 0` alone.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_hasDerivAt`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L155).

> The Reissner–Nordström–de Sitter profile has derivative
> `f' = 2M/r² - 2Q²/r³ - 2Λr/3` away from `r = 0`.

```lean
lemma reissnerNordstromDeSitter_hasDerivAt (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (reissnerNordstromDeSitter M Q Λ).metricFn
      (2 * M / r ^ 2 - 2 * Q ^ 2 / r ^ 3 - 2 * Λ * r / 3) r
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_differentiableAt`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L183).

> The Reissner–Nordström–de Sitter profile is differentiable away from `r = 0`.

```lean
lemma reissnerNordstromDeSitter_differentiableAt (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (reissnerNordstromDeSitter M Q Λ).metricFn r
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_deriv`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L190).

> The derivative of the Reissner–Nordström–de Sitter profile is
> `f' = 2M/r² - 2Q²/r³ - 2Λr/3` away from `r = 0`, so callers of the curvature lemmas need not
> identify `deriv` themselves.

```lean
lemma reissnerNordstromDeSitter_deriv (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    deriv (reissnerNordstromDeSitter M Q Λ).metricFn r =
      2 * M / r ^ 2 - 2 * Q ^ 2 / r ^ 3 - 2 * Λ * r / 3
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_deriv_differentiableAt`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L197).

> The derivative of the Reissner–Nordström–de Sitter profile is differentiable away from
> `r = 0`: this is the `hf'` hypothesis of the curvature lemmas, discharged for the profile.

```lean
lemma reissnerNordstromDeSitter_deriv_differentiableAt (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (deriv (reissnerNordstromDeSitter M Q Λ).metricFn) r
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_eventually_differentiableAt`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L214).

> The Reissner–Nordström–de Sitter profile is differentiable on a neighbourhood of every point
> away from `r = 0`.

```lean
lemma reissnerNordstromDeSitter_eventually_differentiableAt (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    ∀ᶠ s in nhds r, DifferentiableAt ℝ (reissnerNordstromDeSitter M Q Λ).metricFn s
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_deriv_deriv`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L221).

> The second derivative of the Reissner–Nordström–de Sitter profile is
> `f'' = -4M/r³ + 6Q²/r⁴ - 2Λ/3` away from `r = 0`.

```lean
lemma reissnerNordstromDeSitter_deriv_deriv (M Q Λ : ℝ) {r : ℝ} (hr : r ≠ 0) :
    deriv (deriv (reissnerNordstromDeSitter M Q Λ).metricFn) r =
      -4 * M / r ^ 3 + 6 * Q ^ 2 / r ^ 4 - 2 * Λ / 3
```

## C. The off-diagonal components

> The vanishing holds for every profile, so the Reissner–Nordström–de Sitter case needs nothing
> beyond the differentiability of Section B.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_ricciComp_eq_zero`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L259).

> The off-diagonal Ricci components of the Reissner–Nordström–de Sitter metric vanish.

```lean
lemma reissnerNordstromDeSitter_ricciComp_eq_zero (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).ricciComp x σ ν = 0
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einsteinComp_eq_zero`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L269).

> The off-diagonal Einstein components of the Reissner–Nordström–de Sitter metric vanish.

```lean
lemma reissnerNordstromDeSitter_einsteinComp_eq_zero (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x σ ν = 0
```

## D. A regular point

> For nonpositive `Λ` the cosmological term does not decrease the profile at `r = 4M`, where it is
> `1/2 + Q²/(16M²) - 16ΛM²/3 > 0`, so the chart is regular there and Section C is not vacuous.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_pointAt_mem_regular`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L289).

> At `r = 4M` and `θ = π/2` the Reissner–Nordström–de Sitter chart is regular whenever `M ≠ 0` and
> `Λ ≤ 0`.

```lean
lemma reissnerNordstromDeSitter_pointAt_mem_regular (M Q Λ : ℝ) (hM : M ≠ 0) (hΛ : Λ ≤ 0) :
    pointAt (4 * M) (Real.pi / 2) ∈ regular (reissnerNordstromDeSitter M Q Λ)
```

## E. The field equations: a cosmological constant and a radial electric field

> The profile solves `G^t_t = G^r_r = -(Λ + Q²/r⁴)` and `G^θ_θ = G^φ_φ = -Λ + Q²/r⁴`: a
> cosmological constant together with the stress-energy of a radial electric field, whose mixed
> components are `(-Q²/r⁴, -Q²/r⁴, Q²/r⁴, Q²/r⁴)`. In lower indices the constant enters every
> component with the sign of `-Λ g` and the charge enters the two spatial angular components with the
> opposite sign to `g`, which is why the `t` and `r` components read `-(Λ + Q²/r⁴) g` and the angular
> ones read `(-Λ + Q²/r⁴) g`. Setting `Q = 0` leaves Einstein's equations with a cosmological
> constant alone.
>
> The profile has `G^r_r = G^t_t` and `G^φ_φ = G^θ_θ`, so only its `t` and `θ` mixed components are
> stated in the two slices below: at `Λ = 0` the charge is the whole source, and at `Q = Λ = 0` the
> Schwarzschild slice is vacuum.

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_tt`**, a lemma, [line 323](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L323).

> `G_{tt} = -(Λ + Q²/r⁴) g_{tt}` for the Reissner–Nordström–de Sitter profile.

```lean
lemma reissnerNordstromDeSitter_einstein_tt (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
        (Sum.inl 0) (Sum.inl 0) =
      -(Λ + Q ^ 2 / (radius x) ^ 4) *
        gComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inl 0) (Sum.inl 0)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_rr`**, a lemma, [line 342](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L342).

> `G_{rr} = -(Λ + Q²/r⁴) g_{rr}` for the Reissner–Nordström–de Sitter profile.

```lean
lemma reissnerNordstromDeSitter_einstein_rr (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
        (Sum.inr 0) (Sum.inr 0) =
      -(Λ + Q ^ 2 / (radius x) ^ 4) *
        gComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 0) (Sum.inr 0)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_thetatheta`**, a lemma, [line 361](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L361).

> `G_{θθ} = (-Λ + Q²/r⁴) g_{θθ}` for the Reissner–Nordström–de Sitter profile.

```lean
lemma reissnerNordstromDeSitter_einstein_thetatheta (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
        (Sum.inr 1) (Sum.inr 1) =
      (-Λ + Q ^ 2 / (radius x) ^ 4) *
        gComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 1) (Sum.inr 1)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_phiphi`**, a lemma, [line 380](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L380).

> `G_{φφ} = (-Λ + Q²/r⁴) g_{φφ}` for the Reissner–Nordström–de Sitter profile.

```lean
lemma reissnerNordstromDeSitter_einstein_phiphi (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
        (Sum.inr 2) (Sum.inr 2) =
      (-Λ + Q ^ 2 / (radius x) ^ 4) *
        gComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 2) (Sum.inr 2)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_tt`**, a lemma, [line 400](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L400).

> The mixed component `G^t_t = -(Λ + Q²/r⁴)`: the metric is diagonal, so raising the index
> multiplies by the single inverse-metric entry.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_tt (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    ginvComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inl 0) (Sum.inl 0) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
          (Sum.inl 0) (Sum.inl 0) =
      -(Λ + Q ^ 2 / (radius x) ^ 4)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_rr`**, a lemma, [line 411](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L411).

> The mixed component `G^r_r = -(Λ + Q²/r⁴)`.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_rr (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    ginvComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 0) (Sum.inr 0) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
          (Sum.inr 0) (Sum.inr 0) =
      -(Λ + Q ^ 2 / (radius x) ^ 4)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_thetatheta`**, a lemma, [line 423](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L423).

> The mixed component `G^θ_θ = -Λ + Q²/r⁴`.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_thetatheta (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    ginvComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 1) (Sum.inr 1) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
          (Sum.inr 1) (Sum.inr 1) =
      -Λ + Q ^ 2 / (radius x) ^ 4
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_phiphi`**, a lemma, [line 435](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L435).

> The mixed component `G^φ_φ = -Λ + Q²/r⁴`.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_phiphi (M Q Λ : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q Λ)) :
    ginvComp (reissnerNordstromDeSitter M Q Λ) x (Sum.inr 2) (Sum.inr 2) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q Λ)).einsteinComp x
          (Sum.inr 2) (Sum.inr 2) =
      -Λ + Q ^ 2 / (radius x) ^ 4
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_tt_lambda_zero`**, a lemma, [line 447](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L447).

> `G^t_t = -Q²/r⁴` on the Reissner–Nordström slice.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_tt_lambda_zero (M Q : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q 0)) :
    ginvComp (reissnerNordstromDeSitter M Q 0) x (Sum.inl 0) (Sum.inl 0) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q 0)).einsteinComp x
          (Sum.inl 0) (Sum.inl 0) =
      -(Q ^ 2 / (radius x) ^ 4)
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_thetatheta_lambda_zero`**, a lemma, [line 457](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L457).

> `G^θ_θ = Q²/r⁴` on the Reissner–Nordström slice.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_thetatheta_lambda_zero (M Q : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M Q 0)) :
    ginvComp (reissnerNordstromDeSitter M Q 0) x (Sum.inr 1) (Sum.inr 1) *
        (toCoordinateMetric (reissnerNordstromDeSitter M Q 0)).einsteinComp x
          (Sum.inr 1) (Sum.inr 1) =
      Q ^ 2 / (radius x) ^ 4
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_tt_flat_uncharged`**, a lemma, [line 467](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L467).

> `G^t_t = 0` on the Schwarzschild slice: the vacuum `t` component.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_tt_flat_uncharged (M : ℝ) (x : SpaceTime 3)
    (hx : x ∈ regular (reissnerNordstromDeSitter M 0 0)) :
    ginvComp (reissnerNordstromDeSitter M 0 0) x (Sum.inl 0) (Sum.inl 0) *
        (toCoordinateMetric (reissnerNordstromDeSitter M 0 0)).einsteinComp x
          (Sum.inl 0) (Sum.inl 0) =
      0
```

**`GeneralRelativity.Metrics.Spherical.reissnerNordstromDeSitter_einstein_mixed_thetatheta_flat_uncharged`**, a lemma, [line 477](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean#L477).

> `G^θ_θ = 0` on the Schwarzschild slice: the vacuum angular component.

```lean
lemma reissnerNordstromDeSitter_einstein_mixed_thetatheta_flat_uncharged (M : ℝ)
    (x : SpaceTime 3) (hx : x ∈ regular (reissnerNordstromDeSitter M 0 0)) :
    ginvComp (reissnerNordstromDeSitter M 0 0) x (Sum.inr 1) (Sum.inr 1) *
        (toCoordinateMetric (reissnerNordstromDeSitter M 0 0)).einsteinComp x
          (Sum.inr 1) (Sum.inr 1) =
      0
```

## Depends on

- [The Reissner–Nordström metric in the static spherical chart](metrics-spherical-reissnernordstrom.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/ReissnerNordstromDeSitter.lean)
