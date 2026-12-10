---
declaration: module
origin: cited
lean: GeneralRelativity.ricciScalarOfRiemann, GeneralRelativity.ricciScalarOfRiemann_def, GeneralRelativity.ricciScalarOfRiemann_eq_sum_ginvComp_comp, GeneralRelativity.ricciScalarOfRiemann_comp_swap, GeneralRelativity.ricciScalarOfRiemann_eq_diag, GeneralRelativity.ricciScalarOfRiemann_flat
statement: formalized
proof: formalized
---

# Ricci scalar

The module `PhyslibAlpha.Relativity.General.Ricci.Scalar`, [PhyslibAlpha/Relativity/General/Ricci/Scalar.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean): 6 declarations, 6 with a docstring.

> The Ricci scalar, the trace of the Ricci tensor against the inverse metric.

## i. Overview

> The Ricci scalar `R = g^{σν} Ric_{σν}` is the single curvature invariant that enters the
> Einstein–Hilbert action, and the one that survives when all other curvature information is averaged
> out. It is computed here from the Ricci components of `Ricci/OfRiemann.lean` and the same
> contravariant metric components, so it needs no further curvature data. For a diagonal inverse
> metric it reduces to the sum `∑ σ, g^{σσ} Ric_{σσ}`, and it vanishes for the flat Riemann tensor.

## ii. Key results

> - `ricciScalarOfRiemann` : the Ricci scalar `R = ∑ σ ν, g^{σν} Ric_{σν}`.
> - `ricciScalarOfRiemann_eq_sum_ginvComp_comp` : the scalar as the trace
>   `∑ σ ν, g^{σν} (ricciTensorOfRiemann ginv hginv R).comp σ ν` of the packaged Ricci tensor.
> - `ricciScalarOfRiemann_comp_swap` : the scalar is unchanged by swapping the two Ricci indices.
> - `ricciScalarOfRiemann_eq_diag` : reduction to `∑ σ, g^{σσ} Ric_{σσ}` for a diagonal inverse
>   metric.
> - `ricciScalarOfRiemann_flat` : the flat Riemann tensor gives a vanishing Ricci scalar.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. The Ricci scalar

> The definition uses only `ricciOfRiemannComp`, so the scalar is available wherever the Ricci
> components are.

**`GeneralRelativity.ricciScalarOfRiemann`**, a def, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L64).

> The Ricci scalar `R = ∑ σ ν, g^{σν} Ric_{σν}`, the trace of the Ricci tensor against the
> contravariant metric components.

```lean
noncomputable def ricciScalarOfRiemann {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (R : RiemannTensor d) : ℝ
```

**`GeneralRelativity.ricciScalarOfRiemann_def`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L70).

> The Ricci scalar as the trace `∑ σ ν, g^{σν} Ric_{σν}` of the Ricci tensor against the
> inverse metric.

```lean
lemma ricciScalarOfRiemann_def {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (R : RiemannTensor d) :
    ricciScalarOfRiemann ginv R = ∑ σ, ∑ ν, ginv σ ν * ricciOfRiemannComp ginv R σ ν
```

**`GeneralRelativity.ricciScalarOfRiemann_eq_sum_ginvComp_comp`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L76).

> The Ricci scalar is the trace of the packaged Ricci tensor against the inverse metric:
> `R = ∑ σ ν, g^{σν} (ricciTensorOfRiemann ginv hginv R).comp σ ν`.

```lean
lemma ricciScalarOfRiemann_eq_sum_ginvComp_comp {d : ℕ}
    (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (hginv : ∀ k l, ginv k l = ginv l k)
    (R : RiemannTensor d) :
    ricciScalarOfRiemann ginv R =
      ∑ σ, ∑ ν, ginv σ ν * (ricciTensorOfRiemann ginv hginv R).comp σ ν
```

**`GeneralRelativity.ricciScalarOfRiemann_comp_swap`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L87).

> The Ricci scalar only sees the symmetric part of the Ricci components: for a symmetric inverse
> metric, swapping the two Ricci indices leaves it unchanged.

```lean
lemma ricciScalarOfRiemann_comp_swap {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) :
    ricciScalarOfRiemann ginv R = ∑ σ, ∑ ν, ginv σ ν * ricciOfRiemannComp ginv R ν σ
```

**`GeneralRelativity.ricciScalarOfRiemann_eq_diag`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L95).

> For a diagonal inverse metric the Ricci scalar reduces to `∑ σ, g^{σσ} Ric_{σσ}`.

```lean
lemma ricciScalarOfRiemann_eq_diag {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hdiag : ∀ k l, k ≠ l → ginv k l = 0) (R : RiemannTensor d) :
    ricciScalarOfRiemann ginv R = ∑ σ, ginv σ σ * ricciOfRiemannComp ginv R σ σ
```

**`GeneralRelativity.ricciScalarOfRiemann_flat`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean#L108).

> The flat Riemann tensor gives a vanishing Ricci scalar.

```lean
lemma ricciScalarOfRiemann_flat {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) :
    ricciScalarOfRiemann ginv (RiemannTensor.flat d) = 0
```

## Depends on

- [Ricci tensor from the Riemann tensor](ricci-ofriemann.md)

## Sources

- [PhyslibAlpha/Relativity/General/Ricci/Scalar.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Scalar.lean)
