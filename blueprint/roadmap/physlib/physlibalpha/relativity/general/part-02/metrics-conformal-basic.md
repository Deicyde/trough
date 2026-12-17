---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Conformal.conformal, GeneralRelativity.Metrics.Conformal.conformal_domain, GeneralRelativity.Metrics.Conformal.conformal_gComp, GeneralRelativity.Metrics.Conformal.conformal_ginvComp
statement: formalized
proof: formalized
---

# Conformal rescalings of a coordinate metric

The module `PhyslibAlpha.Relativity.General.Metrics.Conformal.Basic`, [PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean): 4 declarations, 4 with a docstring.

> Conformal transformations `g̃ = φ g` of a spacetime metric and their inverse `φ⁻¹ g⁻¹`

## i. Overview

> A conformal rescaling multiplies a spacetime metric `g_{μν}` by a nowhere-vanishing scalar factor
> `φ`, and the inverse metric by `φ⁻¹`. On a coordinate chart the rescaled metric is again a
> `CoordinateMetric`, so the rescaling is packaged as `conformal` with the domain restricted to the
> points where `φ` does not vanish. This is the Jordan-to-Einstein frame transformation of
> scalar-tensor theories, and the setting for conformally flat spacetimes such as Nordström's.

## ii. Key results

> - `conformal` : the rescaled metric `φ g` with inverse `φ⁻¹ g⁻¹` as a `CoordinateMetric`
> - `conformal_gComp`, `conformal_ginvComp` : its component functions
> - `conformal_domain` : the chart on which the rescaled metric is regular

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D, the conformal transformation of the metric and
>   of its inverse. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=84). [ref: Carroll1997]

## A. Conformal rescaling of a coordinate metric

> Rescaling a metric by a nowhere-vanishing scalar factor preserves symmetry and scales the inverse
> metric by the reciprocal factor.

### A.1. The rescaled metric

> The rescaled covariant components are `φ x * g_{μν}` and the rescaled contravariant components are
> `(φ x)⁻¹ * g^{μν}`, which contract to the Kronecker delta because the two factors cancel.

**`GeneralRelativity.Metrics.Conformal.conformal`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean#L76).

> The conformal rescaling `g̃ = φ g` of a coordinate metric, with inverse `g̃⁻¹ = φ⁻¹ g⁻¹`, on the
> chart where the original metric is regular and `φ` does not vanish.

```lean
noncomputable def conformal {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) :
    CoordinateMetric d
```

**`GeneralRelativity.Metrics.Conformal.conformal_domain`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean#L95).

> The chart domain of a conformal rescaling is the chart domain of the original metric, cut down
> to the points where the conformal factor does not vanish.

```lean
lemma conformal_domain {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) :
    (conformal C φ).domain = {x | x ∈ C.domain ∧ φ x ≠ 0}
```

### A.2. Component functions

> The covariant components are multiplied by `φ` and the contravariant ones by `φ⁻¹` at each point.

**`GeneralRelativity.Metrics.Conformal.conformal_gComp`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean#L107).

> Covariant components of a conformally rescaled metric: `g̃_{μν} = φ g_{μν}`.

```lean
lemma conformal_gComp {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (conformal C φ).gComp x μ ν = φ x * C.gComp x μ ν
```

**`GeneralRelativity.Metrics.Conformal.conformal_ginvComp`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean#L113).

> Contravariant components of a conformally rescaled metric: `g̃^{μν} = φ⁻¹ g^{μν}`.

```lean
lemma conformal_ginvComp {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (conformal C φ).ginvComp x μ ν = (φ x)⁻¹ * C.ginvComp x μ ν
```

## Depends on

- [Coordinate metric fields](../part-01/coordinatemetric-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Basic.lean)
