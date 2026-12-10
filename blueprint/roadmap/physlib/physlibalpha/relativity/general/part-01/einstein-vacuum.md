---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.ricciScalar_eq_zero_of_einsteinComp_eq_zero, GeneralRelativity.CoordinateMetric.einsteinComp_eq_zero_iff_ricciComp_eq_zero, GeneralRelativity.CoordinateMetric.einsteinComp_add_lambda_gComp_eq_zero_iff
statement: formalized
proof: formalized
---

# Vacuum and Einstein-space equations

The module `PhyslibAlpha.Relativity.General.Einstein.Vacuum`, [PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean): 3 declarations, 3 with a docstring.

> The four-dimensional consequences of the trace of the Einstein tensor.

## i. Overview

> In four dimensions the trace of the Einstein tensor is minus the Ricci scalar
> (`sum_ginvComp_mul_einsteinComp_three`), so a vanishing Einstein tensor forces the scalar curvature
> to vanish and therefore forces Ricci flatness. Running the implication backwards, a Ricci-flat
> metric has vanishing Einstein tensor, because the Ricci scalar is then zero as well. The same trace
> identity with a cosmological term shows that `G_{σν} + Λ g_{σν} = 0` is equivalent to the
> Einstein-space condition `Ric_{σν} = Λ g_{σν}`, with the scalar curvature then fixed at `R = 4 Λ`.

## ii. Key results

> - `CoordinateMetric.ricciScalar_eq_zero_of_einsteinComp_eq_zero` : in four dimensions `G = 0`
>   forces `R = 0`.
> - `CoordinateMetric.einsteinComp_eq_zero_iff_ricciComp_eq_zero` : in four dimensions the vacuum
>   Einstein equation is equivalent to Ricci flatness.
> - `CoordinateMetric.einsteinComp_add_lambda_gComp_eq_zero_iff` : in four dimensions
>   `G + Λ g = 0` is equivalent to `Ric = Λ g`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4, The Field Equations
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. Four-dimensional vacuum and Einstein space

> With `d = 3` the trace of the Einstein tensor is `-R` and the trace of the metric is `4`, which
> turns the trace identity of `Einstein/Trace.lean` into the vacuum and Einstein-space
> equivalences.

**`GeneralRelativity.CoordinateMetric.ricciScalar_eq_zero_of_einsteinComp_eq_zero`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean#L67).

> In four dimensions, `G = 0` forces the scalar curvature to vanish.

```lean
lemma ricciScalar_eq_zero_of_einsteinComp_eq_zero (C : CoordinateMetric 3) {x : SpaceTime 3}
    (hdom : C.domain ∈ nhds x) (h : ∀ σ ν, C.einsteinComp x σ ν = 0) :
    C.ricciScalar x = 0
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_eq_zero_iff_ricciComp_eq_zero`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean#L79).

> In four dimensions the vacuum Einstein equation `G = 0` is equivalent to Ricci flatness.

```lean
lemma einsteinComp_eq_zero_iff_ricciComp_eq_zero (C : CoordinateMetric 3) {x : SpaceTime 3}
    (hdom : C.domain ∈ nhds x) :
    (∀ σ ν, C.einsteinComp x σ ν = 0) ↔ (∀ σ ν, C.ricciComp x σ ν = 0)
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_add_lambda_gComp_eq_zero_iff`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean#L95).

> In four dimensions, the Einstein equation with cosmological constant `G + Λ g = 0` is
> equivalent to the Einstein-space condition `Ric = Λ g` (with scalar curvature `R = 4 Λ`).

```lean
lemma einsteinComp_add_lambda_gComp_eq_zero_iff (C : CoordinateMetric 3) {x : SpaceTime 3}
    (hdom : C.domain ∈ nhds x) (Λ : ℝ) :
    (∀ σ ν, C.einsteinComp x σ ν + Λ * C.gComp x σ ν = 0) ↔
      (∀ σ ν, C.ricciComp x σ ν = Λ * C.gComp x σ ν)
```

## Depends on

- [Einstein tensor of a coordinate metric](coordinatemetric-einstein.md)

## Proof depends on

- [Trace of the Einstein tensor](einstein-trace.md)

## Sources

- [PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Vacuum.lean)
