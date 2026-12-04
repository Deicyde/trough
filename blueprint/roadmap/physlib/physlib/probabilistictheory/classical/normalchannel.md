---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.average, ProbabilisticTheory.Classical.ofKernel, ProbabilisticTheory.Classical.ofKernel_apply, ProbabilisticTheory.Classical.isNormal_ofKernel, ProbabilisticTheory.Classical.isNormal_dirac_comap, ProbabilisticTheory.Classical.toKernel, ProbabilisticTheory.Classical.toKernel_apply, ProbabilisticTheory.Classical.ofKernel_toKernel
statement: formalized
proof: formalized
---

# Normal classical channels

The module `Physlib.ProbabilisticTheory.Classical.NormalChannel`, [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean): 11 declarations (1 instance with no name), 8 with a docstring.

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

## iv. References

> * None.

## A. Channels of Markov kernels

**`ProbabilisticTheory.Classical.average`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L57).

> The average `x ↦ ∫ f d(κ x)` of an observable against a Markov kernel.

```lean
noncomputable def average (f : Observables (measurable X)) : Observables (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel`**, a def, [line 67](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L67).

> The channel of a Markov kernel `κ` turns each observable into its average against `κ`.

```lean
noncomputable def ofKernel : Channel (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.ofKernel_apply`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L90).

```lean
lemma ofKernel_apply (f : Observables (measurable X)) (x : Y) :
    ofKernel κ f x = ∫ y, f y ∂(κ x)
```

**`ProbabilisticTheory.Classical.isNormal_ofKernel`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L94).

> The channel of a Markov kernel is normal.

```lean
lemma isNormal_ofKernel : (ofKernel κ).IsNormal
```

## B. Markov kernels of normal channels

**`ProbabilisticTheory.Classical.isNormal_dirac_comap`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L106).

> A normal channel turns each Dirac state into a normal state.

```lean
lemma isNormal_dirac_comap (x : Y) : ((dirac _ x).comap K).IsNormal
```

**`ProbabilisticTheory.Classical.toKernel`**, a def, [line 111](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L111).

> The Markov kernel of a normal channel `K` gives at `x` the probability distribution of the
> state `f ↦ K f x`.

```lean
noncomputable def toKernel : Kernel Y X
```

**`ProbabilisticTheory.Classical.toKernel_apply`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L119).

```lean
lemma toKernel_apply (s : Event X) (x : Y) :
    toKernel K hK x s = ENNReal.ofReal (K (indicator s) x)
```

**An instance with no name**, [line 123](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L123).

```lean
instance : IsMarkovKernel (toKernel K hK)
```

## C. Normal channels are Markov kernels

**`ProbabilisticTheory.Classical.ofKernel_toKernel`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L130).

> A normal channel is the channel of its Markov kernel.

```lean
lemma ofKernel_toKernel : ofKernel (toKernel K hK) = K
```

**`ProbabilisticTheory.Classical.toKernel_ofKernel`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L137).

> A Markov kernel is the kernel of its channel.

```lean
lemma toKernel_ofKernel :
    toKernel (ofKernel κ) (isNormal_ofKernel κ) = κ
```

**`ProbabilisticTheory.Classical.kernelEquiv`**, a def, [line 145](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean#L145).

> The normal channels between two classical systems are the Markov kernels between their
> configuration spaces.

```lean
noncomputable def kernelEquiv : {K : Channel (measurable X) (measurable Y) // K.IsNormal} ≃
    {κ : Kernel Y X // IsMarkovKernel κ}
```

## Depends on

- [Normal classical states](normalstate.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/NormalChannel.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Classical/NormalChannel.lean)
