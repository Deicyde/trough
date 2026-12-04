---
declaration: module
origin: cited
lean: QuantumMechanics.ProjectiveUnitary, QuantumMechanics.conjStarAlgAut_surjective, QuantumMechanics.projectiveUnitaryEquiv, QuantumMechanics.reversibleQuantumChannelEquiv, QuantumMechanics.extend_reversibleQuantumChannelEquiv_symm
statement: formalized
proof: formalized
---

# Reversible quantum channels

The module `Physlib.QuantumMechanics.HilbertSpaces.Reversible`, [Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean): 5 declarations, 5 with a docstring.

> The reversible quantum channels form the projective unitary group.

## i. Overview

> A reversible quantum channel sends an observable `A` to `U A U⋆` for a unitary `U`, which is
> unique up to a phase. So the reversible quantum channels form the projective unitary group of the
> Hilbert space.

## ii. Key results

> - `QuantumMechanics.ProjectiveUnitary` : unitaries up to a global phase.
> - `QuantumMechanics.projectiveUnitaryEquiv` : the projective unitaries are the ⋆-automorphisms of
>   the bounded operators.
> - `QuantumMechanics.reversibleQuantumChannelEquiv` : the reversible quantum channels are the
>   projective unitaries.
> - `QuantumMechanics.extend_reversibleQuantumChannelEquiv_symm` : the reversible quantum channel
>   of a unitary `U` sends `A` to `U A U⋆`.

## iv. References

> * None.

## A. The projective unitary group

**`QuantumMechanics.ProjectiveUnitary`**, an abbrev, [line 57](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean#L57).

> The projective unitary group of `H`, unitaries up to a global phase.

```lean
abbrev ProjectiveUnitary
```

**`QuantumMechanics.conjStarAlgAut_surjective`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean#L61).

> Every ⋆-automorphism of the bounded operators is conjugation by a unitary.

```lean
lemma conjStarAlgAut_surjective : Function.Surjective (Unitary.conjStarAlgAut ℂ 𝓑(H))
```

**`QuantumMechanics.projectiveUnitaryEquiv`**, a def, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean#L70).

> The projective unitaries are the ⋆-automorphisms of the bounded operators.

```lean
noncomputable def projectiveUnitaryEquiv : ProjectiveUnitary H ≃* (𝓑(H) ≃⋆ₐ[ℂ] 𝓑(H))
```

## B. Reversible quantum channels

**`QuantumMechanics.reversibleQuantumChannelEquiv`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean#L76).

> The reversible quantum channels are the projective unitaries.

```lean
noncomputable def reversibleQuantumChannelEquiv : (QuantumChannel H H)ˣ ≃* ProjectiveUnitary H
```

**`QuantumMechanics.extend_reversibleQuantumChannelEquiv_symm`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean#L80).

> The reversible quantum channel of a unitary `U` sends `A` to `U A U⋆`.

```lean
lemma extend_reversibleQuantumChannelEquiv_symm (U : unitary 𝓑(H)) (A : 𝓑(H)) :
    ((reversibleQuantumChannelEquiv H).symm U : QuantumChannel H H).1.extend A =
      U * A * star (U : 𝓑(H))
```

## Depends on

- [Reversible transformations of C⋆-algebras](../../probabilistictheory/cstaralgebra/reversible.md)
- [The Hilbert space of a quantum system](basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Reversible.lean)
