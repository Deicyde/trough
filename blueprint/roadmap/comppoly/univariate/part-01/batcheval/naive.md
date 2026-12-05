---
catalog: module
lean: CompPoly.CPolynomial.evalBatch, CompPoly.CPolynomial.evalBatchHorner
statement: formalized
proof: formalized
---

# Naive Batch Evaluation

`CompPoly.Univariate.BatchEval.Naive`, in [CompPoly/Univariate/BatchEval/Naive.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Univariate/BatchEval/Naive.lean), by Valerii Huhnin.

> Specification-level batch evaluators for canonical univariate polynomials.

`CompPoly.CPolynomial.evalBatch` (definition, [line 24](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Univariate/BatchEval/Naive.lean#L24))

> Evaluate a polynomial at every point using the direct sum-of-powers evaluator.

```lean
def evalBatch [Semiring R] (p : CPolynomial R) (xs : Array R) : Array R
```

`CompPoly.CPolynomial.evalBatchHorner` (definition, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Univariate/BatchEval/Naive.lean#L29))

> Evaluate a polynomial at every point using Horner evaluation.

```lean
def evalBatchHorner [Semiring R] (p : CPolynomial R) (xs : Array R) : Array R
```

## Depends on

- [Computable Univariate Polynomials](../basic.md)

## Sources

- [CompPoly/Univariate/BatchEval/Naive.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Univariate/BatchEval/Naive.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.BatchEval.Naive.json)
