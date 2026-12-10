---
declaration: module
origin: cited
lean: GeneralRelativity.einsteinOfRiemannComp, GeneralRelativity.einsteinOfRiemannComp_def, GeneralRelativity.einsteinOfRiemannComp_symm, GeneralRelativity.einsteinTensorOfRiemannTensor, GeneralRelativity.einsteinTensorOfRiemannTensor_basis_repr, GeneralRelativity.einsteinTensorOfRiemannTensor_swap, GeneralRelativity.einsteinTensorOfRiemann, GeneralRelativity.einsteinTensorOfRiemann_comp
statement: formalized
proof: formalized
---

# Einstein tensor from the Riemann tensor

The module `PhyslibAlpha.Relativity.General.Einstein.OfRiemann`, [PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean): 10 declarations, 10 with a docstring.

> Trace reversal of the Ricci tensor of a Riemann tensor and an inverse metric.

## i. Overview

> The Einstein tensor is the trace-reversed Ricci tensor, `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`, where
> `R = g^{kl} Ric_{kl}` is the Ricci scalar of `Ricci/Scalar.lean`. Written this way it needs only the
> Ricci components contracted from the covariant curvature, together with the metric and its
> inverse, so no new curvature data enters. The trace reversal is symmetric because the Ricci tensor
> and the metric are, and it vanishes for the flat Riemann tensor, whose Ricci tensor and scalar both
> vanish.

## ii. Key results

> - `einsteinOfRiemannComp` : Einstein components `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`.
> - `einsteinOfRiemannComp_symm` : symmetry `G_{σν} = G_{νσ}` for symmetric metric data.
> - `einsteinOfRiemannComp_flat` : the flat Riemann tensor gives a vanishing Einstein tensor.
> - `einsteinTensorOfRiemannTensor_swap` : the rank-two swap `![1, 0]` of the tensor, the component
>   symmetry `G_{σν} = G_{νσ}`.
> - `einsteinTensorOfRiemann` : the Einstein tensor packaged as an `EinsteinTensor`, with
>   `einsteinTensorOfRiemann_comp` identifying its components with `einsteinOfRiemannComp` and
>   `einsteinTensorOfRiemann_tensor` its underlying tensor with `einsteinTensorOfRiemannTensor`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4, The Field Equations
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. Trace reversal of the Ricci tensor

> Both the Ricci components and the Ricci scalar are traces of the covariant curvature, so the
> Einstein components are traces of that curvature minus half their own trace times the metric.

**`GeneralRelativity.einsteinOfRiemannComp`**, a def, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L68).

> Einstein components `G_{σν} = ∑ k l, g^{kl} R_{kσlν} - (1/2) (∑ k l, g^{kl} Ric_{kl}) g_{σν}`
> from the covariant Riemann tensor, the metric and its inverse.

```lean
noncomputable def einsteinOfRiemannComp {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d)
    (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.einsteinOfRiemannComp_def`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L75).

> The Einstein components as the trace-reversed Ricci components
> `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`.

```lean
lemma einsteinOfRiemannComp_def {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d)
    (σ ν : Fin 1 ⊕ Fin d) :
    einsteinOfRiemannComp g ginv R σ ν =
      ricciOfRiemannComp ginv R σ ν - (1 / 2) * ricciScalarOfRiemann ginv R * g σ ν
```

**`GeneralRelativity.einsteinOfRiemannComp_symm`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L83).

> The Einstein components are symmetric in their two free indices when the metric data are
> symmetric: `G_{σν} = G_{νσ}`.

```lean
lemma einsteinOfRiemannComp_symm {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hg : ∀ μ ν, g μ ν = g ν μ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    einsteinOfRiemannComp g ginv R σ ν = einsteinOfRiemannComp g ginv R ν σ
```

**`GeneralRelativity.einsteinTensorOfRiemannTensor`**, a def, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L93).

> The all-covariant Einstein tensor of a Riemann tensor and the metric data, with components
> `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`.

```lean
noncomputable def einsteinTensorOfRiemannTensor {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d) :
    ℝT[d, .down, .down]
```

**`GeneralRelativity.einsteinTensorOfRiemannTensor_basis_repr`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L102).

> The components of the all-covariant Einstein tensor are the Einstein components
> `einsteinOfRiemannComp`.

```lean
lemma einsteinTensorOfRiemannTensor_basis_repr {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (R : RiemannTensor d)
    (b : ComponentIdx (S := realLorentzTensor d) ![Color.down, Color.down]) :
    (Tensor.basis (S := realLorentzTensor d) ![Color.down, Color.down]).repr
        (einsteinTensorOfRiemannTensor g ginv R) b =
      einsteinOfRiemannComp g ginv R (b 0) (b 1)
```

**`GeneralRelativity.einsteinTensorOfRiemannTensor_swap`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L113).

> The Einstein components are symmetric, `G_{σν} = G_{νσ}`: exchanging the two lower indices
> leaves the all-covariant Einstein tensor unchanged.

```lean
lemma einsteinTensorOfRiemannTensor_swap {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hg : ∀ μ ν, g μ ν = g ν μ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) :
    einsteinTensorOfRiemannTensor g ginv R =
      permT ![1, 0]
        (IsReindexing.swap_of_eq (c := ![Color.down, Color.down])
          (c1 := ![Color.down, Color.down]) rfl rfl)
        (einsteinTensorOfRiemannTensor g ginv R)
```

**`GeneralRelativity.einsteinTensorOfRiemann`**, a def, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L134).

> The Einstein tensor of symmetric metric data contracted with a Riemann tensor, carrying the
> symmetry `G_{σν} = G_{νσ}` as a field.

```lean
noncomputable def einsteinTensorOfRiemann {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hg : ∀ μ ν, g μ ν = g ν μ)
    (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) : EinsteinTensor d
```

**`GeneralRelativity.einsteinTensorOfRiemann_comp`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L143).

> The components of `einsteinTensorOfRiemann` are the Einstein components
> `einsteinOfRiemannComp`.

```lean
lemma einsteinTensorOfRiemann_comp {d : ℕ} (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hg : ∀ μ ν, g μ ν = g ν μ) (hginv : ∀ k l, ginv k l = ginv l k)
    (R : RiemannTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    (einsteinTensorOfRiemann g ginv hg hginv R).comp σ ν =
      einsteinOfRiemannComp g ginv R σ ν
```

**`GeneralRelativity.einsteinTensorOfRiemann_tensor`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L153).

> The underlying tensor of the packaged Einstein tensor is
> `einsteinTensorOfRiemannTensor`; its symmetry is the only extra information the packaging adds.

```lean
lemma einsteinTensorOfRiemann_tensor {d : ℕ}
    (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hg : ∀ μ ν, g μ ν = g ν μ) (hginv : ∀ k l, ginv k l = ginv l k) (R : RiemannTensor d) :
    (einsteinTensorOfRiemann g ginv hg hginv R).tensor =
      einsteinTensorOfRiemannTensor g ginv R
```

**`GeneralRelativity.einsteinOfRiemannComp_flat`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean#L161).

> The flat Riemann tensor gives a vanishing Einstein tensor.

```lean
lemma einsteinOfRiemannComp_flat {d : ℕ} (g ginv : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (σ ν : Fin 1 ⊕ Fin d) : einsteinOfRiemannComp g ginv (RiemannTensor.flat d) σ ν = 0
```

## Depends on

- [Einstein curvature tensor](einstein-basic.md)
- [Ricci scalar](../part-02/ricci-scalar.md)

## Sources

- [PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/OfRiemann.lean)
