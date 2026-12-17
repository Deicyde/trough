---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.hasDerivAt_derivFn_div_two_mul, GeneralRelativity.Metrics.deriv_derivFn_div_two_mul, GeneralRelativity.Metrics.hasDerivAt_neg_derivFn_div_two_mul, GeneralRelativity.Metrics.deriv_neg_derivFn_div_two_mul, GeneralRelativity.Metrics.hasDerivAt_metricFn_mul_derivFn_div_two, GeneralRelativity.Metrics.deriv_metricFn_mul_derivFn_div_two, GeneralRelativity.Metrics.deriv_neg_mul_metricFn, GeneralRelativity.Metrics.deriv_neg_sin_mul_cos
statement: formalized
proof: formalized
---

# The common layer of the metric charts

The module `PhyslibAlpha.Relativity.General.Metrics.Basic`, [PhyslibAlpha/Relativity/General/Metrics/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean): 23 declarations, 23 with a docstring.

> The lemmas that two or more metric charts share, so that no chart folder repeats them.

## i. Overview

> The charts of `Metrics/` are static diagonal line elements, so several of them share the same
> one-variable computations even when their coordinate scales differ. This module collects those
> computations once, for every chart that needs them: a lemma belongs here as soon as a second chart
> shares it, and a chart folder keeps only what is genuinely its own, such as the scales of its
> coordinates, the closed forms of its nonvanishing symbols, and the closed-form table with its case
> analysis over the index triple.
>
> Two families live here. The first are the profiles of the time-time and radial components `-f(ξ)`
> and `f(ξ)⁻¹`, namely `f'/(2f)`, `-f'/(2f)` and `f f'/2`, with their derivatives: whatever the chart,
> the connection carries `Γ^t_{tξ} = f'/(2f)`, `Γ^ξ_{tt} = f f'/2` and `Γ^ξ_{ξξ} = -f'/(2f)`, and the
> symbols `Γ^t_{tξ}` and `Γ^ξ_{ξξ}` share a profile up to sign, so one lemma covers both.
>
> The second are the profiles of the angular scales. `-r f(r)` is the `Γ^r_{θθ}` of any chart whose
> polar scale is `r²`, and `-sin θ cos θ` and `cos θ / sin θ` are the `Γ^φ_{φθ}` of any chart whose
> azimuthal scale is `r² sin²θ`.

## ii. Key results

> - `GeneralRelativity.Metrics.deriv_derivFn_div_two_mul` : the derivative of `f'/(2f)`, the profile
>   of the symbols `Γ^t_{tξ}` and `Γ^ξ_{ξξ}`.
> - `GeneralRelativity.Metrics.deriv_metricFn_mul_derivFn_div_two` : the derivative of `f f'/2`, the
>   profile of the symbol `Γ^ξ_{tt}`.
> - `GeneralRelativity.Metrics.deriv_neg_derivFn_div_two_mul` : the derivative of `-f'/(2f)`, the sign
>   twin of the first profile, which the chart branches use for `Γ^ξ_{ξξ}`.
> - `GeneralRelativity.Metrics.deriv_neg_mul_metricFn` : the derivative of the polar profile `-r f(r)`
>   of a chart whose angular scale is `r²`.
> - `GeneralRelativity.Metrics.deriv_neg_sin_mul_cos`, `deriv_cot` : the derivatives of the
>   polar profiles `-sin θ cos θ` and `cot θ` of a chart whose angular scale is `r² sin²θ`.
> - `GeneralRelativity.Metrics.StaticDiagonal` : the diagonal entries of a static diagonal chart and
> their reciprocals on its regular chart, with the components `StaticDiagonal.gComp` and
> `StaticDiagonal.ginvComp`, the Kronecker-delta contraction and `StaticDiagonal.toCoordinateMetric`
> that every such chart shares.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.3). [ref: wald\_1984\_general\_relativity]

## A. Derivatives of the profile combinations

> Each combination is differentiated with the quotient or product rule of one-variable calculus, which
> is why the results can be stated without reference to a chart.

**`GeneralRelativity.Metrics.hasDerivAt_derivFn_div_two_mul`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L85).

> The derivative of the profile combination `f'/(2f)` carried by the symbols `Γ^t_{tξ}` and
> `Γ^ξ_{ξξ}` of a static diagonal chart, as a one-variable `HasDerivAt`, which is the form
> `SpaceTime.deriv_comp_coord` consumes.

```lean
lemma hasDerivAt_derivFn_div_two_mul (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) (hf0 : f s ≠ 0) :
    HasDerivAt (fun u : ℝ => deriv f u / (2 * f u))
      ((deriv (deriv f) s * (2 * f s) - deriv f s * (2 * deriv f s)) / (2 * f s) ^ 2) s
```

**`GeneralRelativity.Metrics.deriv_derivFn_div_two_mul`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L92).

> The `deriv` form of `hasDerivAt_derivFn_div_two_mul`.

