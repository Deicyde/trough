# Degree-sum formula

The degree-sum formula.  This is also known as the handshaking lemma, which might
more specifically refer to `SimpleGraph.even_card_odd_degree_vertices`.

```lean
SimpleGraph.sum_degrees_eq_twice_card_edges.{u} {V : Type u} (G : SimpleGraph V) [Fintype V]
  [DecidableRel G.Adj] : ∑ v, G.degree v = 2 * G.edgeFinset.card
```

## Depends on

- [Finite set](../../data-structures/sets/finite-set.md)
- [Natural number](../../general-algebra/numbers/natural-number.md)
- [Simple graph](simple-graph.md)

## Sources

- [Mathlib documentation: `SimpleGraph.sum_degrees_eq_twice_card_edges`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SimpleGraph/DegreeSum.html#SimpleGraph.sum_degrees_eq_twice_card_edges)
- [Source of `SimpleGraph.sum_degrees_eq_twice_card_edges` in Mathlib/Combinatorics/SimpleGraph/DegreeSum.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/Combinatorics/SimpleGraph/DegreeSum.lean#L99)
- [Mathlib overview: Combinatorics › Graph theory](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/overview.yaml#L524)
