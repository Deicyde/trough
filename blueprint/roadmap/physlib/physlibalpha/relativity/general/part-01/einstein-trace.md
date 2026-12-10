---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp, GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp_add, GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp_three
statement: formalized
proof: formalized
---

# Trace of the Einstein tensor

The module `PhyslibAlpha.Relativity.General.Einstein.Trace`, [PhyslibAlpha/Relativity/General/Einstein/Trace.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Trace.lean): 3 declarations, 3 with a docstring.

> The contraction of the Einstein tensor against the inverse metric.

## i. Overview

> Contracting `G_{σν} = Ric_{σν} - (1/2) R g_{σν}` against the inverse metric and using
> `g^{σν} g_{σν} = 1 + d` leaves `g^{σν} G_{σν} = (1 - (1 + d)/2) R`, so in `(1 + d)` dimensions the
> trace of the Einstein tensor is a fixed multiple of the Ricci scalar and vanishes with it. This is
> the identity behind the vacuum equivalence `G_{σν} = 0 ↔ R = 0` in four dimensions, where the factor
> is `-1` and the trace is `-R`.

## ii. Key results

> - `CoordinateMetric.sum_ginvComp_mul_einsteinComp` : `∑ σ ν, g^{σν} G_{σν} = (1 - (1 + d)/2) R`.
> - `CoordinateMetric.sum_ginvComp_mul_einsteinComp_three` : in four dimensions the trace is `-R`.
> - `CoordinateMetric.sum_ginvComp_mul_einsteinComp_add` : the trace of `G_{σν} + Λ g_{σν}`, which
>   adds `Λ (1 + d)` to the trace above.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4, The Field Equations
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. The trace of the Einstein tensor

> The trace uses `ricciScalar` for the Ricci term and the metric-inverse contraction identity
> `g^{σν} g_{σν} = 1 + d` for the metric term.

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Trace.lean#L63).

> The inverse-metric contraction of the Einstein components of a coordinate metric is
> `(1 - (1 + d)/2)` times its Ricci scalar: `∑ σ ν, g^{σν} G_{σν} = (1 - (1 + d)/2) R`.

```lean
lemma sum_ginvComp_mul_einsteinComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x) :
    (∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.ginvComp x σ ν * C.einsteinComp x σ ν) =
      (1 - ((d : ℝ) + 1) / 2) * C.ricciScalar x
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp_add`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Trace.lean#L93).

> The inverse-metric contraction of `G_{σν} + Λ g_{σν}`:
> `∑ σ ν, g^{σν} (G_{σν} + Λ g_{σν}) = (1 - (1 + d)/2) R + Λ (1 + d)`.

```lean
lemma sum_ginvComp_mul_einsteinComp_add {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x) (Λ : ℝ) :
    (∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.ginvComp x σ ν * (C.einsteinComp x σ ν + Λ * C.gComp x σ ν)) =
      (1 - ((d : ℝ) + 1) / 2) * C.ricciScalar x + Λ * ((d : ℝ) + 1)
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_einsteinComp_three`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Trace.lean#L117).

> In four dimensions the inverse-metric contraction of the Einstein components is minus the
> Ricci scalar: `∑ σ ν, g^{σν} G_{σν} = -R`.

```lean
lemma sum_ginvComp_mul_einsteinComp_three (C : CoordinateMetric 3) {x : SpaceTime 3}
    (hdom : C.domain ∈ nhds x) :
    (∑ σ : Fin 1 ⊕ Fin 3, ∑ ν : Fin 1 ⊕ Fin 3,
        C.ginvComp x σ ν * C.einsteinComp x σ ν) = -C.ricciScalar x
```

## Depends on

- [Einstein tensor of a coordinate metric](coordinatemetric-einstein.md)

## Sources

- [PhyslibAlpha/Relativity/General/Einstein/Trace.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Trace.lean)
