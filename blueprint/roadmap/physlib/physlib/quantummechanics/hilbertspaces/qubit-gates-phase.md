---
declaration: module
origin: cited
lean: QuantumMechanics.Qubit.phaseS, QuantumMechanics.Qubit.phaseT, QuantumMechanics.Qubit.phaseS_mul_self, QuantumMechanics.Qubit.phaseT_mul_self, QuantumMechanics.Qubit.pauli_three_mul_phaseS, QuantumMechanics.Qubit.pauli_three_mul_phaseT, QuantumMechanics.Qubit.phaseS_mul_phaseT, QuantumMechanics.Qubit.phaseS_mem_unitary
statement: formalized
proof: formalized
---

# The phase gates

The module `Physlib.QuantumMechanics.HilbertSpaces.Qubit.Gates.Phase`, [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean): 9 declarations, 2 with a docstring.

## i. Overview

> The phase gates `S` and `T` as bounded operators on `Qubit`, the images of their matrices in the
> standard basis under `FiniteHilbertSpace.toOperator`. They satisfy `T² = S` and `S² = Z`,
> commute with each other and with the Pauli gate `Z`, and are unitary.

## ii. Key results

> - `Qubit.phaseS`, `Qubit.phaseT` : the phase gates.
> - `Qubit.phaseS_mul_self`, `Qubit.phaseT_mul_self` : `S² = Z`, `T² = S`.
> - `Qubit.pauli_three_mul_phaseS` and the other commutation relations.
> - `Qubit.phaseS_mem_unitary`, `Qubit.phaseT_mem_unitary` : `S` and `T` are unitary.

## iv. References

> * M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Section 4.2.

## A. The phase gates

**`QuantumMechanics.Qubit.phaseS`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L55).

> The phase gate `S`.

```lean
noncomputable def phaseS : 𝓑(Qubit)
```

**`QuantumMechanics.Qubit.phaseT`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L58).

> The phase gate `T`.

```lean
noncomputable def phaseT : 𝓑(Qubit)
```

## B. Products of phase gates

**`QuantumMechanics.Qubit.phaseS_mul_self`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L66).

```lean
lemma phaseS_mul_self : phaseS * phaseS = pauli 3
```

**`QuantumMechanics.Qubit.phaseT_mul_self`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L70).

```lean
lemma phaseT_mul_self : phaseT * phaseT = phaseS
```

**`QuantumMechanics.Qubit.pauli_three_mul_phaseS`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L76).

```lean
lemma pauli_three_mul_phaseS : pauli 3 * phaseS = phaseS * pauli 3
```

**`QuantumMechanics.Qubit.pauli_three_mul_phaseT`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L80).

```lean
lemma pauli_three_mul_phaseT : pauli 3 * phaseT = phaseT * pauli 3
```

**`QuantumMechanics.Qubit.phaseS_mul_phaseT`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L84).

```lean
lemma phaseS_mul_phaseT : phaseS * phaseT = phaseT * phaseS
```

## C. Unitarity

**`QuantumMechanics.Qubit.phaseS_mem_unitary`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L94).

```lean
lemma phaseS_mem_unitary : phaseS ∈ unitary 𝓑(Qubit)
```

**`QuantumMechanics.Qubit.phaseT_mem_unitary`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean#L99).

```lean
lemma phaseT_mem_unitary : phaseT ∈ unitary 𝓑(Qubit)
```

## Depends on

- [The Pauli gates](qubit-gates-pauli.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/Gates/Phase.lean)
