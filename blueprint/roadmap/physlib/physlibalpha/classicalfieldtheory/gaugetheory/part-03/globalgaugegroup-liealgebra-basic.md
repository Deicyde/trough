---
declaration: module
origin: cited
lean: GlobalGaugeGroup.lieAlgebra, GlobalGaugeGroup.mem_lieAlgebra_iff, GlobalGaugeGroup.lieSubalgebra, GlobalGaugeGroup.mem_lieSubalgebra, GlobalGaugeGroup.fderiv_mul_inv_mem_lieAlgebra, GlobalGaugeGroup.star_eq_neg_of_mem_lieAlgebra
statement: formalized
proof: formalized
---

# The Lie algebra of a global gauge group

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.LieAlgebra.Basic`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean): 11 declarations (5 instances with no name), 5 with a docstring.

> The generators of the one-parameter subgroups of a global gauge group.

## i. Overview

> The Lie algebra `𝔤` of a global gauge group `G ⊆ GL(κ, ℂ)` is determined by the group. It
> is the real subspace of matrices `X` whose one-parameter subgroup `t ↦ exp (t X)` lies in
> `G`, `Matrix.lieAlgebraOfIsClosed`. That this is a subspace closed under the commutator, and
> invariant under conjugation by `G`, is proved there. A finite group has zero Lie algebra. For
> a compact group inside the unitary group the generators `X` are anti-hermitian, and the
> hermitian generators of physics are `−i X`. For a map `U` into `G`, differentiable as a map into
> matrices, the right logarithmic derivative `(∂_v U) U⁻¹` lies in `𝔤`, since it is the velocity of
> a curve through the identity in `G`.
>
> The one-parameter subgroups of the generators are in
> `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.LieAlgebra.OneParameter`,
> and the adjoint action of `G` on `𝔤` is in
> `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.LieAlgebra.Adjoint`.

## ii. Key results

> - `GlobalGaugeGroup.lieAlgebra` : the Lie algebra of a global gauge group.
> - `GlobalGaugeGroup.lieSubalgebra` : the Lie algebra as a Lie subalgebra of matrices.
> - `GlobalGaugeGroup.fderiv_mul_inv_mem_lieAlgebra` : the right logarithmic derivative of a map
>   into the group lies in the Lie algebra.
> - `GlobalGaugeGroup.star_eq_neg_of_mem_lieAlgebra` : the generators of a unitary global gauge
>   group are anti-hermitian.

## iv. References

> * B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer (2015).

## A. The Lie algebra

**`GlobalGaugeGroup.lieAlgebra`**, a def, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L73).

> The Lie algebra of a global gauge group, the generators of its one-parameter
> subgroups.

```lean
def lieAlgebra : Submodule ℝ (Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.mem_lieAlgebra_iff`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L76).

```lean
lemma mem_lieAlgebra_iff (X : Matrix κ κ ℂ) : X ∈ G.lieAlgebra ↔
    ∀ t : ℝ, exp (t • X) ∈ Set.range fun g : G.toSubgroup => (g.1 : Matrix κ κ ℂ)
```

## B. The Lie algebra as a Lie subalgebra

**`GlobalGaugeGroup.lieSubalgebra`**, a def, [line 86](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L86).

> The Lie algebra, as a Lie subalgebra of matrices under the commutator.

```lean
def lieSubalgebra : LieSubalgebra ℝ (Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.mem_lieSubalgebra`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L93).

```lean
lemma mem_lieSubalgebra {X : Matrix κ κ ℂ} : X ∈ G.lieSubalgebra ↔ X ∈ G.lieAlgebra
```

**An instance with no name**, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L95).

```lean
noncomputable instance : AddCommGroup G.lieSubalgebra
```

**An instance with no name**, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L97).

```lean
noncomputable instance : Module ℝ G.lieSubalgebra
```

**An instance with no name**, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L99).

```lean
noncomputable instance : LieRing G.lieSubalgebra
```

**An instance with no name**, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L101).

```lean
noncomputable instance : LieAlgebra ℝ G.lieSubalgebra
```

**An instance with no name**, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L104).

> The Lie algebra is finite-dimensional, as a subspace of the matrices.

```lean
instance : Module.Finite ℝ G.lieSubalgebra
```

## C. Derivatives of maps into the group

**`GlobalGaugeGroup.fderiv_mul_inv_mem_lieAlgebra`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L116).

> For a map `U` from a real normed space into a global gauge group, differentiable at `x` as a
> map into matrices, the right logarithmic derivative `(∂_v U)(x) U(x)⁻¹` lies in the Lie
> algebra. It is the velocity at `s = 0` of the curve `s ↦ U(x + s v) U(x)⁻¹` in `G` through
> the identity.

```lean
lemma fderiv_mul_inv_mem_lieAlgebra {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {U : E → G.toSubgroup} {x : E}
    (hU : DifferentiableAt ℝ (fun y => ((U y).1 : Matrix κ κ ℂ)) x) (v : E) :
    fderiv ℝ (fun y => ((U y).1 : Matrix κ κ ℂ)) x v * (↑(U x).1⁻¹ : Matrix κ κ ℂ) ∈
      G.lieAlgebra
```

## D. Generators of unitary groups

**`GlobalGaugeGroup.star_eq_neg_of_mem_lieAlgebra`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean#L143).

> The generators of a global gauge group all of whose elements are unitary are
> anti-hermitian. The conjugate transpose of `exp (t X)` is `exp (t X†)` and is the inverse
> `exp (−t X)`, so the two one-parameter families have the same derivative at `t = 0`.

```lean
lemma star_eq_neg_of_mem_lieAlgebra (hG : ∀ g ∈ G.toSubgroup, star (g : Matrix κ κ ℂ) * g = 1)
    {X : Matrix κ κ ℂ} (hX : X ∈ G.lieAlgebra) : star X = -X
```

## Depends on

- [Global gauge groups](../../../../physlib/classicalfieldtheory/gaugetheory/globalgaugegroup-basic.md)
- [The Lie algebra of a closed group of matrices](../../../mathematics/part-02/formathlib/analysis-normed-algebra-matrixliealgebra.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/LieAlgebra/Basic.lean)
