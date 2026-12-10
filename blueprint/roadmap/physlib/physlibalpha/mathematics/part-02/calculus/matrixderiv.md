---
declaration: module
origin: cited
lean: DifferentiableAt.matrix_det, DifferentiableAt.matrix_adjugate, DifferentiableAt.matrix_inv
statement: formalized
proof: formalized
---

# Differentiability of matrix determinants, adjugates, and inverses

The module `PhyslibAlpha.Mathematics.Calculus.MatrixDeriv`, [PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean): 3 declarations, 3 with a docstring.

> Entrywise differentiability criteria for the determinant, adjugate, and inverse of a matrix-valued
> function of real coordinates.

## i. Overview

> Because the determinant and adjugate of a finite real matrix are multilinear polynomials in its
> entries, entrywise differentiability of a matrix-valued map passes to its determinant, to each
> adjugate entry, and—where the determinant is nonzero—to each entry of the matrix inverse
> `M⁻¹ = det(M)⁻¹ • adjugate M`.

## ii. Key results

> - `DifferentiableAt.matrix_det` : differentiability of `fun y => (M y).det`.
> - `DifferentiableAt.matrix_adjugate` : differentiability of `fun y => (M y).adjugate a b`.
> - `DifferentiableAt.matrix_inv` : differentiability of `fun y => (M y)⁻¹ a b` at nonsingular
>   points.

## iv. References

> * J. R. Magnus and H. Neudecker, *Matrix Differential Calculus with Applications in Statistics
>   and Econometrics* (3rd ed., 2019), Ch. 8, Sec. 8.3–8.4. [ref: magnus\_neudecker\_2019]
> * K. B. Petersen and M. S. Pedersen, *The Matrix Cookbook* (2012), Sec. 2.1–2.2, Derivatives of
>   Determinants and Inverses (https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf#page=8).
>   [ref: petersen\_pedersen\_2012]

## A. Matrix determinant, adjugate, and inverse differentiability

> Expansion of determinants in terms of permutations yields differentiability of determinants,
> cofactor adjugates, and nonsingular inverses from entrywise differentiability.

**`DifferentiableAt.matrix_det`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean#L63).

> If every entry of a matrix-valued map is differentiable at a point, then its determinant is
> differentiable at that point.

```lean
lemma matrix_det {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    {M : E → Matrix ι ι ℝ} {x : E}
    (hM : ∀ a b, DifferentiableAt ℝ (fun y => M y a b) x) :
    DifferentiableAt ℝ (fun y => (M y).det) x
```

**`DifferentiableAt.matrix_adjugate`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean#L75).

> If every entry of a matrix-valued map is differentiable at a point, then every entry of its
> adjugate is differentiable at that point.

```lean
lemma matrix_adjugate {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    {M : E → Matrix ι ι ℝ} {x : E}
    (hM : ∀ a b, DifferentiableAt ℝ (fun y => M y a b) x) (a b : ι) :
    DifferentiableAt ℝ (fun y => (M y).adjugate a b) x
```

**`DifferentiableAt.matrix_inv`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean#L91).

> If every entry of a matrix-valued map is differentiable at a nonsingular point, then every
> entry of its matrix inverse is differentiable at that point.

```lean
lemma matrix_inv {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    {M : E → Matrix ι ι ℝ} {x : E}
    (hM : ∀ a b, DifferentiableAt ℝ (fun y => M y a b) x)
    (hdet_ne : (M x).det ≠ 0) (a b : ι) :
    DifferentiableAt ℝ (fun y => (M y)⁻¹ a b) x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/Calculus/MatrixDeriv.lean)
