---
declaration: module
origin: cited
lean: QuantumMechanics.Qubit.hadamard, QuantumMechanics.Qubit.hadamard_mul_self, QuantumMechanics.Qubit.hadamard_mul_pauli_one, QuantumMechanics.Qubit.hadamard_mul_pauli_three, QuantumMechanics.Qubit.isSelfAdjoint_hadamard, QuantumMechanics.Qubit.hadamard_mem_unitary
statement: formalized
proof: formalized
---

# The Hadamard gate

The module `Physlib.QuantumMechanics.HilbertSpaces.Qubit.Gates.Hadamard`, [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean): 6 declarations, 1 with a docstring.

## i. Overview

> The Hadamard gate as a bounded operator on `Qubit`, the image of its matrix in the standard basis
> under `FiniteHilbertSpace.toOperator`. It squares to the identity, exchanges the Pauli gates
> `X` and `Z` under conjugation, and is self-adjoint and unitary.

## ii. Key results

> - `Qubit.hadamard` : the Hadamard gate.
> - `Qubit.hadamard_mul_self` : `H² = 1`.
> - `Qubit.hadamard_mul_pauli_one`, `Qubit.hadamard_mul_pauli_three` : `H X = Z H`, `H Z = X H`.
> - `Qubit.isSelfAdjoint_hadamard`, `Qubit.hadamard_mem_unitary` : `H` is self-adjoint and
>   unitary.

## iv. References

> * M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Section 4.2.

## A. The Hadamard gate

**`QuantumMechanics.Qubit.hadamard`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L55).

> The Hadamard gate.

```lean
noncomputable def hadamard : 𝓑(Qubit)
```

## B. Products with the Hadamard gate

**`QuantumMechanics.Qubit.hadamard_mul_self`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L65).

```lean
lemma hadamard_mul_self : hadamard * hadamard = 1
```

**`QuantumMechanics.Qubit.hadamard_mul_pauli_one`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L70).

```lean
lemma hadamard_mul_pauli_one : hadamard * pauli 1 = pauli 3 * hadamard
```

**`QuantumMechanics.Qubit.hadamard_mul_pauli_three`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L74).

```lean
lemma hadamard_mul_pauli_three : hadamard * pauli 3 = pauli 1 * hadamard
```

## C. Self-adjointness and unitarity

**`QuantumMechanics.Qubit.isSelfAdjoint_hadamard`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L84).

```lean
lemma isSelfAdjoint_hadamard : IsSelfAdjoint hadamard
```

**`QuantumMechanics.Qubit.hadamard_mem_unitary`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean#L88).

```lean
lemma hadamard_mem_unitary : hadamard ∈ unitary 𝓑(Qubit)
```

## Depends on

- [The Pauli gates](qubit-gates-pauli.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Hadamard.lean)
