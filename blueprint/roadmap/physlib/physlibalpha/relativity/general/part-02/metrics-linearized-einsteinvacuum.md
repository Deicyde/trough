---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum, GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum.add, GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum.scale
statement: formalized
proof: formalized
---

# The linearized vacuum field equations

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.EinsteinVacuum`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean): 3 declarations, 3 with a docstring.

> Away from matter the first-order Einstein tensor vanishes, and weak-field solutions superpose.

## i. Overview

> The exact Einstein tensor vanishes away from matter, so its first-order part vanishes as well:
> this is the linearized vacuum Einstein equation, one equation at each chart point and for each pair
> of indices. Because the first-order Einstein tensor is linear in the perturbation, weak-field
> solutions superpose: the sum of two vacuum solutions is a vacuum solution, and so is a multiple of
> one. That is what lets a gravitational wave be built from its two polarizations and the potential of
> several sources be the sum of the individual potentials.

## ii. Key results

> - `linearizedEinsteinVacuum` : the linearized vacuum field equations `G^{(1)}_{ij} = 0`.
> - `linearizedEinsteinVacuum.add`, `linearizedEinsteinVacuum.scale` : the vacuum equations are solved
>   by sums and multiples of solutions, that is, weak-field solutions superpose.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18 (Sec. 18.1).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. The linearized vacuum field equations

> Away from matter the exact Einstein tensor vanishes, so its first-order part must vanish as well:
> this is the linearized vacuum Einstein equation, one equation per pair of indices and chart point.

**`GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum`**, a def, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean#L67).

> The linearized vacuum field equations: the first-order Einstein tensor vanishes at every chart
> point and for every pair of indices.

```lean
def linearizedEinsteinVacuum (P : MetricPerturbation d) : Prop
```

## B. Superposition of vacuum solutions

> Because the first-order Einstein tensor is additive and homogeneous in the perturbation, the set of
> perturbations that solve the vacuum equations is closed under sums and multiples.

**`GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum.add`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean#L81).

> Superposition of vacuum solutions: the sum of two twice differentiable perturbations that each
> solve the linearized vacuum equations solves them too.

```lean
lemma linearizedEinsteinVacuum.add {P Q : MetricPerturbation d}
    (hP : ∀ x, P.IsC2At x) (hQ : ∀ x, Q.IsC2At x)
    (hvP : linearizedEinsteinVacuum P) (hvQ : linearizedEinsteinVacuum Q) :
    linearizedEinsteinVacuum (P.add Q)
```

**`GeneralRelativity.Metrics.Linearized.linearizedEinsteinVacuum.scale`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean#L89).

> Rescaling a vacuum solution gives another vacuum solution.

```lean
lemma linearizedEinsteinVacuum.scale (c : ℝ) {P : MetricPerturbation d}
    (hP : ∀ x, P.IsC2At x) (hv : linearizedEinsteinVacuum P) :
    linearizedEinsteinVacuum (MetricPerturbation.scale c P)
```

## Depends on

- [Linearized Einstein tensor](metrics-linearized-einsteincurv.md)

## Proof depends on

- [Linearity of the linearized curvature](metrics-linearized-linearity.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/EinsteinVacuum.lean)
