---
declaration: module
origin: cited
lean: ProbabilisticTheory.POVM, ProbabilisticTheory.PVM, ProbabilisticTheory.Measurement.povm, ProbabilisticTheory.Measurement.povm_injective, ProbabilisticTheory.Measurement.pvm
statement: formalized
proof: formalized
---

# Positive operator-valued measures

The module `Physlib.ProbabilisticTheory.Measurement.POVM`, [Physlib/ProbabilisticTheory/Measurement/POVM.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean): 5 declarations, 5 with a docstring.

> The effects of a measurement form a POVM, which determines the measurement.

## i. Overview

> A POVM assigns an effect to every event. The certain event has the unit effect and the effects of
> countably many disjoint events add up. A PVM is a POVM with sharp effects, such as the spectral
> projections of an observable.

## ii. Key results

> - `ProbabilisticTheory.POVM` : positive operator-valued measures.
> - `ProbabilisticTheory.PVM` : projection-valued measures.
> - `ProbabilisticTheory.Measurement.povm` : the POVM of a measurement.
> - `ProbabilisticTheory.Measurement.povm_injective` : a measurement is determined by its POVM.

## iv. References

> * None.

## A. Positive operator-valued measures

**`ProbabilisticTheory.POVM`**, a structure, [line 50](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean#L50).

> A positive operator-valued measure assigns an effect to every event.

```lean
structure POVM where
  /-- The effect of an event. -/
  effect : Event X → P.Effect
  /-- The certain event has the unit effect. -/
  effect_top : effect ⊤ = 1
  /-- Effects of disjoint events add up. -/
  effect_union {s t : Event X} (h : Disjoint (s : Set X) t) :
    (effect (s ∪ t) : P.Observables) = effect s + effect t
  /-- Effects of increasing events increase to the effect of their union. -/
  isLUB_effect_iUnion {s : ℕ → Event X} (hs : Monotone s) :
    IsLUB (Set.range (Subtype.val ∘ effect ∘ s)) (effect (Event.iUnion s))
```

**`ProbabilisticTheory.PVM`**, a structure, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean#L63).

> A projection-valued measure is a POVM with sharp effects.

```lean
structure PVM extends P.POVM X where
  /-- Every event has a sharp effect. -/
  isSharp (s : Event X) : Effect.IsSharp (effect s)
```

## B. The POVM of a measurement

**`ProbabilisticTheory.Measurement.povm`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean#L74).

> The POVM of a measurement.

```lean
noncomputable def povm : P.POVM X
```

**`ProbabilisticTheory.Measurement.povm_injective`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean#L82).

> A measurement is determined by its POVM.

```lean
lemma povm_injective : Injective (povm : P.Measurement X → P.POVM X)
```

**`ProbabilisticTheory.Measurement.pvm`**, a def, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean#L90).

> The PVM of a projective measurement.

```lean
noncomputable def pvm (hM : M.IsProjective) : P.PVM X
```

## Depends on

- [Measurements (Physlib)](basic.md)

## Proof depends on

- [Channels of classical systems](../classical/channel.md)

## Sources

- [Physlib/ProbabilisticTheory/Measurement/POVM.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/POVM.lean)
