---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.deriv_christoffel_of_zero, GeneralRelativity.Metrics.Spherical.deriv_christoffel_comp_radius, GeneralRelativity.Metrics.Spherical.deriv_christoffel_comp_polar, GeneralRelativity.Metrics.Spherical.deriv_christoffel_one_div_radius, GeneralRelativity.Metrics.Spherical.deriv_christoffel_cot, GeneralRelativity.Metrics.Spherical.deriv_christoffel_ttr_ne_radius, GeneralRelativity.Metrics.Spherical.deriv_christoffel_one_div_radius_ne_radius, GeneralRelativity.Metrics.Spherical.deriv_christoffel_cot_ne_polar
statement: formalized
proof: formalized
---

# Ricci curvature of the static spherical metric

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.RicciCurv`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean): 15 declarations, 15 with a docstring; 12 private, not shown.

> The Ricci tensor and the Ricci scalar of `ds² = -f(r) dt² + f(r)⁻¹ dr² + r² dΩ²`, computed from the
> Christoffel table and its derivatives.

## i. Overview

> The Ricci tensor is the trace `Ric_{σν} = ∑ ρ, R^ρ_{σρν}` of the coordinate Riemann tensor, so each
> component combines two derivatives of the connection with a contraction of connection products. For
> a static spherically symmetric metric the connection is the table `christoffel`: its `t`- and
> `φ`-derivatives vanish, and its `r`- and `θ`-derivatives are the profiles differentiated in
> `Metrics/Spherical/ChristoffelDeriv.lean`.
>
> This module computes the four diagonal components, the ones entering the field equations of the
> Schwarzschild, Kottler and Reissner–Nordström spacetimes: `Ric_{tt}` and `Ric_{rr}` carry the
> second derivative of `f`, while `Ric_{θθ}` and `Ric_{φφ}` depend on `f` and `f'` alone. Contracting
> them against the inverse metric gives the Ricci scalar, which is the trace of the field equations.
>
> The twelve remaining components vanish. The chart is diagonal, so every symbol that could reach the
> trace is differentiated in a direction in which it is constant, and the products that survive are
> indexed by two different directions.
>
> A trace differentiates every symbol, including the fifty-five that vanish, and it writes the lower
> indices in the order the trace produces. Section A therefore identifies a symbol by its profile
> alone, so that the components below name only the derivatives they use, and each component then
> reduces to an identity in `f`, `f'`, `f''`, `r` and `sin θ` that `field_simp` and `ring` close.

## ii. Key results

> - `Metrics.Spherical.ricci_tt` : `Ric_{tt} = f (r f'' + 2 f') / (2 r)`.
> - `Metrics.Spherical.ricci_rr` : `Ric_{rr} = -(r f'' + 2 f') / (2 r f)`.
> - `Metrics.Spherical.ricci_thetatheta` : `Ric_{θθ} = 1 - f - r f'`.
> - `Metrics.Spherical.ricci_phiphi` : `Ric_{φφ} = (1 - f - r f') sin²θ`.
> - `Metrics.Spherical.ricciComp_eq_zero_of_ne` : `Ric_{σν} = 0` for `σ ≠ ν`.
> - `Metrics.Spherical.ricciScalar_eq` : `R = (-r² f'' - 4 r f' - 2 f + 2) / r²`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 (Sec. 8.4).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. Derivatives of a symbol identified by its profile

> `Metrics/Spherical/ChristoffelDeriv.lean` differentiates the seven symbols whose profile is
> tabulated there, in the index order in which the Christoffel symbols are read off the metric. A
> Ricci trace instead differentiates every symbol of the table, including the vanishing ones, and it
> produces the lower indices in the order `(σ, ρ)` of the trace. These three lemmas cover that: each
> receives the profile of the symbol and returns its derivative, so the component proofs below can
> identify a term by its value.

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_of_zero`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L94).

> A symbol that vanishes everywhere has vanishing coordinate derivatives, so it contributes
> nothing to a curvature trace.

```lean
lemma deriv_christoffel_of_zero (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j μ : Fin 1 ⊕ Fin 3) (h : ∀ y : SpaceTime 3, christoffel S y k i j = 0) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x = 0
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_comp_radius`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L107).

> The derivative of a symbol whose profile depends on the radius alone is `ψ'(r)` in the radial
> direction and vanishes in the other three, whichever index order the symbol is written in.

```lean
lemma deriv_christoffel_comp_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3) (ψ : ℝ → ℝ)
    (h : ∀ y : SpaceTime 3, christoffel S y k i j = ψ (radius y))
    (hψ : DifferentiableAt ℝ ψ (radius x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x =
      deriv ψ (radius x) * (if μ = Sum.inr 0 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_comp_polar`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L123).

