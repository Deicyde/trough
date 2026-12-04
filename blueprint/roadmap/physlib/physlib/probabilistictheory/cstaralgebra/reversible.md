---
declaration: module
origin: cited
lean: Channel.extend_leftInverse_apply, Channel.extend_star_mul_self_of_inverse, Channel.starAlgEquivOfInverse, Channel.starAlgEquivOfInverse_apply, Channel.leftInverse_ofStarAlgHom_symm, Channel.reversibleOfStarAlgEquiv, Channel.completelyPositiveReversibleEquiv, Channel.completelyPositiveUnitsEquiv
statement: formalized
proof: formalized
---

# Reversible transformations of C⋆-algebras

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Reversible`, [Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean): 8 declarations, 8 with a docstring.

> Reversible transformations that are completely positive in both directions are ⋆-isomorphisms.

## i. Overview

> A reversible transformation can be undone by another transformation. If both are completely
> positive it is a ⋆-isomorphism of the operator algebras. Every ⋆-isomorphism is such a
> transformation.

## ii. Key results

> - `Channel.starAlgEquivOfInverse` : the ⋆-isomorphism of a completely positive channel with a
>   completely positive inverse.
> - `Channel.completelyPositiveReversibleEquiv` : reversible transformations that are completely
>   positive in both directions are the ⋆-isomorphisms.
> - `Channel.completelyPositiveUnitsEquiv` : the invertible completely positive channels of a system
>   are its ⋆-automorphisms.

## iv. References

> * None.

## A. Undoing a channel on all operators

**`Channel.extend_leftInverse_apply`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L56).

> If `Ψ` undoes `Φ` on observables then their extensions cancel on all operators.

```lean
lemma extend_leftInverse_apply (h : Ψ.comp Φ = id _) (a : 𝒜) :
    Ψ.extend (Φ.extend a) = a
```

## B. Channels with completely positive inverses

**`Channel.extend_star_mul_self_of_inverse`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L63).

> The Kadison–Schwarz inequalities for a channel and its inverse give equality on `a⋆ a`.

```lean
lemma extend_star_mul_self_of_inverse
    (hΦ : Φ.IsCompletelyPositive) (hΨ : Ψ.IsCompletelyPositive)
    (h₁ : Ψ.comp Φ = id _) (h₂ : Φ.comp Ψ = id _) (a : 𝒜) :
    Φ.extend (star a * a) = star (Φ.extend a) * Φ.extend a
```

**`Channel.starAlgEquivOfInverse`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L75).

> The ⋆-isomorphism of a completely positive channel with a completely positive inverse.

```lean
noncomputable def starAlgEquivOfInverse (hΦ : Φ.IsCompletelyPositive)
    (hΨ : Ψ.IsCompletelyPositive) (h₁ : Ψ.comp Φ = id _) (h₂ : Φ.comp Ψ = id _) :
    𝒜 ≃⋆ₐ[ℂ] ℬ
```

**`Channel.starAlgEquivOfInverse_apply`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L90).

> The ⋆-isomorphism of a channel with a completely positive inverse is its extension.

```lean
lemma starAlgEquivOfInverse_apply (hΦ : Φ.IsCompletelyPositive) (hΨ : Ψ.IsCompletelyPositive)
    (h₁ : Ψ.comp Φ = id _) (h₂ : Φ.comp Ψ = id _) (a : 𝒜) :
    starAlgEquivOfInverse hΦ hΨ h₁ h₂ a = Φ.extend a
```

## C. Reversible transformations and ⋆-isomorphisms

**`Channel.leftInverse_ofStarAlgHom_symm`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L97).

> The channel of the inverse of a ⋆-isomorphism undoes the channel of the ⋆-isomorphism.

```lean
lemma leftInverse_ofStarAlgHom_symm (E : 𝒜 ≃⋆ₐ[ℂ] ℬ) :
    Function.LeftInverse (ofStarAlgHom E.symm.toStarAlgHom) (ofStarAlgHom E.toStarAlgHom)
```

**`Channel.reversibleOfStarAlgEquiv`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L103).

> A ⋆-isomorphism as a reversible transformation of observables.

```lean
noncomputable def reversibleOfStarAlgEquiv (E : 𝒜 ≃⋆ₐ[ℂ] ℬ) :
    Reversible (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)
```

**`Channel.completelyPositiveReversibleEquiv`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L110).

> Reversible transformations that are completely positive in both directions are the
> ⋆-isomorphisms.

```lean
noncomputable def completelyPositiveReversibleEquiv :
    {e : Reversible (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ) //
      e.toChannel.IsCompletelyPositive ∧ e.symm.toChannel.IsCompletelyPositive} ≃
      (𝒜 ≃⋆ₐ[ℂ] ℬ)
```

**`Channel.completelyPositiveUnitsEquiv`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean#L122).

> The invertible completely positive channels of a system are its ⋆-automorphisms.

```lean
noncomputable def completelyPositiveUnitsEquiv :
    (completelyPositive (𝒜 := 𝒜))ˣ ≃* (𝒜 ≃⋆ₐ[ℂ] 𝒜)
```

## Depends on

- [Completely positive channels](completelypositive.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Reversible.lean)