```lean
lemma deriv_derivFn_div_two_mul (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) (hf0 : f s ≠ 0) :
    deriv (fun u : ℝ => deriv f u / (2 * f u)) s =
      (deriv (deriv f) s * (2 * f s) - deriv f s * (2 * deriv f s)) / (2 * f s) ^ 2
```

**`GeneralRelativity.Metrics.hasDerivAt_neg_derivFn_div_two_mul`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L101).

> The derivative of the profile combination `-f'/(2f)` carried by the symbol `Γ^ξ_{ξξ}` of a
> static diagonal chart, as a one-variable `HasDerivAt`, the sign twin of
> `hasDerivAt_derivFn_div_two_mul`.

```lean
lemma hasDerivAt_neg_derivFn_div_two_mul (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) (hf0 : f s ≠ 0) :
    HasDerivAt (fun u : ℝ => -(deriv f u) / (2 * f u))
      ((-(deriv (deriv f) s) * (2 * f s) + deriv f s * (2 * deriv f s)) / (2 * f s) ^ 2) s
```

**`GeneralRelativity.Metrics.deriv_neg_derivFn_div_two_mul`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L117).

> The `deriv` form of `hasDerivAt_neg_derivFn_div_two_mul`.

```lean
lemma deriv_neg_derivFn_div_two_mul (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) (hf0 : f s ≠ 0) :
    deriv (fun u : ℝ => -(deriv f u) / (2 * f u)) s =
      (-(deriv (deriv f) s) * (2 * f s) + deriv f s * (2 * deriv f s)) / (2 * f s) ^ 2
```

**`GeneralRelativity.Metrics.hasDerivAt_metricFn_mul_derivFn_div_two`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L125).

> The derivative of the profile combination `f f'/2` carried by the symbol `Γ^ξ_{tt}` of a static
> diagonal chart, as a one-variable `HasDerivAt`.

```lean
lemma hasDerivAt_metricFn_mul_derivFn_div_two (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) :
    HasDerivAt (fun u : ℝ => f u * deriv f u / 2)
      ((deriv f s * deriv f s + f s * deriv (deriv f) s) / 2) s
```

**`GeneralRelativity.Metrics.deriv_metricFn_mul_derivFn_div_two`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L132).

> The `deriv` form of `hasDerivAt_metricFn_mul_derivFn_div_two`.

```lean
lemma deriv_metricFn_mul_derivFn_div_two (f : ℝ → ℝ) (s : ℝ)
    (hf : DifferentiableAt ℝ f s) (hf' : DifferentiableAt ℝ (deriv f) s) :
    deriv (fun u : ℝ => f u * deriv f u / 2) s =
      (deriv f s * deriv f s + f s * deriv (deriv f) s) / 2
```

**`GeneralRelativity.Metrics.deriv_neg_mul_metricFn`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L140).

> The derivative of the profile combination `-r f(r)`, carried by the symbol `Γ^r_{θθ}` of a
> static diagonal chart whose polar scale is `r²`.

```lean
lemma deriv_neg_mul_metricFn (f : ℝ → ℝ) (r : ℝ) (hf : DifferentiableAt ℝ f r) :
    deriv (fun s : ℝ => -(s * f s)) r = -(f r + r * deriv f r)
```

**`GeneralRelativity.Metrics.deriv_neg_sin_mul_cos`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L147).

> The derivative of the polar profile combination `-sin θ cos θ`, carried by the symbol
> `Γ^φ_{θφ}` of a static diagonal chart whose azimuthal scale is `r² sin²θ`.

```lean
lemma deriv_neg_sin_mul_cos (θ : ℝ) :
    deriv (fun s : ℝ => -(Real.sin s * Real.cos s)) θ = Real.sin θ ^ 2 - Real.cos θ ^ 2
```

**`GeneralRelativity.Metrics.deriv_cot`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L155).

> The derivative of `cot θ`, carried by the symbols `Γ^φ_{φθ}` and `Γ^φ_{θφ}` of a static diagonal
> chart whose azimuthal scale is `r² sin²θ`.

```lean
lemma deriv_cot (θ : ℝ) (h : Real.sin θ ≠ 0) :
    deriv (fun s : ℝ => Real.cos s / Real.sin s) θ = -((Real.sin θ ^ 2)⁻¹)
```

## B. The components of a static diagonal chart

> Every chart of `Metrics/` is diagonal in its coordinates, so its components, their symmetry, the
> Kronecker-delta contraction with the inverse and the packaging as a `CoordinateMetric` are the same
> construction whatever the chart; only the diagonal entries differ. They are collected here once, so
> that a chart supplies its three entries and inherits everything else.

**`GeneralRelativity.Metrics.StaticDiagonal`**, a structure, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L176).

> The component data of a static diagonal chart: the diagonal entries `g_{μμ}` of the covariant
> metric and `g^{μμ}` of its inverse, the regular chart, and the reciprocity of the two diagonals
> there. A chart builds this from its own scales and then reads its components off it.