> The derivative of a symbol whose profile depends on the polar angle alone is `ψ'(θ)` in the
> polar direction and vanishes in the other three.

```lean
lemma deriv_christoffel_comp_polar (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3) (ψ : ℝ → ℝ)
    (h : ∀ y : SpaceTime 3, christoffel S y k i j = ψ (polar y))
    (hψ : DifferentiableAt ℝ ψ (polar x)) (μ : Fin 1 ⊕ Fin 3) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x =
      deriv ψ (polar x) * (if μ = Sum.inr 1 then 1 else 0)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_one_div_radius`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L139).

> The radial derivative of a symbol whose profile is `1/r`, such as `Γ^θ_{rθ}` and `Γ^θ_{θr}`,
> in whichever order its lower indices are written.

```lean
lemma deriv_christoffel_one_div_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3) (h : ∀ y : SpaceTime 3, christoffel S y k i j = 1 / radius y) :
    ∂_ (Sum.inr 0) (fun y => (toCoordinateMetric S).christoffel y k i j) x =
      deriv (fun s : ℝ => 1 / s) (radius x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_cot`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L155).

> The polar derivative of a symbol whose profile is `cos θ / sin θ`, such as `Γ^φ_{θφ}` and
> `Γ^φ_{φθ}`, in whichever order its lower indices are written.

```lean
lemma deriv_christoffel_cot (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3)
    (h : ∀ y : SpaceTime 3, christoffel S y k i j = Real.cos (polar y) / Real.sin (polar y)) :
    ∂_ (Sum.inr 1) (fun y => (toCoordinateMetric S).christoffel y k i j) x =
      deriv (fun s : ℝ => Real.cos s / Real.sin s) (polar x)
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_ttr_ne_radius`**, a lemma, [line 173](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L173).

> A symbol whose profile is `f'/(2f)` depends on the radius alone, so its derivative in the time,
> polar and azimuthal directions vanishes.

```lean
lemma deriv_christoffel_ttr_ne_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    (k i j : Fin 1 ⊕ Fin 3)
    (h : ∀ y : SpaceTime 3,
      christoffel S y k i j = deriv S.metricFn (radius y) / (2 * S.metricFn (radius y)))
    (μ : Fin 1 ⊕ Fin 3) (hμ : μ ≠ Sum.inr 0) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x = 0
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_one_div_radius_ne_radius`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L195).

> A symbol whose profile is `1/r` depends on the radius alone, so its derivative in the time,
>   polar
> and azimuthal directions vanishes.

```lean
lemma deriv_christoffel_one_div_radius_ne_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3) (h : ∀ y : SpaceTime 3, christoffel S y k i j = 1 / radius y)
    (μ : Fin 1 ⊕ Fin 3) (hμ : μ ≠ Sum.inr 0) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x = 0
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_cot_ne_polar`**, a lemma, [line 211](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L211).

> A symbol whose profile is `cot θ` depends on the polar angle alone, so its derivative in the
> time, radial and azimuthal directions vanishes.

```lean
lemma deriv_christoffel_cot_ne_polar (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (k i j : Fin 1 ⊕ Fin 3)
    (h : ∀ y : SpaceTime 3, christoffel S y k i j = Real.cos (polar y) / Real.sin (polar y))
    (μ : Fin 1 ⊕ Fin 3) (hμ : μ ≠ Sum.inr 1) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y k i j) x = 0
```

**`GeneralRelativity.Metrics.Spherical.deriv_christoffel_rrr_ne_radius`**, a lemma, [line 229](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L229).

> The radial symbol `Γ^r_{rr}` depends on the radius alone, so its derivative in the other three
> directions vanishes.

```lean
lemma deriv_christoffel_rrr_ne_radius (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    (μ : Fin 1 ⊕ Fin 3) (hμ : μ ≠ Sum.inr 0) :
    ∂_ μ (fun y => (toCoordinateMetric S).christoffel y (Sum.inr 0) (Sum.inr 0) (Sum.inr 0)) x =
      0
```

## B. The diagonal components

> Each component is the trace of the Riemann tensor over one index of each pair, so the four terms of
> the sum over `ρ` collapse to the two or three whose symbol does not vanish. Every surviving term is
> a radial or polar derivative of a tabulated symbol, and the vanishing ones are removed by
> `deriv_christoffel_of_zero`, which leaves an identity in the profile that `field_simp` and `ring`
> close.

**`GeneralRelativity.Metrics.Spherical.ricci_tt`**, a lemma, [line 256](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L256).

