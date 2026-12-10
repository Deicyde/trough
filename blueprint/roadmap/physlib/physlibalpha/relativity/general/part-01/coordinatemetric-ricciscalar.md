---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.ricciScalar, GeneralRelativity.CoordinateMetric.ricciScalar_def, GeneralRelativity.CoordinateMetric.ricciScalar_eq_ricciScalarOfRiemann, GeneralRelativity.CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciTensor, GeneralRelativity.CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciComp_swap, GeneralRelativity.CoordinateMetric.ricciScalar_eq_diag, GeneralRelativity.CoordinateMetric.ricciScalar_const
statement: formalized
proof: formalized
---

# Ricci scalar of a coordinate metric

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.RicciScalar`, [PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean): 7 declarations, 7 with a docstring.

> The scalar curvature of a spacetime coordinate metric field.

## i. Overview

> Contracting the Ricci components of a metric with its inverse metric gives the scalar curvature
> `R = g^{σν} Ric_{σν}`, the curvature invariant of the Einstein–Hilbert action. In coordinates the
> trace is a sum over the inverse-metric components and the Ricci components of the same metric, so
> it needs no derivatives beyond those already used for the Christoffel symbols. A metric that is
> constant in a neighbourhood of a point has vanishing scalar curvature there. This file sits in the
> `CoordinateMetric` hierarchy, alongside `CoordinateMetric/Ricci.lean`, and states the scalar both
> through `ricciComp` and as the trace of the packaged `RicciTensor`.

## ii. Key results

> - `CoordinateMetric.ricciScalar` : the Ricci scalar `R = ∑ σ ν, g^{σν} Ric_{σν}` of a coordinate
>   metric.
> - `CoordinateMetric.ricciScalar_eq_ricciScalarOfRiemann` : the scalar curvature of the packaged
>   `RiemannTensor`, `ricciScalarOfRiemann g^{·} R`.
> - `CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciTensor` : the scalar as the trace
>   `∑ σ ν, g^{σν} (ricciTensor hdom hgC2).comp σ ν` of the packaged coordinate Ricci tensor.
> - `CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciComp_swap` : the scalar is unchanged by
>   swapping the two Ricci indices.
> - `CoordinateMetric.ricciScalar_eq_diag` : reduction to `∑ σ, g^{σσ} Ric_{σσ}` for a diagonal
>   inverse metric.
> - `CoordinateMetric.ricciScalar_const` : vanishing Ricci scalar for a locally constant metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. The Ricci scalar of a metric

> The trace reuses both `ginvComp` and `ricciComp` of the same coordinate metric.

**`GeneralRelativity.CoordinateMetric.ricciScalar`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L72).

> The Ricci scalar of a metric on `SpaceTime d`: `R = ∑ σ ν, g^{σν} Ric_{σν}`, the trace of the
> Ricci tensor against the inverse metric.

```lean
noncomputable def ricciScalar {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_def`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L77).

> The Ricci scalar as the trace `∑ σ ν, g^{σν} Ric_{σν}` of the Ricci components against the
> inverse metric.

```lean
lemma ricciScalar_def {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    C.ricciScalar x = ∑ σ, ∑ ν, C.ginvComp x σ ν * C.ricciComp x σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_eq_ricciScalarOfRiemann`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L82).

> The Ricci scalar of a coordinate metric is the Ricci scalar of its curvature read as a
> `RiemannTensor`, with the same inverse metric: `R = ricciScalarOfRiemann g^{·} R`.

```lean
lemma ricciScalar_eq_ricciScalarOfRiemann {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.ricciScalar x =
      ricciScalarOfRiemann (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciTensor`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L93).

> The Ricci scalar is the trace of the packaged coordinate Ricci tensor against the inverse
> metric: `R = ∑ σ ν, g^{σν} (ricciTensor hdom hgC2).comp σ ν`.

```lean
lemma ricciScalar_eq_sum_ginvComp_ricciTensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.ricciScalar x =
      ∑ σ, ∑ ν, C.ginvComp x σ ν * (C.ricciTensor hdom hgC2).comp σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_eq_sum_ginvComp_ricciComp_swap`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L105).

> The scalar curvature only sees the symmetric part of the Ricci tensor: swapping the two Ricci
> indices leaves it unchanged, by `ricciComp_symm`.

```lean
lemma ricciScalar_eq_sum_ginvComp_ricciComp_swap {d : ℕ} (C : CoordinateMetric d)
    {x : SpaceTime d} (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.ricciScalar x = ∑ σ, ∑ ν, C.ginvComp x σ ν * C.ricciComp x ν σ
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_eq_diag`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L115).

> For a diagonal inverse metric the Ricci scalar reduces to the single sum
> `∑ σ, g^{σσ} Ric_{σσ}`.

```lean
lemma ricciScalar_eq_diag {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hdiag : ∀ k l, k ≠ l → C.ginvComp x k l = 0) :
    C.ricciScalar x = ∑ σ, C.ginvComp x σ σ * C.ricciComp x σ σ
```

**`GeneralRelativity.CoordinateMetric.ricciScalar_const`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean#L128).

> If the metric is constant in a neighborhood of a spacetime point, its Ricci scalar vanishes
> there.

```lean
lemma ricciScalar_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) : C.ricciScalar x = 0
```

## Depends on

- [Ricci curvature of a coordinate metric](coordinatemetric-ricci.md)
- [Ricci scalar](../part-02/ricci-scalar.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/RicciScalar.lean)
