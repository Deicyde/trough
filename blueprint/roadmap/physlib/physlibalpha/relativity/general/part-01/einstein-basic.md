---
declaration: module
origin: cited
lean: GeneralRelativity.EinsteinTensor, GeneralRelativity.EinsteinTensor.comp, GeneralRelativity.EinsteinTensor.basis_repr_apply, GeneralRelativity.EinsteinTensor.basis_repr_symm, GeneralRelativity.EinsteinTensor.comp_symm, GeneralRelativity.EinsteinTensor.ext, GeneralRelativity.EinsteinTensor.ext_comp, GeneralRelativity.EinsteinTensor.flat
statement: formalized
proof: formalized
---

# Einstein curvature tensor

The module `PhyslibAlpha.Relativity.General.Einstein.Basic`, [PhyslibAlpha/Relativity/General/Einstein/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean): 10 declarations, 10 with a docstring.

> All-covariant symmetric `(0, 2)` Einstein tensor and its components.

## i. Overview

> The Einstein tensor `G_{σν} = Ric_{σν} - (1/2) R g_{σν}` packages the trace-reversed Ricci tensor
> and is the curvature side of the Einstein field equations, its vanishing expressing the vacuum. The
> subtracted trace is what fixes the trace of `G` itself to `-R` in four dimensions, as
> `Einstein/Trace.lean` shows. The tensor is symmetric in its two indices, because the Ricci tensor
> and the metric both are, which is why it is represented here as an all-covariant `(0, 2)` real
> Lorentz tensor carrying the symmetry `G_{σν} = G_{νσ}` as a field, as `RicciTensor` and
> `RiemannTensor` do for their symmetries.

## ii. Key results

> - `EinsteinTensor` : all-covariant `(0, 2)` Einstein curvature tensor with an explicit symmetry
>   field.
> - `EinsteinTensor.comp` : standard-basis components `G_{σν}` indexed by `Fin 1 ⊕ Fin d`.
> - `EinsteinTensor.comp_symm` : symmetry of the components, `G_{σν} = G_{νσ}`.
> - `EinsteinTensor.flat` : the vanishing Einstein tensor of flat spacetime.
> - `EinsteinTensor.ext`, `EinsteinTensor.ext_comp` : equality from the underlying tensor or the
>   components.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4, The Field Equations
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. The covariant Einstein tensor

> Carrying the symmetry as a field means every later statement about the Einstein tensor can use
> `G_{σν} = G_{νσ}` without reproving it.

**`GeneralRelativity.EinsteinTensor`**, a structure, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L66).

> All-covariant `(0, 2)` Einstein curvature tensor `G_{σν} = Ric_{σν} - (1/2) R g_{σν}` in
> `(1 + d)` spacetime dimensions, carrying symmetry in its two indices: `G_{σν} = G_{νσ}`.

```lean
structure EinsteinTensor (d : ℕ := 3) where
  /-- Underlying covariant `(0, 2)` tensor `G_{σν}`. -/
  tensor : ℝT[d, .down, .down]
  /-- Symmetry in the two indices: `G_{σν} = G_{νσ}`. -/
  symm : {tensor | σ ν = tensor | ν σ}ᵀ
```

**`GeneralRelativity.EinsteinTensor.comp`**, a def, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L79).

> Covariant component `G_{σν}` in the standard basis.

```lean
noncomputable def comp {d : ℕ} (S : EinsteinTensor d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.EinsteinTensor.basis_repr_apply`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L84).

> Evaluating a covariant Einstein tensor in the standard basis gives the Einstein component
> `G_{σν}`.

```lean
lemma basis_repr_apply {d : ℕ} (S : EinsteinTensor d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.down, .down]) :
    (Tensor.basis _).repr S.tensor b = S.comp (b 0) (b 1)
```

**`GeneralRelativity.EinsteinTensor.basis_repr_symm`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L94).

> The symmetry `G_{σν} = G_{νσ}` of the components in the standard basis, read from the
> symmetry of the tensor.

```lean
lemma basis_repr_symm {d : ℕ} (T : ℝT[d, .down, .down])
    (hsymm : {T | σ ν = T | ν σ}ᵀ) (σ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![σ, ν] = (Tensor.basis _).repr T ![ν, σ]
```

**`GeneralRelativity.EinsteinTensor.comp_symm`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L106).

> Component form of symmetry: `G_{σν} = G_{νσ}`.

```lean
lemma comp_symm {d : ℕ} (S : EinsteinTensor d) (σ ν : Fin 1 ⊕ Fin d) :
    S.comp σ ν = S.comp ν σ
```

**`GeneralRelativity.EinsteinTensor.ext`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L112).

> Two covariant Einstein tensors are equal when their underlying curvature tensors agree.

```lean
lemma ext {S T : EinsteinTensor d} (h : S.tensor = T.tensor) : S = T
```

**`GeneralRelativity.EinsteinTensor.ext_comp`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L119).

> Two covariant Einstein tensors are equal when all of their covariant components agree.

```lean
lemma ext_comp {S T : EinsteinTensor d}
    (h : ∀ σ ν, S.comp σ ν = T.comp σ ν) : S = T
```

**`GeneralRelativity.EinsteinTensor.flat`**, a def, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L128).

> The zero Einstein curvature tensor of flat spacetime.

```lean
def flat (d : ℕ := 3) : EinsteinTensor d
```

**`GeneralRelativity.EinsteinTensor.flat_tensor`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L134).

> The flat-spacetime Einstein tensor vanishes identically.

```lean
lemma flat_tensor {d : ℕ} : (flat d).tensor = 0
```

**`GeneralRelativity.EinsteinTensor.flat_comp`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean#L138).

> Every component of the flat-spacetime Einstein tensor vanishes.

```lean
lemma flat_comp {d : ℕ} (σ ν : Fin 1 ⊕ Fin d) : (flat d).comp σ ν = 0
```

## Depends on

- [Physlib.Relativity.Tensors.RealTensor.Basic](../../../../physlib/relativity/tensors/part-03/realtensor-basic.md)

## Proof depends on

- [Reindexing inverse helpers for tensor permutations](../../tensors/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/General/Einstein/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Einstein/Basic.lean)