> The time-time component, `Ric_{tt} = f (r f'' + 2 f') / (2 r)`. It carries the second derivative
> of the metric function, and is the component the time-time field equation sets to zero.

```lean
lemma ricci_tt (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).ricciComp x (Sum.inl 0) (Sum.inl 0) =
      S.metricFn (radius x) *
        (radius x * deriv (deriv S.metricFn) (radius x) + 2 * deriv S.metricFn (radius x)) /
        (2 * radius x)
```

**`GeneralRelativity.Metrics.Spherical.ricci_rr`**, a lemma, [line 290](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L290).

> The radial component, `Ric_{rr} = -(r f'' + 2 f') / (2 r f)`. It is `-1/f²` times the time-time
> component, the ratio fixed by `g_tt g_rr = -1`.

```lean
lemma ricci_rr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).ricciComp x (Sum.inr 0) (Sum.inr 0) =
      -(radius x * deriv (deriv S.metricFn) (radius x) + 2 * deriv S.metricFn (radius x)) /
        (2 * radius x * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.ricci_thetatheta`**, a lemma, [line 323](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L323).

> The polar component, `Ric_{θθ} = 1 - f - r f'`. Unlike the time and radial components it
> involves no second derivative, which is why the vacuum equations fix `f` from `f'` alone.

```lean
lemma ricci_thetatheta (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).ricciComp x (Sum.inr 1) (Sum.inr 1) =
      1 - S.metricFn (radius x) - radius x * deriv S.metricFn (radius x)
```

**`GeneralRelativity.Metrics.Spherical.ricci_phiphi`**, a lemma, [line 355](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L355).

> The azimuthal component, `Ric_{φφ} = (1 - f - r f') sin²θ`: the polar component scaled by the
> azimuthal scale `sin²θ` of the chart.

```lean
lemma ricci_phiphi (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).ricciComp x (Sum.inr 2) (Sum.inr 2) =
      (1 - S.metricFn (radius x) - radius x * deriv S.metricFn (radius x)) *
        Real.sin (polar x) ^ 2
```

## C. The off-diagonal components

> The chart is diagonal, so `Ric_{σν}` vanishes for `σ ≠ ν`. Every symbol that could reach the
> trace is constant in the direction of the partial derivative that hits it: a symbol with a
> radial profile is differentiated in time or in an angle, and one with a polar profile in the
> radius. The surviving products are indexed by two different directions, so they vanish too.
>
> `ricciComp_eq_zero_of_ne` is the public statement. Its twelve ordered pairs are proved as
> file-local lemmas, one per pair, so that each case stays short and readable.

**`GeneralRelativity.Metrics.Spherical.ricciComp_eq_zero_of_ne`**, a lemma, [line 700](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L700).

> Every off-diagonal Ricci component vanishes: `Ric_{σν} = 0` for distinct indices `σ` and `ν`.
> The chart is diagonal, so each symbol the trace reaches is either identically zero or constant in
> the direction its partial derivative uses.

```lean
lemma ricciComp_eq_zero_of_ne (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x))
    {σ ν : Fin 1 ⊕ Fin 3} (hσν : σ ≠ ν) :
    (toCoordinateMetric S).ricciComp x σ ν = 0
```

## D. The Ricci scalar

> Contracting the diagonal Ricci tensor against the diagonal inverse metric leaves the single sum
> `∑ σ, g^{σσ} Ric_{σσ}`, that is `-(1/f) Ric_{tt} + f Ric_{rr} + r⁻² Ric_{θθ} + r⁻² sin⁻²θ Ric_{φφ}`.
> The `sin²θ` of `Ric_{φφ}` cancels the `sin⁻²θ` of the inverse metric, so the scalar depends on the
> radius alone.

**`GeneralRelativity.Metrics.Spherical.ricciScalar_eq`**, a lemma, [line 737](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean#L737).

> The Ricci scalar `R = (-r² f'' - 4 r f' - 2 f + 2) / r²`, the trace of the field equations.

```lean
lemma ricciScalar_eq (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).ricciScalar x =
      (-((radius x) ^ 2) * deriv (deriv S.metricFn) (radius x) -
          4 * radius x * deriv S.metricFn (radius x) - 2 * S.metricFn (radius x) + 2) /
        (radius x) ^ 2
```

## Depends on

- [Ricci scalar of a coordinate metric](../part-01/coordinatemetric-ricciscalar.md)
- [The Christoffel table of a static spherically symmetric metric](metrics-spherical-tables.md)

## Proof depends on

- [Derivatives of the static spherical Christoffel symbols](metrics-spherical-christoffelderiv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/RicciCurv.lean)
