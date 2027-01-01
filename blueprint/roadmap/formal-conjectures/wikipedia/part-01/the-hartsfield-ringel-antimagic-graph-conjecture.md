---
declaration: theorem
origin: cited
lean: AntimagicGraph.hartsfield_ringel_antimagic
statement: formalized
---

# The Hartsfield–Ringel antimagic graph conjecture

> *References:*
> - [Wikipedia: Graph labeling](https://en.wikipedia.org/wiki/Graph_labeling#Antimagic_labeling)
> - N. Hartsfield and G. Ringel, *Pearls in Graph Theory*, Academic Press, 1990.
>
> An *antimagic labeling* of a graph $G$ with $m$ edges is a bijection from the edges of $G$ to
> $\{1, \dots, m\}$ such that the *weights* of the vertices are pairwise distinct, where the
> weight of a vertex is the sum of the labels of the edges incident to it.
>
> Hartsfield and Ringel conjectured in 1990 that every connected graph other than $K_2$ admits an
> antimagic labeling. The conjecture is known for many classes (for example dense graphs, regular
> graphs, and trees with at most one vertex of degree two), but remains open in general.

*Quoted from [FormalConjectures/Wikipedia/AntimagicGraph.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AntimagicGraph.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `AntimagicGraph.hartsfield_ringel_antimagic`

Open: stated without proof.

> **The antimagic graph conjecture (Hartsfield–Ringel, 1990).** Every connected graph other than
> $K_2$ is antimagic.

```lean
theorem hartsfield_ringel_antimagic {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.Connected) (hK2 : ¬ Nonempty (G ≃g completeGraph (Fin 2))) :
    IsAntimagic G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/AntimagicGraph.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AntimagicGraph.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/AntimagicGraph.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AntimagicGraph.lean)
- [Wikipedia: Graph labeling](https://en.wikipedia.org/wiki/Graph_labeling#Antimagic_labeling)
