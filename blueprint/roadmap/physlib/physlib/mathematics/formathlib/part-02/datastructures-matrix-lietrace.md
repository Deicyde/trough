---
declaration: module
origin: cited
lean: Matrix.diag_exp_of_blockTriangular_id, Matrix.det_exp, Matrix.det_exp_real, Matrix.tsum_eq_zero, Matrix.matrix_tsum_apply, Matrix.diag_mul_of_blockTriangular_id, Matrix.blockTriangular.pow, Matrix.diag_pow_of_blockTriangular_id
statement: formalized
proof: formalized
---

# Lie's Trace Formula

The module `Physlib.Mathematics.ForMathlib.DataStructures.Matrix.LieTrace`, [Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean): 21 declarations (1 instance with no name), 17 with a docstring, 3 listed as significant.

> The determinant of a matrix exponential is the exponential of its trace.

## i. Overview

> Lie's trace formula relates the matrix exponential to the determinant, including for complex
> and real matrices. The complex proof first treats upper-triangular matrices and then uses
> Schur triangularization. The finite-index version requires no chosen order on the indices,
> so it applies directly to matrix groups.

## ii. Key results

> - `Matrix.det_exp`: Lie's trace formula over an algebraically closed scalar field.
> - `Matrix.det_exp_of_fintype`: the formula for a finite index type without a chosen order.
> - `Matrix.det_exp_real`: Lie's trace formula for real matrices.

## iv. References

> * None.

## A. Matrix series

**An instance with no name**, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L56).

```lean
instance [UniformSpace 𝕂] : UniformSpace (Matrix m n 𝕂)
```

**`Matrix.tsum_eq_zero`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L59).

> If every term of a series is zero, then its sum is zero.

```lean
lemma tsum_eq_zero
    {β : Type*} [TopologicalSpace β] [AddCommMonoid β]
    {f : ℕ → β} (h : ∀ n, f n = 0) :
    (∑' n, f n) = 0
```

## B. The determinant of the matrix exponential

**`Matrix.matrix_tsum_apply`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L77).

> Apply a matrix `tsum` to a given entry.

```lean
lemma matrix_tsum_apply
    {f : ℕ → Matrix m m 𝕂} (hf : Summable f) (i j : m) :
    (∑' n, f n) i j = ∑' n, (f n) i j
```

**`Matrix.diag_mul_of_blockTriangular_id`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L93).

> For upper-triangular matrices, the diagonal of a product is the product of the diagonals.
> This is a specific case of a more general property for block-triangular matrices.

```lean
lemma diag_mul_of_blockTriangular_id {A B : Matrix m m 𝕂}
    (hA : BlockTriangular A id) (hB : BlockTriangular B id) : (A * B).diag = A.diag * B.diag
```

**`Matrix.blockTriangular.pow`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L105).

> Powers of block triangular matrices are block triangular.

```lean
lemma blockTriangular.pow {A : Matrix m m 𝕂} (hA : BlockTriangular A id) (k : ℕ) :
    BlockTriangular (A ^ k) id
```

**`Matrix.diag_pow_of_blockTriangular_id`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L112).

> For an upper-triangular matrix, the diagonal of a power is the power of the diagonal.

```lean
lemma diag_pow_of_blockTriangular_id {A : Matrix m m 𝕂}
    (hA : BlockTriangular A id) (k : ℕ) : (A ^ k).diag = A.diag ^ k
```

**`Matrix.blockTriangular_exp_of_blockTriangular_id`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L121).

> The exponential of an upper-triangular matrix is upper-triangular.

```lean
lemma blockTriangular_exp_of_blockTriangular_id
    {A : Matrix m m 𝕂} (hA : BlockTriangular A id) :
    (NormedSpace.exp A).BlockTriangular id
```

**`Matrix.diag_pow_entry_eq_pow_diag_entry`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L142).

> For an upper–triangular matrix `A`, the `(i,i)` entry of the power `A ^ n`
> is simply the `n`-th power of the original diagonal entry.

```lean
lemma diag_pow_entry_eq_pow_diag_entry {A : Matrix m m 𝕂}
    (hA : BlockTriangular A id) (n : ℕ) (i : m) :
    (A ^ n) i i = (A i i) ^ n
```

**`Matrix.exp_series_diag_term_eq`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L150).

> Each term in the matrix exponential series equals the corresponding scalar term on the
> diagonal

```lean
lemma exp_series_diag_term_eq {A : Matrix m m 𝕂} (hA : BlockTriangular A id)
    (n : ℕ) (i : m) :
    ((n.factorial : 𝕂)⁻¹ • (A ^ n)) i i = (n.factorial : 𝕂)⁻¹ • (A i i) ^ n
```

**`Matrix.matrix_exp_series_diag_eq_scalar_series`**, a lemma, [line 156](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L156).

> The diagonal of the matrix exponential series equals the scalar exponential series

