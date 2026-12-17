---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Spherical.kretschmannPairContribution, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tr, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tth, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tph, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_rth, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_rph, GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_thph, GeneralRelativity.Metrics.Spherical.kretschmann_eq_pair_sum
statement: formalized
proof: formalized
---

# The value of the Kretschmann scalar of the static spherical chart

The module `PhyslibAlpha.Relativity.General.Metrics.Spherical.KretschmannValue`, [PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean): 9 declarations, 9 with a docstring.

> The scalar evaluated in closed form from the six nonvanishing components of the chart.

## i. Overview

> The Kretschmann scalar contracts four inverse-metric slots against squares of covariant Riemann
> components. In the static spherical chart a covariant component vanishes unless the two index
> pairs agree, so of the `256` summands only the `24` orientations of the six index pairs survive.
> Their values are the six the chart tabulates in `CovariantRiemann`, whose fifteen vanishing
> patterns cover the remaining orientations, and the surviving sum is the rational expression in
> the profile and its first two derivatives.
>
> The six surviving index pairs `{t, r}`, `{t, θ}`, `{t, φ}`, `{r, θ}`, `{r, φ}` and `{θ, φ}` split
> the sum into six independent pieces. Each piece contributes the four orientations of its pair,
> all weighted by the same product of inverse-metric entries and the same squared component, so it
> is the single number `Metrics.Spherical.kretschmannPairContribution`. Section A evaluates the six
> pieces, section B reduces the sum to them, and section C adds the six values.
>
> This is the curvature invariant that separates genuine curvature from a coordinate artefact: it is
> the quantity that blows up at `r = 0` even though the profile and the connection stay finite there,
> and it is constant along the horizon at `r = 2M`, where the chart only appears singular.

## ii. Key results

> - `Metrics.Spherical.kretschmannPairContribution` : the contribution of one index pair to the sum.
> - `Metrics.Spherical.kretschmannPairContribution_tr` and its five companions : the value of each
>   of the six pair contributions.
> - `Metrics.Spherical.kretschmann_eq_pair_sum` : `K` is the sum of the six pair contributions.
> - `Metrics.Spherical.kretschmann_value` : `K = f''² + 4 f'²/r² + 4 (1 - f)²/r⁴`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13 (Sec. 13.5).
>   [ref: mtw\_1973\_gravitation]

## A. The six pair contributions

> A covariant component of the chart pairs the index set `{ρ, σ}` with `{μ, ν}`, and it vanishes
> unless the two sets agree. For a pair `{a, b}` with `a ≠ b` the agreeing orientations are
> `(a, b, a, b)`, `(a, b, b, a)`, `(b, a, a, b)` and `(b, a, b, a)`. The antisymmetries of the
> covariant curvature make the four components alternate in sign, so the four squares coincide and
> the four weights coincide as well, since the inverse metric is diagonal. The pair therefore
> contributes `4 (g^{aa} g^{bb})² R_{abab}²`, which is the definition below, and the six lemmas of
> this section evaluate it for the six pairs.

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution`**, a def, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L86).

> The contribution of one index pair to the Kretschmann sum: the four orientations in which both
> index pairs are `{a, b}`, each weighted by the four diagonal entries of the inverse metric and by
> the square of the covariant component.

```lean
noncomputable def kretschmannPairContribution (S : StaticSphericalMetric) (x : SpaceTime 3)
    (a b : Fin 1 ⊕ Fin 3) : ℝ
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tr`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L92).

> The pair `{t, r}` contributes `(f'')²`.

```lean
lemma kretschmannPairContribution_tr (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 0) =
      (deriv (deriv S.metricFn) (radius x)) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tth`**, a lemma, [line 109](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L109).

> The pair `{t, θ}` contributes `f'²/r²`.

```lean
lemma kretschmannPairContribution_tth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 1) =
      (deriv S.metricFn (radius x)) ^ 2 / (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_tph`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L124).

> The pair `{t, φ}` contributes `f'²/r²`.

```lean
lemma kretschmannPairContribution_tph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 2) =
      (deriv S.metricFn (radius x)) ^ 2 / (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_rth`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L139).

