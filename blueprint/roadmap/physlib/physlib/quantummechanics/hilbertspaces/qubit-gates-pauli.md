---
declaration: module
origin: cited
lean: QuantumMechanics.Qubit.pauli, QuantumMechanics.Qubit.pauli_zero, QuantumMechanics.Qubit.pauli_one, QuantumMechanics.Qubit.pauli_two, QuantumMechanics.Qubit.pauli_three, QuantumMechanics.Qubit.pauli_mul_self, QuantumMechanics.Qubit.pauli_two_mul_pauli_one, QuantumMechanics.Qubit.pauli_three_mul_pauli_one
statement: formalized
proof: formalized
---

# The Pauli gates

The module `Physlib.QuantumMechanics.HilbertSpaces.Qubit.Gates.Pauli`, [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean): 11 declarations, 1 with a docstring.

## i. Overview

> The Pauli gates as bounded operators on `Qubit`. `Qubit.pauli μ` for `μ : Fin 4` is the image of
> the Pauli matrix `PauliMatrix.pauliMatrix` under `FiniteHilbertSpace.toOperator`, with `pauli 0`
> the identity and `pauli 1`, `pauli 2`, `pauli 3` the gates `X`, `Y`, `Z`. The relations between
> the gates are transferred from the Pauli matrices.

## ii. Key results

> - `Qubit.pauli` : the Pauli gates, indexed by `Fin 4`.
> - `Qubit.pauli_mul_self` : each Pauli gate squares to the identity.
> - `Qubit.pauli_two_mul_pauli_one` and the other anticommutators of `X`, `Y`, `Z`.
> - `Qubit.isSelfAdjoint_pauli`, `Qubit.pauli_mem_unitary` : the Pauli gates are self-adjoint
>   and unitary.

## iv. References

> * M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Section 4.2.

## A. The Pauli gates

**`QuantumMechanics.Qubit.pauli`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L59).

> The Pauli gates on a qubit: `pauli 0` is the identity and `pauli 1`, `pauli 2`, `pauli 3` are
> the gates `X`, `Y`, `Z`.

```lean
noncomputable def pauli (μ : Fin 4) : 𝓑(Qubit)
```

**`QuantumMechanics.Qubit.pauli_zero`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L61).

```lean
lemma pauli_zero : pauli 0 = 1
```

**`QuantumMechanics.Qubit.pauli_one`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L65).

```lean
lemma pauli_one : pauli 1 = toOperator !![0, 1; 1, 0]
```

**`QuantumMechanics.Qubit.pauli_two`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L67).

```lean
lemma pauli_two : pauli 2 = toOperator !![0, -I; I, 0]
```

**`QuantumMechanics.Qubit.pauli_three`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L69).

```lean
lemma pauli_three : pauli 3 = toOperator !![1, 0; 0, -1]
```

## B. Products of Pauli gates

**`QuantumMechanics.Qubit.pauli_mul_self`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L78).

```lean
lemma pauli_mul_self (μ : Fin 4) : pauli μ * pauli μ = 1
```

**`QuantumMechanics.Qubit.pauli_two_mul_pauli_one`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L81).

```lean
lemma pauli_two_mul_pauli_one : pauli 2 * pauli 1 = -(pauli 1 * pauli 2)
```

**`QuantumMechanics.Qubit.pauli_three_mul_pauli_one`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L85).

```lean
lemma pauli_three_mul_pauli_one : pauli 3 * pauli 1 = -(pauli 1 * pauli 3)
```

**`QuantumMechanics.Qubit.pauli_three_mul_pauli_two`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L89).

```lean
lemma pauli_three_mul_pauli_two : pauli 3 * pauli 2 = -(pauli 2 * pauli 3)
```

## C. Self-adjointness and unitarity

**`QuantumMechanics.Qubit.isSelfAdjoint_pauli`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L99).

```lean
lemma isSelfAdjoint_pauli (μ : Fin 4) : IsSelfAdjoint (pauli μ)
```

**`QuantumMechanics.Qubit.pauli_mem_unitary`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean#L102).

```lean
lemma pauli_mem_unitary (μ : Fin 4) : pauli μ ∈ unitary 𝓑(Qubit)
```

## Depends on

- [Matrices as operators on a finite target Hilbert space](finitetarget-operators.md)
- [The qubit](qubit-basic.md)
- [Physlib.Relativity.PauliMatrices.Basic](../../relativity/paulimatrices/basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Pauli.lean)
