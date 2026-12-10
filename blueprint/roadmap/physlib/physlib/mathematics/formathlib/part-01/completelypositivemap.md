---
declaration: module
origin: cited
lean: LinearMap.IsCompletelyPositive, LinearMap.IsCompletelyPositive.toCompletelyPositiveMap, LinearMap.IsCompletelyPositive.comp
statement: formalized
proof: formalized
---

# Complete positivity of linear maps

The module `Physlib.Mathematics.ForMathlib.CompletelyPositiveMap`, [Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean): 3 declarations, 3 with a docstring.

> The complete positivity test for a linear map between C⋆-algebras.

## i. Overview

> A completely positive linear map preserves positive matrices when applied entrywise.
> A proof of complete positivity bundles the linear map as a Mathlib `A →CP B`.

## ii. Key results

> - `LinearMap.IsCompletelyPositive` : complete positivity of a linear map.
> - `LinearMap.IsCompletelyPositive.toCompletelyPositiveMap` : bundle a completely positive map.
> - `LinearMap.IsCompletelyPositive.comp` : complete positivity is preserved by composition.

## iv. References

## A. Complete positivity

**`LinearMap.IsCompletelyPositive`**, a def, [line 45](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean#L45).

> A linear map is completely positive if its entrywise action preserves positive matrices.

```lean
def LinearMap.IsCompletelyPositive (f : A →ₗ[ℂ] B) : Prop
```

**`LinearMap.IsCompletelyPositive.toCompletelyPositiveMap`**, a def, [line 49](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean#L49).

> Bundle a completely positive linear map as a Mathlib completely positive map.

```lean
def LinearMap.IsCompletelyPositive.toCompletelyPositiveMap {f : A →ₗ[ℂ] B}
    (hf : f.IsCompletelyPositive) : A →CP B
```

**`LinearMap.IsCompletelyPositive.comp`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean#L54).

> The composite of two completely positive maps is completely positive.

```lean
lemma LinearMap.IsCompletelyPositive.comp {g : B →ₗ[ℂ] C} {f : A →ₗ[ℂ] B}
    (hg : g.IsCompletelyPositive) (hf : f.IsCompletelyPositive) : (g.comp f).IsCompletelyPositive
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompletelyPositiveMap.lean)
