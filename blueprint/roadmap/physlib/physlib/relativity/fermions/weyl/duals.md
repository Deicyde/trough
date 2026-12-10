---
declaration: module
origin: cited
lean: Fermion.LeftHandedWeyl.dual, Fermion.LeftHandedWeyl.dual_hom_apply, Fermion.DualLeftHandedWeyl.dual, Fermion.DualLeftHandedWeyl.dual_hom_apply, Fermion.LeftHandedWeyl.dualEquiv, Fermion.LeftHandedWeyl.dualEquiv_hom_hom_apply, Fermion.LeftHandedWeyl.dualEquiv_inv_hom_apply, Fermion.RightHandedWeyl.dual
statement: formalized
proof: formalized
---

# Duals for fermions

The module `Physlib.Relativity.Fermions.Weyl.Duals`, [Physlib/Relativity/Fermions/Weyl/Duals.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean): 15 declarations, 11 with a docstring.

> In this file we give the relationship between Weyl fermions
> and their duals.

## Duals of Weyl fermions

> The dual of `LeftHandedWeyl` is `DualLeftHandedWeyl`, and the dual of `RightHandedWeyl` is
> `DualRightHandedWeyl`.

**`Fermion.LeftHandedWeyl.dual`**, a def, [line 44](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L44).

> The morphism between the representation `leftHanded` and the representation
> `dualLeftHanded` defined by multiplying an element of
> `leftHanded` by the matrix `εᵃ⁰ᵃ¹ = !![0, 1; -1, 0]]`.

```lean
def LeftHandedWeyl.dual : LeftHandedWeyl.rep.IntertwiningMap DualLeftHandedWeyl.rep
```

**`Fermion.LeftHandedWeyl.dual_hom_apply`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L65).

```lean
lemma LeftHandedWeyl.dual_hom_apply (ψ : LeftHandedWeyl) :
    LeftHandedWeyl.dual ψ =
    DualLeftHandedWeyl.toFin2ℂEquiv.symm (!![0, 1; -1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.DualLeftHandedWeyl.dual`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L72).

> The morphism from `dualLeftHanded` to
> `leftHanded` defined by multiplying an element of
> DualLeftHandedWeyl by the matrix `εₐ₁ₐ₂ = !![0, -1; 1, 0]`.

```lean
def DualLeftHandedWeyl.dual : DualLeftHandedWeyl.rep.IntertwiningMap LeftHandedWeyl.rep
```

**`Fermion.DualLeftHandedWeyl.dual_hom_apply`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L96).

```lean
lemma DualLeftHandedWeyl.dual_hom_apply (ψ : DualLeftHandedWeyl) :
    DualLeftHandedWeyl.dual ψ =
    LeftHandedWeyl.toFin2ℂEquiv.symm (!![0, -1; 1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.LeftHandedWeyl.dualEquiv`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L103).

> The equivalence between the representation `leftHanded` and the representation
> `dualLeftHanded` defined by multiplying an element of
> `leftHanded` by the matrix `εᵃ⁰ᵃ¹ = !![0, 1; -1, 0]]`.

```lean
def LeftHandedWeyl.dualEquiv : LeftHandedWeyl.rep.Equiv DualLeftHandedWeyl.rep
```

**`Fermion.LeftHandedWeyl.dualEquiv_hom_hom_apply`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L124).

> `leftHandedDualEquiv` acting on an element `ψ : leftHanded` corresponds
> to multiplying `ψ` by the matrix `!![0, 1; -1, 0]`.

```lean
lemma LeftHandedWeyl.dualEquiv_hom_hom_apply (ψ : LeftHandedWeyl) :
    LeftHandedWeyl.dualEquiv ψ =
    DualLeftHandedWeyl.toFin2ℂEquiv.symm (!![0, 1; -1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.LeftHandedWeyl.dualEquiv_inv_hom_apply`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L130).

> The inverse of `leftHandedDualEquiv` acting on an element`ψ : dualLeftHanded` corresponds
> to multiplying `ψ` by the matrix `!![0, -1; 1, 0]`.

```lean
lemma LeftHandedWeyl.dualEquiv_inv_hom_apply (ψ : DualLeftHandedWeyl) :
    LeftHandedWeyl.dualEquiv.symm ψ =
    LeftHandedWeyl.toFin2ℂEquiv.symm (!![0, -1; 1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.RightHandedWeyl.dual`**, a def, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L137).

