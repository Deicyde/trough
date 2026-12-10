---
declaration: module
origin: cited
lean: QuantumMechanics.DensityOperator, QuantumMechanics.DensityOperator.ofOperator, QuantumMechanics.DensityOperator.toState, QuantumMechanics.DensityOperator.extend_toState, QuantumMechanics.DensityOperator.toState_apply, QuantumMechanics.DensityOperator.toState_injective
statement: formalized
proof: formalized
---

# Density operators (Physlib)

The module `Physlib.QuantumMechanics.HilbertSpaces.DensityOperator`, [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean): 6 declarations, 6 with a docstring.

> The positive trace-class operators of trace one on the Hilbert space of a quantum system.

## i. Overview

> A density operator of a quantum system is a positive trace-class operator of trace one on its
> Hilbert space. The Hilbert space can have any dimension.
>
> The state of a density operator `ρ` assigns the value `tr (ρ A)` to a bounded operator `A`.
> Different density operators give different states.

## ii. Key results

> - `QuantumMechanics.DensityOperator` : the density operators.
> - `QuantumMechanics.DensityOperator.ofOperator` : a positive operator whose diagonal entries sum to
>   one is a density operator.
> - `QuantumMechanics.DensityOperator.toState` : the state of a density operator.
> - `QuantumMechanics.DensityOperator.toState_injective` : different density operators give
>   different states.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. Density operators

**`QuantumMechanics.DensityOperator`**, an abbrev, [line 62](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L62).

> A density operator is a positive trace-class operator of trace one.

```lean
abbrev DensityOperator
```

**`QuantumMechanics.DensityOperator.ofOperator`**, a def, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L68).

> A positive operator is a density operator if its diagonal entries in a Hilbert basis sum to
> one.

```lean
def ofOperator {ρ : 𝓑(H)} (hρ : 0 ≤ ρ) (b : HilbertBasis ι ℂ H)
    (h : HasSum (fun i ↦ ⟪b i, ρ (b i)⟫_ℂ) 1) : DensityOperator H
```

## B. The state of a density operator

**`QuantumMechanics.DensityOperator.toState`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L76).

> The state of a density operator `ρ` assigns the value `tr (ρ A)` to the operator `A`.

```lean
noncomputable def toState (ρ : DensityOperator H) : (quantum H).State
```

**`QuantumMechanics.DensityOperator.extend_toState`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L84).

> The state of `ρ` sends `A` to `tr (ρ A)`.

```lean
lemma extend_toState (ρ : DensityOperator H) (A : 𝓑(H)) :
    ρ.toState.extend A = (ρ.val.mulRight A).trace
```

**`QuantumMechanics.DensityOperator.toState_apply`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L91).

> The expectation of `A` in the state of `ρ` is the real part of `tr (ρ A)`.

```lean
lemma toState_apply (ρ : DensityOperator H) (A : (quantum H).Observables) :
    ρ.toState A = (ρ.val.mulRight A).trace.re
```

**`QuantumMechanics.DensityOperator.toState_injective`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L97).

> Different density operators give different states.

```lean
lemma toState_injective : Function.Injective (toState (H := H))
```

## Depends on

- [The functional of a trace-class operator](../../mathematics/formathlib/part-02/hilbertspace-traceclass-functional.md)
- [States of a C⋆-algebra](../../probabilistictheory/cstaralgebra/state.md)
- [The Hilbert space of a quantum system](basic.md)

## Proof depends on

- [The absolute value of a trace-class operator](../../mathematics/formathlib/part-02/hilbertspace-traceclass-absolutevalue.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean)
