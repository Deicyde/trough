---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.lorenzDivergence, GeneralRelativity.Metrics.Linearized.lorenzDivergence_def, GeneralRelativity.Metrics.Linearized.IsLorenzGauge
statement: formalized
proof: formalized
---

# Lorenz gauge

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.LorenzGauge`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean): 3 declarations, 3 with a docstring.

## i. Overview

> The divergence `∂^i h̄_{ij}` of a trace-reversed perturbation is a vector, and in the Lorenz
> (harmonic, de Donder) gauge it vanishes. That condition is what makes the linearized Einstein
> equations a wave equation: away from the source the trace-reversed perturbation then satisfies
> `□h̄_{ij} = 0` rather than a coupled system. The gauge is reachable because a pure-gauge shift
> `δh_{μν} = ∂_μ ξ_ν + ∂_ν ξ_μ` shifts the divergence by a flat d'Alembertian of `ξ`, which can be
> solved for any prescribed divergence. The module defines the divergence of a trace-reversed
> perturbation and the gauge condition itself; the flat wave operator to which the condition
> simplifies the field equations is `minkowskiDalembertian`, in the spacetime derivative tree.

## ii. Key results

> - `lorenzDivergence` : the divergence `∂^i h̄_{ij}` of the trace-reversed perturbation.
> - `lorenzDivergence_def` : the divergence as a double contraction of the perturbation gradient with
>   the flat inverse metric.
> - `IsLorenzGauge` : the Lorenz gauge condition `∂^i h̄_{ij} = 0`, whose vanishing simplifies the
>   field equations to a wave equation.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Lorenz gauge

> Contracting the derivatives of the trace-reversed perturbation with the flat inverse metric gives
> the Lorenz gauge divergence `∂^j h̄_{ij}`, whose vanishing is the Lorenz (de Donder) gauge
> condition. In this gauge the linearized Einstein equations reduce to a wave equation for `h̄`.

**`GeneralRelativity.Metrics.Linearized.lorenzDivergence`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean#L72).

> The Lorenz gauge divergence `∂^i h̄_{ij} = η^{ik} ∂_k h̄_{ij}` of a trace-reversed
> perturbation, the flat-inverse-metric contraction of the gradient of `h̄`.

```lean
noncomputable def lorenzDivergence (P : MetricPerturbation d) (x : SpaceTime d)
    (j : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.lorenzDivergence_def`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean#L80).

> The divergence is a double contraction of the gradient of the trace-reversed perturbation with
> the flat inverse metric, `∂^i h̄_{ij} = η^{ik} ∂_k h̄_{ij}`.

```lean
lemma lorenzDivergence_def (P : MetricPerturbation d) (x : SpaceTime d) (j : Fin 1 ⊕ Fin d) :
    lorenzDivergence P x j =
      ∑ i : Fin 1 ⊕ Fin d, ∑ k : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x i k *
          ∂_ k (fun z => (P.traceReversed).hComp z i j) x
```

**`GeneralRelativity.Metrics.Linearized.IsLorenzGauge`**, a def, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean#L87).

> The Lorenz gauge condition `∂^j h̄_{ij} = 0`.

```lean
def IsLorenzGauge (P : MetricPerturbation d) (x : SpaceTime d) (j : Fin 1 ⊕ Fin d) : Prop
```

## Depends on

- [Trace-reversed metric perturbations](metrics-linearized-tracereversed.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/LorenzGauge.lean)
