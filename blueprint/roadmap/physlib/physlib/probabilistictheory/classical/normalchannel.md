---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.average, ProbabilisticTheory.Classical.ofKernel, ProbabilisticTheory.Classical.ofKernel_apply, ProbabilisticTheory.Classical.isNormal_ofKernel, ProbabilisticTheory.Classical.isNormal_dirac_comap, ProbabilisticTheory.Classical.toKernel, ProbabilisticTheory.Classical.toKernel_apply, ProbabilisticTheory.Classical.ofKernel_toKernel
statement: formalized
proof: formalized
---

# Normal classical channels

The module `Physlib.ProbabilisticTheory.Classical.NormalChannel`, [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean): 14 declarations (1 instance with no name), 11 with a docstring.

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

## ii. Key results

> - `ProbabilisticTheory.Classical.ofKernel` : the channel of a Markov kernel.
> - `ProbabilisticTheory.Classical.toKernel` : the Markov kernel of a normal channel.
> - `ProbabilisticTheory.Classical.kernelEquiv` : normal channels are Markov kernels.
>
> - `ProbabilisticTheory.Classical.isExtreme_iff_preservesSharp` : a normal classical channel is
>   extreme exactly when it preserves sharp effects.

## iv. References

> * None.

## A. Channels of Markov kernels

**`ProbabilisticTheory.Classical.average`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L62).

> The average `x ↦ ∫ f d(κ x)` of an observable against a Markov kernel.

```lean
noncomputable def average (f : Observables (measurable X)) : Observables (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L72).

> The channel of a Markov kernel `κ` turns each observable into its average against `κ`.

```lean
noncomputable def ofKernel : Channel (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel_apply`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L95).

```lean
lemma ofKernel_apply (f : Observables (measurable X)) (x : Y) :
    ofKernel κ f x = ∫ y, f y ∂(κ x)
```

**`ProbabilisticTheory.Classical.isNormal_ofKernel`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L99).

> The channel of a Markov kernel is normal.

```lean
lemma isNormal_ofKernel : IsNormal (ofKernel κ)
```

## B. Markov kernels of normal channels

**`ProbabilisticTheory.Classical.isNormal_dirac_comap`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L111).

> A normal channel turns each Dirac state into a normal state.

```lean
lemma isNormal_dirac_comap (x : Y) : IsNormal ((dirac _ x).comap K)
```

**`ProbabilisticTheory.Classical.toKernel`**, a def, [line 116](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L116).

> The Markov kernel of a normal channel `K` gives at `x` the probability distribution of the
> state `f ↦ K f x`.

```lean
noncomputable def toKernel : Kernel Y X
```

**`ProbabilisticTheory.Classical.toKernel_apply`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L124).

```lean
lemma toKernel_apply (s : Event X) (x : Y) :
    toKernel K hK x s = ENNReal.ofReal (K (indicator s) x)
```

**An instance with no name**, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L128).

```lean
instance : IsMarkovKernel (toKernel K hK)
```

## C. Normal channels are Markov kernels

**`ProbabilisticTheory.Classical.ofKernel_toKernel`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L135).

> A normal channel is the channel of its Markov kernel.

```lean
lemma ofKernel_toKernel : ofKernel (toKernel K hK) = K
```

**`ProbabilisticTheory.Classical.toKernel_ofKernel`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L142).

> A Markov kernel is the kernel of its channel.

```lean
lemma toKernel_ofKernel :
    toKernel (ofKernel κ) (isNormal_ofKernel κ) = κ
```

**`ProbabilisticTheory.Classical.kernelEquiv`**, a def, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L150).

> The normal channels between two classical systems are the Markov kernels between their
> configuration spaces.

```lean
noncomputable def kernelEquiv : {K : Channel (measurable X) (measurable Y) // IsNormal K} ≃
    {κ : Kernel Y X // IsMarkovKernel κ}
```

## D. Extreme channels preserve sharp effects

> A normal classical channel is extreme exactly when it preserves sharp effects.
> A sharp classical effect is the indicator of an event.

**`ProbabilisticTheory.Classical.map_effect_mul_of_isExtreme`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L165).

> An extreme classical channel is multiplicative when one factor is an effect.

```lean
lemma map_effect_mul_of_isExtreme {Φ : Channel (measurable X) (measurable Y)} (h : IsExtreme Φ)
    (e : Effect (measurable X)) (f : Observables (measurable X)) :
    Φ (e * f) = Φ e * Φ f
```

**`ProbabilisticTheory.Classical.preservesSharp_of_isExtreme`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L184).

> An extreme classical channel preserves sharp effects.

```lean
lemma preservesSharp_of_isExtreme {Φ : Channel (measurable X) (measurable Y)} (h : IsExtreme Φ) :
    PreservesSharp Φ
```

**`ProbabilisticTheory.Classical.isExtreme_iff_preservesSharp`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L194).

> A normal classical channel is extreme exactly when it preserves sharp effects.

```lean
lemma isExtreme_iff_preservesSharp {Φ : Channel (measurable X) (measurable Y)} (hΦ : IsNormal Φ) :
    IsExtreme Φ ↔ PreservesSharp Φ
```

## Depends on

- [Effects under channels](../channel/effect.md)
- [Normal classical states](normalstate.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean)
