---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedEinstein, GeneralRelativity.Metrics.Linearized.linearizedEinstein_def, GeneralRelativity.Metrics.Linearized.sum_ginvComp_mul_linearizedEinstein
statement: formalized
proof: formalized
---

# Linearized Einstein tensor

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.EinsteinCurv`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean): 3 declarations, 3 with a docstring.

> First-order linearized Einstein tensor for a `MetricPerturbation` around Minkowski spacetime.

## i. Overview

> Forming the trace-reversed combination `G^{(1)}_{ij} = R^{(1)}_{ij} - ½ η_{ij} R^{(1)}` defines
> the first-order Einstein tensor around Minkowski spacetime, supplying the gravitational field
> operator for linearized gauge invariance, Lorenz-gauge wave equations, gravitational radiation, and
> the Newtonian Poisson limit.

## ii. Key results

> - `linearizedEinstein` : linearized Einstein tensor `G^{(1)}_{ij}`.
> - `linearizedEinstein_def` : its components `R^{(1)}_{ij} - ½ η_{ij} R^{(1)}`.
> - `sum_ginvComp_mul_linearizedEinstein` : the contraction `η^{ij} G^{(1)}_{ij}`, which is
>   `(1 - (1 + d)/2) R^{(1)}`, and so `-R^{(1)}` in four dimensions.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Linearized Einstein tensor

> The weak-field Einstein tensor is the trace-reversed linearized Ricci tensor on Minkowski
> background.

**`GeneralRelativity.Metrics.Linearized.linearizedEinstein`**, a def, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean#L64).

> Linearized Einstein tensor `G^{(1)}_{ij} = R^{(1)}_{ij} - ½ η_{ij} R^{(1)}`.

```lean
noncomputable def linearizedEinstein (P : MetricPerturbation d) (x : SpaceTime d)
    (i j : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.linearizedEinstein_def`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean#L71).

> The components of the linearized Einstein tensor,
> `G^{(1)}_{ij} = R^{(1)}_{ij} - ½ η_{ij} R^{(1)}`.

```lean
lemma linearizedEinstein_def (P : MetricPerturbation d) (x : SpaceTime d)
    (i j : Fin 1 ⊕ Fin d) :
    linearizedEinstein P x i j = linearizedRicci P x i j
      - (1 / 2) * (CoordinateMetric.minkowski d).gComp x i j * linearizedRicciScalar P x
```

**`GeneralRelativity.Metrics.Linearized.sum_ginvComp_mul_linearizedEinstein`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean#L78).

> The inverse-metric contraction of the linearized Einstein components is `(1 - (1 + d)/2)`
> times the linearized Ricci scalar: `∑ η^{ij} G^{(1)}_{ij} = (1 - (1 + d)/2) R^{(1)}`.

```lean
lemma sum_ginvComp_mul_linearizedEinstein (P : MetricPerturbation d) (x : SpaceTime d) :
    (∑ i : Fin 1 ⊕ Fin d, ∑ j : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x i j * linearizedEinstein P x i j) =
      (1 - ((d : ℝ) + 1) / 2) * linearizedRicciScalar P x
```

## Depends on

- [Linearized Ricci curvature](metrics-linearized-riccicurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinCurv.lean)
