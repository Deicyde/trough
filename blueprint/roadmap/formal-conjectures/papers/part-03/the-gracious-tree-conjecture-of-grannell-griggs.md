---
declaration: theorem
origin: cited
lean: GraciousTree.gracious_tree_conjecture
statement: formalized
---

# The gracious tree conjecture of Grannell, Griggs and Holroyd

> *References:*
> - M. Grannell, T. Griggs and F. Holroyd, *Modular gracious labelings of trees*, Discrete Math.
>   231 (2001), 199–219.
> - S. I. El-Zanati, M. J. Kenig and C. Vanden Eynden, *Near $\alpha$-labelings of bipartite graphs*,
>   Australas. J. Combin. 21 (2000), 275–285.
> - J. A. Gallian, *A dynamic survey of graph labeling*, Electron. J. Combin., Dynamic Survey DS6
>   (29th edition, 2026), Section 3.1.
>
> Let $G$ be a bipartite graph with $q$ edges and bipartition $(D, U)$. A *gracious labeling* of
> $G$ is an injection $f$ from the vertices of $G$ to $\{0, 1, \dots, q\}$ (which is a bijection
> when $G$ is a tree, since a tree with $q$ edges has $q + 1$ vertices) such that the edge labels
> $f(u) - f(v)$, taken over all edges $uv$ with $u \in U$ and $v \in D$, are exactly
> $\{1, 2, \dots, q\}$. Equivalently, a gracious labeling is a graceful labeling in which every
> vertex of $D$ receives a smaller label than each of its neighbours. Gracious labelings were
> introduced by Grannell, Griggs and Holroyd (2001); the same notion was introduced independently
> by El-Zanati, Kenig and Vanden Eynden under the name *near $\alpha$-labeling*.
>
> Grannell, Griggs and Holroyd verified by computer that every tree with at most $20$ edges has a
> gracious labeling, and conjectured that every tree has a gracious labeling. Since every gracious
> labeling is graceful, this conjecture implies the graceful tree conjecture of Ringel and Kotzig.
> Near $\alpha$-labelings are of interest for graph decompositions: a graph with a near
> $\alpha$-labeling cyclically decomposes $K_{2qx+1}$ for every $x$. The conjecture remains open.

*Quoted from [FormalConjectures/Paper/GraciousTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GraciousTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 3 API statements, counted here but not shown.

## `GraciousTree.gracious_tree_conjecture`

Open: stated without proof.

> **The gracious tree conjecture (Grannell–Griggs–Holroyd, 2001).** Every tree has a gracious
> labeling.

```lean
theorem gracious_tree_conjecture [Fintype V] (T : SimpleGraph V) [DecidableRel T.Adj]
    (hT : T.IsTree) : IsGracious T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/GraciousTree.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GraciousTree.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/GraciousTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GraciousTree.lean)
