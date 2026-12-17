---
declaration: module
origin: cited
lean: QuantumMechanics.DensityOperator, QuantumMechanics.DensityOperator.isClosed, QuantumMechanics.DensityOperator.ofOperator, QuantumMechanics.DensityOperator.norm_eq_one, QuantumMechanics.DensityOperator.toState, QuantumMechanics.DensityOperator.extend_toState, QuantumMechanics.DensityOperator.toState_apply, QuantumMechanics.DensityOperator.toState_injective
statement: formalized
proof: formalized
---

# Density operators (Physlib)

The module `Physlib.QuantumMechanics.HilbertSpaces.DensityOperator`, [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean): 9 declarations (1 instance with no name), 9 with a docstring.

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
> - `QuantumMechanics.DensityOperator.isClosed` : the density operators are closed in the trace
>   class, so they are complete.
> - `QuantumMechanics.DensityOperator.toState` : the state of a density operator.
> - `QuantumMechanics.DensityOperator.toState_injective` : different density operators give
>   different states.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. Density operators

**`QuantumMechanics.DensityOperator`**, an abbrev, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L64).

> A density operator is a positive trace-class operator of trace one.

```lean
abbrev DensityOperator
```

**`QuantumMechanics.DensityOperator.isClosed`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L69).

> The density operators are a closed subset of the trace class.

```lean
lemma isClosed : IsClosed {ρ : TraceClass H | 0 ≤ ρ.toOperator ∧ ρ.trace = 1}
```

**An instance with no name**, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L74).

> The density operators are complete in the trace norm.

```lean
instance : CompleteSpace (DensityOperator H)
```

**`QuantumMechanics.DensityOperator.ofOperator`**, a def, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L78).

> A positive operator is a density operator if its diagonal entries in a Hilbert basis sum to
> one.

```lean
def ofOperator {ρ : 𝓑(H)} (hρ : 0 ≤ ρ) (b : HilbertBasis ι ℂ H)
    (h : HasSum (fun i ↦ ⟪b i, ρ (b i)⟫_ℂ) 1) : DensityOperator H
```

**`QuantumMechanics.DensityOperator.norm_eq_one`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L84).

> A density operator has trace norm one.

```lean
lemma norm_eq_one (ρ : DensityOperator H) : ‖ρ.1‖ = 1
```

## B. The state of a density operator

**`QuantumMechanics.DensityOperator.toState`**, a def, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L90).

> The state of a density operator `ρ` assigns the value `tr (ρ A)` to the operator `A`.

```lean
noncomputable def toState (ρ : DensityOperator H) : (quantum H).State
```

**`QuantumMechanics.DensityOperator.extend_toState`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L98).

> The state of `ρ` sends `A` to `tr (ρ A)`.

```lean
lemma extend_toState (ρ : DensityOperator H) (A : 𝓑(H)) :
    ρ.toState.extend A = (ρ.val.mulRight A).trace
```

**`QuantumMechanics.DensityOperator.toState_apply`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L105).

> The expectation of `A` in the state of `ρ` is the real part of `tr (ρ A)`.

```lean
lemma toState_apply (ρ : DensityOperator H) (A : (quantum H).Observables) :
    ρ.toState A = (ρ.val.mulRight A).trace.re
```

**`QuantumMechanics.DensityOperator.toState_injective`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L111).

> Different density operators give different states.

```lean
lemma toState_injective : Function.Injective (toState (H := H))
```

## Depends on

- [The trace norm](../../mathematics/formathlib/part-02/hilbertspace-traceclass-norm.md)
- [States of a C⋆-algebra](../../probabilistictheory/cstaralgebra/state.md)
- [The Hilbert space of a quantum system](basic.md)

## Proof depends on

- [Completeness of the trace class](../../mathematics/formathlib/part-02/hilbertspace-traceclass-complete.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean)
