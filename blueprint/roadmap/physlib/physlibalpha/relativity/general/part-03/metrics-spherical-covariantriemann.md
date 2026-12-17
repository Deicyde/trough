---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trtth, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trtph, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trrth, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trrph, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trthph, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthtph, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthrth, GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthrph
statement: formalized
proof: formalized
---

# Covariant Riemann components of the static spherical chart

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.CovariantRiemann`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean): 21 declarations, 21 with a docstring.

> The fifteen vanishing patterns and the six nonvanishing components of the covariant Riemann
> tensor, from which its symmetries give every component of the chart.

## i. Overview

> A covariant component `R_{ρσμν}` of the static spherical chart pairs the index set `{ρ, σ}`
> with the index set `{μ, ν}`, and it vanishes unless the two sets agree. Only fifteen patterns of
> two distinct pairs occur, so fifteen computations cover all `232` vanishing components; the
> algebraic symmetries of the covariant curvature carry each of them to its four orientations.
>
> Names list the four indices in order, with `t` the time direction, `r` the radius, `th` the polar
> angle and `ph` the azimuth, so `covariantRiemann_zero_trtth` is `R_{t r t th} = 0`.

## ii. Key results

> - `Metrics.Spherical.covariantRiemann_zero_trtth` and its fourteen companions : the vanishing of
>   one representative per pair of distinct index pairs.
> - `Metrics.Spherical.covariantRiemann_trtr` and its five companions : the nonvanishing covariant
>   components, one per index pair.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]

## A. The fifteen patterns of vanishing components

> The representative for each unordered pair of distinct index pairs, in the orientation with the
> first index of each pair smaller than the second.

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trtth`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L66).

> `R_{trtth} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_trtth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inl 0) (Sum.inr 1) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trtph`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L91).

> `R_{trtph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_trtph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inl 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trrth`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L116).

> `R_{trrth} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_trrth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inr 0) (Sum.inr 1) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trrph`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L138).

> `R_{trrph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_trrph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inr 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_trthph`**, a lemma, [line 160](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L160).

> `R_{trthph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_trthph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inr 1) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthtph`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L182).

> `R_{tthtph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tthtph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 1)
      (Sum.inl 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthrth`**, a lemma, [line 204](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L204).

> `R_{tthrth} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tthrth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 1)
      (Sum.inr 0) (Sum.inr 1) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tthrph`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L226).

> `R_{tthrph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tthrph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 1)
      (Sum.inr 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tththph`**, a lemma, [line 248](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L248).

> `R_{tththph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tththph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 1)
      (Sum.inr 1) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tphrth`**, a lemma, [line 270](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L270).

> `R_{tphrth} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tphrth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 2)
      (Sum.inr 0) (Sum.inr 1) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tphrph`**, a lemma, [line 292](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L292).

> `R_{tphrph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tphrph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 2)
      (Sum.inr 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_tphthph`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L314).

> `R_{tphthph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_tphthph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 2)
      (Sum.inr 1) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_rthrph`**, a lemma, [line 336](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L336).

> `R_{rthrph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_rthrph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 0) (Sum.inr 1)
      (Sum.inr 0) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_rththph`**, a lemma, [line 358](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L358).

> `R_{rththph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_rththph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 0) (Sum.inr 1)
      (Sum.inr 1) (Sum.inr 2) = 0
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_zero_rphthph`**, a lemma, [line 381](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L381).

> `R_{rphthph} = 0`: the two index pairs differ, so the component carries no
> curvature.

```lean
lemma covariantRiemann_zero_rphthph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 0) (Sum.inr 2)
      (Sum.inr 1) (Sum.inr 2) = 0
```

## B. The six nonvanishing covariant components

> The pairs `{t, r}`, `{t, θ}`, `{t, φ}`, `{r, θ}`, `{r, φ}` and `{θ, φ}` are the only index pairs
> whose curvature survives, and their components are the mixed ones of `RiemannCurv` with the first
> index lowered. For the three pairs that do not begin with an index whose mixed component is known,
> the antisymmetry moves the leading index into place first.

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_trtr`**, a lemma, [line 414](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L414).

> `R_{trtr} = f''/2` for the profile `f`.

```lean
lemma covariantRiemann_trtr (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hf' : DifferentiableAt ℝ (deriv S.metricFn) (radius x)) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 0)
      (Sum.inl 0) (Sum.inr 0) =
    deriv (deriv S.metricFn) (radius x) / 2
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_tthtth`**, a lemma, [line 427](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L427).

> `R_{tθtθ} = r f' f / 2`.

```lean
lemma covariantRiemann_tthtth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 1)
      (Sum.inl 0) (Sum.inr 1) =
    radius x * deriv S.metricFn (radius x) * S.metricFn (radius x) / 2
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_tphtph`**, a lemma, [line 439](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L439).

> `R_{tφtφ} = r f' f sin²θ / 2`.

```lean
lemma covariantRiemann_tphtph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inl 0) (Sum.inr 2)
      (Sum.inl 0) (Sum.inr 2) =
    radius x * deriv S.metricFn (radius x) * S.metricFn (radius x) * Real.sin (polar x) ^ 2 /
      2
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_rthrth`**, a lemma, [line 452](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L452).

> `R_{rθrθ} = -r f'/(2 f)`.

```lean
lemma covariantRiemann_rthrth (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hdom : (toCoordinateMetric S).domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => (toCoordinateMetric S).gComp y i j) x) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 0) (Sum.inr 1)
      (Sum.inr 0) (Sum.inr 1) =
    -(radius x * deriv S.metricFn (radius x)) / (2 * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_rphrph`**, a lemma, [line 477](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L477).

> `R_{rφrφ} = -r f' sin²θ / (2 f)`.

```lean
lemma covariantRiemann_rphrph (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hdom : (toCoordinateMetric S).domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => (toCoordinateMetric S).gComp y i j) x) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 0) (Sum.inr 2)
      (Sum.inr 0) (Sum.inr 2) =
    -(radius x * deriv S.metricFn (radius x) * Real.sin (polar x) ^ 2) /
      (2 * S.metricFn (radius x))
```

**`GeneralRelativity.Metrics.Spherical.covariantRiemann_thphthph`**, a lemma, [line 503](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean#L503).

> `R_{θφθφ} = r² sin²θ (1 - f)`.

```lean
lemma covariantRiemann_thphthph (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hcont : ContinuousAt S.metricFn (radius x))
    (hd : ∀ᶠ s in nhds (radius x), DifferentiableAt ℝ S.metricFn s)
    (hf : DifferentiableAt ℝ S.metricFn (radius x)) (hf0 : S.metricFn (radius x) ≠ 0)
    (hdom : (toCoordinateMetric S).domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => (toCoordinateMetric S).gComp y i j) x) :
    (toCoordinateMetric S).covariantRiemannComp x (Sum.inr 1) (Sum.inr 2)
      (Sum.inr 1) (Sum.inr 2) =
    radius x ^ 2 * Real.sin (polar x) ^ 2 * (1 - S.metricFn (radius x))
```

## Depends on

- [Covariant coordinate Riemann curvature](../part-01/coordinatemetric-covariantriemann.md)
- [Static spherically symmetric metrics](../part-02/metrics-spherical-basic.md)

## Proof depends on

- [Kretschmann scalar of the static spherical chart](metrics-spherical-kretschmann.md)
- [Ricci curvature of the static spherical metric](metrics-spherical-riccicurv.md)
- [Riemann curvature of the static spherical metric](metrics-spherical-riemanncurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/CovariantRiemann.lean)