```lean
structure StaticDiagonal where
  /-- The diagonal entries `g_{μμ}` of the covariant metric. -/
  diag : SpaceTime 3 → Fin 1 ⊕ Fin 3 → ℝ
  /-- The diagonal entries `g^{μμ}` of the inverse metric. -/
  diagInv : SpaceTime 3 → Fin 1 ⊕ Fin 3 → ℝ
  /-- The regular chart, on which the metric is nondegenerate. -/
  regular : Set (SpaceTime 3)
  /-- The regular chart is the set of points at which no diagonal entry vanishes. -/
  mem_regular : ∀ x, x ∈ regular ↔ ∀ i, diag x i ≠ 0
  /-- The two diagonals are reciprocal on the regular chart. -/
  inv : ∀ x ∈ regular, ∀ i, diag x i * diagInv x i = 1
```

**`GeneralRelativity.Metrics.StaticDiagonal.gComp`**, a def, [line 193](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L193).

> The covariant component `g_{μν}` of a static diagonal chart.

```lean
noncomputable def gComp (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.StaticDiagonal.ginvComp`**, a def, [line 197](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L197).

> The contravariant component `g^{μν}` of a static diagonal chart.

```lean
noncomputable def ginvComp (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.StaticDiagonal.gComp_diag`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L202).

> A diagonal entry of the covariant metric.

```lean
lemma gComp_diag (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) : C.gComp x μ μ = C.diag x μ
```

**`GeneralRelativity.Metrics.StaticDiagonal.ginvComp_diag`**, a lemma, [line 207](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L207).

> A diagonal entry of the inverse metric.

```lean
lemma ginvComp_diag (x : SpaceTime 3) (μ : Fin 1 ⊕ Fin 3) : C.ginvComp x μ μ = C.diagInv x μ
```

**`GeneralRelativity.Metrics.StaticDiagonal.gComp_off`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L212).

> Off-diagonal metric components vanish, so the metric is diagonal.

```lean
lemma gComp_off (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3} (h : μ ≠ ν) : C.gComp x μ ν = 0
```

**`GeneralRelativity.Metrics.StaticDiagonal.ginvComp_off`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L217).

> Off-diagonal inverse metric components vanish, so the inverse metric is diagonal.

```lean
lemma ginvComp_off (x : SpaceTime 3) {μ ν : Fin 1 ⊕ Fin 3} (h : μ ≠ ν) : C.ginvComp x μ ν = 0
```

**`GeneralRelativity.Metrics.StaticDiagonal.gComp_symm`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L221).

> The components of a static diagonal chart are symmetric, `g_{μν} = g_{νμ}`.

```lean
lemma gComp_symm (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) : C.gComp x μ ν = C.gComp x ν μ
```

**`GeneralRelativity.Metrics.StaticDiagonal.sum_gComp_mul_ginvComp`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L228).

> On the regular chart a static diagonal chart and its inverse contract to the Kronecker delta,
> `∑ ρ, g_{μρ} g^{ρν} = δ_μ^ν`.

```lean
lemma sum_gComp_mul_ginvComp (x : SpaceTime 3) (hx : x ∈ C.regular) (μ ν : Fin 1 ⊕ Fin 3) :
    (∑ ρ : Fin 1 ⊕ Fin 3, C.gComp x μ ρ * C.ginvComp x ρ ν) = if μ = ν then 1 else 0
```

**`GeneralRelativity.Metrics.StaticDiagonal.eventually_regular`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L249).

> The chart of regular points of a static diagonal chart is open: regularity persists on a
> neighbourhood, as soon as the diagonal entries are continuous there.

```lean
lemma eventually_regular {x : SpaceTime 3} (hx : x ∈ C.regular)
    (h : ∀ i, ContinuousAt (fun y : SpaceTime 3 => C.diag y i) x) :
    ∀ᶠ y in nhds x, y ∈ C.regular
```

**`GeneralRelativity.Metrics.StaticDiagonal.toCoordinateMetric`**, a def, [line 257](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L257).

> A static diagonal chart as a `CoordinateMetric 3` on its regular chart.

```lean
noncomputable def toCoordinateMetric : CoordinateMetric 3
```

**`GeneralRelativity.Metrics.StaticDiagonal.toCoordinateMetric_domain`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L263).

> The regular chart of the packaged coordinate metric is `C.regular`.

```lean
lemma toCoordinateMetric_domain : C.toCoordinateMetric.domain = C.regular
```

**`GeneralRelativity.Metrics.StaticDiagonal.toCoordinateMetric_gComp`**, a lemma, [line 267](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L267).

> The covariant components of the packaged coordinate metric are `C.gComp`.

```lean
lemma toCoordinateMetric_gComp (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    C.toCoordinateMetric.gComp x μ ν = C.gComp x μ ν
```

**`GeneralRelativity.Metrics.StaticDiagonal.toCoordinateMetric_ginvComp`**, a lemma, [line 273](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean#L273).

> The contravariant components of the packaged coordinate metric are `C.ginvComp`.

```lean
lemma toCoordinateMetric_ginvComp (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    C.toCoordinateMetric.ginvComp x μ ν = C.ginvComp x μ ν
```

## Depends on

- [Coordinate metric fields](coordinatemetric-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Basic.lean)
