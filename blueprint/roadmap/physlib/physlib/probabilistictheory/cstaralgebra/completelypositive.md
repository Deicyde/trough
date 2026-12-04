---
declaration: module
origin: cited
lean: Channel.IsCompletelyPositive, Channel.IsCompletelyPositive.toCompletelyPositiveMap, Channel.completelyPositiveEquiv, Channel.ofStarAlgHom, Channel.coe_ofStarAlgHom_apply, Channel.extend_ofStarAlgHom_apply, Channel.isCompletelyPositive_ofStarAlgHom, Channel.isCompletelyPositive_id
statement: formalized
proof: formalized
---

# Completely positive channels

The module `Physlib.ProbabilisticTheory.CStarAlgebra.CompletelyPositive`, [Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean): 11 declarations, 10 with a docstring.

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

## iv. References

## A. Completely positive channels

**`Channel.IsCompletelyPositive`**, a def, [line 61](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L61).

> A channel is completely positive when its extension to all operators keeps positive `k × k`
> matrices of operators positive for every `k`.

```lean
def IsCompletelyPositive (Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)) : Prop
```

**`Channel.IsCompletelyPositive.toCompletelyPositiveMap`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L65).

> The completely positive map of all operators of a completely positive channel.

```lean
noncomputable def IsCompletelyPositive.toCompletelyPositiveMap
    {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)} (h : Φ.IsCompletelyPositive) :
    𝒜 →CP ℬ
```

**`Channel.completelyPositiveEquiv`**, a def, [line 73](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L73).

> Completely positive channels are the same as unital completely positive maps of all
> operators.

```lean
noncomputable def completelyPositiveEquiv :
    {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ) // Φ.IsCompletelyPositive} ≃
      {f : 𝒜 →CP ℬ // f 1 = 1}
```

## B. Star homomorphisms

**`Channel.ofStarAlgHom`**, a def, [line 89](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L89).

> The channel of a unital star homomorphism `π` applies `π` to every observable.

```lean
noncomputable def ofStarAlgHom (π : 𝒜 →⋆ₐ[ℂ] ℬ) : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)
```

**`Channel.coe_ofStarAlgHom_apply`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L93).

```lean
lemma coe_ofStarAlgHom_apply (π : 𝒜 →⋆ₐ[ℂ] ℬ) (A : selfAdjoint 𝒜) :
    (ofStarAlgHom π A : ℬ) = π A
```

**`Channel.extend_ofStarAlgHom_apply`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L98).

> The channel of a star homomorphism extends back to the star homomorphism.

```lean
lemma extend_ofStarAlgHom_apply (π : 𝒜 →⋆ₐ[ℂ] ℬ) (a : 𝒜) : (ofStarAlgHom π).extend a = π a
```

**`Channel.isCompletelyPositive_ofStarAlgHom`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L102).

> The channel of a unital star homomorphism is completely positive.

```lean
lemma isCompletelyPositive_ofStarAlgHom (π : 𝒜 →⋆ₐ[ℂ] ℬ) :
    (ofStarAlgHom π).IsCompletelyPositive
```

## C. Composition

**`Channel.isCompletelyPositive_id`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L111).

> The identity channel is completely positive.

```lean
lemma isCompletelyPositive_id : (Channel.id (ofCStarAlgebra 𝒜)).IsCompletelyPositive
```

**`Channel.IsCompletelyPositive.comp`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L115).

> The composite of two completely positive channels is completely positive.

```lean
lemma IsCompletelyPositive.comp {Ψ : Channel (ofCStarAlgebra ℬ) (ofCStarAlgebra 𝒞)}
    {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)} (hΨ : Ψ.IsCompletelyPositive)
    (hΦ : Φ.IsCompletelyPositive) : (Ψ.comp Φ).IsCompletelyPositive
```

**`Channel.completelyPositive`**, a def, [line 123](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L123).

> The completely positive channels of a C⋆-algebra form a monoid under composition.

```lean
def completelyPositive : Submonoid (Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra 𝒜))
```

## D. The Kadison–Schwarz inequality

**`Channel.IsCompletelyPositive.kadison_schwarz`**, a lemma, [line 131](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean#L131).

> A completely positive channel satisfies the Kadison–Schwarz inequality on all operators.

```lean
lemma IsCompletelyPositive.kadison_schwarz {Φ : Channel (ofCStarAlgebra 𝒜) (ofCStarAlgebra ℬ)}
    (hΦ : Φ.IsCompletelyPositive) (a : 𝒜) :
    star (Φ.extend a) * Φ.extend a ≤ Φ.extend (star a * a)
```

## Depends on

- [Channels of C⋆-algebras](channel.md)

## Proof depends on

- [The Kadison–Schwarz inequality](../../mathematics/cstaralgebra/completelypositivemap.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/CompletelyPositive.lean)