> The morphism between the representation `RightHandedWeyl.rep` and the representation
> `DualRightHandedWeyl.rep` defined by multiplying an element of
> `RightHandedWeyl` by the matrix `εᵃ⁰ᵃ¹ = !![0, 1; -1, 0]`.

```lean
def RightHandedWeyl.dual : RightHandedWeyl.rep.IntertwiningMap DualRightHandedWeyl.rep
```

**`Fermion.RightHandedWeyl.dual_hom_apply`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L159).

```lean
lemma RightHandedWeyl.dual_hom_apply (ψ : RightHandedWeyl) :
    RightHandedWeyl.dual ψ =
    DualRightHandedWeyl.toFin2ℂEquiv.symm (!![0, 1; -1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.DualRightHandedWeyl.dual`**, a def, [line 166](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L166).

> The morphism from `DualRightHandedWeyl.rep` to
> `RightHandedWeyl.rep` defined by multiplying an element of
> `DualRightHandedWeyl` by the matrix `εₐ₁ₐ₂ = !![0, -1; 1, 0]`.

```lean
def DualRightHandedWeyl.dual : DualRightHandedWeyl.rep.IntertwiningMap RightHandedWeyl.rep
```

**`Fermion.DualRightHandedWeyl.dual_hom_apply`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L189).

```lean
lemma DualRightHandedWeyl.dual_hom_apply (ψ : DualRightHandedWeyl) :
    DualRightHandedWeyl.dual ψ =
    RightHandedWeyl.toFin2ℂEquiv.symm (!![0, -1; 1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.RightHandedWeyl.dualEquiv`**, a def, [line 196](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L196).

> The equivalence between the representation `RightHandedWeyl.rep` and the representation
> `DualRightHandedWeyl.rep` defined by multiplying an element of
> `RightHandedWeyl` by the matrix `εᵃ⁰ᵃ¹ = !![0, 1; -1, 0]`.

```lean
def RightHandedWeyl.dualEquiv : RightHandedWeyl.rep.Equiv DualRightHandedWeyl.rep
```

**`Fermion.RightHandedWeyl.dualEquiv_hom_hom_apply`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L217).

> `RightHandedWeyl.dualEquiv` acting on an element `ψ : RightHandedWeyl` corresponds
> to multiplying `ψ` by the matrix `!![0, 1; -1, 0]`.

```lean
lemma RightHandedWeyl.dualEquiv_hom_hom_apply (ψ : RightHandedWeyl) :
    RightHandedWeyl.dualEquiv ψ =
    DualRightHandedWeyl.toFin2ℂEquiv.symm (!![0, 1; -1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.RightHandedWeyl.dualEquiv_inv_hom_apply`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L223).

> The inverse of `RightHandedWeyl.dualEquiv` acting on an element `ψ : DualRightHandedWeyl`
> corresponds to multiplying `ψ` by the matrix `!![0, -1; 1, 0]`.

```lean
lemma RightHandedWeyl.dualEquiv_inv_hom_apply (ψ : DualRightHandedWeyl) :
    RightHandedWeyl.dualEquiv.symm ψ =
    RightHandedWeyl.toFin2ℂEquiv.symm (!![0, -1; 1, 0] *ᵥ ψ.toFin2ℂ)
```

**`Fermion.RightHandedWeyl.dualEquiv_equivariant`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean#L230).

> The linear equivalence `RightHandedWeyl.dualEquiv` is equivariant with respect to the action
> of `SL(2,ℂ)` on `RightHandedWeyl` and `DualRightHandedWeyl`: lowering the index of a
> right-handed Weyl fermion with `ε` commutes with Lorentz transformations.

```lean
lemma RightHandedWeyl.dualEquiv_equivariant (M : SL(2,ℂ)) (ψ : RightHandedWeyl) :
    RightHandedWeyl.dualEquiv (RightHandedWeyl.rep M ψ) =
    DualRightHandedWeyl.rep M (RightHandedWeyl.dualEquiv ψ)
```

## Depends on

- [Dual left handed Weyl fermions](duallefthanded.md)
- [Dual right handed Weyl fermions](dualrighthanded.md)
- [Left handed Weyl fermions](lefthanded.md)
- [Right handed Weyl fermions](righthanded.md)

## Proof depends on

- [The group SL(2, ℂ) and it's relation to the Lorentz group](../../sl2c/basic.md)

## Sources

- [Physlib/Relativity/Fermions/Weyl/Duals.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Fermions/Weyl/Duals.lean)
