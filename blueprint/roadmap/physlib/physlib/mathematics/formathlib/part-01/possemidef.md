---
declaration: module
origin: cited
lean: Matrix.norm_det_le_one, Matrix.PosDef.inv_sqrt_mul_mul_conjTranspose, Matrix.PosDef.norm_det_le_re_det, Matrix.norm_det_le_re_det, Matrix.abs_det_le_det_of_posSemidef
statement: formalized
proof: formalized
---

# A determinant bound for positive semidefinite matrices

The module `Physlib.Mathematics.ForMathlib.PosSemidef`, [Physlib/Mathematics/ForMathlib/PosSemidef.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean): 5 declarations, 5 with a docstring.

> If `-A ≤ B ≤ A`, then `‖det B‖ ≤ det A`.

## i. Overview

> The order `A ≤ B` means that `B - A` is positive semidefinite. The inequalities
> `-A ≤ B ≤ A` imply that `A` is positive semidefinite and `B` is Hermitian.
> For positive definite `A` conjugation by its inverse square root reduces the determinant bound
> to the case `A = 1`.

## ii. Key results

> - `Matrix.norm_det_le_one` : `‖det K‖ ≤ 1` when `-1 ≤ K ≤ 1`.
> - `Matrix.norm_det_le_re_det` : `‖det B‖ ≤ det A` when `-A ≤ B ≤ A`.
> - `Matrix.abs_det_le_det_of_posSemidef` : `|det W| ≤ det S` when `S + i W` is positive
>   semidefinite.

## iv. References

> * None.

## A. Matrices between `-1` and `1`

**`Matrix.norm_det_le_one`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean#L54).

> A matrix `K` with `-1 ≤ K ≤ 1` has `‖det K‖ ≤ 1`.

```lean
lemma norm_det_le_one {K : Matrix n n 𝕜} (h₁ : -1 ≤ K) (h₂ : K ≤ 1) : ‖K.det‖ ≤ 1
```

## B. Positive definite matrices

**`Matrix.PosDef.inv_sqrt_mul_mul_conjTranspose`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean#L67).

> The inverse square root `T` of a positive definite `A` satisfies `T A Tᴴ = 1`.

```lean
lemma inv_sqrt_mul_mul_conjTranspose {A : Matrix n n 𝕜} (hA : A.PosDef) :
    (CFC.sqrt A)⁻¹ * A * ((CFC.sqrt A)⁻¹)ᴴ = 1
```

**`Matrix.PosDef.norm_det_le_re_det`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean#L78).

> If `-A ≤ B ≤ A` for a positive definite `A`, then `‖det B‖ ≤ re (det A)`: conjugating by the
> inverse square root of `A` puts `B` between `-1` and `1`.

```lean
lemma norm_det_le_re_det {A B : Matrix n n 𝕜} (hA : A.PosDef) (h₁ : -A ≤ B) (h₂ : B ≤ A) :
    ‖B.det‖ ≤ RCLike.re A.det
```

## C. Positive semidefinite matrices

**`Matrix.norm_det_le_re_det`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean#L101).

> If `-A ≤ B ≤ A`, then `‖det B‖ ≤ re (det A)`.

```lean
lemma norm_det_le_re_det {A B : Matrix n n 𝕜} (h₁ : -A ≤ B) (h₂ : B ≤ A) :
    ‖B.det‖ ≤ RCLike.re A.det
```

## D. Real and imaginary parts

**`Matrix.abs_det_le_det_of_posSemidef`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean#L120).

> For real `S` and `W`, if `S + i W` is positive semidefinite then `|det W| ≤ det S`.

```lean
lemma abs_det_le_det_of_posSemidef {S W : Matrix n n ℝ}
    (h : (S.map Complex.ofReal + Complex.I • W.map Complex.ofReal).PosSemidef) :
    |W.det| ≤ S.det
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [Eigenvalue bounds for Hermitian matrices](hermitian.md)

## Sources

- [Physlib/Mathematics/ForMathlib/PosSemidef.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/PosSemidef.lean)
