---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedRicci, GeneralRelativity.Metrics.Linearized.linearizedRicciScalar, GeneralRelativity.Metrics.Linearized.linearizedRicciScalar_def
statement: formalized
proof: formalized
---

# Linearized Ricci curvature

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.RicciCurv`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean): 3 declarations, 3 with a docstring.

> First-order linearized Ricci tensor and scalar curvature for a `MetricPerturbation` around
> Minkowski spacetime.

## i. Overview

> Contracting the first and third indices of the linearized Riemann tensor yields the first-order
> Ricci tensor `R^{(1)}_{ij}`, and taking its Minkowski trace yields the linearized Ricci scalar
> `R^{(1)} = η^{ij} R^{(1)}_{ij}`.

## ii. Key results

> - `linearizedRicci`, `linearizedRicciScalar` : linearized Ricci tensor and Ricci scalar.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Linearized Ricci tensor and scalar curvature

> These contractions assemble the weak-field Ricci curvature entering the linearized Einstein tensor.

**`GeneralRelativity.Metrics.Linearized.linearizedRicci`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean#L60).

> Linearized Ricci tensor `R^{(1)}_{ij} = ∑_r R^{(1)r}_{i r j}`.

```lean
noncomputable def linearizedRicci (P : MetricPerturbation d) (x : SpaceTime d)
    (i j : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicciScalar`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean#L65).

> Linearized Ricci scalar `R^{(1)} = η^{ij} R^{(1)}_{ij}`.

```lean
noncomputable def linearizedRicciScalar (P : MetricPerturbation d) (x : SpaceTime d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.linearizedRicciScalar_def`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean#L71).

> The linearized Ricci scalar is the contraction of the linearized Ricci tensor with the flat
> inverse metric, `R^{(1)} = η^{ij} R^{(1)}_{ij}`.

```lean
lemma linearizedRicciScalar_def (P : MetricPerturbation d) (x : SpaceTime d) :
    linearizedRicciScalar P x =
      ∑ i : Fin 1 ⊕ Fin d, ∑ j : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x i j * linearizedRicci P x i j
```

## Depends on

- [Linearized Riemann curvature](metrics-linearized-riemanncurv.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/RicciCurv.lean)
