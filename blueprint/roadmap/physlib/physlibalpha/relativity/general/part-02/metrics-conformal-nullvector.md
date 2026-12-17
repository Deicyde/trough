---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Conformal.IsNullVector, GeneralRelativity.Metrics.Conformal.sum_conformal_gComp, GeneralRelativity.Metrics.Conformal.isNullVector_conformal_iff
statement: formalized
proof: formalized
---

# Null vectors and conformal invariance

The module `PhyslibAlpha.Relativity.General.Metrics.Conformal.NullVector`, [PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean): 3 declarations, 3 with a docstring.

> The quadratic null-cone condition `g_{μν} v^μ v^ν = 0` and its invariance under nonzero conformal
> rescalings of the metric

## i. Overview

> Light rays propagate along null tangent vectors `v` satisfying `g_{μν} v^μ v^ν = 0`. Because a
> conformal rescaling `g ↦ φ g` multiplies the quadratic form by `φ`, it preserves the null cone
> identically, explaining why conformally flat metrics cannot bend light rays.

## ii. Key results

> - `IsNullVector` : the null-cone predicate `g_{μν} v^μ v^ν = 0`
> - `isNullVector_conformal_iff` : invariance of the null cone under nonzero conformal rescalings

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=84). [ref: Carroll1997]

## A. Null cones

> The light cone is the zero set of the metric quadratic form. A conformal rescaling multiplies that
> quadratic form by the conformal factor, so the cone itself is unchanged.

### A.1. The null-cone predicate

> A vector is null when the metric quadratic form vanishes on it.

**`GeneralRelativity.Metrics.Conformal.IsNullVector`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean#L72).

> The null-cone predicate `g_{μν} v^μ v^ν = 0`: the tangent vector `v` is lightlike for the metric
> `C` at the point `x`.

```lean
def IsNullVector {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (v : Fin 1 ⊕ Fin d → ℝ) : Prop
```

### A.2. Conformal invariance of the null cone

> Multiplying the quadratic form by a nonzero factor does not change its zero set, so light rays are
> conformal invariants: conformally flat spacetimes cannot bend light.

**`GeneralRelativity.Metrics.Conformal.sum_conformal_gComp`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean#L87).

> The metric quadratic form of a conformal rescaling is the original one multiplied by the
> conformal factor.

```lean
lemma sum_conformal_gComp {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (v : Fin 1 ⊕ Fin d → ℝ) :
    (∑ μ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        (conformal C φ).gComp x μ ν * v μ * v ν) =
      φ x * ∑ μ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d, C.gComp x μ ν * v μ * v ν
```

**`GeneralRelativity.Metrics.Conformal.isNullVector_conformal_iff`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean#L97).

> The null cone is invariant under a conformal rescaling at every point where the conformal
> factor does not vanish: `g̃_{μν} v^μ v^ν = 0 ↔ g_{μν} v^μ v^ν = 0`.

```lean
lemma isNullVector_conformal_iff {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hφ : φ x ≠ 0) (v : Fin 1 ⊕ Fin d → ℝ) :
    IsNullVector (conformal C φ) x v ↔ IsNullVector C x v
```

## Depends on

- [Conformal rescalings of a coordinate metric](metrics-conformal-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/NullVector.lean)
