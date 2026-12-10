---
declaration: module
origin: cited
lean: CStarMatrix.nonneg_apply_self, CompletelyPositiveMap.star_apply_mul_apply_le, PositiveLinearMap.apply_mul_of_apply_star_mul_self
statement: formalized
proof: formalized
---

# The Kadison–Schwarz inequality

The module `Physlib.Mathematics.CStarAlgebra.CompletelyPositiveMap`, [Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean): 3 declarations, 3 with a docstring.

> Unital completely positive maps satisfy `f a⋆ f a ≤ f (a⋆ a)`.

## i. Overview

> A positive map is multiplicative if equality holds for every `a`.

## ii. Key results

> - `CompletelyPositiveMap.star_apply_mul_apply_le` : the Kadison–Schwarz inequality.
> - `PositiveLinearMap.apply_mul_of_apply_star_mul_self` : multiplicativity from equality.

## iv. References

## A. Diagonal entries of positive matrices

**`CStarMatrix.nonneg_apply_self`**, a lemma, [line 45](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean#L45).

> The diagonal entries of a positive matrix over a C⋆-algebra are positive.

```lean
lemma CStarMatrix.nonneg_apply_self {M : CStarMatrix n n B} (hM : 0 ≤ M) (i : n) :
    0 ≤ M i i
```

## B. The Kadison–Schwarz inequality

**`CompletelyPositiveMap.star_apply_mul_apply_le`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean#L58).

> The Kadison–Schwarz inequality `f a⋆ f a ≤ f (a⋆ a)` for a unital completely positive map.

```lean
lemma CompletelyPositiveMap.star_apply_mul_apply_le (f : A →CP B) (hf : f 1 = 1) (a : A) :
    star (f a) * f a ≤ f (star a * a)
```

## C. Multiplicativity

**`PositiveLinearMap.apply_mul_of_apply_star_mul_self`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean#L70).

> A positive linear map with `f (a⋆ a) = f a⋆ f a` for every `a` is multiplicative.

```lean
lemma PositiveLinearMap.apply_mul_of_apply_star_mul_self (f : A →ₚ[ℂ] B)
    (h : ∀ a, f (star a * a) = star (f a) * f a) (a b : A) : f (a * b) = f a * f b
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/CStarAlgebra/CompletelyPositiveMap.lean)
