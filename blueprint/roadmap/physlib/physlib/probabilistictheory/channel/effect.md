---
declaration: module
origin: cited
lean: Channel.mapEffect, Channel.coe_mapEffect, Channel.PreservesSharp, Channel.apply_eq_of_mix
statement: formalized
proof: formalized
---

# Effects under channels

The module `Physlib.ProbabilisticTheory.Channel.Effect`, [Physlib/ProbabilisticTheory/Channel/Effect.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean): 4 declarations, 3 with a docstring.

> A channel sends effects to effects and may preserve sharp effects.

## i. Overview

> A channel sends effects to effects. A sharp effect can become unsharp.
>
> A sharp effect is no genuine mixture of other effects. So if a genuine mixture of two channels
> sends `e` to a sharp effect then both channels send `e` to that same effect.

## ii. Key results

> - `Channel.mapEffect` : the effect a channel assigns to an effect.
> - `Channel.PreservesSharp` : a channel preserving sharp effects.
> - `Channel.apply_eq_of_mix` : the components of a genuine mixture agree with it where it gives a
>   sharp effect.

## iv. References

> * None.

## A. Effects under channels

**`Channel.mapEffect`**, a def, [line 51](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean#L51).

> The effect `Φ e` of a channel `Φ` and an effect `e`.

```lean
def mapEffect (Φ : Channel P Q) (e : P.Effect) : Q.Effect
```

**`Channel.coe_mapEffect`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean#L55).

```lean
lemma coe_mapEffect (Φ : Channel P Q) (e : P.Effect) : (Φ.mapEffect e : Q.Observables) = Φ e
```

**`Channel.PreservesSharp`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean#L59).

> A channel preserves sharp effects when it sends every sharp effect to a sharp effect.

```lean
def PreservesSharp (Φ : Channel P Q) : Prop
```

**`Channel.apply_eq_of_mix`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean#L64).

> If a genuine mixture of two channels sends `e` to a sharp effect then its first component
> sends `e` to the same effect.

```lean
lemma apply_eq_of_mix {Ψ Χ : Channel P Q} {t : unitInterval} (ht0 : 0 < t) (ht1 : t < 1)
    {e : P.Effect} (he : IsSharp ((mix Ψ Χ t).mapEffect e)) :
    Ψ (e : P.Observables) = mix Ψ Χ t e
```

## Depends on

- [Convex spaces of channels](convex.md)
- [Sharp effects (Physlib)](../effect/sharp.md)

## Sources

- [Physlib/ProbabilisticTheory/Channel/Effect.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Effect.lean)
