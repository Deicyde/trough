---
declaration: module
origin: cited
lean: LinearPMap.IsUnbounded, LinearPMap.isUnbounded_def, LinearPMap.HasDenseDomain.isUnbounded_iff_isClosable, LinearPMap.IsClosable.isUnbounded_iff_hasDenseDomain, LinearPMap.IsClosed.isUnbounded_iff_hasDenseDomain, LinearPMap.IsUnbounded.hasDenseDomain, LinearPMap.IsUnbounded.isClosable, LinearPMap.IsUnbounded.smul
statement: formalized
proof: formalized
---

# Unbounded operators (Operators/Unbounded)

The module `Physlib.QuantumMechanics.Operators.Unbounded`, [Physlib/QuantumMechanics/Operators/Unbounded.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean): 17 declarations, 12 with a docstring.

## i. Overview

> We take a more narrow definition of *unbounded operator* to be a partially-defined linear map
> which is both densely-defined and closable.

## ii. Key results

> - `IsUnbounded` : The definition of an unbounded operator as being both densely defined
>   and closable.
> - `IsUnbounded.adjoint` : The adjoint of an unbounded operator is unbounded.
> - `IsUnbounded.adjoint_closure_eq_adjoint` : The identity `U.closure† = U†` for unbounded `U`.
> - `IsUnbounded.adjoint_adjoint_eq_closure` : The identity `U†† = U.closure` for unbounded `U`.

## iv. References

## A. Definition of unbounded operator

**`LinearPMap.IsUnbounded`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L54).

> A `LinearPMap` is an unbounded operator if it has dense domain and is closable.

```lean
def IsUnbounded (U : H →ₗ.[ℂ] H') : Prop
```

**`LinearPMap.isUnbounded_def`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L56).

```lean
lemma isUnbounded_def : U.IsUnbounded ↔ U.HasDenseDomain ∧ U.IsClosable
```

## B. Unbounded from dense domain and closable

**`LinearPMap.HasDenseDomain.isUnbounded_iff_isClosable`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L63).

> A densely defined operators is unbounded *if and only if* it is closable.

```lean
lemma HasDenseDomain.isUnbounded_iff_isClosable (h : U.HasDenseDomain) :
    U.IsUnbounded ↔ U.IsClosable
```

**`LinearPMap.IsClosable.isUnbounded_iff_hasDenseDomain`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L68).

> A closable operator is unbounded *if and only if* it is densely defined.

```lean
lemma IsClosable.isUnbounded_iff_hasDenseDomain (h : U.IsClosable) :
    U.IsUnbounded ↔ U.HasDenseDomain
```

**`LinearPMap.IsClosed.isUnbounded_iff_hasDenseDomain`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L73).

> A closed operator is unbounded *if and only if* it is densely defined.

```lean
lemma IsClosed.isUnbounded_iff_hasDenseDomain (h : U.IsClosed) : U.IsUnbounded ↔ U.HasDenseDomain
```

## C. Properties of unbounded operators

**`LinearPMap.IsUnbounded.hasDenseDomain`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L87).

> An unbounded operator is densely defined.

```lean
lemma hasDenseDomain : U.HasDenseDomain
```

**`LinearPMap.IsUnbounded.isClosable`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L90).

> An unbounded operator is closable.

```lean
lemma isClosable : U.IsClosable
```

### C.1. Algebraic

**`LinearPMap.IsUnbounded.smul`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L97).

```lean
protected lemma smul (c : ℂ) : (c • U).IsUnbounded
```

**`LinearPMap.IsUnbounded.neg`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L100).

```lean
protected lemma neg : (-U).IsUnbounded
```

### C.2. Adjoints and closures

**`LinearPMap.IsUnbounded.adjoint`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L107).

> The adjoint of an unbounded operator is unbounded.

```lean
lemma adjoint [CompleteSpace H] [CompleteSpace H'] : U†.IsUnbounded
```

**`LinearPMap.IsUnbounded.closure`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L126).

> The closure of an unbounded operator is unbounded.

```lean
lemma closure : U.closure.IsUnbounded
```

**`LinearPMap.IsUnbounded.adjoint_closure_eq_adjoint`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L130).

> An unbounded operator has the same adjoint as its closure.

```lean
lemma adjoint_closure_eq_adjoint [CompleteSpace H] : U.closure† = U†
```

**`LinearPMap.IsUnbounded.adjoint_adjoint_eq_closure`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L140).

> The double adjoint of an unbounded operator is its closure.

```lean
lemma adjoint_adjoint_eq_closure [CompleteSpace H] [CompleteSpace H'] : U†† = U.closure
```

**`LinearPMap.IsUnbounded.le_adjoint_adjoint`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L148).

```lean
lemma le_adjoint_adjoint [CompleteSpace H] [CompleteSpace H'] : U ≤ U††
```

**`LinearPMap.IsUnbounded.isClosed_iff`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L151).

```lean
lemma isClosed_iff [CompleteSpace H] [CompleteSpace H'] : U.IsClosed ↔ U†† = U
```

### C.3. Range, kernel and orthogonal subspaces

**`LinearPMap.IsUnbounded.orthogonal_adjoint_range`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L159).

> `U†.rangeᗮ = U.closure.ker`

```lean
lemma orthogonal_adjoint_range [CompleteSpace H] [CompleteSpace H'] :
    U†.toFun.rangeᗮ = U.closure.toFun.ker.map U.closure.domain.subtype
```

**`LinearPMap.IsUnbounded.orthogonal_closure_ker`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean#L164).

> `U.closure.kerᗮ = U†.range`

```lean
lemma orthogonal_closure_ker [CompleteSpace H] [CompleteSpace H'] :
    (U.closure.toFun.ker.map U.closure.domain.subtype)ᗮ = U†.toFun.range.closure
```

## Depends on

- [Unbounded operators (Basic)](basic.md)

## Sources

- [Physlib/QuantumMechanics/Operators/Unbounded.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Unbounded.lean)
