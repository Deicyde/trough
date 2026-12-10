---
declaration: module
origin: cited
lean: ProbabilisticTheory.Reversible, ProbabilisticTheory.Reversible.ext, ProbabilisticTheory.Reversible.refl, ProbabilisticTheory.Reversible.symm, ProbabilisticTheory.Reversible.trans, ProbabilisticTheory.Reversible.refl_apply, ProbabilisticTheory.Reversible.symm_apply_apply, ProbabilisticTheory.Reversible.apply_symm_apply
statement: formalized
proof: formalized
---

# Reversible transformations of observables

The module `Physlib.ProbabilisticTheory.Channel.Reversible`, [Physlib/ProbabilisticTheory/Channel/Reversible.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean): 24 declarations (1 instance with no name), 12 with a docstring.

> Reversible transformations of observables, their group structure and transport of group actions.

## i. Overview

> Time evolution, spatial symmetries and changes of reference frame all have something in common:
> they transform observables in a way that can be undone.
>
> This motivates reversible transformations, defined as unital linear order isomorphisms of
> observable spaces. They form a group. A group representation by
> reversible transformations describes symmetries or reversible dynamics. For example, time evolution
> is represented by the additive group of real numbers. A reversible transformation also transports a
> group action from one observable space to another by conjugation.

## ii. Key results

> - `Reversible`: Reversible transformations, i.e. unital linear order isomorphisms of
>   observable spaces.
> - `Reversible.toChannelHom`: Reversible transformations embed in the monoid of channels.
> - `Reversible.isNormal_toChannel`: Reversible transformations are normal channels.
> - `Reversible.transport`: Transport of a group action along a reversible transformation.

## iv. References

## A. Reversible transformations

### A.1. Definition

**`ProbabilisticTheory.Reversible`**, a structure, [line 59](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L59).

> A reversible transformation between observable spaces: a linear bijection that preserves and
> reflects the order and preserves the order unit. Both it and its inverse are channels.

```lean
structure ProbabilisticTheory.Reversible (P Q : ProbabilisticTheory)
    extends P.Observables ≃ₗ[ℝ] Q.Observables where
  /-- The equivalence preserves and reflects the order. -/
  map_le_map_iff' : ∀ {x y : P.Observables}, toLinearEquiv x ≤ toLinearEquiv y ↔ x ≤ y
  /-- The order unit is preserved. -/
  map_one' : toLinearEquiv 1 = 1
```

**An instance with no name**, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L70).

```lean
instance : FunLike (Reversible P Q) P.Observables Q.Observables
```

**`ProbabilisticTheory.Reversible.ext`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L79).

```lean
lemma ext {e f : Reversible P Q} (h : ∀ x, e x = f x) : e = f
```

### A.2. Group structure

**`ProbabilisticTheory.Reversible.refl`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L84).

> The identity reversible transformation.

```lean
def refl (P : ProbabilisticTheory) : Reversible P P
```

**`ProbabilisticTheory.Reversible.symm`**, a def, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L90).

> The inverse of a reversible transformation.

```lean
def symm (e : Reversible P Q) : Reversible Q P
```

**`ProbabilisticTheory.Reversible.trans`**, a def, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L97).

> Composition of reversible transformations, applying `e₁` before `e₂`.

```lean
def trans (e₁ : Reversible P Q) (e₂ : Reversible Q R) : Reversible P R
```

**`ProbabilisticTheory.Reversible.refl_apply`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L105).

```lean
lemma refl_apply (x : P.Observables) : refl P x = x
```

**`ProbabilisticTheory.Reversible.symm_apply_apply`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L107).

```lean
lemma symm_apply_apply (e : Reversible P Q) (x : P.Observables) : e.symm (e x) = x
```

**`ProbabilisticTheory.Reversible.apply_symm_apply`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L110).

```lean
lemma apply_symm_apply (e : Reversible P Q) (y : Q.Observables) : e (e.symm y) = y
```

**`ProbabilisticTheory.Reversible.symm_symm`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L113).

```lean
lemma symm_symm (e : Reversible P Q) : e.symm.symm = e
```

**`ProbabilisticTheory.Reversible.trans_apply`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L115).

```lean
lemma trans_apply (e₁ : Reversible P Q) (e₂ : Reversible Q R) (x : P.Observables) :
    e₁.trans e₂ x = e₂ (e₁ x)
```

**`ProbabilisticTheory.Reversible.automorphismGroup`**, an instance, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L119).

> Reversible transformations of a single space form a group under composition.

```lean
instance automorphismGroup : Group (Reversible P P)
```

**`ProbabilisticTheory.Reversible.mul_apply`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L128).

```lean
lemma mul_apply (f g : Reversible P P) (x : P.Observables) : (f * g) x = f (g x)
```

**`ProbabilisticTheory.Reversible.one_apply`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L130).

```lean
lemma one_apply (x : P.Observables) : (1 : Reversible P P) x = x
```

**`ProbabilisticTheory.Reversible.inv_apply`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L132).

```lean
lemma inv_apply (f : Reversible P P) (x : P.Observables) : f⁻¹ x = f.symm x
```

### A.3. As channels

**`ProbabilisticTheory.Reversible.ofChannels`**, a def, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L137).

> Two inverse channels define a reversible transformation.

```lean
def ofChannels (f : Channel P Q) (g : Channel Q P)
    (hgf : Function.LeftInverse g f) (hfg : Function.RightInverse g f) : Reversible P Q
```

**`ProbabilisticTheory.Reversible.toChannel`**, a def, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L150).

> A reversible transformation regarded as a channel.

```lean
def toChannel (e : Reversible P Q) : Channel P Q
```

**`ProbabilisticTheory.Reversible.toChannel_apply`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L154).

```lean
lemma toChannel_apply (e : Reversible P Q) (x : P.Observables) : e.toChannel x = e x
```

**`ProbabilisticTheory.Reversible.toOrderIso`**, a def, [line 157](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L157).

> A reversible transformation as an order isomorphism.

```lean
def toOrderIso (e : Reversible P Q) : P.Observables ≃o Q.Observables
```

**`ProbabilisticTheory.Reversible.isNormal_toChannel`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L161).

> A reversible transformation preserves least upper bounds, so its channel is normal.

```lean
lemma isNormal_toChannel (e : Reversible P Q) : e.toChannel.IsNormal
```

**`ProbabilisticTheory.Reversible.toChannelHom`**, a def, [line 167](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L167).

> Regarding reversible transformations as channels is a homomorphism of monoids.

```lean
def toChannelHom : Reversible P P →* Channel P P
```

**`ProbabilisticTheory.Reversible.toChannelHom_apply`**, a lemma, [line 172](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L172).

```lean
lemma toChannelHom_apply (e : Reversible P P) (x : P.Observables) :
    toChannelHom e x = e x
```

## B. Transport of group actions

### B.1. Conjugation

**`ProbabilisticTheory.Reversible.conj`**, a def, [line 180](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L180).

> Conjugation transports reversible dynamics between observable spaces.

```lean
def conj (e : Reversible P Q) : Reversible P P →* Reversible Q Q
```

### B.2. Transported actions

**`ProbabilisticTheory.Reversible.transport`**, a def, [line 188](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean#L188).

> Transport a group action between observable spaces along a reversible transformation.

```lean
def transport (ρ : G →* Reversible P P) (e : Reversible P Q) :
    G →* Reversible Q Q
```

## Depends on

- [Channels between observable spaces](basic.md)

## Sources

- [Physlib/ProbabilisticTheory/Channel/Reversible.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Channel/Reversible.lean)
