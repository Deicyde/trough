---
declaration: module
origin: cited
lean: ContinuousLinearMap.exists_contraction_of_norm_eq, ContinuousLinearMap.norm_apply_eq_norm_abs_apply, ContinuousLinearMap.polarFactor, ContinuousLinearMap.norm_polarFactor_le, ContinuousLinearMap.polarFactor_mul_abs, ContinuousLinearMap.star_polarFactor_mul_self
statement: formalized
proof: formalized
---

# Polar decomposition

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.PolarDecomposition`, [Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean): 6 declarations, 6 with a docstring.

> Every bounded operator on a Hilbert space is the product of a contraction and its absolute value.

## i. Overview

> Operators with the same norm on each vector are related by a contraction. Applying this
> to `T` and `|T|` gives the polar factor `V` with `V |T| = T` and `V⋆ T = |T|`.

## ii. Key results

> - `ContinuousLinearMap.exists_contraction_of_norm_eq` : operators with the same norm on every
>   vector are related by a contraction.
> - `ContinuousLinearMap.polarFactor` : the polar factor of a bounded operator.
> - `ContinuousLinearMap.polarFactor_mul_abs` : the polar decomposition `V |T| = T`.
> - `ContinuousLinearMap.star_polarFactor_mul_self` : the absolute value is `V⋆ T = |T|`.

## iv. References

## A. Operators with the same norm on every vector

**`ContinuousLinearMap.exists_contraction_of_norm_eq`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L55).

> If `‖T x‖ = ‖A x‖` for every `x`, then a contraction `V` maps `A x` to `T x` and its adjoint
> maps `T x` back to `A x`.

```lean
lemma exists_contraction_of_norm_eq {T : E →L[𝕜] F} {A : E →L[𝕜] G} (h : ∀ x, ‖T x‖ = ‖A x‖) :
    ∃ V : G →L[𝕜] F, ‖V‖ ≤ 1 ∧ V ∘L A = T ∧ V.adjoint ∘L T = A
```

## B. The polar factor

**`ContinuousLinearMap.norm_apply_eq_norm_abs_apply`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L78).

> A bounded operator and its absolute value have the same norm on every vector.

```lean
lemma norm_apply_eq_norm_abs_apply (T : H →L[ℂ] H) (x : H) : ‖T x‖ = ‖CFC.abs T x‖
```

**`ContinuousLinearMap.polarFactor`**, a def, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L85).

> The polar factor of `T` is a contraction that maps `|T| x` to `T x`.

```lean
noncomputable def polarFactor (T : H →L[ℂ] H) : H →L[ℂ] H
```

**`ContinuousLinearMap.norm_polarFactor_le`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L89).

> The polar factor is a contraction.

```lean
lemma norm_polarFactor_le (T : H →L[ℂ] H) : ‖polarFactor T‖ ≤ 1
```

**`ContinuousLinearMap.polarFactor_mul_abs`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L93).

> The polar decomposition of a bounded operator.

```lean
lemma polarFactor_mul_abs (T : H →L[ℂ] H) : polarFactor T * CFC.abs T = T
```

**`ContinuousLinearMap.star_polarFactor_mul_self`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean#L97).

> The adjoint of the polar factor maps `T x` back to `|T| x`.

```lean
lemma star_polarFactor_mul_self (T : H →L[ℂ] H) : star (polarFactor T) * T = CFC.abs T
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/PolarDecomposition.lean)
