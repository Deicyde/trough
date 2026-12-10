---
declaration: module
origin: cited
lean: GlobalGaugeGroup.adjoint, GlobalGaugeGroup.adjoint_val, GlobalGaugeGroup.adjoint_one, GlobalGaugeGroup.adjoint_mul, GlobalGaugeGroup.adjointLinear, GlobalGaugeGroup.adjointLinear_apply, GlobalGaugeGroup.adjoint_zero, GlobalGaugeGroup.adjoint_add
statement: formalized
proof: formalized
---

# The adjoint action of a global gauge group on its Lie algebra

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.LieAlgebra.Adjoint`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean): 10 declarations, 3 with a docstring.

> The action `X ↦ g X g⁻¹` of a global gauge group on its Lie algebra.

## i. Overview

> A global gauge group `G` acts on its Lie algebra `𝔤` by conjugation, `X ↦ g X g⁻¹`. This is
> the adjoint action, the way an infinitesimal gauge transformation changes under a global
> one, and it is how the gauge fields transform under `G`. It maps the one-parameter subgroup
> of `X` to the conjugate by `g` of that subgroup, since `exp (t g X g⁻¹) = g exp (t X) g⁻¹`.

## ii. Key results

> - `GlobalGaugeGroup.adjoint` : the adjoint action of the group on its Lie algebra.
> - `GlobalGaugeGroup.adjointLinear` : the adjoint action as a real linear map.
> - `GlobalGaugeGroup.oneParameterSubgroup_adjoint` : the one-parameter subgroup of `g X g⁻¹`
>   is the conjugate of that of `X`.

## iv. References

> * B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer (2015).

## A. The adjoint action

**`GlobalGaugeGroup.adjoint`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L54).

> The adjoint action `X ↦ g X g⁻¹` of an element `g` of the group on its Lie algebra.

```lean
def adjoint (g : G.toSubgroup) (X : G.lieAlgebra) : G.lieAlgebra
```

**`GlobalGaugeGroup.adjoint_val`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L61).

```lean
lemma adjoint_val (g : G.toSubgroup) (X : G.lieAlgebra) :
    (G.adjoint g X : Matrix κ κ ℂ) = (g.1 : Matrix κ κ ℂ) * X * (↑g.1⁻¹ : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.adjoint_one`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L65).

```lean
lemma adjoint_one (X : G.lieAlgebra) : G.adjoint 1 X = X
```

**`GlobalGaugeGroup.adjoint_mul`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L70).

```lean
lemma adjoint_mul (g h : G.toSubgroup) (X : G.lieAlgebra) :
    G.adjoint (g * h) X = G.adjoint g (G.adjoint h X)
```

**`GlobalGaugeGroup.adjointLinear`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L77).

> Conjugation by `g`, as a real linear map on the gauge Lie algebra.

```lean
def adjointLinear (g : G.toSubgroup) : G.lieAlgebra →ₗ[ℝ] G.lieAlgebra
```

**`GlobalGaugeGroup.adjointLinear_apply`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L83).

```lean
lemma adjointLinear_apply (g : G.toSubgroup) (X : G.lieAlgebra) :
    G.adjointLinear g X = G.adjoint g X
```

**`GlobalGaugeGroup.adjoint_zero`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L87).

```lean
lemma adjoint_zero (g : G.toSubgroup) : G.adjoint g 0 = 0
```

**`GlobalGaugeGroup.adjoint_add`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L91).

```lean
lemma adjoint_add (g : G.toSubgroup) (X Y : G.lieAlgebra) :
    G.adjoint g (X + Y) = G.adjoint g X + G.adjoint g Y
```

**`GlobalGaugeGroup.adjoint_neg`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L96).

```lean
lemma adjoint_neg (g : G.toSubgroup) (X : G.lieAlgebra) :
    G.adjoint g (-X) = -G.adjoint g X
```

## B. The adjoint action on one-parameter subgroups

**`GlobalGaugeGroup.oneParameterSubgroup_adjoint`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean#L107).

> The one-parameter subgroup of `g X g⁻¹` is the conjugate by `g` of that of `X`.

```lean
lemma oneParameterSubgroup_adjoint (g : G.toSubgroup) (X : G.lieAlgebra) (t : ℝ) :
    G.oneParameterSubgroup (G.adjoint g X) t = g * G.oneParameterSubgroup X t * g⁻¹
```

## Depends on

- [One-parameter subgroups of a global gauge group](globalgaugegroup-liealgebra-oneparameter.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Adjoint.lean)
