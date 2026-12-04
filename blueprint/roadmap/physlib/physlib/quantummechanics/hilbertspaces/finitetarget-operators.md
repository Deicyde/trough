---
declaration: module
origin: cited
lean: QuantumMechanics.FiniteHilbertSpace.toOperator
statement: formalized
proof: formalized
---

# Matrices as operators on a finite target Hilbert space

The module `Physlib.QuantumMechanics.HilbertSpaces.FiniteTarget.Operators`, [Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean): 1 declaration, 1 with a docstring.

## i. Overview

> A square matrix indexed by `d` acts on `𝓗[d]` through the standard basis. `toOperator` packages
> this as a star algebra equivalence between `Matrix d d ℂ` and the bounded operators `𝓑(𝓗[d])`, so
> that products, adjoints and unitaries of matrices correspond to those of operators. Identities
> between operators can then be proved by computing with matrices, and general results such as
> `IsSelfAdjoint.map` and `Unitary.map_mem` transfer self-adjointness and unitarity.

## ii. Key results

> - `FiniteHilbertSpace.toOperator` : square matrices as operators on `𝓗[d]`.

## iv. References

> * None.

## A. Matrices as operators

**`QuantumMechanics.FiniteHilbertSpace.toOperator`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L54).

> Square matrices as operators on `𝓗[d]`, via the standard basis. This is a star algebra
> equivalence, so products, adjoints and unitaries correspond.

```lean
noncomputable def toOperator : Matrix d d ℂ ≃⋆ₐ[ℂ] 𝓑(FiniteHilbertSpace d)
```

## Depends on

- [The Hilbert space of a finite target quantum mechanical system](finitetarget-basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean)
