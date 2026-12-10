---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedRiemann, GeneralRelativity.Metrics.Linearized.linearizedRiemann_antisymm
statement: formalized
proof: formalized
---

# Linearized Riemann curvature

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.RiemannCurv`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean): 2 declarations, 2 with a docstring.

> The first-order Riemann curvature of the metric `η_{μν} + h_{μν}`.

## i. Overview

> The coordinate Riemann tensor is
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μl} Γ^l_{νσ} - Γ^ρ_{νl} Γ^l_{μσ}`. Expanding
> `Γ = Γ^{(1)} + O(h²)` and keeping first order, the quadratic connection products drop and the whole
> curvature sits in the derivatives of the first-order connection:
>
> `R^{(1)ρ}_{σμν} = ∂_μ Γ^{(1)ρ}_{νσ} - ∂_ν Γ^{(1)ρ}_{μσ}`.
>
> This module defines that first-order curvature from `linearizedChristoffel` and proves its
> antisymmetry in the last two indices, the symmetry that survives linearization.

## ii. Key results

> - `linearizedRiemann` : the first-order curvature `R^{(1)ρ}_{σμν}`.
> - `linearizedRiemann_antisymm` : antisymmetry `R^{(1)ρ}_{σμν} = -R^{(1)ρ}_{σνμ}` in the last pair.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18 (Sec. 18.1).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. The linearized curvature

> To first order the connection products are quadratic in `h` and vanish, so the curvature is the
> alternating sum of the derivatives of the first-order connection.

**`GeneralRelativity.Metrics.Linearized.linearizedRiemann`**, a def, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean#L70).

> The first-order Riemann curvature
> `R^{(1)ρ}_{σμν} = ∂_μ Γ^{(1)ρ}_{νσ} - ∂_ν Γ^{(1)ρ}_{μσ}` of the metric `η_{μν} + h_{μν}`.

```lean
noncomputable def linearizedRiemann (P : MetricPerturbation d) (x : SpaceTime d)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

## B. Antisymmetry in the last two indices

> Antisymmetry is the one Riemann symmetry that is visible in the linearized expression itself, since
> it holds for `∂_μ Γ_{νσ} - ∂_ν Γ_{μσ}` for any connection.

**`GeneralRelativity.Metrics.Linearized.linearizedRiemann_antisymm`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean#L85).

> Antisymmetry of the linearized Riemann curvature in its last two indices.

```lean
lemma linearizedRiemann_antisymm (P : MetricPerturbation d) (x : SpaceTime d)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    linearizedRiemann P x ρ σ μ ν = -linearizedRiemann P x ρ σ ν μ
```

## Depends on

- [Linearized Christoffel symbols](metrics-linearized-christoffel.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/RiemannCurv.lean)
