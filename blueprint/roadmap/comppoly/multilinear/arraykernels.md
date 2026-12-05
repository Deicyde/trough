---
catalog: module
lean: CompPoly.CMlPolynomialEval.evalMleFold, CompPoly.CMlPolynomialEval.lagrangeBasisFast, CompPoly.CMlPolynomialEval.evalMleFold_eq_evalMle, CompPoly.CMlPolynomialEval.lagrangeBasisFast_eq_lagrangeBasis
statement: formalized
proof: formalized
---

# Array kernels for multilinear evaluation

`CompPoly.Multilinear.ArrayKernels`, in [CompPoly/Multilinear/ArrayKernels.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean), by Quang Dao.

> Two kernels on hypercube tables, each proved equal to its specification in
> `CompPoly.Multilinear.Basic`:
>
> * `CMlPolynomialEval.evalMleFold p x` evaluates the multilinear extension of `p` at `x` by
>   folding one variable at a time inside one array. A layer at `r` sets entry `j` to
>   `a[2j] + r * (a[2j+1] - a[2j])`, one multiplication per pair, and reads both entries before
>   it overwrites any of them. `evalMleFold_eq_evalMle` proves it equal to `evalMle`.
> * `CMlPolynomialEval.lagrangeBasisFast w` builds the table `k ↦ eq̃(w, k)` by doubling. Round
>   `i` splits each of the first `2^i` entries `v` into `v - v * w[i]` and `v * w[i]`. That is
>   one multiplication per new entry and `2^n - 1` in total. `lagrangeBasisFast_eq_lagrangeBasis`
>   proves it equal to `lagrangeBasis`, which computes a product of `n` factors per entry.
>
> Both use the little-endian convention of `CMlPolynomialEval`: coordinate `j` of a point binds
> bit `j` of a table index.

> ### The in-place fold

`CompPoly.CMlPolynomialEval.evalMleFold` (definition, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean#L57))

> Evaluate the multilinear extension of a hypercube table by folding it in place, one
> variable at a time, low variable first. It computes `evalMle p x` with one multiplication per
> pair and a single array, which it copies only if `p` is shared.

```lean
def evalMleFold (p : CMlPolynomialEval R n) (x : Vector R n) : R
```

> ### The `eq` table by doubling

`CompPoly.CMlPolynomialEval.lagrangeBasisFast` (definition, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean#L94))

> The table `k ↦ eq̃(w, k)` of length `2 ^ n`, built by doubling with one multiplication
> per new entry. It equals `lagrangeBasis w` (`lagrangeBasisFast_eq_lagrangeBasis`).

```lean
def lagrangeBasisFast (w : Vector R n) : Vector R (2 ^ n)
```

> ### Correctness of the fold

`CompPoly.CMlPolynomialEval.evalMleFold_eq_evalMle` (theorem, [line 182](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean#L182))

> The in-place fold computes `evalMle`.

```lean
theorem evalMleFold_eq_evalMle (p : CMlPolynomialEval R n) (x : Vector R n) :
    evalMleFold p x = evalMle p x
```

> ### Correctness of the `eq` table

`CompPoly.CMlPolynomialEval.lagrangeBasisFast_eq_lagrangeBasis` (theorem, [line 277](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean#L277))

> The doubling table is the Lagrange basis.

```lean
theorem lagrangeBasisFast_eq_lagrangeBasis (w : Vector R n) :
    lagrangeBasisFast w = lagrangeBasis w
```

## Depends on

- [Multilinear Polynomials](basic.md)

## Sources

- [CompPoly/Multilinear/ArrayKernels.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Multilinear/ArrayKernels.lean)
- [Declaration ledger](../../../sources/comppoly/CompPoly.Multilinear.ArrayKernels.json)
