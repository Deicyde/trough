---
declaration: module
origin: cited
lean: Matrix.specialUnitaryGroup.modelSubmodule, Matrix.specialUnitaryGroup.mem_modelSubmodule_iff, Matrix.specialUnitaryGroup.exp_mem, Matrix.specialUnitaryGroup.exp, Matrix.specialUnitaryGroup.coe_exp, Matrix.specialUnitaryGroup.exp_zero, Matrix.specialUnitaryGroup.continuous_exp
statement: formalized
proof: formalized
---

# Special unitary generators and matrix exponentiation

The module `Physlib.Mathematics.Groups.SpecialUnitary.Exponential`, [Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean): 7 declarations, 7 with a docstring.

> The real model space and global matrix exponential of the special unitary group.

## i. Overview

> Traceless skew-Hermitian matrices describe infinitesimal special unitary transformations.
> Matrix exponentiation sends them into the group: skew-Hermitian matrices exponentiate to
> unitary matrices, and zero trace forces the determinant to one by Lie's trace formula.
> The construction works for every finite matrix index type.
> The exponential is continuous in the usual matrix topology.

## ii. Key results

> * `Matrix.specialUnitaryGroup.modelSubmodule`: the traceless skew-Hermitian model space.
> * `Matrix.specialUnitaryGroup.exp`: the global matrix exponential into the group.
> * `Matrix.specialUnitaryGroup.coe_exp`: its underlying matrix formula.
> * `Matrix.specialUnitaryGroup.exp_zero`: zero exponentiates to the identity.
> * `Matrix.specialUnitaryGroup.continuous_exp`: continuity of the exponential into the group.

## iv. References

> * None.

## A. The model space

**`Matrix.specialUnitaryGroup.modelSubmodule`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L57).

> The real model subspace of the special unitary group: trace-zero skew-Hermitian matrices.

```lean
def modelSubmodule (ι : Type*) [Fintype ι] : Submodule ℝ (Mat[ι])
```

**`Matrix.specialUnitaryGroup.mem_modelSubmodule_iff`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L61).

> A matrix is a model coordinate exactly when it is skew-Hermitian and traceless.

```lean
lemma mem_modelSubmodule_iff {ι : Type*} [Fintype ι] {A : Mat[ι]} :
    A ∈ modelSubmodule ι ↔ Aᴴ = -A ∧ A.trace = 0
```

## B. The matrix exponential

**`Matrix.specialUnitaryGroup.exp_mem`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L75).

> The exponential of a trace-zero skew-Hermitian matrix belongs to the special unitary group.

```lean
lemma exp_mem {A : Mat[ι]} (hA : A ∈ modelSubmodule ι) :
    NormedSpace.exp A ∈ Matrix.specialUnitaryGroup ι ℂ
```

**`Matrix.specialUnitaryGroup.exp`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L82).

> Matrix exponentiation of traceless skew-Hermitian matrices into the special unitary group.

```lean
def exp (A : modelSubmodule ι) : SU[ι]
```

**`Matrix.specialUnitaryGroup.coe_exp`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L85).

> The underlying matrix of the special unitary exponential is the matrix exponential.

```lean
lemma coe_exp (A : modelSubmodule ι) : (exp A).val = NormedSpace.exp A.val
```

**`Matrix.specialUnitaryGroup.exp_zero`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L90).

> The special unitary exponential sends zero to the identity.

```lean
lemma exp_zero (ι : Type*) [Fintype ι] [DecidableEq ι] :
    exp (0 : modelSubmodule ι) = 1
```

**`Matrix.specialUnitaryGroup.continuous_exp`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean#L97).

> The special unitary exponential is continuous in the usual matrix topology.

```lean
lemma continuous_exp : Continuous (exp : modelSubmodule ι → SU[ι])
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [Lie's Trace Formula](../formathlib/part-02/datastructures-matrix-lietrace.md)

## Sources

- [Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/Exponential.lean)
