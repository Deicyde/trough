---
declaration: module
origin: cited
lean: GeneralRelativity.ricciOfRiemannComp, GeneralRelativity.ricciOfRiemannComp_def, GeneralRelativity.ricciOfRiemannComp_symm, GeneralRelativity.ricciTensorOfRiemannTensor, GeneralRelativity.ricciTensorOfRiemannTensor_basis_repr, GeneralRelativity.ricciTensorOfRiemannTensor_swap, GeneralRelativity.ricciTensorOfRiemann, GeneralRelativity.ricciTensorOfRiemann_comp
statement: formalized
proof: formalized
---

# Ricci tensor from the Riemann tensor

The module `PhyslibAlpha.Relativity.General.Ricci.OfRiemann`, [PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean): 11 declarations, 11 with a docstring.

> Contraction of the covariant Riemann tensor against an inverse metric to form the Ricci components.

## i. Overview

> The Ricci tensor is the trace of the Riemann tensor, `Ric_{σν} = g^{kl} R_{kσlν}`. Written this
> way it needs only the covariant curvature of `Riemann/Basic.lean` and the contravariant metric
> components. The contraction is symmetric because the Riemann tensor is symmetric under exchange
> of its index pairs and the inverse metric is symmetric; it reduces to a single sum when the inverse
> metric is diagonal, and it vanishes for the flat Riemann tensor.

## ii. Key results

> - `ricciOfRiemannComp` : Ricci components `Ric_{σν} = ∑ k l, g^{kl} R_{kσlν}`.
> - `ricciOfRiemannComp_symm` : symmetry `Ric_{σν} = Ric_{νσ}` for a symmetric inverse metric.
> - `ricciOfRiemannComp_eq_diag` : reduction to one sum for a diagonal inverse metric.
> - `ricciOfRiemannComp_flat` : the flat Riemann tensor gives a vanishing Ricci tensor.
> - `ricciTensorOfRiemannTensor_swap` : the rank-two swap `![1, 0]` of the tensor, the component
>   symmetry `Ric_{σν} = Ric_{νσ}`.
> - `ricciTensorOfRiemann` : the Ricci tensor packaged as a `RicciTensor`, with
>   `ricciTensorOfRiemann_comp` identifying its components with `ricciOfRiemannComp` and
>   `ricciTensorOfRiemann_tensor` its underlying tensor with `ricciTensorOfRiemannTensor`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. Contraction of the Riemann tensor

> Contracting the first and third indices of `R_{ρσμν}` against the contravariant metric gives the
> Ricci components `Ric_{σν}`.

**`GeneralRelativity.ricciOfRiemannComp`**, a def, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L68).

> Ricci components `Ric_{σν} = ∑ k l, g^{kl} R_{kσlν}` from the covariant Riemann tensor and the
> contravariant metric components.

```lean
noncomputable def ricciOfRiemannComp {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.ricciOfRiemannComp_def`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L73).

> The Ricci components as the double sum `∑ k l, g^{kl} R_{kσlν}` against the inverse metric.

```lean
lemma ricciOfRiemannComp_def {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    ricciOfRiemannComp ginv R σ ν = ∑ k, ∑ l, ginv k l * R.comp k σ l ν
```

**`GeneralRelativity.ricciOfRiemannComp_symm`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L79).

> The Riemann contraction is symmetric in its two free indices when the inverse metric is
> symmetric: `Ric_{σν} = Ric_{νσ}`.

```lean
lemma ricciOfRiemannComp_symm {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    ricciOfRiemannComp ginv R σ ν = ricciOfRiemannComp ginv R ν σ
```

**`GeneralRelativity.ricciTensorOfRiemannTensor`**, a def, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L89).

> The all-covariant Ricci tensor of a Riemann tensor and an inverse metric, with components
> `Ric_{σν} = ∑ k l, g^{kl} R_{kσlν}`.

```lean
noncomputable def ricciTensorOfRiemannTensor {d : ℕ}
    (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d) :
    ℝT[d, .down, .down]
```

**`GeneralRelativity.ricciTensorOfRiemannTensor_basis_repr`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L98).

> The components of the all-covariant Ricci tensor are the Ricci components
> `ricciOfRiemannComp`.

```lean
lemma ricciTensorOfRiemannTensor_basis_repr {d : ℕ}
    (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d)
    (b : ComponentIdx (S := realLorentzTensor d) ![Color.down, Color.down]) :
    (Tensor.basis (S := realLorentzTensor d) ![Color.down, Color.down]).repr
        (ricciTensorOfRiemannTensor ginv R) b = ricciOfRiemannComp ginv R (b 0) (b 1)
```

**`GeneralRelativity.ricciTensorOfRiemannTensor_swap`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L108).

> The Ricci components are symmetric, `Ric_{σν} = Ric_{νσ}`: exchanging the two lower indices
> leaves the all-covariant Ricci tensor unchanged.

```lean
lemma ricciTensorOfRiemannTensor_swap {d : ℕ}
    (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) :
    ricciTensorOfRiemannTensor ginv R =
      permT ![1, 0]
        (IsReindexing.swap_of_eq (c := ![Color.down, Color.down])
          (c1 := ![Color.down, Color.down]) rfl rfl)
        (ricciTensorOfRiemannTensor ginv R)
```

**`GeneralRelativity.ricciTensorOfRiemann`**, a def, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L128).

> The Ricci tensor of a symmetric inverse metric contracted with a Riemann tensor, carrying the
> symmetry `Ric_{σν} = Ric_{νσ}` as a field.

```lean
noncomputable def ricciTensorOfRiemann {d : ℕ}
    (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) : RicciTensor d
```

**`GeneralRelativity.ricciTensorOfRiemann_comp`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L135).

> The components of `ricciTensorOfRiemann` are the Ricci components `ricciOfRiemannComp`.

```lean
lemma ricciTensorOfRiemann_comp {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    (ricciTensorOfRiemann ginv hginv R).comp σ ν = ricciOfRiemannComp ginv R σ ν
```

**`GeneralRelativity.ricciTensorOfRiemann_tensor`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L143).

> The underlying tensor of the packaged Ricci tensor is `ricciTensorOfRiemannTensor`; its
> symmetry is the only extra information the packaging adds.

```lean
lemma ricciTensorOfRiemann_tensor {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) :
    (ricciTensorOfRiemann ginv hginv R).tensor = ricciTensorOfRiemannTensor ginv R
```

**`GeneralRelativity.ricciOfRiemannComp_eq_diag`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L149).

> For a diagonal inverse metric (`g^{kl} = 0` for `k ≠ l`) the contraction reduces to the single
> sum `∑ k, g^{kk} R_{kσkν}`.

```lean
lemma ricciOfRiemannComp_eq_diag {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hdiag : ∀ k l, k ≠ l → ginv k l = 0) (R : RiemannTensor d)
    (σ ν : Fin 1 ⊕ Fin d) :
    ricciOfRiemannComp ginv R σ ν = ∑ k, ginv k k * R.comp k σ k ν
```

**`GeneralRelativity.ricciOfRiemannComp_flat`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean#L163).

> The flat Riemann tensor gives a vanishing Ricci tensor.

```lean
lemma ricciOfRiemannComp_flat {d : ℕ} (ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (σ ν : Fin 1 ⊕ Fin d) : ricciOfRiemannComp ginv (RiemannTensor.flat d) σ ν = 0
```

## Depends on

- [Ricci curvature tensor](ricci-basic.md)
- [Covariant Riemann curvature tensor](riemann-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/OfRiemann.lean)
