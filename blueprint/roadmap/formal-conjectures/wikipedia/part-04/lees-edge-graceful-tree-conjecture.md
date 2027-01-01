---
declaration: theorem
origin: cited
lean: EdgeGracefulTree.lee_edge_graceful_tree
statement: formalized
---

# Lee's edge-graceful tree conjecture

> *References:*
> - S.-M. Lee, *A conjecture on edge-graceful trees*, Scientia Ser. A Math. Sci. 3 (1989), 45–57.
> - S.-P. Lo, *On edge-graceful labelings of graphs*, Congr. Numer. 50 (1985), 231–241.
> - J. A. Gallian, *A dynamic survey of graph labeling*, Electron. J. Combin., Dynamic Survey DS6
>   (29th edition, 2026), Section 7.3.
>
> An *edge-graceful labeling* of a graph $G$ with $p$ vertices and $q$ edges is a bijection $f$
> from the edges of $G$ to $\{1, \dots, q\}$ such that the induced vertex values
> $f^+(v) = \sum_{e \ni v} f(e) \pmod p$ are pairwise distinct.
>
> Lee conjectured in 1989 that every tree of odd order is edge-graceful. (By Lo's necessary
> condition $q(q+1) \equiv p(p-1)/2 \pmod p$, a tree of even order is never edge-graceful.) The
> conjecture has been verified for many families, for example trees of odd order with at most two
> vertices of degree two (Meng, 2026), and for all trees of odd order at least $10^{28} + 1$
> (Ulyanov, 2026), but it remains open in general.

*Quoted from [FormalConjectures/Wikipedia/EdgeGracefulTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EdgeGracefulTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `EdgeGracefulTree.lee_edge_graceful_tree`

Open: stated without proof.

> **Lee's edge-graceful tree conjecture (1989).** Every tree with an odd number of vertices is
> edge-graceful.

```lean
theorem lee_edge_graceful_tree {V : Type*} [Fintype V] [DecidableEq V] (T : SimpleGraph V)
    [DecidableRel T.Adj] (hT : T.IsTree) (hodd : Odd (Fintype.card V)) :
    IsEdgeGraceful T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/EdgeGracefulTree.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EdgeGracefulTree.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/EdgeGracefulTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EdgeGracefulTree.lean)
