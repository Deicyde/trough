---
declaration: module
origin: cited
lean: LinearPMap.IsEssentiallySelfAdjoint.mem_regularityDomain_of_im_ne_zero, LinearPMap.IsEssentiallySelfAdjoint.defectNumber_eq_zero, LinearPMap.IsEssentiallySelfAdjoint.dense_range_sub_smul
statement: formalized
proof: formalized
---

# Spectral theory for essentially self-adjoint operators

The module `Physlib.QuantumMechanics.Operators.SpectralTheory.EssentiallySelfAdjoint`, [Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean): 3 declarations, 3 with a docstring.

## i. Overview

> An operator `T` is essentially self-adjoint if its closure is self-adjoint. Many properties of
> `T` follow from the corresponding results for the self-adjoint operator `T.closure`. In this
> module we collect such properties.
>
> For non-real `z` the operator `T.closure - z • 1` is surjective. Since `T` and `T.closure` have
> the same defect numbers off the real axis, the defect numbers of `T` vanish there, and the range
> of `T - z • 1` is dense.

## ii. Key results

> - `IsEssentiallySelfAdjoint.mem_regularityDomain_of_im_ne_zero` : every non-real `z` lies in the
>     regularity domain of an essentially self-adjoint operator.
> - `IsEssentiallySelfAdjoint.defectNumber_eq_zero` : the defect numbers of an essentially
>     self-adjoint operator vanish at every non-real `z`.
> - `IsEssentiallySelfAdjoint.dense_range_sub_smul` : for an essentially self-adjoint operator the
>     range of `T - z • 1` is dense for every non-real `z`.

## iv. References

> * None.

## A. Defect numbers and dense ranges

**`LinearPMap.IsEssentiallySelfAdjoint.mem_regularityDomain_of_im_ne_zero`**, a lemma, [line 60](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean#L60).

> Every non-real `z` lies in the regularity domain of an essentially self-adjoint operator.

```lean
lemma mem_regularityDomain_of_im_ne_zero {z : ℂ} (hz : z.im ≠ 0) : z ∈ T.regularityDomain
```

**`LinearPMap.IsEssentiallySelfAdjoint.defectNumber_eq_zero`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean#L65).

> The defect numbers of an essentially self-adjoint operator vanish at every non-real `z`:
> `T.closure - z • 1` is surjective, and `T` has the same defect number as its closure.

```lean
lemma defectNumber_eq_zero {z : ℂ} (hz : z.im ≠ 0) : T.defectNumber z = 0
```

**`LinearPMap.IsEssentiallySelfAdjoint.dense_range_sub_smul`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean#L73).

> For an essentially self-adjoint operator the range of `T - z • 1` is dense for every
> non-real `z`.

```lean
lemma dense_range_sub_smul {z : ℂ} (hz : z.im ≠ 0) :
    Dense ((T - z • 1).toFun.range : Set H)
```

## Depends on

- [Essentially self-adjoint operators](../../part-01/essentiallyselfadjoint.md)
- [Spectral theory for closed operators](basic.md)

## Proof depends on

- [Spectral theory for self-adjoint operators](selfadjoint.md)

## Sources

- [Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/EssentiallySelfAdjoint.lean)
