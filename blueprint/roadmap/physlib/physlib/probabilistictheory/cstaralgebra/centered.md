---
declaration: module
origin: cited
lean: ProbabilisticTheory.State.centered, ProbabilisticTheory.State.apply_centered, ProbabilisticTheory.State.coe_centered
statement: formalized
proof: formalized
---

# Centered observables

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Centered`, [Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean): 3 declarations, 3 with a docstring.

> An observable minus its mean in a state.

## i. Overview

> A state `ω` gives each observable `a` its mean `ω a`. The centered observable `a - ω a` describes
> the fluctuation of `a` around this mean and has mean zero. Central moments, covariances and
> uncertainty relations are built from centered observables.

## ii. Key results

> - `ProbabilisticTheory.State.centered` : an observable minus its mean.

## iv. References

> * None.

## A. Centered observables

**`ProbabilisticTheory.State.centered`**, a def, [line 44](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean#L44).

> The observable `a` minus its mean in the state `ω`.

```lean
noncomputable def centered (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) : selfAdjoint 𝒜
```

**`ProbabilisticTheory.State.apply_centered`**, a lemma, [line 49](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean#L49).

> A centered observable has mean zero.

```lean
lemma apply_centered (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) : ω (ω.centered a) = 0
```

**`ProbabilisticTheory.State.coe_centered`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean#L53).

> The centered observable as an operator.

```lean
lemma coe_centered (ω : (ofCStarAlgebra 𝒜).State) (a : selfAdjoint 𝒜) :
    (ω.centered a : 𝒜) = a - (ω a : ℂ) • 1
```

## Depends on

- [The observables of a C⋆-algebra (Physlib)](basic.md)
- [States](../state/basic.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Centered.lean)
