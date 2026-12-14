# Triangle removal lemma

**Triangle Removal Lemma**. If there are not too many triangles \(on the order of `(card α)^3`\)
then they can all be removed by removing a few edges \(on the order of `(card α)^2`\).

```lean
SimpleGraph.triangle_removal.{u_1} {α : Type u_1} [DecidableEq α] [Fintype α] {G : SimpleGraph α}
  [DecidableRel G.Adj] {ε : ℝ}
  (hG : ↑(G.cliqueFinset 3).card < SimpleGraph.triangleRemovalBound ε * ↑(Fintype.card α) ^ 3) :
  ∃ G' ≤ G,
    ∃ x, ↑G.edgeFinset.card - ↑G'.edgeFinset.card < ε * ↑(Fintype.card α ^ 2) ∧ G'.CliqueFree 3
```

## Depends on

- [Logarithm](../../analysis/special-functions/logarithm.md)
- [Simple graph](simple-graph.md)

## Proof depends on

- [Characteristic p](../../general-algebra/field-theory/characteristic-p.md)
- [Regularity lemma](regularity-lemma.md)
- [Triangle counting lemma](triangle-counting-lemma.md)

## Sources

- [Mathlib documentation: `SimpleGraph.triangle_removal`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SimpleGraph/Triangle/Removal.html#SimpleGraph.triangle_removal)
- [Source of `SimpleGraph.triangle_removal` in Mathlib/Combinatorics/SimpleGraph/Triangle/Removal.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Combinatorics/SimpleGraph/Triangle/Removal.lean#L165)
- [Mathlib overview: Combinatorics › Graph theory](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L532)
