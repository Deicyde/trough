---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.MetricPerturbation, GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp, GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp_symm, GeneralRelativity.Metrics.Linearized.MetricPerturbation.IsC2At, GeneralRelativity.Metrics.Linearized.MetricPerturbation.IsC2At.eventually, GeneralRelativity.Metrics.Linearized.MetricPerturbation.add, GeneralRelativity.Metrics.Linearized.MetricPerturbation.add_hComp, GeneralRelativity.Metrics.Linearized.MetricPerturbation.scale
statement: formalized
proof: formalized
---

# Linearized metric perturbations

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.Basic`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean): 10 declarations, 10 with a docstring.

> A first-order symmetric perturbation `h_{μν}` of the flat metric `η_{μν}` on a coordinate chart
> `SpaceTime d`.

## i. Overview

> In linearized general relativity the metric is expanded around Minkowski spacetime as
> `g_{μν}(x) = η_{μν} + h_{μν}(x)` with `|h_{μν}| ≪ 1`, the background `η` being the flat coordinate
> metric `CoordinateMetric.minkowski`. The perturbation is a genuine `(0, 2)` tensor field: it takes
> values in `ℝT[d, .down, .down]`, so its two lower slots carry the same variance as the metric they
> perturb, and contracting it with the inverse background raises them as for any covariant tensor. A
> `MetricPerturbation` pairs such a field with the pointwise symmetry `h_{μν} = h_{νμ}` that a metric
> perturbation must have.
>
> Component access is through `MetricPerturbation.hComp`, which evaluates the field in the standard
> basis of the tensor species, exactly as `CoordinateMetric.gComp` does for a metric.

## ii. Key results

> - `MetricPerturbation` : a symmetric `(0, 2)` perturbation field `h_{μν}(x)` of the flat metric.
> - `MetricPerturbation.hComp` : the standard-basis components `h_{μν}` of the perturbation.
> - `MetricPerturbation.hComp_symm` : component symmetry `h_{μν}(x) = h_{νμ}(x)`.
> - `MetricPerturbation.IsC2At` : `C²` regularity of every component at a chart point, and
>   `MetricPerturbation.IsC2At.eventually` the same on a neighbourhood.
> - `MetricPerturbation.add`, `MetricPerturbation.add_hComp` : pointwise sum of two
>   perturbations, and its components.
> - `MetricPerturbation.scale`, `MetricPerturbation.hComp_scale` : pointwise multiple of a
>   perturbation, and its components.
> - `MetricPerturbation.ext` : two perturbations with the same field at every chart point are equal.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation`**, a structure, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L67).

> A small symmetric `(0, 2)` perturbation `h_{μν}(x)` of the flat metric `η_{μν}` on a
> coordinate chart.

```lean
structure MetricPerturbation (d : ℕ := 3) where
  /-- The covariant perturbation field `h_{μν}(x)`. -/
  h : SpaceTime d → ℝT[d, .down, .down]
  /-- Pointwise symmetry `h_{μν}(x) = h_{νμ}(x)`. -/
  symm : ∀ x, {h x | μ ν = h x | ν μ}ᵀ
```

## A. The perturbation field and its components

> The metric perturbation is the difference between the perturbed metric and the flat background, so
> it is a rank-`(0, 2)` tensor on the chart rather than a matrix of numbers.

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp`**, a def, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L87).

> Standard-basis component `h_{μν}(x)` of a metric perturbation.

```lean
noncomputable def hComp (P : MetricPerturbation d) (x : SpaceTime d)
    (μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp_symm`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L93).

> A metric perturbation is symmetric in its two indices: `h_{μν} = h_{νμ}` at every chart
> point.

```lean
lemma hComp_symm (P : MetricPerturbation d) (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    P.hComp x μ ν = P.hComp x ν μ
```

## B. Regularity and addition

> First-order curvature needs the components of `h` twice differentiable, and the linearized
> equations are linear, so the perturbation fields carry a pointwise `C²` predicate and a pointwise
> sum.

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.IsC2At`**, a def, [line 114](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L114).

> Every component of a metric perturbation is `C²` at the point `x`.

```lean
def IsC2At (P : MetricPerturbation d) (x : SpaceTime d) : Prop
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.IsC2At.eventually`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L118).

> Pointwise `C²` regularity of a metric perturbation extends to an open neighbourhood.

```lean
lemma IsC2At.eventually {P : MetricPerturbation d} {x : SpaceTime d} (hP : P.IsC2At x) :
    ∀ᶠ y in nhds x, P.IsC2At y
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.add`**, a def, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L125).

> Pointwise sum `(P + Q)_{μν}(x) = P_{μν}(x) + Q_{μν}(x)` of two metric perturbations.

```lean
def add (P Q : MetricPerturbation d) : MetricPerturbation d
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.add_hComp`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L132).

> The components of a pointwise sum are the sums of the components.

```lean
lemma add_hComp (P Q : MetricPerturbation d) (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (P.add Q).hComp x μ ν = P.hComp x μ ν + Q.hComp x μ ν
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.scale`**, a def, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L139).

> Pointwise multiple `(c h)_{μν}(x) = c h_{μν}(x)` of a metric perturbation, so that
> perturbations of a fixed chart can be rescaled.

```lean
noncomputable def scale (c : ℝ) (P : MetricPerturbation d) : MetricPerturbation d
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp_scale`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L146).

> The components of a pointwise multiple are the multiples of the components.

```lean
lemma hComp_scale (c : ℝ) (P : MetricPerturbation d) (x : SpaceTime d)
    (μ ν : Fin 1 ⊕ Fin d) :
    (MetricPerturbation.scale c P).hComp x μ ν = c * P.hComp x μ ν
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.ext`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean#L153).

> Two perturbations are equal once their fields agree at every chart point.

```lean
lemma ext {P Q : MetricPerturbation d} (h : ∀ x, P.h x = Q.h x) : P = Q
```

## Depends on

- [Coordinate metric fields](../part-01/coordinatemetric-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Basic.lean)