```lean
lemma matrix_exp_series_diag_eq_scalar_series {A : Matrix m m 𝕂} (hA : BlockTriangular A id)
    (i : m) :
    (∑' n, ((n.factorial : 𝕂)⁻¹ • (A ^ n)) i i) = ∑' n, (n.factorial : 𝕂)⁻¹ • (A i i) ^ n
```

**`Matrix.diag_exp_of_blockTriangular_id`**, a theorem, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L163). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/scripts/lint/exemptions/Theorems.txt).

> The diagonal of the exponential of an upper-triangular matrix `A` consists of the
> exponentials of the diagonal entries of `A`.

```lean
theorem diag_exp_of_blockTriangular_id
    {A : Matrix m m 𝕂} (hA : BlockTriangular A id) :
    (NormedSpace.exp A).diag = fun i => NormedSpace.exp (A i i)
```

**`Matrix.det_exp_of_blockTriangular_id`**, a lemma, [line 173](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L173).

> Lie's trace formula for upper triangular matrices.

```lean
lemma det_exp_of_blockTriangular_id {A : Matrix m m 𝕂} (hA : BlockTriangular A id) :
    (NormedSpace.exp A).det = NormedSpace.exp A.trace
```

**`Matrix.trace_unitary_conj`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L186).

> The trace is invariant under unitary conjugation.

```lean
lemma trace_unitary_conj (A : Matrix m m 𝕂) (U : unitaryGroup m 𝕂) :
    trace ((U : Matrix m m 𝕂) * A * star (U : Matrix m m 𝕂)) = trace A
```

**`Matrix.det_unitary_conj`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L194).

> The determinant is invariant under unitary conjugation.

```lean
lemma det_unitary_conj (A : Matrix m m 𝕂) (U : unitaryGroup m 𝕂) :
    det ((U : Matrix m m 𝕂) * A * star (U : Matrix m m 𝕂)) = det A
```

**`Matrix.exp_unitary_conj`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L200).

> The exponential of a matrix commutes with unitary conjugation.

```lean
lemma exp_unitary_conj (A : Matrix m m 𝕂) (U : unitaryGroup m 𝕂) :
    NormedSpace.exp ((U : Matrix m m 𝕂) * A * star (U : Matrix m m 𝕂)) =
      (U : Matrix m m 𝕂) * NormedSpace.exp A * star (U : Matrix m m 𝕂)
```

**`Matrix.det_exp_unitary_conj`**, a lemma, [line 211](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L211).

```lean
lemma det_exp_unitary_conj (A : Matrix m m 𝕂) (U : unitaryGroup m 𝕂) :
    (NormedSpace.exp ((U : Matrix m m 𝕂) * A * star (U : Matrix m m 𝕂))).det =
    (NormedSpace.exp A).det
```

**`Matrix.det_exp`**, a theorem, [line 218](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L218). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/scripts/lint/exemptions/Theorems.txt).

> The determinant of the exponential of a matrix is the exponential of its trace.
> This is also known as **Lie's trace formula**.

```lean
theorem det_exp {𝕂 m : Type*} [RCLike 𝕂] [IsAlgClosed 𝕂] [Fintype m] [LinearOrder m]
    (A : Matrix m m 𝕂) :
    (NormedSpace.exp A).det = NormedSpace.exp A.trace
```

**`Matrix.det_exp_of_fintype`**, a lemma, [line 234](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L234).

> Lie's trace formula for a finite index type, without a chosen order on its indices.

```lean
lemma det_exp_of_fintype {𝕂 ι : Type*} [RCLike 𝕂] [IsAlgClosed 𝕂]
    [Fintype ι] [DecidableEq ι] (A : Matrix ι ι 𝕂) :
    (NormedSpace.exp A).det = NormedSpace.exp A.trace
```

## C. Matrix maps and complexification

**`Matrix.map_tsum`**, a lemma, [line 257](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L257).

```lean
lemma map_tsum {α β m n : Type*}
    [AddCommMonoid α] [AddCommMonoid β] [TopologicalSpace α] [TopologicalSpace β]
    [T2Space β]
    (f : α →+ β) (hf : Continuous f) {s : ℕ → Matrix m n α} (hs : Summable s) :
    (∑' k, s k).map f = ∑' k, (s k).map f
```

**`NormedSpace.exp_map_algebraMap`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L274).

```lean
lemma exp_map_algebraMap {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) :
    (exp A).map (algebraMap ℝ ℂ) = exp (A.map (algebraMap ℝ ℂ))
```

## D. Real matrices

**`Matrix.det_exp_real`**, a theorem, [line 306](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean#L306). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/scripts/lint/exemptions/Theorems.txt).

> Lie's trace formula over ℝ: det(exp(A)) = exp(tr(A)) for any real matrix A.
> This is proved by transferring the result from ℂ using the naturality of polynomial identities.

```lean
theorem det_exp_real {n : Type*} [Fintype n] [LinearOrder n]
    (A : Matrix n n ℝ) : (NormedSpace.exp A).det = Real.exp A.trace
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [Schur triangulation](schurtriangulation.md)

## Sources

- [Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/DataStructures/Matrix/LieTrace.lean)
