---
declaration: module
origin: cited
lean: Channel.mix, Channel.mix_apply, Channel.toLinearMap_mix, Channel.mix_symm, Channel.channelSpace, Channel.channelSpace_convex, Channel.mem_openSegment_iff_exists_mix, Channel.IsExtreme
statement: formalized
proof: formalized
---

# Convex spaces of channels

The module `Physlib.ProbabilisticTheory.Channel.Convex`, [Physlib/ProbabilisticTheory/Channel/Convex.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean): 9 declarations, 9 with a docstring.

> Random choice between channels and convexity of the resulting space of linear maps.

## i. Overview

> A random choice between two channels is again a channel: their convex combination preserves
> positivity and the certain outcome. Channels therefore form a convex set inside the real
> linear maps between their observable spaces. States inherit this construction as channels
> into ℝ.
>
> A channel is extreme when it is no genuine mixture of two other channels. It cannot be built by
> tossing a coin between two different devices, so it adds no randomness of its own.

## ii. Key results

> - `Channel.mix` : choose between two channels with a specified probability.
> - `Channel.channelSpace_convex` : channels form a convex set of linear maps.
> - `Channel.mem_openSegment_iff_exists_mix` : genuine mixtures describe open segments.
> - `Channel.IsExtreme` : extreme channels are extreme points of the channel space.
> - `Channel.isExtreme_iff_forall_mix_eq` : a channel is extreme exactly when every genuine
>   mixture giving it is trivial.

## iv. References

> * None.

## A. Mixing channels

**`Channel.mix`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L59).

> Choose the first channel with probability `t` and the second with probability `1 - t`.

```lean
def mix (Φ Ψ : Channel P Q) (t : unitInterval) : Channel P Q
```

**`Channel.mix_apply`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L66).

> A channel mixture acts by the corresponding convex combination of outputs.

```lean
lemma mix_apply (Φ Ψ : Channel P Q) (t : unitInterval) (A : P.Observables) :
    mix Φ Ψ t A = (t : ℝ) • Φ A + (1 - (t : ℝ)) • Ψ A
```

**`Channel.toLinearMap_mix`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L70).

> The linear map of a channel mixture is the same convex combination of linear maps.

```lean
lemma toLinearMap_mix (Φ Ψ : Channel P Q) (t : unitInterval) :
    (mix Φ Ψ t).toLinearMap = (t : ℝ) • Φ.toLinearMap + (1 - (t : ℝ)) • Ψ.toLinearMap
```

**`Channel.mix_symm`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L74).

> Swapping the channels swaps their probabilities.

```lean
lemma mix_symm (Φ Ψ : Channel P Q) (t : unitInterval) : mix Φ Ψ t = mix Ψ Φ (σ t)
```

## B. The convex channel space

**`Channel.channelSpace`**, a def, [line 81](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L81).

> Channels viewed as a subset of the real linear maps between observable spaces.

```lean
def channelSpace : Set (P.Observables →ₗ[ℝ] Q.Observables)
```

**`Channel.channelSpace_convex`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L85).

> Channels form a convex set in the space of real linear maps.

```lean
lemma channelSpace_convex : Convex ℝ (channelSpace (P := P) (Q := Q))
```

**`Channel.mem_openSegment_iff_exists_mix`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L93).

> Open segments between channels consist exactly of their genuine mixtures.

```lean
lemma mem_openSegment_iff_exists_mix (Φ Ψ Χ : Channel P Q) :
    Φ.toLinearMap ∈ openSegment ℝ Ψ.toLinearMap Χ.toLinearMap ↔
      ∃ t : unitInterval, 0 < t ∧ t < 1 ∧ mix Ψ Χ t = Φ
```

## C. Extreme channels

**`Channel.IsExtreme`**, a def, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L104).

> A channel is extreme when it is an extreme point of the channel space.

```lean
def IsExtreme (Φ : Channel P Q) : Prop
```

**`Channel.isExtreme_iff_forall_mix_eq`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean#L108).

> A channel `Φ` is extreme exactly when every genuine mixture of `Ψ` and `Χ` giving `Φ` has
> `Ψ = Φ`.

```lean
lemma isExtreme_iff_forall_mix_eq {Φ : Channel P Q} :
    Φ.IsExtreme ↔ ∀ Ψ Χ t, 0 < t → t < 1 → mix Ψ Χ t = Φ → Ψ = Φ
```

## Depends on

- [Channels between observable spaces](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Channel/Convex.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/Channel/Convex.lean)
