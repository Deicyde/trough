---
declaration: module
origin: cited
lean: ProbabilisticTheory.Measurement, ProbabilisticTheory.Measurement.toChannel_injective, ProbabilisticTheory.Measurement.effect, ProbabilisticTheory.Measurement.coe_effect, ProbabilisticTheory.Measurement.IsProjective, ProbabilisticTheory.Measurement.map, ProbabilisticTheory.Measurement.coe_effect_map
statement: formalized
proof: formalized
---

# Measurements (Physlib)

The module `Physlib.ProbabilisticTheory.Measurement.Basic`, [Physlib/ProbabilisticTheory/Measurement/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean): 7 declarations, 5 with a docstring.

> A measurement turns states into probability distributions of outcomes.

## i. Overview

> A measurement with outcomes in `X` is a normal channel from the classical system on `X`. The
> effect of an event `s` is the observable whose expectation value in a state is the probability
> that the outcome lies in `s`. A measurement is projective when its effects are sharp.

## ii. Key results

> - `ProbabilisticTheory.Measurement` : measurements with outcomes in `X`.
> - `ProbabilisticTheory.Measurement.effect` : the effect of an event.
> - `ProbabilisticTheory.Measurement.IsProjective` : projective measurements.
> - `ProbabilisticTheory.Measurement.map` : measuring after a channel.

## iv. References

> * None.

## A. Measurements

**`ProbabilisticTheory.Measurement`**, a structure, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L52).

> A measurement with outcomes in `X` is a normal channel from the classical system on `X`.

```lean
structure Measurement extends Channel (measurable X) P where
  /-- Probabilities of countably many disjoint events add up. -/
  isNormal : toChannel.IsNormal
```

**`ProbabilisticTheory.Measurement.toChannel_injective`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L61).

> A measurement is determined by its channel.

```lean
lemma toChannel_injective : Injective (toChannel : P.Measurement X → _)
```

## B. The effect of an event

**`ProbabilisticTheory.Measurement.effect`**, a def, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L69).

> The effect of an event `s` is the observable whose expectation value in a state is the
> probability that the outcome lies in `s`.

```lean
noncomputable def effect (s : Event X) : P.Effect
```

**`ProbabilisticTheory.Measurement.coe_effect`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L73).

```lean
lemma coe_effect (s : Event X) : (M.effect s : P.Observables) = M.toChannel (indicator s)
```

**`ProbabilisticTheory.Measurement.IsProjective`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L76).

> A measurement is projective when all its effects are sharp.

```lean
def IsProjective : Prop
```

## C. Measuring after a channel

**`ProbabilisticTheory.Measurement.map`**, a def, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L81).

> Measuring `M` after the normal channel `φ`.

```lean
noncomputable def map (φ : Channel P Q) (hφ : φ.IsNormal) : Q.Measurement X
```

**`ProbabilisticTheory.Measurement.coe_effect_map`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean#L85).

```lean
lemma coe_effect_map (φ : Channel P Q) (hφ : φ.IsNormal) (s : Event X) :
    ((M.map φ hφ).effect s : Q.Observables) = φ (M.effect s)
```

## Depends on

- [Effects under channels](../channel/effect.md)
- [Effects of classical theories](../classical/effect.md)

## Sources

- [Physlib/ProbabilisticTheory/Measurement/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ProbabilisticTheory/Measurement/Basic.lean)
