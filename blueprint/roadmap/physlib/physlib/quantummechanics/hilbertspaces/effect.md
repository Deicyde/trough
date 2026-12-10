---
declaration: module
origin: cited
lean: Submodule.toEffect, Submodule.coe_toEffect, Submodule.toEffect_le_toEffect_iff, Submodule.toEffect_orthogonal, Submodule.isSharp_toEffect, Submodule.starProjectionOrderIso, Submodule.sharpEffectOrderIso
statement: formalized
proof: formalized
---

# Effects of subspaces

The module `Physlib.QuantumMechanics.HilbertSpaces.Effect`, [Physlib/QuantumMechanics/HilbertSpaces/Effect.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean): 7 declarations, 6 with a docstring.

> The sharp effects of a quantum system are exactly the closed subspaces of its Hilbert space.

## i. Overview

> The orthogonal projection onto a closed subspace `K` of the Hilbert space `H` is an effect of the
> quantum system. This effect is sharp. A smaller subspace gives a smaller effect and the orthogonal
> complement `Kᗮ` gives the complementary effect `1 - P`.
>
> Every sharp effect is the projection onto its range. So the sharp effects are exactly the closed
> subspaces.

## ii. Key results

> - `Submodule.toEffect` : the effect of a subspace.
> - `Submodule.toEffect_orthogonal` : the orthogonal complement gives the complementary effect.
> - `Submodule.starProjectionOrderIso` : the closed subspaces correspond to their projections.
> - `Submodule.sharpEffectOrderIso` : the sharp effects are exactly the closed subspaces.

## iv. References

## A. The projection of a subspace as an effect

**`Submodule.toEffect`**, a def, [line 53](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L53).

> The effect of a subspace `K`, the orthogonal projection onto `K`.

```lean
noncomputable def toEffect (K : Submodule ℂ H) [K.HasOrthogonalProjection] : (quantum H).Effect
```

**`Submodule.coe_toEffect`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L57).

```lean
lemma coe_toEffect (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    (K.toEffect : 𝓑(H)) = K.starProjection
```

**`Submodule.toEffect_le_toEffect_iff`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L61).

> The order of effects is the inclusion of subspaces.

```lean
lemma toEffect_le_toEffect_iff {K L : Submodule ℂ H} [K.HasOrthogonalProjection]
    [L.HasOrthogonalProjection] : K.toEffect ≤ L.toEffect ↔ K ≤ L
```

**`Submodule.toEffect_orthogonal`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L67).

> The orthogonal complement gives the complementary effect.

```lean
lemma toEffect_orthogonal (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    Kᗮ.toEffect = complement K.toEffect
```

**`Submodule.isSharp_toEffect`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L74).

> The effect of a subspace is sharp.

```lean
lemma isSharp_toEffect (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    IsSharp K.toEffect
```

## B. Sharp effects are closed subspaces

**`Submodule.starProjectionOrderIso`**, a def, [line 81](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L81).

> The closed subspaces of `H` correspond to the projections onto them.

```lean
noncomputable def starProjectionOrderIso :
    ClosedSubmodule ℂ H ≃o {P : 𝓑(H) // IsStarProjection P}
```

**`Submodule.sharpEffectOrderIso`**, a def, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean#L95).

> The sharp effects of a quantum system are exactly the closed subspaces of its Hilbert space.

```lean
noncomputable def sharpEffectOrderIso :
    ClosedSubmodule ℂ H ≃o {e : (quantum H).Effect // IsSharp e}
```

## Depends on

- [Effects of a C⋆-algebra](../../probabilistictheory/cstaralgebra/effect.md)
- [The Hilbert space of a quantum system](basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Effect.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Effect.lean)
