---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.koopman, ProbabilisticTheory.Classical.coe_koopman, ProbabilisticTheory.Classical.ofKernel_deterministic
statement: formalized
proof: formalized
---

# Koopman channels

The module `Physlib.ProbabilisticTheory.Classical.Koopman`, [Physlib/ProbabilisticTheory/Classical/Koopman.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Koopman.lean): 3 declarations, 2 with a docstring.

> A deterministic change of the configuration acts on observables by composition.

## i. Overview

> A measurable map `φ` sends the configuration `y` of one system to the configuration `φ y` of
> another. An observable `f` of the second system then reads `f (φ y)`, so `φ` gives the channel
> `f ↦ f ∘ φ`. This is the Koopman channel of `φ`. It is the channel of the deterministic Markov
> kernel of `φ`.

## ii. Key results

> - `ProbabilisticTheory.Classical.koopman` : the channel `f ↦ f ∘ φ` of a measurable map `φ`.
> - `ProbabilisticTheory.Classical.ofKernel_deterministic` : it is the channel of the deterministic
>   Markov kernel of `φ`.

## iv. References

> * None.

## A. Koopman channels

**`ProbabilisticTheory.Classical.koopman`**, a def, [line 49](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L49).

> The Koopman channel of a measurable map `φ` of configurations turns `f` into `f ∘ φ`.

```lean
noncomputable def koopman (φ : Y → X) (hφ : Measurable φ) : Channel (measurable X) (measurable Y)
```

**`ProbabilisticTheory.Classical.coe_koopman`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L70).

```lean
lemma coe_koopman (φ : Y → X) (hφ : Measurable φ) (f : Observables (measurable X)) :
    ⇑(koopman φ hφ f) = f ∘ φ
```

**`ProbabilisticTheory.Classical.ofKernel_deterministic`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Koopman.lean#L74).

> The Koopman channel of `φ` is the channel of the deterministic Markov kernel of `φ`.

```lean
lemma ofKernel_deterministic (φ : Y → X) (hφ : Measurable φ) :
    ofKernel (Kernel.deterministic φ hφ) = koopman φ hφ
```

## Depends on

- [Normal classical channels](normalchannel.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Koopman.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Koopman.lean)
