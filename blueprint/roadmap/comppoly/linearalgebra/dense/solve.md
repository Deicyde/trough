---
catalog: module
lean: CompPoly.DenseMatrix.solveLinearMulti, CompPoly.DenseMatrix.solveLinearMulti_spec, CompPoly.DenseMatrix.solveLinearMulti_of_singular, CompPoly.DenseMatrix.solveLinear, CompPoly.DenseMatrix.solveLinear_spec, CompPoly.DenseMatrix.solveLinear_of_singular
statement: formalized
proof: formalized
---

# Gaussian elimination for square systems

`CompPoly.LinearAlgebra.Dense.Solve`, in [CompPoly/LinearAlgebra/Dense/Solve.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean), by Quang Dao.

> `solveLinearMulti` solves several systems with the same coefficient matrix in one
> Gauss-Jordan reduction. `solveLinear` handles a single right-hand side.
>
> The loop stores the matrix by columns. After each pivot, the processed columns agree
> with the identity matrix. If the next column has no pivot, it is a linear combination
> of the processed columns, contradicting injectivity. Each pivot applies the same
> invertible row operation to the coefficient matrix and all right-hand sides.
>
> Each step materializes both blocks as vectors of vectors. This lets the evaluator read
> each entry directly without recomputing earlier row operations.

`CompPoly.DenseMatrix.solveLinearMulti` (definition, [line 200](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L200))

> Solve `∑ w, A i w * X j w = B j i` for all `j` in one Gauss-Jordan reduction.
> The first index of `B` and `X` selects the right-hand side. Return `none` if `A` is singular.

```lean
def solveLinearMulti [Zero F] [Mul F] [Sub F] [Inv F] [DecidableEq F]
    (A : Fin N → Fin N → F) (B : Fin M → Fin N → F) :
    Option (Fin M → Fin N → F)
```

`CompPoly.DenseMatrix.solveLinearMulti_spec` (theorem, [line 206](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L206))

> For an injective coefficient matrix, the solver returns the given simultaneous solution.

```lean
theorem solveLinearMulti_spec [DivisionRing F] [DecidableEq F]
    (A : Fin N → Fin N → F) (B X : Fin M → Fin N → F)
    (hinj : Function.Injective (fun x : Fin N → F ↦ fun i ↦ ∑ j, A i j * x j))
    (hs : ∀ r i, ∑ j, A i j * X r j = B r i) :
    solveLinearMulti A B = some X
```

`CompPoly.DenseMatrix.solveLinearMulti_of_singular` (theorem, [line 214](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L214))

> A singular matrix yields no result, even when all right-hand sides are consistent.

```lean
theorem solveLinearMulti_of_singular [DivisionRing F] [DecidableEq F]
    (A : Fin N → Fin N → F) (B : Fin M → Fin N → F)
    (hs : ¬ Function.Injective (fun x : Fin N → F ↦ fun i ↦ ∑ j, A i j * x j)) :
    solveLinearMulti A B = none
```

`CompPoly.DenseMatrix.solveLinear` (definition, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L224))

> Solve a square system with one right-hand side. Return `none` if `A` is singular.

```lean
def solveLinear [Zero F] [Mul F] [Sub F] [Inv F] [DecidableEq F]
    (A : Fin N → Fin N → F) (b : Fin N → F) :
    Option (Fin N → F)
```

`CompPoly.DenseMatrix.solveLinear_spec` (theorem, [line 230](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L230))

> For an injective coefficient matrix, `solveLinear` recovers the given solution.

```lean
theorem solveLinear_spec [DivisionRing F] [DecidableEq F] (A : Fin N → Fin N → F) (b x : Fin N → F)
    (hinj : Function.Injective (fun y : Fin N → F ↦ fun i ↦ ∑ j, A i j * y j))
    (hs : ∀ i, ∑ j, A i j * x j = b i) :
    solveLinear A b = some x
```

`CompPoly.DenseMatrix.solveLinear_of_singular` (theorem, [line 238](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean#L238))

> A singular matrix yields no result for any right-hand side.

```lean
theorem solveLinear_of_singular [DivisionRing F] [DecidableEq F] (A : Fin N → Fin N → F)
    (b : Fin N → F)
    (hs : ¬ Function.Injective (fun x : Fin N → F ↦ fun i ↦ ∑ j, A i j * x j)) :
    solveLinear A b = none
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/LinearAlgebra/Dense/Solve.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/LinearAlgebra/Dense/Solve.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.LinearAlgebra.Dense.Solve.json)
