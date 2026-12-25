---
declaration: theorem
origin: cited
lean: GraphEmbedding.graph_embedding_conjecture
statement: formalized
---

# Linear-size sphere triangulations containing a graph

> This file formalizes a question about embedding every finite graph into a triangulation of a
> fixed manifold, with the number of faces bounded linearly by the size of the graph. We use the
> 6-sphere suggested in the source.
>
> *Reference:* [GitHub issue #5019](https://github.com/google-deepmind/formal-conjectures/issues/5019)

*Quoted from [FormalConjectures/Other/GraphEmbedding.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/GraphEmbedding.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 2 API statements, counted here but not shown.

## `GraphEmbedding.graph_embedding_conjecture`

Open: stated without proof.

> Is there a constant $C$ such that every nonempty finite graph with $n$ vertices and $m$ edges
> embeds as a subcomplex of a triangulation of $S^6$ having at most $C(n+m)$ nonempty faces?

```lean
theorem graph_embedding_conjecture :
    ∃ C : ℕ, ∀ (V : Type) [Fintype V] [Nonempty V] [DecidableEq V] (G : SimpleGraph V)
      [DecidableRel G.Adj], ∃ (d : ℕ) (K : SimplicialComplex ℝ (EuclideanSpace ℝ (Fin d))),
        TriangulatesSphereSix K ∧ G.EmbedsAsSubcomplex K ∧ K.faces.Finite ∧
          K.faces.ncard ≤ C * (Fintype.card V + G.edgeFinset.card)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [57 Manifolds and cell complexes](../../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Other/GraphEmbedding.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/GraphEmbedding.lean#L98).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/GraphEmbedding.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/GraphEmbedding.lean)
- [GitHub issue #5019](https://github.com/google-deepmind/formal-conjectures/issues/5019)
