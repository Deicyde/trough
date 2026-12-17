---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.average, ProbabilisticTheory.Classical.ofKernel, ProbabilisticTheory.Classical.ofKernel_apply, ProbabilisticTheory.Classical.isNormal_ofKernel, ProbabilisticTheory.Classical.isNormal_dirac_comap, ProbabilisticTheory.Classical.toKernel, ProbabilisticTheory.Classical.toKernel_apply, ProbabilisticTheory.Classical.ofKernel_toKernel
statement: formalized
proof: formalized
---

# Normal classical channels

The module `Physlib.ProbabilisticTheory.Classical.NormalChannel`, [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean): 17 declarations (1 instance with no name), 14 with a docstring.

> The normal channels between classical systems are the Markov kernels between their
> configuration spaces.

## i. Overview

> A Markov kernel `κ` describes a random change of the configuration. For a system that starts at
> `x` it gives the probability distribution `κ x` of the new configuration. This distribution
> depends measurably on `x`.
>
> A Markov kernel gives the normal channel that turns an observable `f` into its expected value
> `x ↦ ∫ f d(κ x)` after the change. Every normal channel arises this way from a unique Markov
> kernel.
>
> A normal channel is extreme exactly when its Markov kernel is deterministic.

## ii. Key results

> - `ProbabilisticTheory.Classical.ofKernel` : the channel of a Markov kernel.
> - `ProbabilisticTheory.Classical.toKernel` : the Markov kernel of a normal channel.
> - `ProbabilisticTheory.Classical.kernelEquiv` : normal channels are Markov kernels.
> - `ProbabilisticTheory.Classical.isExtreme_iff_preservesSharp` : a normal classical channel is
>   extreme exactly when it preserves sharp effects.
> - `ProbabilisticTheory.Classical.isExtreme_iff_isDeterministic` : an extreme normal channel has
>   a deterministic kernel and conversely.

## iv. References

> * None.

## A. Channels of Markov kernels

**`ProbabilisticTheory.Classical.average`**, a def, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L67).

> The average `x ↦ ∫ f d(κ x)` of an observable against a Markov kernel.

```lean
noncomputable def average (f : Observables (measurable X)) : Observables (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L77).

> The channel of a Markov kernel `κ` turns each observable into its average against `κ`.

```lean
noncomputable def ofKernel : Channel (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel_apply`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L100).

```lean
lemma ofKernel_apply (f : Observables (measurable X)) (x : Y) :
    ofKernel κ f x = ∫ y, f y ∂(κ x)
```

**`ProbabilisticTheory.Classical.isNormal_ofKernel`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L104).

> The channel of a Markov kernel is normal.

```lean
lemma isNormal_ofKernel : IsNormal (ofKernel κ)
```

## B. Markov kernels of normal channels

**`ProbabilisticTheory.Classical.isNormal_dirac_comap`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L116).

> A normal channel turns each Dirac state into a normal state.

```lean
lemma isNormal_dirac_comap (x : Y) : IsNormal ((dirac _ x).comap K)
```

**`ProbabilisticTheory.Classical.toKernel`**, a def, [line 121](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L121).

> The Markov kernel of a normal channel `K` gives at `x` the probability distribution of the
> state `f ↦ K f x`.

```lean
noncomputable def toKernel : Kernel Y X
```

**`ProbabilisticTheory.Classical.toKernel_apply`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L129).

```lean
lemma toKernel_apply (s : Event X) (x : Y) :
    toKernel K hK x s = ENNReal.ofReal (K (indicator s) x)
```

**An instance with no name**, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L133).

```lean
instance : IsMarkovKernel (toKernel K hK)
```

## C. Normal channels are Markov kernels

**`ProbabilisticTheory.Classical.ofKernel_toKernel`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L140).

> A normal channel is the channel of its Markov kernel.

```lean
lemma ofKernel_toKernel : ofKernel (toKernel K hK) = K
```

**`ProbabilisticTheory.Classical.toKernel_ofKernel`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L147).

> A Markov kernel is the kernel of its channel.

```lean
lemma toKernel_ofKernel :
    toKernel (ofKernel κ) (isNormal_ofKernel κ) = κ
```

**`ProbabilisticTheory.Classical.kernelEquiv`**, a def, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L155).

> The normal channels between two classical systems are the Markov kernels between their
> configuration spaces.

```lean
noncomputable def kernelEquiv : {K : Channel (measurable X) (measurable Y) // IsNormal K} ≃
    {κ : Kernel Y X // IsMarkovKernel κ}
```

## D. Extreme channels preserve sharp effects

> A normal classical channel is extreme exactly when it preserves sharp effects.
> A sharp classical effect is the indicator of an event.

**`ProbabilisticTheory.Classical.map_effect_mul_of_isExtreme`**, a lemma, [line 170](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L170).

> An extreme classical channel is multiplicative when one factor is an effect.

```lean
lemma map_effect_mul_of_isExtreme {Φ : Channel (measurable X) (measurable Y)} (h : IsExtreme Φ)
    (e : Effect (measurable X)) (f : Observables (measurable X)) :
    Φ (e * f) = Φ e * Φ f
```

**`ProbabilisticTheory.Classical.preservesSharp_of_isExtreme`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L189).

> An extreme classical channel preserves sharp effects.

```lean
lemma preservesSharp_of_isExtreme {Φ : Channel (measurable X) (measurable Y)} (h : IsExtreme Φ) :
    PreservesSharp Φ
```

**`ProbabilisticTheory.Classical.isExtreme_iff_preservesSharp`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L199).

> A normal classical channel is extreme exactly when it preserves sharp effects.

```lean
lemma isExtreme_iff_preservesSharp {Φ : Channel (measurable X) (measurable Y)} (hΦ : IsNormal Φ) :
    IsExtreme Φ ↔ PreservesSharp Φ
```

## E. Extreme channels have deterministic kernels

**`ProbabilisticTheory.Classical.isDeterministic_of_preservesSharp`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L214).

> A normal channel that keeps sharp effects sharp gives every event probability zero or one, so
> its Markov kernel is deterministic.

```lean
lemma isDeterministic_of_preservesSharp {Φ : Channel (measurable X) (measurable Y)}
    (hΦ : Φ.IsNormal) (h : PreservesSharp Φ) : IsDeterministic (toKernel Φ hΦ)
```

**`ProbabilisticTheory.Classical.preservesSharp_of_isDeterministic`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L223).

> A normal channel with a deterministic Markov kernel sends events to events.

```lean
lemma preservesSharp_of_isDeterministic {Φ : Channel (measurable X) (measurable Y)}
    (hΦ : Φ.IsNormal) (h : IsDeterministic (toKernel Φ hΦ)) : PreservesSharp Φ
```

**`ProbabilisticTheory.Classical.isExtreme_iff_isDeterministic`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L236).

> A normal classical channel is extreme exactly when its Markov kernel is deterministic.

```lean
lemma isExtreme_iff_isDeterministic {Φ : Channel (measurable X) (measurable Y)}
    (hΦ : Φ.IsNormal) : Φ.IsExtreme ↔ IsDeterministic (toKernel Φ hΦ)
```

## Depends on

- [Effects under channels](../channel/effect.md)
- [Normal classical states](normalstate.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean)
