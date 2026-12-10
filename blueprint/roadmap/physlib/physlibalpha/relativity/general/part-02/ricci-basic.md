---
declaration: module
origin: cited
lean: GeneralRelativity.RicciTensor, GeneralRelativity.RicciTensor.comp, GeneralRelativity.RicciTensor.basis_repr_apply, GeneralRelativity.RicciTensor.basis_repr_symm, GeneralRelativity.RicciTensor.comp_symm, GeneralRelativity.RicciTensor.ext, GeneralRelativity.RicciTensor.ext_comp, GeneralRelativity.RicciTensor.flat
statement: formalized
proof: formalized
---

# Ricci curvature tensor

The module `PhyslibAlpha.Relativity.General.Ricci.Basic`, [PhyslibAlpha/Relativity/General/Ricci/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean): 10 declarations, 10 with a docstring.

> All-covariant symmetric `(0, 2)` Ricci curvature tensor and its components.

## i. Overview

> The Ricci tensor is the trace of the Riemann tensor over one pair of indices,
> `Ric_{σν} = R^ρ_{σρν}`, and measures how volumes of geodesic bundles change along a flow. It is
> symmetric in its two indices, which is why it is represented here as an all-covariant `(0, 2)` real
> Lorentz tensor carrying the symmetry `Ric_{σν} = Ric_{νσ}` as a field, as `RiemannTensor` does for
> its algebraic symmetries.

## ii. Key results

> - `RicciTensor` : all-covariant `(0, 2)` Ricci curvature tensor with an explicit symmetry field.
> - `RicciTensor.comp` : standard-basis components `Ric_{σν}` indexed by `Fin 1 ⊕ Fin d`.
> - `RicciTensor.comp_symm` : symmetry of the components, `Ric_{σν} = Ric_{νσ}`.
> - `RicciTensor.flat` : the vanishing Ricci tensor of flat spacetime.
> - `RicciTensor.ext`, `RicciTensor.ext_comp` : equality from the underlying tensor or the components.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. The covariant Ricci tensor

> Carrying the symmetry as a field means every later statement about the Ricci tensor can use
> `Ric_{σν} = Ric_{νσ}` without reproving it.

**`GeneralRelativity.RicciTensor`**, a structure, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L64).

> All-covariant `(0, 2)` Ricci curvature tensor in `(1 + d)` spacetime dimensions, carrying
> symmetry in its two indices: `Ric_{σν} = Ric_{νσ}`.

```lean
structure RicciTensor (d : ℕ := 3) where
  /-- Underlying covariant `(0, 2)` tensor `Ric_{σν}`. -/
  tensor : ℝT[d, .down, .down]
  /-- Symmetry in the two indices: `Ric_{σν} = Ric_{νσ}`. -/
  symm : {tensor | σ ν = tensor | ν σ}ᵀ
```

**`GeneralRelativity.RicciTensor.comp`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L77).

> Covariant component `Ric_{σν}` in the standard basis.

```lean
noncomputable def comp {d : ℕ} (S : RicciTensor d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.RicciTensor.basis_repr_apply`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L82).

> Evaluating a covariant Ricci tensor in the standard basis gives the Ricci component
> `Ric_{σν}`.

```lean
lemma basis_repr_apply {d : ℕ} (S : RicciTensor d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.down, .down]) :
    (Tensor.basis _).repr S.tensor b = S.comp (b 0) (b 1)
```

**`GeneralRelativity.RicciTensor.basis_repr_symm`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L92).

> The symmetry `Ric_{σν} = Ric_{νσ}` of the components in the standard basis, read from the
> symmetry of the tensor.

```lean
lemma basis_repr_symm {d : ℕ} (T : ℝT[d, .down, .down])
    (hsymm : {T | σ ν = T | ν σ}ᵀ) (σ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![σ, ν] = (Tensor.basis _).repr T ![ν, σ]
```

**`GeneralRelativity.RicciTensor.comp_symm`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L104).

> Component form of symmetry: `Ric_{σν} = Ric_{νσ}`.

```lean
lemma comp_symm {d : ℕ} (S : RicciTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    S.comp σ ν = S.comp ν σ
```

**`GeneralRelativity.RicciTensor.ext`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L110).

> Two covariant Ricci tensors are equal when their underlying curvature tensors agree.

```lean
lemma ext {S T : RicciTensor d} (h : S.tensor = T.tensor) : S = T
```

**`GeneralRelativity.RicciTensor.ext_comp`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L117).

> Two covariant Ricci tensors are equal when all of their covariant components agree.

```lean
lemma ext_comp {S T : RicciTensor d}
    (h : ∀ σ ν, S.comp σ ν = T.comp σ ν) : S = T
```

**`GeneralRelativity.RicciTensor.flat`**, a def, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L126).

> The zero Ricci curvature tensor of flat spacetime.

```lean
def flat (d : ℕ := 3) : RicciTensor d
```

**`GeneralRelativity.RicciTensor.flat_tensor`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L132).

> The flat-spacetime Ricci tensor vanishes identically.

```lean
lemma flat_tensor {d : ℕ} : (flat d).tensor = 0
```

**`GeneralRelativity.RicciTensor.flat_comp`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean#L136).

> Every component of the flat-spacetime Ricci tensor vanishes.

```lean
lemma flat_comp {d : ℕ} (σ ν : Fin 1 ⊕ Fin d) : (flat d).comp σ ν = 0
```

## Depends on

- [Physlib.Relativity.Tensors.RealTensor.Basic](../../../../physlib/relativity/tensors/part-03/realtensor-basic.md)

## Proof depends on

- [Reindexing inverse helpers for tensor permutations](../../tensors/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/General/Ricci/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Ricci/Basic.lean)
