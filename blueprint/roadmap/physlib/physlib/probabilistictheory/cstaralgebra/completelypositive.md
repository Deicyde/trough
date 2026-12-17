---
declaration: module
origin: cited
lean: Channel.IsCompletelyPositive, Channel.isCompletelyPositive_ofComplex, Channel.completelyPositiveEquiv, Channel.ofStarAlgHom, Channel.coe_ofStarAlgHom_apply, Channel.extend_ofStarAlgHom_apply, Channel.isCompletelyPositive_ofStarAlgHom, Channel.isCompletelyPositive_id
statement: formalized
proof: formalized
---

# Completely positive channels

The module `Physlib.ProbabilisticTheory.CStarAlgebra.CompletelyPositive`, [Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean): 13 declarations, 12 with a docstring.

> A channel between C⋆-algebras is completely positive when it stays positive on matrices of
> operators.

## i. Overview

> A channel between C⋆-algebras extends to a positive map of all operators. It is completely
> positive when this extension, applied entry by entry, keeps positive `k × k` matrices of
> operators positive for every `k`.

## ii. Key results

> - `Channel.IsCompletelyPositive` : a channel is completely positive.
> - `Channel.completelyPositiveEquiv` : completely positive channels are the same as unital
>   completely positive maps of all operators.
> - `Channel.isCompletelyPositive_ofStarAlgHom` : a unital star homomorphism is a completely
>   positive channel.
> - `Channel.IsCompletelyPositive.kadison_schwarz` : the Kadison–Schwarz inequality for
>   completely positive channels.
> - `Channel.completelyPositive` : the completely positive channels of a C⋆-algebra form a monoid
>   under composition.
> - `Channel.isCompletelyPositive_of_commutative_target` : every channel into a commutative
>   C⋆-algebra is completely positive.
> - `Channel.isCompletelyPositive_of_commutative_source` : every channel out of a commutative
>   C⋆-algebra is completely positive.

## iv. References

> * None.

## A. Completely positive channels

**`Channel.IsCompletelyPositive`**, an abbrev, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L70).

> Complete positivity of the complex extension of a channel.

```lean
abbrev IsCompletelyPositive (Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)) : Prop
```

**`Channel.isCompletelyPositive_ofComplex`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L74).

> The restriction of a unital completely positive map to observables is completely positive.

```lean
lemma isCompletelyPositive_ofComplex (f : 𝒜 →ₚ[ℂ] ℬ) (h : f 1 = 1)
    (hf : f.toLinearMap.IsCompletelyPositive) : (ofComplex f h).IsCompletelyPositive
```

**`Channel.completelyPositiveEquiv`**, a def, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L80).

> Completely positive channels are the same as unital completely positive maps of all
> operators.

```lean
noncomputable def completelyPositiveEquiv :
    {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ) // Φ.IsCompletelyPositive} ≃
      {f : 𝒜 →CP ℬ // f 1 = 1}
```

## B. Star homomorphisms

**`Channel.ofStarAlgHom`**, a def, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L94).

> The channel of a unital star homomorphism `π` applies `π` to every observable.

```lean
noncomputable def ofStarAlgHom (π : 𝒜 →⋆ₐ[ℂ] ℬ) : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)
```

**`Channel.coe_ofStarAlgHom_apply`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L98).

```lean
lemma coe_ofStarAlgHom_apply (π : 𝒜 →⋆ₐ[ℂ] ℬ) (A : selfAdjoint 𝒜) :
    (ofStarAlgHom π A : ℬ) = π A
```

**`Channel.extend_ofStarAlgHom_apply`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L103).

> The channel of a star homomorphism extends back to the star homomorphism.

```lean
lemma extend_ofStarAlgHom_apply (π : 𝒜 →⋆ₐ[ℂ] ℬ) (a : 𝒜) : (ofStarAlgHom π).extend a = π a
```

**`Channel.isCompletelyPositive_ofStarAlgHom`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L107).

> The channel of a unital star homomorphism is completely positive.

```lean
lemma isCompletelyPositive_ofStarAlgHom (π : 𝒜 →⋆ₐ[ℂ] ℬ) :
    (ofStarAlgHom π).IsCompletelyPositive
```

## C. Composition

**`Channel.isCompletelyPositive_id`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L115).

> The identity channel is completely positive.

```lean
lemma isCompletelyPositive_id : (Channel.id (ofCStarAlgebra 𝒜)).IsCompletelyPositive
```

**`Channel.IsCompletelyPositive.comp`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L119).

> The composite of two completely positive channels is completely positive.

```lean
lemma IsCompletelyPositive.comp {Ψ : Channel (ofCStarAlgebra ℬ) (ofCStarAlgebra 𝒞)}
    {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)} (hΨ : Ψ.IsCompletelyPositive)
    (hΦ : Φ.IsCompletelyPositive) : (Ψ.comp Φ).IsCompletelyPositive
```

**`Channel.completelyPositive`**, a def, [line 126](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L126).

> The completely positive channels of a C⋆-algebra form a monoid under composition.

```lean
def completelyPositive : Submonoid (Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra 𝒜))
```

## D. The Kadison–Schwarz inequality

**`Channel.IsCompletelyPositive.kadison_schwarz`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L134).

> A completely positive channel satisfies the Kadison–Schwarz inequality on all operators.

```lean
lemma IsCompletelyPositive.kadison_schwarz {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)}
    (hΦ : Φ.IsCompletelyPositive) (a : 𝒜) :
    star (Φ.extend a) * Φ.extend a ≤ Φ.extend (star a * a)
```

## E. Channels with a commutative source or target

**`Channel.isCompletelyPositive_of_commutative_target`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L142).

> Every channel into a commutative C⋆-algebra is completely positive.

```lean
lemma isCompletelyPositive_of_commutative_target
    (Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra 𝒟)) : Φ.IsCompletelyPositive
```

**`Channel.isCompletelyPositive_of_commutative_source`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L147).

> Every channel out of a commutative C⋆-algebra is completely positive.

```lean
lemma isCompletelyPositive_of_commutative_source
    (Φ : Channel (ofCStarAlgebra 𝒟) (ofCStarAlgebra 𝒜)) : Φ.IsCompletelyPositive
```

## Depends on

- [Complete positivity of linear maps](../../mathematics/formathlib/part-01/completelypositivemap.md)
- [Channels of C⋆-algebras](channel.md)

## Proof depends on

- [The Kadison–Schwarz inequality](../../mathematics/cstaralgebra/completelypositivemap.md)
- [Complete positivity and commutative C⋆-algebras](../../mathematics/formathlib/part-02/cstaralgebra-commutativecompletelypositive.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean)
