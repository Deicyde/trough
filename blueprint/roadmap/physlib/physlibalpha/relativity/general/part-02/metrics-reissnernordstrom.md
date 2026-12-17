---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.reissnerNordstromFn, GeneralRelativity.Metrics.reissnerNordstromFn_inv, GeneralRelativity.Metrics.reissnerNordstromFn_hasDerivAt, GeneralRelativity.Metrics.reissnerNordstromFn_differentiableAt, GeneralRelativity.Metrics.reissnerNordstromFn_deriv, GeneralRelativity.Metrics.reissnerNordstromFn_deriv_differentiableAt, GeneralRelativity.Metrics.reissnerNordstromFn_deriv_deriv, GeneralRelativity.Metrics.reissnerNordstromFn_eventually_differentiableAt
statement: formalized
proof: formalized
---

# The Reissner–Nordström radial profile

The module `PhyslibAlpha.Relativity.General.Metrics.ReissnerNordstrom`, [PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean): 9 declarations, 9 with a docstring.

> The charged profile `f(r) = 1 - 2M/r + Q²/r²` and its derivatives.

## i. Overview

> Every static chart of the Reissner–Nordström family carries the same radial metric function: the
> profile `f(r) = 1 - 2M/r + Q²/r²`, where `M` is the mass and `Q` the electric charge in geometric
> units. The charts differ in their spatial scales, not in the profile, so `f'`, `f''` and the
> differentiability of both away from `r = 0` are stated once here and reused by each chart's family
> file.
>
> The profile is a sum of inverse powers of the radius, so every derivative fact follows from `r ≠ 0`
> alone; the horizons, the roots of `r² - 2Mr + Q² = 0`, are excluded automatically by the chart
> condition `f(r) ≠ 0`.

## ii. Key results

> - `Metrics.reissnerNordstromFn` : the profile `f(r) = 1 - 2M/r + Q²/r²`.
> - `Metrics.reissnerNordstromFn_deriv` : `f' = 2M/r² - 2Q²/r³` away from `r = 0`.
> - `Metrics.reissnerNordstromFn_deriv_deriv` : `f'' = -4M/r³ + 6Q²/r⁴` away from `r = 0`.
> - `Metrics.reissnerNordstromFn_deriv_differentiableAt` : `f'` is differentiable away from `r = 0`.
> - `Metrics.reissnerNordstromFn_contDiffAt` : `f` is `C²` away from `r = 0`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 6 (Sec. 6.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 31 (Sec. 31.2).
>   [ref: mtw\_1973\_gravitation]

## A. The profile

> The charge enters through `Q²/r²`, so the profile agrees with Schwarzschild exactly when `Q = 0`.

**`GeneralRelativity.Metrics.reissnerNordstromFn`**, a def, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L73).

> The Reissner–Nordström radial profile `f(r) = 1 - 2M/r + Q²/r²`: the metric function shared by
> every static chart of the family, with mass `M` and charge `Q` in geometric units.

```lean
noncomputable def reissnerNordstromFn (M Q : ℝ) : ℝ → ℝ
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_inv`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L77).

> The radial metric function of the Reissner–Nordström metric, written with inverse powers.

```lean
lemma reissnerNordstromFn_inv (M Q : ℝ) :
    reissnerNordstromFn M Q = fun r : ℝ => 1 - 2 * M * r⁻¹ + Q ^ 2 * (r ^ 2)⁻¹
```

## B. Derivatives of the radial metric function

> The profile is a sum of inverse powers of the radius, so `f`, `f'` and the differentiability of both
> follow from `r ≠ 0` alone.

**`GeneralRelativity.Metrics.reissnerNordstromFn_hasDerivAt`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L92).

> The Reissner–Nordström profile has derivative `f' = 2M/r² - 2Q²/r³` away from `r = 0`.

```lean
lemma reissnerNordstromFn_hasDerivAt (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (reissnerNordstromFn M Q) (2 * M / r ^ 2 - 2 * Q ^ 2 / r ^ 3) r
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_differentiableAt`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L110).

> The Reissner–Nordström profile is differentiable away from `r = 0`.

```lean
lemma reissnerNordstromFn_differentiableAt (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (reissnerNordstromFn M Q) r
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_deriv`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L116).

> The derivative of the Reissner–Nordström profile is `f' = 2M/r² - 2Q²/r³` away from `r = 0`,
> so callers of the curvature lemmas need not identify `deriv` themselves.

```lean
lemma reissnerNordstromFn_deriv (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    deriv (reissnerNordstromFn M Q) r = 2 * M / r ^ 2 - 2 * Q ^ 2 / r ^ 3
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_deriv_differentiableAt`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L122).

> The derivative of the Reissner–Nordström profile is differentiable away from `r = 0`: this is
> the `hf'` hypothesis of the curvature lemmas, discharged for the profile.

```lean
lemma reissnerNordstromFn_deriv_differentiableAt (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    DifferentiableAt ℝ (deriv (reissnerNordstromFn M Q)) r
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_deriv_deriv`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L137).

> The derivative of the derivative of the Reissner–Nordström profile is `f'' = -4M/r³ + 6Q²/r⁴`
> away from `r = 0`, so the curvature values can be written without any `deriv`.

```lean
lemma reissnerNordstromFn_deriv_deriv (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    deriv (deriv (reissnerNordstromFn M Q)) r = -4 * M / r ^ 3 + 6 * Q ^ 2 / r ^ 4
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_eventually_differentiableAt`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L161).

> The Reissner–Nordström profile is differentiable on a neighbourhood of every point away from
> `r = 0`.

```lean
lemma reissnerNordstromFn_eventually_differentiableAt (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    ∀ᶠ s in nhds r, DifferentiableAt ℝ (reissnerNordstromFn M Q) s
```

**`GeneralRelativity.Metrics.reissnerNordstromFn_contDiffAt`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean#L168).

> The Reissner–Nordström profile is `C²` away from `r = 0`: this is the `hc2` hypothesis of the
> chart's Kretschmann value, discharged for the profile.

```lean
lemma reissnerNordstromFn_contDiffAt (M Q : ℝ) {r : ℝ} (hr : r ≠ 0) :
    ContDiffAt ℝ 2 (reissnerNordstromFn M Q) r
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/ReissnerNordstrom.lean)
