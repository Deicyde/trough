---
declaration: module
origin: cited
lean: LinearPMap.IsSymmetric.isSelfAdjoint_iff, LinearPMap.IsSymmetric.isSelfAdjoint_of_range_eq_top, LinearPMap.IsSelfAdjoint.isSymmetric, LinearPMap.IsSelfAdjoint.isClosable, LinearPMap.IsSelfAdjoint.isUnbounded, LinearPMap.IsSelfAdjoint.adjoint, LinearPMap.IsSelfAdjoint.smul, LinearPMap.IsSelfAdjoint.real_smul
statement: formalized
proof: formalized
---

# Self-adjoint operators

The module `Physlib.QuantumMechanics.Operators.SelfAdjoint`, [Physlib/QuantumMechanics/Operators/SelfAdjoint.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean): 9 declarations, 6 with a docstring.

## i. Overview

> The purpose of this module is to collect basic properties of self-adjoint operators.
> For aspects of the spectral theory of self-adjoint operators
> see `Physlib.QuantumMechanics.Operators.SpectralTheory.SelfAdjoint`.
>
> See `LinearPMap.instStar` and `LinearPMap.isSelfAdjoint_def` for the definition of `IsSelfAdjoint`
> for `LinearPMap`s.

## ii. Key results

## iv. References

## A. Self-adjoint from symmetric

**`LinearPMap.IsSymmetric.isSelfAdjoint_iff`**, a lemma, [line 46](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L46).

> A densely-defined symmetric operators is self-adjoint *if and only if*
> it has the same domain as its adjoint.

```lean
lemma IsSymmetric.isSelfAdjoint_iff (h : T.IsSymmetric) (h' : T.HasDenseDomain) :
    IsSelfAdjoint T ↔ T†.domain = T.domain
```

**`LinearPMap.IsSymmetric.isSelfAdjoint_of_range_eq_top`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L55).

> Self-adjointness from surjectivity of `T ± i`: a symmetric, densely-defined operator `T` for
> which `T + I • 1` and `T - I • 1` both have full range is self-adjoint.

```lean
lemma IsSymmetric.isSelfAdjoint_of_range_eq_top (hsym : T.IsSymmetric) (hdense : T.HasDenseDomain)
    (hadd : (T + I • 1).toFun.range = ⊤) (hsub : (T - I • 1).toFun.range = ⊤) :
    IsSelfAdjoint T
```

## B. Properties

**`LinearPMap.IsSelfAdjoint.isSymmetric`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L97).

> A self-adjoint operator is symmetric.

```lean
lemma isSymmetric : T.IsSymmetric
```

**`LinearPMap.IsSelfAdjoint.isClosable`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L103).

> A self-adjoint operator is closable.

```lean
lemma isClosable : T.IsClosable
```

**`LinearPMap.IsSelfAdjoint.isUnbounded`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L106).

> A self-adjoint operator is unbounded (densely defined and closable).

```lean
lemma isUnbounded : T.IsUnbounded
```

**`LinearPMap.IsSelfAdjoint.adjoint`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L110).

> The adjoint of a self-adjoint operator is self-adjoint.

```lean
protected lemma adjoint : IsSelfAdjoint T†
```

**`LinearPMap.IsSelfAdjoint.smul`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L114).

```lean
protected lemma smul {c : ℂ} (hc : c ≠ 0) (hc' : conj c = c) : IsSelfAdjoint (c • T)
```

**`LinearPMap.IsSelfAdjoint.real_smul`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L118).

```lean
protected lemma real_smul {r : ℝ} (hr : r ≠ 0) : IsSelfAdjoint (r • T)
```

**`LinearPMap.IsSelfAdjoint.neg`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean#L122).

```lean
protected lemma neg : IsSelfAdjoint (-T)
```

## Depends on

- [Symmetric operators](symmetric.md)

## Sources

- [Physlib/QuantumMechanics/Operators/SelfAdjoint.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SelfAdjoint.lean)
