---
declaration: module
origin: cited
lean: GlobalGaugeGroup.isClosed_specialUnitaryGroup, GlobalGaugeGroup.SU, GlobalGaugeGroup.mem_SU_iff, GlobalGaugeGroup.SU.star_mul_self_val, GlobalGaugeGroup.SU.groupEquiv, GlobalGaugeGroup.SU.groupEquiv_val
statement: formalized
proof: formalized
---

# The global gauge group SU(n)

The module `Physlib.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.SU`, [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean): 6 declarations, 5 with a docstring.

> The special unitary group as a closed subgroup of `GL(n, ℂ)`.

## i. Overview

> As a global gauge group, `SU(n)` is the group of special unitary `n × n` matrices acting on
> the `n` components of a field in the fundamental representation, and its elements are those
> of Mathlib's `Matrix.specialUnitaryGroup`.

## ii. Key results

> - `GlobalGaugeGroup.SU` : the global gauge group `SU(n)`.
> - `GlobalGaugeGroup.mem_SU_iff` : an invertible matrix lies in `SU(n)` exactly when it is
>   unitary of determinant one.
> - `GlobalGaugeGroup.SU.groupEquiv` : the isomorphism with the group of special unitary
>   matrices.

## iv. References

> * None.

## A. The group SU(n)

**`GlobalGaugeGroup.isClosed_specialUnitaryGroup`**, a lemma, [line 52](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L52).

> A limit of special unitary matrices is special unitary.

```lean
lemma isClosed_specialUnitaryGroup (n : ℕ) :
    IsClosed (specialUnitaryGroup (Fin n) ℂ : Set (Matrix (Fin n) (Fin n) ℂ))
```

**`GlobalGaugeGroup.SU`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L59).

> The global gauge group `SU(n)`, the unitary `n × n` complex matrices of determinant
> one.

```lean
def SU (n : ℕ) : GlobalGaugeGroup (Fin n)
```

**`GlobalGaugeGroup.mem_SU_iff`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L63).

> An invertible matrix lies in `SU(n)` exactly when it is unitary of determinant one.

```lean
lemma mem_SU_iff {n : ℕ} {g : GeneralLinearGroup (Fin n) ℂ} :
    g ∈ (SU n).toSubgroup ↔ (g : Matrix (Fin n) (Fin n) ℂ) ∈ specialUnitaryGroup (Fin n) ℂ
```

**`GlobalGaugeGroup.SU.star_mul_self_val`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L69).

> The elements of `SU(n)` are unitary, `g† g = 1`.

```lean
lemma SU.star_mul_self_val {n : ℕ} {g : GeneralLinearGroup (Fin n) ℂ}
    (hg : g ∈ (SU n).toSubgroup) : star (g : Matrix (Fin n) (Fin n) ℂ) * g = 1
```

## B. Elements as special unitary matrices

**`GlobalGaugeGroup.SU.groupEquiv`**, a def, [line 80](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L80).

> The isomorphism taking each special unitary matrix to the same matrix in `SU(n)`.

```lean
def SU.groupEquiv (n : ℕ) : specialUnitaryGroup (Fin n) ℂ ≃* (SU n).toSubgroup
```

**`GlobalGaugeGroup.SU.groupEquiv_val`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean#L84).

```lean
lemma SU.groupEquiv_val {n : ℕ} (g : specialUnitaryGroup (Fin n) ℂ) :
    (((SU.groupEquiv n g : (SU n).toSubgroup) : GeneralLinearGroup (Fin n) ℂ) :
      Matrix (Fin n) (Fin n) ℂ) = g
```

## Depends on

- [Global gauge groups](globalgaugegroup-basic.md)

## Sources

- [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/SU.lean)
