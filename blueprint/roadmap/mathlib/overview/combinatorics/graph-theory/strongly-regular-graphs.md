# Strongly regular graphs

A graph is strongly regular with parameters `n k ℓ μ` if

* its vertex set has cardinality `n`

* it is regular with degree `k`

* every pair of adjacent vertices has `ℓ` common neighbors

* every pair of nonadjacent vertices has `μ` common neighbors

```lean
SimpleGraph.IsSRGWith.{u} {V : Type u} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
  (n k ℓ μ : ℕ) : Prop
```

## Depends on

- [Finite set](../../data-structures/sets/finite-set.md)
- [Natural number](../../general-algebra/numbers/natural-number.md)
- [Simple graph](simple-graph.md)

## Sources

- [Mathlib documentation: `SimpleGraph.IsSRGWith`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SimpleGraph/StronglyRegular.html#SimpleGraph.IsSRGWith)
- [Source of `SimpleGraph.IsSRGWith` in Mathlib/Combinatorics/SimpleGraph/StronglyRegular.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Combinatorics/SimpleGraph/StronglyRegular.lean#L47)
- [Mathlib overview: Combinatorics › Graph theory](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L527)
