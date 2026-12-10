---
declaration: module
origin: cited
lean: Channel.mix, Channel.mix_apply, Channel.toLinearMap_mix, Channel.mix_symm, Channel.isNormal_of_mix, Channel.channelSpace, Channel.channelSpace_convex, Channel.mem_openSegment_iff_exists_mix
statement: formalized
proof: formalized
---

# Convex spaces of channels

The module `Physlib.ProbabilisticTheory.Channel.Convex`, [Physlib/ProbabilisticTheory/Channel/Convex.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean): 11 declarations, 11 with a docstring.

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
>
> - `Channel.perturbation_eq_zero_of_isExtreme` : an extreme channel admits only a zero two-sided
>   perturbation.

## iv. References

> * None.

## A. Mixing channels

**`Channel.mix`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L63).

> Choose the first channel with probability `t` and the second with probability `1 - t`.

```lean
def mix (Φ Ψ : Channel P Q) (t : unitInterval) : Channel P Q
```

**`Channel.mix_apply`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L70).

> A channel mixture acts by the corresponding convex combination of outputs.

```lean
lemma mix_apply (Φ Ψ : Channel P Q) (t : unitInterval) (A : P.Observables) :
    mix Φ Ψ t A = (t : ℝ) • Φ A + (1 - (t : ℝ)) • Ψ A
```

**`Channel.toLinearMap_mix`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L74).

> The linear map of a channel mixture is the same convex combination of linear maps.

```lean
lemma toLinearMap_mix (Φ Ψ : Channel P Q) (t : unitInterval) :
    (mix Φ Ψ t).toLinearMap = (t : ℝ) • Φ.toLinearMap + (1 - (t : ℝ)) • Ψ.toLinearMap
```

**`Channel.mix_symm`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L78).

> Swapping the channels swaps their probabilities.

```lean
lemma mix_symm (Φ Ψ : Channel P Q) (t : unitInterval) : mix Φ Ψ t = mix Ψ Φ (σ t)
```

**`Channel.isNormal_of_mix`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L83).

> The first component of a genuine mixture giving a normal channel is normal.

```lean
lemma isNormal_of_mix {Φ Ψ : Channel P Q} {t : unitInterval} (ht : 0 < t)
    (h : IsNormal (mix Φ Ψ t)) : IsNormal Φ
```

## B. The convex channel space

**`Channel.channelSpace`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L99).

> Channels viewed as a subset of the real linear maps between observable spaces.

```lean
def channelSpace : Set (P.Observables →ₗ[ℝ] Q.Observables)
```

**`Channel.channelSpace_convex`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L103).

> Channels form a convex set in the space of real linear maps.

```lean
lemma channelSpace_convex : Convex ℝ (channelSpace (P := P) (Q := Q))
```

**`Channel.mem_openSegment_iff_exists_mix`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L111).

> Open segments between channels consist exactly of their genuine mixtures.

```lean
lemma mem_openSegment_iff_exists_mix (Φ Ψ Χ : Channel P Q) :
    Φ.toLinearMap ∈ openSegment ℝ Ψ.toLinearMap Χ.toLinearMap ↔
      ∃ t : unitInterval, 0 < t ∧ t < 1 ∧ mix Ψ Χ t = Φ
```

## C. Extreme channels

**`Channel.IsExtreme`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L122).

> A channel is extreme when it is an extreme point of the channel space.

```lean
def IsExtreme (Φ : Channel P Q) : Prop
```

**`Channel.isExtreme_iff_forall_mix_eq`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L126).

> A channel `Φ` is extreme exactly when every genuine mixture of `Ψ` and `Χ` giving `Φ` has
> `Ψ = Φ`.

```lean
lemma isExtreme_iff_forall_mix_eq {Φ : Channel P Q} :
    Φ.IsExtreme ↔ ∀ Ψ Χ t, 0 < t → t < 1 → mix Ψ Χ t = Φ → Ψ = Φ
```

**`Channel.perturbation_eq_zero_of_isExtreme`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean#L135).

> If adding and subtracting a unit-annihilating perturbation both give positive maps
> then the perturbation of an extreme channel is zero.

```lean
lemma perturbation_eq_zero_of_isExtreme {Φ : Channel P Q} (h : IsExtreme Φ)
    (D : P.Observables →ₗ[ℝ] Q.Observables) (hD : D 1 = 0)
    (hplus : ∀ a, 0 ≤ a → 0 ≤ Φ a + D a)
    (hminus : ∀ a, 0 ≤ a → 0 ≤ Φ a - D a) : D = 0
```

## Depends on

- [Channels between observable spaces](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Channel/Convex.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Convex.lean)
