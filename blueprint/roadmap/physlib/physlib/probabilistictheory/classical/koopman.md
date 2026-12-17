---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.koopman, ProbabilisticTheory.Classical.coe_koopman, ProbabilisticTheory.Classical.ofKernel_deterministic, ProbabilisticTheory.Classical.isNormal_koopman, ProbabilisticTheory.Classical.toKernel_koopman, ProbabilisticTheory.Classical.isExtreme_koopman, ProbabilisticTheory.Classical.koopman_inj, ProbabilisticTheory.Classical.exists_eq_koopman
statement: formalized
proof: formalized
---

# Koopman channels

The module `Physlib.ProbabilisticTheory.Classical.Koopman`, [Physlib/ProbabilisticTheory/Classical/Koopman.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean): 10 declarations, 8 with a docstring.

> A deterministic change of the configuration acts on observables by composition.

## i. Overview

> A measurable map `φ` sends the configuration `y` of one system to the configuration `φ y` of
> another. An observable `f` of the second system then reads `f (φ y)`, so `φ` gives the channel
> `f ↦ f ∘ φ`. This is the Koopman channel of `φ`. It is the channel of the deterministic Markov
> kernel of `φ`.
>
> The Koopman channels are exactly the extreme normal channels.

## ii. Key results

> - `ProbabilisticTheory.Classical.koopman` : the channel `f ↦ f ∘ φ` of a measurable map `φ`.
> - `ProbabilisticTheory.Classical.ofKernel_deterministic` : it is the channel of the deterministic
>   Markov kernel of `φ`.
> - `ProbabilisticTheory.Classical.isExtreme_koopman` : a Koopman channel is extreme.
> - `ProbabilisticTheory.Classical.exists_eq_koopman` : an extreme normal channel is a Koopman
>   channel.
> - `ProbabilisticTheory.Classical.koopmanEquiv` : the Koopman channels are the extreme normal
>   channels.

## iv. References

> * None.

## A. Koopman channels

**`ProbabilisticTheory.Classical.koopman`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L58).

> The Koopman channel of a measurable map `φ` of configurations turns `f` into `f ∘ φ`.

```lean
noncomputable def koopman (φ : Y → X) (hφ : Measurable φ) : Channel (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.coe_koopman`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L79).

```lean
lemma coe_koopman (φ : Y → X) (hφ : Measurable φ) (f : Observables (measurable X)) :
    ⇑(koopman φ hφ f) = f ∘ φ
```

**`ProbabilisticTheory.Classical.ofKernel_deterministic`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L83).

> The Koopman channel of `φ` is the channel of the deterministic Markov kernel of `φ`.

```lean
lemma ofKernel_deterministic (φ : Y → X) (hφ : Measurable φ) :
    ofKernel (Kernel.deterministic φ hφ) = koopman φ hφ
```

## B. Extreme channels are Koopman channels

**`ProbabilisticTheory.Classical.isNormal_koopman`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L94).

> A Koopman channel is normal.

```lean
lemma isNormal_koopman (φ : Y → X) (hφ : Measurable φ) : (koopman φ hφ).IsNormal
```

**`ProbabilisticTheory.Classical.toKernel_koopman`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L98).

> The Markov kernel of the Koopman channel of `φ` moves each configuration `y` to `φ y`.

```lean
lemma toKernel_koopman (φ : Y → X) (hφ : Measurable φ) :
    toKernel (koopman φ hφ) (isNormal_koopman φ hφ) = Kernel.deterministic φ hφ
```

**`ProbabilisticTheory.Classical.isExtreme_koopman`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L105).

> A deterministic change of configuration is not a mixture of other channels.

```lean
lemma isExtreme_koopman (φ : Y → X) (hφ : Measurable φ) : (koopman φ hφ).IsExtreme
```

**`ProbabilisticTheory.Classical.koopman_inj`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L112).

> Different changes of configuration give different Koopman channels.

```lean
lemma koopman_inj {φ ψ : Y → X} (hφ : Measurable φ) (hψ : Measurable ψ) :
    koopman φ hφ = koopman ψ hψ ↔ φ = ψ
```

**`ProbabilisticTheory.Classical.exists_eq_koopman`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L125).

> Every extreme normal channel is the Koopman channel of a measurable map.

```lean
lemma exists_eq_koopman {Φ : Channel (measurable X) (measurable Y)} (hΦ : Φ.IsNormal)
    (he : Φ.IsExtreme) :
    ∃ (φ : Y → X) (hφ : Measurable φ), Φ = koopman φ hφ
```

**`ProbabilisticTheory.Classical.koopmanEquiv`**, a def, [line 142](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L142).

> The Koopman channels of measurable maps are exactly the extreme normal channels.

```lean
noncomputable def koopmanEquiv :
    {φ : Y → X // Measurable φ} ≃
      {Φ : Channel (measurable X) (measurable Y) // Φ.IsNormal ∧ Φ.IsExtreme}
```

**`ProbabilisticTheory.Classical.coe_koopmanEquiv_apply`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L151).

```lean
lemma coe_koopmanEquiv_apply (φ : {φ : Y → X // Measurable φ}) :
    (koopmanEquiv φ : Channel (measurable X) (measurable Y)) = koopman φ.1 φ.2
```

## Depends on

- [Normal classical channels](normalchannel.md)

## Proof depends on

- [Countably separated measurable spaces](../../mathematics/formathlib/part-01/countablyseparated.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Koopman.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Classical/Koopman.lean)
