---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedChristoffel_add, GeneralRelativity.Metrics.Linearized.linearizedRiemann_add, GeneralRelativity.Metrics.Linearized.linearizedRicci_add, GeneralRelativity.Metrics.Linearized.linearizedRicciScalar_add, GeneralRelativity.Metrics.Linearized.linearizedEinstein_add, GeneralRelativity.Metrics.Linearized.linearizedChristoffel_scale, GeneralRelativity.Metrics.Linearized.linearizedRiemann_scale, GeneralRelativity.Metrics.Linearized.linearizedRicci_scale
statement: formalized
proof: formalized
---

# Linearity of the linearized curvature

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.Linearity`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean): 10 declarations, 10 with a docstring.

> The first-order Christoffel symbols, Riemann and Ricci tensors, Ricci scalar and Einstein tensor are
> linear in the metric perturbation.

## i. Overview

> The linearized curvature is built from the components of the perturbation by first derivatives,
> sums weighted by the constant background metric and constant combinations of those sums, so all of
> it is linear in the perturbation. This module records additivity and homogeneity from the
> Christoffel symbols up to the Einstein tensor. What it is for is superposition: weak-field solutions
> add, so the field equations of a sum of sources are the sum of the field equations of the individual
> sources.

## ii. Key results

> - `linearizedChristoffel_add`, `linearizedRiemann_add`, `linearizedRicci_add`,
>   `linearizedRicciScalar_add`, `linearizedEinstein_add` : additivity in the perturbation.
> - `linearizedChristoffel_scale`, `linearizedRiemann_scale`, `linearizedRicci_scale`,
>   `linearizedRicciScalar_scale`, `linearizedEinstein_scale` : homogeneity in the perturbation.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18 (Sec. 18.1).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Additivity in the perturbation

> Additivity propagates from the perturbation through the derivatives and the contractions with the
> constant background metric, so the field equations of a sum of perturbations are the sums of their
> field equations.

**`GeneralRelativity.Metrics.Linearized.linearizedChristoffel_add`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L69).

> The first-order Christoffel symbols are additive in the perturbation.

```lean
lemma linearizedChristoffel_add {P Q : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (hQ : Q.IsC2At x) (ρ μ ν : Fin 1 ⊕ Fin d) :
    linearizedChristoffel (P.add Q) x ρ μ ν =
      linearizedChristoffel P x ρ μ ν + linearizedChristoffel Q x ρ μ ν
```

**`GeneralRelativity.Metrics.Linearized.linearizedRiemann_add`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L97).

> The first-order Riemann curvature is additive in the perturbation.

```lean
lemma linearizedRiemann_add {P Q : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (hQ : Q.IsC2At x) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    linearizedRiemann (P.add Q) x ρ σ μ ν =
      linearizedRiemann P x ρ σ μ ν + linearizedRiemann Q x ρ σ μ ν
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicci_add`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L120).

> The first-order Ricci tensor is additive in the perturbation.

```lean
lemma linearizedRicci_add {P Q : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (hQ : Q.IsC2At x) (i j : Fin 1 ⊕ Fin d) :
    linearizedRicci (P.add Q) x i j = linearizedRicci P x i j + linearizedRicci Q x i j
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicciScalar_add`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L127).

> The first-order Ricci scalar is additive in the perturbation.

```lean
lemma linearizedRicciScalar_add {P Q : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (hQ : Q.IsC2At x) :
    linearizedRicciScalar (P.add Q) x =
      linearizedRicciScalar P x + linearizedRicciScalar Q x
```

**`GeneralRelativity.Metrics.Linearized.linearizedEinstein_add`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L147).

> The first-order Einstein tensor is additive in the perturbation, so the linearized field
> equations are linear.

```lean
lemma linearizedEinstein_add {P Q : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (hQ : Q.IsC2At x) (i j : Fin 1 ⊕ Fin d) :
    linearizedEinstein (P.add Q) x i j =
      linearizedEinstein P x i j + linearizedEinstein Q x i j
```

## B. Homogeneity in the perturbation

> The same operations are homogeneous, so a multiple of a perturbation has the multiple of its
> curvature.

**`GeneralRelativity.Metrics.Linearized.linearizedChristoffel_scale`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L165).

> The first-order Christoffel symbols are homogeneous in the perturbation.

```lean
lemma linearizedChristoffel_scale (c : ℝ) {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (ρ μ ν : Fin 1 ⊕ Fin d) :
    linearizedChristoffel (MetricPerturbation.scale c P) x ρ μ ν =
      c * linearizedChristoffel P x ρ μ ν
```

**`GeneralRelativity.Metrics.Linearized.linearizedRiemann_scale`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L186).

> The first-order Riemann curvature is homogeneous in the perturbation.

```lean
lemma linearizedRiemann_scale (c : ℝ) {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    linearizedRiemann (MetricPerturbation.scale c P) x ρ σ μ ν =
      c * linearizedRiemann P x ρ σ μ ν
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicci_scale`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L205).

> The first-order Ricci tensor is homogeneous in the perturbation.

```lean
lemma linearizedRicci_scale (c : ℝ) {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (i j : Fin 1 ⊕ Fin d) :
    linearizedRicci (MetricPerturbation.scale c P) x i j = c * linearizedRicci P x i j
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicciScalar_scale`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L212).

> The first-order Ricci scalar is homogeneous in the perturbation.

```lean
lemma linearizedRicciScalar_scale (c : ℝ) {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) :
    linearizedRicciScalar (MetricPerturbation.scale c P) x =
      c * linearizedRicciScalar P x
```

**`GeneralRelativity.Metrics.Linearized.linearizedEinstein_scale`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean#L223).

> The first-order Einstein tensor is homogeneous in the perturbation.

```lean
lemma linearizedEinstein_scale (c : ℝ) {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (i j : Fin 1 ⊕ Fin d) :
    linearizedEinstein (MetricPerturbation.scale c P) x i j =
      c * linearizedEinstein P x i j
```

## Depends on

- [Linearized Einstein tensor](metrics-linearized-einsteincurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/Linearity.lean)
