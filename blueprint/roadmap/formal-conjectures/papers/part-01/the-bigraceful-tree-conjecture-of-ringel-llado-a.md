---
declaration: theorem
origin: cited
lean: BigracefulTree.bigraceful_tree_conjecture
statement: formalized
---

# The bigraceful tree conjecture of Ringel, Lladó and Serra

> *References:*
> - G. Ringel, A. S. Lladó and O. Serra, *Decomposition of complete bipartite graphs into trees*,
>   DMAT Research Report 11/96, Univ. Politècnica de Catalunya, 1996.
> - J. A. Gallian, *A dynamic survey of graph labeling*, Electron. J. Combin., Dynamic Survey DS6
>   (29th edition, 2026), Section 3.1.
>
> Let $T$ be a tree with $n$ edges (so $n + 1$ vertices) and bipartition $(A, B)$. A labeling $f$
> of the vertices of $T$ by elements of $\{1, 2, \dots, n\}$ is a *bigraceful labeling* if $f$ is
> injective on $A$, injective on $B$, and the edge labels $f(y) - f(x)$, taken over all edges $yx$
> with $y \in B$ and $x \in A$, are exactly $\{0, 1, 2, \dots, n - 1\}$.
>
> Ringel, Lladó and Serra introduced bigraceful labelings in their approach to Ringel's conjecture
> that $K_{n,n}$ can be decomposed into $n$ copies of any tree with $n$ edges. (This bipartite
> decomposition problem is still open; the results of Montgomery, Pokrovskiy and Sudakov and of
> Keevash and Staden settle the different problem of decomposing the complete graph $K_{2n+1}$
> for sufficiently large $n$.)
> They showed that
> lobsters, trees of diameter at most five, spiders with equal-length legs and complete $d$-ary
> trees for odd $d$ are bigraceful, and that every tree becomes bigraceful after adding sufficiently
> many leaves at a suitable vertex. They conjectured that all trees are bigraceful. (The same word
> *bigraceful* is used by Gnanajothi for a different notion, namely graphs that are graceful
> together with their line graphs.) The conjecture remains open.

*Quoted from [FormalConjectures/Paper/BigracefulTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BigracefulTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 4 API statements, counted here but not shown.

## `BigracefulTree.bigraceful_tree_conjecture`

Open: stated without proof.

> **The bigraceful tree conjecture (Ringel–Lladó–Serra, 1996).** Every tree with at least one edge
> is bigraceful.

```lean
theorem bigraceful_tree_conjecture [Fintype V] (T : SimpleGraph V) [DecidableRel T.Adj]
    (hT : T.IsTree) (hn : 1 ≤ T.edgeFinset.card) : IsBigraceful T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BigracefulTree.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BigracefulTree.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/BigracefulTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BigracefulTree.lean)
