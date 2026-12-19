---
catalog: module
lean: Cslib.Query.complexMulNaive_eval_honest, Cslib.Query.complexMulGauss_eval_honest, Cslib.Query.complexMulNaive_cost, Cslib.Query.complexMulGauss_cost, Cslib.Query.gauss_le_naive, Cslib.Query.gauss_le_naive_iff
statement: formalized
proof: formalized
---

# Complex Multiplication: Correctness and Cost Analysis

`Cslib.Algorithms.Lean.Query.Arith.Lemmas`, in [Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean), by Kim Morrison.

> A simple example showing how to use `FreeM.cost` with variable/parametrized query costs.
>
> We prove that both `complexMulNaive` and `complexMulGauss` correctly compute
> complex multiplication when given an honest oracle, and compute their exact
> costs under a parametric weight function. The cost theorems hold for *any* oracle
> (not just honest ones), because both algorithms are straight-line (no branching
> on query results).

> ## Correctness

`Cslib.Query.complexMulNaive_eval_honest` (theorem, [line 34](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L34))

```lean
theorem complexMulNaive_eval_honest [Add α] [Sub α] [Mul α] (a b c d : α) :
    (complexMulNaive a b c d).eval ArithQuery.honest = (a * c - b * d, a * d + b * c)
```

`Cslib.Query.complexMulGauss_eval_honest` (theorem, [line 38](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L38))

```lean
theorem complexMulGauss_eval_honest [CommRing α] (a b c d : α) :
    (complexMulGauss a b c d).eval ArithQuery.honest = (a * c - b * d, a * d + b * c)
```

> ## Exact cost counts

`Cslib.Query.complexMulNaive_cost` (theorem, [line 45](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L45))

```lean
theorem complexMulNaive_cost (oracle : {ι : Type} → ArithQuery α ι → ι)
    (c_add c_mul : Nat) (a b c d : α) :
    (complexMulNaive a b c d).cost oracle (ArithQuery.weight c_add c_mul) =
      4 * c_mul + 2 * c_add
```

`Cslib.Query.complexMulGauss_cost` (theorem, [line 52](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L52))

```lean
theorem complexMulGauss_cost (oracle : {ι : Type} → ArithQuery α ι → ι)
    (c_add c_mul : Nat) (a b c d : α) :
    (complexMulGauss a b c d).cost oracle (ArithQuery.weight c_add c_mul) =
      3 * c_mul + 5 * c_add
```

> ## Crossover: Gauss beats naive when multiplication costs at least 3× addition

`Cslib.Query.gauss_le_naive` (theorem, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L61))

```lean
theorem gauss_le_naive (oracle : {ι : Type} → ArithQuery α ι → ι)
    (c_add c_mul : Nat) (a b c d : α) (h : 3 * c_add ≤ c_mul) :
    (complexMulGauss a b c d).cost oracle (ArithQuery.weight c_add c_mul) ≤
      (complexMulNaive a b c d).cost oracle (ArithQuery.weight c_add c_mul)
```

`Cslib.Query.gauss_le_naive_iff` (theorem, [line 68](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean#L68))

```lean
theorem gauss_le_naive_iff (oracle : {ι : Type} → ArithQuery α ι → ι)
    (c_add c_mul : Nat) (a b c d : α) :
    (complexMulGauss a b c d).cost oracle (ArithQuery.weight c_add c_mul) ≤
      (complexMulNaive a b c d).cost oracle (ArithQuery.weight c_add c_mul) ↔
        3 * c_add ≤ c_mul
```

## Depends on

- [Arithmetic Queries and Complex Multiplication](defs.md)
- [FreeM: query/cost interpreters and lower-bound lemma](../freem.md)

## Sources

- [Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Algorithms/Lean/Query/Arith/Lemmas.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Algorithms.Lean.Query.Arith.Lemmas.json)
