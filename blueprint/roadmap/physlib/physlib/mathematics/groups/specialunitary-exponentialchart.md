---
declaration: module
origin: cited
lean: Matrix.specialUnitaryGroup.expOpenPartialHomeomorph, Matrix.specialUnitaryGroup.matrixLogCoordinates, Matrix.specialUnitaryGroup.zero_mem_expOpenPartialHomeomorph_source, Matrix.specialUnitaryGroup.one_mem_expOpenPartialHomeomorph_target, Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_apply, Matrix.specialUnitaryGroup.coe_expOpenPartialHomeomorph_apply, Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_zero, Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_symm_one
statement: formalized
proof: formalized
---

# Local exponential coordinates of the special unitary group

The module `Physlib.Mathematics.Groups.SpecialUnitary.ExponentialChart`, [Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean): 10 declarations, 10 with a docstring; 5 private, not shown.

> An exponential chart near the identity with real analytic inverse coordinates.

## i. Overview

> Exponential coordinates describe gauge transformations close to the identity by parameters in a
> linear space of generators. Varying the parameters keeps the transformation special unitary, so
> variations and spacetime derivatives can be studied without separately imposing the group
> constraints. The SU(3) and SU(2) transformations of the Standard Model can be treated this way.

## ii. Key results

> * `Matrix.specialUnitaryGroup.expOpenPartialHomeomorph`: the local exponential chart.
> * `Matrix.specialUnitaryGroup.zero_mem_expOpenPartialHomeomorph_source`: its domain
>   contains zero.
> * `Matrix.specialUnitaryGroup.one_mem_expOpenPartialHomeomorph_target`: its target
>   contains the identity.
> * `Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_symm_apply`: the formula for the inverse
>   chart using `matrixLogCoordinates`.
> * `Matrix.specialUnitaryGroup.matrixLogCoordinates`: extended inverse coordinates, real analytic
>   at matrices in the chart target.

## iv. References

> * None.

## A. The exponential chart

> For a spacetime-dependent `g(x)` in the chart target near the identity, `g(x) = exp X(x)`
> determines the unique traceless skew-Hermitian generator `X(x)` in the chart source near zero.
> In the Hermitian convention, `X(x) = i H(x)` with `H(x)` traceless and Hermitian.

**`Matrix.specialUnitaryGroup.expOpenPartialHomeomorph`**, a def, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L102).

> The exponential chart from traceless skew-Hermitian generators near zero to special unitary
> matrices near the identity.

```lean
def expOpenPartialHomeomorph (ι : Type*) [Fintype ι] [DecidableEq ι] :
    OpenPartialHomeomorph (modelSubmodule ι) (SU[ι])
```

## B. Inverse coordinates and basic properties

> Independent variations of matrix entries can leave SU, so we extend inverse coordinates to complex
> matrices near the identity for differentiation. Their real analytic local logarithm need not be
> traceless and skew-Hermitian, so we project it onto that space. On the chart target the logarithm is
> already a generator, so projection leaves it unchanged. Outside that target, different projections
> may give different values, which need not exponentiate back to the input matrix.

**`Matrix.specialUnitaryGroup.matrixLogCoordinates`**, a def, [line 274](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L274).

> An extension of the local inverse coordinates to complex matrices near the identity.

```lean
def matrixLogCoordinates (ι : Type*) [Fintype ι] [DecidableEq ι] :
    Mat[ι] → modelSubmodule ι
```

**`Matrix.specialUnitaryGroup.zero_mem_expOpenPartialHomeomorph_source`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L279).

> Zero belongs to the domain of the exponential chart.

```lean
lemma zero_mem_expOpenPartialHomeomorph_source (ι : Type*) [Fintype ι] [DecidableEq ι] :
    (0 : modelSubmodule ι) ∈ (expOpenPartialHomeomorph ι).source
```

**`Matrix.specialUnitaryGroup.one_mem_expOpenPartialHomeomorph_target`**, a lemma, [line 284](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L284).

> The identity belongs to the target of the exponential chart, the domain of its inverse.

```lean
lemma one_mem_expOpenPartialHomeomorph_target (ι : Type*) [Fintype ι] [DecidableEq ι] :
    (1 : SU[ι]) ∈ (expOpenPartialHomeomorph ι).target
```

**`Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_apply`**, a lemma, [line 291](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L291).

> The forward map of the local exponential chart is the global matrix exponential.

```lean
lemma expOpenPartialHomeomorph_apply (A : modelSubmodule ι) :
    expOpenPartialHomeomorph ι A = exp A
```

**`Matrix.specialUnitaryGroup.coe_expOpenPartialHomeomorph_apply`**, a lemma, [line 297](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L297).

> In the exponential chart, the underlying matrix is the matrix exponential.

```lean
lemma coe_expOpenPartialHomeomorph_apply (A : modelSubmodule ι) :
    (expOpenPartialHomeomorph ι A).val = NormedSpace.exp A.val
```

**`Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_zero`**, a lemma, [line 302](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L302).

> The exponential chart sends zero to the identity.

```lean
lemma expOpenPartialHomeomorph_zero (ι : Type*) [Fintype ι] [DecidableEq ι] :
    expOpenPartialHomeomorph ι 0 = 1
```

**`Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_symm_one`**, a lemma, [line 307](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L307).

> The local logarithm sends the identity to zero.

```lean
lemma expOpenPartialHomeomorph_symm_one (ι : Type*) [Fintype ι] [DecidableEq ι] :
    (expOpenPartialHomeomorph ι).symm 1 = 0
```

**`Matrix.specialUnitaryGroup.expOpenPartialHomeomorph_symm_apply`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L314).

> The inverse chart applies `matrixLogCoordinates` to the special unitary matrix.

```lean
lemma expOpenPartialHomeomorph_symm_apply (U : SU[ι]) :
    (expOpenPartialHomeomorph ι).symm U = matrixLogCoordinates ι U.val
```

**`Matrix.specialUnitaryGroup.contDiffAt_matrixLogCoordinates_of_mem_expOpenPartialHomeomorph_target`**, a lemma, [line 320](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean#L320).

> The extended inverse coordinates are real analytic at each matrix in the chart target.

```lean
lemma contDiffAt_matrixLogCoordinates_of_mem_expOpenPartialHomeomorph_target {U : SU[ι]}
    (hU : U ∈ (expOpenPartialHomeomorph ι).target) :
    ContDiffAt ℝ ω (matrixLogCoordinates ι) U.val
```

## Depends on

- [Special unitary generators and matrix exponentiation](specialunitary-exponential.md)

## Sources

- [Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Groups/SpecialUnitary/ExponentialChart.lean)