> The pair `{r, θ}` contributes `f'²/r²`.

```lean
lemma kretschmannPairContribution_rth (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inr 0) (Sum.inr 1) =
      (deriv S.metricFn (radius x)) ^ 2 / (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_rph`**, a lemma, [line 160](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L160).

> The pair `{r, φ}` contributes `f'²/r²`.

```lean
lemma kretschmannPairContribution_rph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inr 0) (Sum.inr 2) =
      (deriv S.metricFn (radius x)) ^ 2 / (radius x) ^ 2
```

**`GeneralRelativity.Metrics.Spherical.kretschmannPairContribution_thph`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L181).

> The pair `{θ, φ}` contributes `4 (1 - f)²/r⁴`.

```lean
lemma kretschmannPairContribution_thph (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmannPairContribution S x (Sum.inr 1) (Sum.inr 2) =
      4 * (1 - S.metricFn (radius x)) ^ 2 / (radius x) ^ 4
```

## B. The reduction of the fourfold sum

> Expanding `kretschmann_eq` gives the `256` summands of the fourfold sum. The two parametric
> vanishings of `Metrics.self_first` and `Metrics.self_last` dispose of the `112` summands whose
> indices repeat inside a pair. The antisymmetries and the exchange of the two pairs, oriented as
> rewrite rules, carry every other summand to the orientation in which both pairs increase and
> follow in the order `t < r < θ < φ`, and the fifteen vanishings of `CovariantRiemann` remove the
> summands whose two pairs differ. What remains is the `24` orientations of the six pairs, which
> group into the six contributions of section A.

**`GeneralRelativity.Metrics.Spherical.kretschmann_eq_pair_sum`**, a lemma, [line 216](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L216).

> The Kretschmann scalar of the static spherical chart is the sum of the contributions of the
> six index pairs `{t, r}`, `{t, θ}`, `{t, φ}`, `{r, θ}`, `{r, φ}` and `{θ, φ}`.

```lean
lemma kretschmann_eq_pair_sum (S : StaticSphericalMetric) (x : SpaceTime 3)
    (hx : x ∈ regular S) (hf0 : S.metricFn (radius x) ≠ 0)
    (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmann S x =
      kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 0) +
        kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 1) +
          kretschmannPairContribution S x (Sum.inl 0) (Sum.inr 2) +
            kretschmannPairContribution S x (Sum.inr 0) (Sum.inr 1) +
              kretschmannPairContribution S x (Sum.inr 0) (Sum.inr 2) +
                kretschmannPairContribution S x (Sum.inr 1) (Sum.inr 2)
```

## C. The value of the scalar

> Adding the six contributions of section A, with the four pairs `{t, θ}`, `{t, φ}`, `{r, θ}` and
> `{r, φ}` sharing the value `f'²/r²`, gives the closed form.

**`GeneralRelativity.Metrics.Spherical.kretschmann_value`**, a lemma, [line 407](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean#L407).

> The Kretschmann scalar of the static spherical chart as a function of the profile and its
> first two derivatives: `K = f''² + 4 f'²/r² + 4 (1 - f)²/r⁴`.

```lean
lemma kretschmann_value (S : StaticSphericalMetric) (x : SpaceTime 3) (hx : x ∈ regular S)
    (hf0 : S.metricFn (radius x) ≠ 0) (hc2 : ContDiffAt ℝ 2 S.metricFn (radius x)) :
    kretschmann S x =
      (deriv (deriv S.metricFn) (radius x)) ^ 2 +
        4 * (deriv S.metricFn (radius x)) ^ 2 / (radius x) ^ 2 +
          4 * (1 - S.metricFn (radius x)) ^ 2 / (radius x) ^ 4
```

## Depends on

- [Kretschmann scalar of the static spherical chart](metrics-spherical-kretschmann.md)

## Proof depends on

- [The index algebra of the covariant Riemann components](../part-01/metrics-covariantriemann.md)
- [Covariant Riemann components of the static spherical chart](metrics-spherical-covariantriemann.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Spherical/KretschmannValue.lean)
