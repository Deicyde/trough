---
declaration: module
origin: cited
lean: ProbabilisticTheory.Effect.ofProjection, ProbabilisticTheory.Effect.coe_ofProjection, ProbabilisticTheory.Effect.mem_nonneg_inter_closedBall_iff, ProbabilisticTheory.Effect.image_coe_eq_nonneg_inter_closedBall, ProbabilisticTheory.Effect.isSharp_iff_isStarProjection, ProbabilisticTheory.Effect.isSharp_ofProjection, ProbabilisticTheory.Effect.projectionOrderIso
statement: formalized
proof: formalized
---

# Effects of a C⋆-algebra

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Effect`, [Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean): 7 declarations, 6 with a docstring.

> The sharp effects of a C⋆-algebra are exactly its projections.

## i. Overview

> An effect is an observable between `0` and the order unit `1`. The effects form a convex set and
> the sharp effects are its extreme points. They are no nontrivial mixtures of other effects.
>
> In a C⋆-algebra the sharp effects are exactly the projections, the elements `P` with
> `P = P⋆ = P²`.

## ii. Key results

> - `ProbabilisticTheory.Effect.ofProjection` : a projection as an effect.
> - `ProbabilisticTheory.Effect.isSharp_iff_isStarProjection` : an effect is sharp exactly when it
>   is a projection.
> - `ProbabilisticTheory.Effect.projectionOrderIso` : the sharp effects are exactly the projections.

## iv. References

> * None.

## A. Projections as effects

**`ProbabilisticTheory.Effect.ofProjection`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L54).

> A projection `P` as an effect.

```lean
def ofProjection {P : 𝒜} (hP : IsStarProjection P) : Effect (ofCStarAlgebra 𝒜)
```

**`ProbabilisticTheory.Effect.coe_ofProjection`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L58).

```lean
lemma coe_ofProjection {P : 𝒜} (hP : IsStarProjection P) :
    (ofProjection hP : 𝒜) = P
```

## B. Sharp effects are projections

**`ProbabilisticTheory.Effect.mem_nonneg_inter_closedBall_iff`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L64).

> An element lies in the positive part of the unit ball exactly when it is an effect.

```lean
lemma mem_nonneg_inter_closedBall_iff (x : selfAdjoint 𝒜) :
    (x : 𝒜) ∈ {a : 𝒜 | 0 ≤ a} ∩ closedBall 0 1 ↔ x ∈ Effect (ofCStarAlgebra 𝒜)
```

**`ProbabilisticTheory.Effect.image_coe_eq_nonneg_inter_closedBall`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L72).

> The effects are the positive part of the unit ball.

```lean
lemma image_coe_eq_nonneg_inter_closedBall :
    (selfAdjoint.submodule ℝ 𝒜).subtype '' Effect (ofCStarAlgebra 𝒜) =
      {a : 𝒜 | 0 ≤ a} ∩ closedBall 0 1
```

**`ProbabilisticTheory.Effect.isSharp_iff_isStarProjection`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L83).

> An effect of a C⋆-algebra is sharp exactly when it is a projection.

```lean
lemma isSharp_iff_isStarProjection (e : Effect (ofCStarAlgebra 𝒜)) :
    IsSharp e ↔ IsStarProjection (e : 𝒜)
```

**`ProbabilisticTheory.Effect.isSharp_ofProjection`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L95).

> The effect of a projection is sharp.

```lean
lemma isSharp_ofProjection {P : 𝒜} (hP : IsStarProjection P) : IsSharp (ofProjection hP)
```

**`ProbabilisticTheory.Effect.projectionOrderIso`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean#L99).

> The sharp effects of a C⋆-algebra are exactly its projections.

```lean
def projectionOrderIso :
    {P : 𝒜 // IsStarProjection P} ≃o {e : Effect (ofCStarAlgebra 𝒜) // IsSharp e}
```

## Depends on

- [The observables of a C⋆-algebra (Physlib)](basic.md)
- [Sharp effects (Physlib)](../effect/sharp.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/CStarAlgebra/Effect.lean)
