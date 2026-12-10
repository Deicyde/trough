---
declaration: module
origin: cited
lean: QuantumMechanics.QuantumHilbertSpace, ProbabilisticTheory.quantum, QuantumMechanics.QuantumChannel
statement: formalized
proof: formalized
---

# The Hilbert space of a quantum system

The module `Physlib.QuantumMechanics.HilbertSpaces.Basic`, [Physlib/QuantumMechanics/HilbertSpaces/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean): 4 declarations (1 instance with no name), 4 with a docstring.

## i. Overview

> A quantum system is specified first of all by its Hilbert space of states: a complex Hilbert
> space, that is a normed additive commutative group with a complex inner product, complete for
> the induced norm.
>
> `QuantumHilbertSpace HS` is a `variable_alias` for this collection of instances on a type `HS`.
> It carries no data and is not a class. Its purpose is to state the assumptions of a quantum
> system in one place: one only types
>
> ```
> variable? (HS : Type*) [QuantumHilbertSpace HS]
> ```
>
> and Lean inserts the instances `NormedAddCommGroup HS`, `InnerProductSpace ℂ HS` and
> `CompleteSpace HS` itself, offering a `Try this` suggestion that appends them after `=>`.
> Accepting it records the expanded form, which Lean then checks if the instances change.
> A concrete system is given by its type, for example `Qubit`, on which these instances are found
> directly.
>
> The bounded operators `𝓑(H)` on a Hilbert space `H` form a C⋆-algebra. Its self-adjoint elements
> are the bounded observables of the system. A quantum channel between two systems is a completely
> positive channel between their bounded operators.

## ii. Key results

> - `QuantumHilbertSpace` : the instances making a type a complex Hilbert space, the space of
>   states of a quantum system.
> - `𝓑(H)` : the bounded operators on a Hilbert space.
> - `ProbabilisticTheory.quantum` : the probabilistic theory of the bounded observables.
> - `QuantumMechanics.QuantumChannel` : the quantum channels between two quantum systems.

## iv. References

> * None.

## A. The variable alias `QuantumHilbertSpace`

**`QuantumMechanics.QuantumHilbertSpace`**, a structure, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean#L74).

> The Hilbert space of a quantum system: the instances making `HS` a complex Hilbert space.
> This is a `variable_alias`, to be used with `variable?`.

```lean
structure QuantumHilbertSpace (HS : Type*) [NormedAddCommGroup HS] [InnerProductSpace ℂ HS]
    [CompleteSpace HS]
```

## B. The quantum theory of bounded observables

**`ProbabilisticTheory.quantum`**, an abbrev, [line 98](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean#L98).

> The quantum theory whose observables are the self-adjoint bounded operators on the Hilbert
> space `H`.

```lean
noncomputable abbrev _root_.ProbabilisticTheory.quantum : ProbabilisticTheory
```

**`QuantumMechanics.QuantumChannel`**, an abbrev, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean#L102).

> A quantum channel is a completely positive channel from `quantum H` to `quantum K`.

```lean
abbrev QuantumChannel
```

**An instance with no name**, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean#L105).

> The quantum channels of a system form a monoid under composition.

```lean
noncomputable instance : Monoid (QuantumChannel H H)
```

## Depends on

- [Completely positive channels](../../probabilistictheory/cstaralgebra/completelypositive.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Basic.lean)
