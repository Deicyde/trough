---
declaration: module
origin: cited
lean: Matrix.IsHermitian.abs_eigenvalues_le_one
statement: formalized
proof: formalized
---

# Eigenvalue bounds for Hermitian matrices

The module `Physlib.Mathematics.ForMathlib.Hermitian`, [Physlib/Mathematics/ForMathlib/Hermitian.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Hermitian.lean): 1 declaration, 1 with a docstring.

> The matrix order bounds the eigenvalues of a Hermitian matrix.

## i. Overview

> If a Hermitian matrix `K` lies between `-1` and `1`, so do its eigenvalues.

## ii. Key results

> - `Matrix.IsHermitian.abs_eigenvalues_le_one` : the eigenvalues have absolute value at most one.

## iv. References

## A. Eigenvalues of a matrix between `-1` and `1`

**`Matrix.IsHermitian.abs_eigenvalues_le_one`**, a lemma, [line 42](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Hermitian.lean#L42).

> The eigenvalues of a Hermitian `K` with `-1 ≤ K ≤ 1` lie in `[-1, 1]`.

```lean
lemma abs_eigenvalues_le_one {K : Matrix n n 𝕜} (hK : K.IsHermitian)
    (h₁ : -1 ≤ K) (h₂ : K ≤ 1) (i : n) : |hK.eigenvalues i| ≤ 1
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/Hermitian.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Hermitian.lean)
