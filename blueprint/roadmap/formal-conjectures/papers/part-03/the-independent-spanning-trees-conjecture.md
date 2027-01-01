---
declaration: theorem
origin: cited
lean: IndependentSpanningTrees.independent_spanning_trees, IndependentSpanningTrees.independent_spanning_trees.variants.five, IndependentSpanningTrees.independent_spanning_trees.variants.le_four
statement: formalized
---

# The independent spanning trees conjecture

> Two spanning trees with the same root $r$ are *independent* if, for every vertex $v \ne r$, the
> paths from $r$ to $v$ in the two trees are different and have only $r$ and $v$ in common.
> Zehavi and Itai conjectured that every $k$-connected graph has $k$ pairwise independent spanning
> trees rooted at any prescribed vertex. This would strengthen Menger's theorem.
>
> *References:*
> - [ZeIt89] Zehavi, Avram and Itai, Alon, *Three tree-paths*. J. Graph Theory 13 (1989), 175-188.
> - [ItRo88] Itai, Alon and Rodeh, Michael, *The multi-tree approach to reliability in distributed
>   networks*. Inform. and Comput. 79 (1988), 43-59.
> - [ChMa88] Cheriyan, Joseph and Maheshwari, S. N., *Finding nonseparating induced cycles and
>   independent spanning trees in 3-connected graphs*. J. Algorithms 9 (1988), 507-537.
> - [CLY06] Curran, Sean and Lee, Orlando and Yu, Xingxing, *Finding four independent trees*.
>   SIAM J. Comput. 35 (2006), 1023-1058.
> - [DFKPY25] Draganić, Nemanja and Frankston, Keith and Krivelevich, Michael and Pokrovskiy, Alexey
>   and Yepremyan, Liana, *On independent spanning trees in random and pseudorandom graphs*.
>   [arXiv:2509.26401](https://arxiv.org/abs/2509.26401)
> - [Mo26] Monteiro, Rodrigo Santos, *Independent and end-faithful spanning trees in infinite graphs*.
>   [arXiv:2611.28938](https://arxiv.org/abs/2611.28938)

*Quoted from [FormalConjectures/Paper/IndependentSpanningTrees.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/IndependentSpanningTrees.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 3 test statements and 1 API statement, counted here but not shown.

## `IndependentSpanningTrees.independent_spanning_trees`

Open: stated without proof.

> **The independent spanning trees conjecture** (Zehavi and Itai, 1989 [ZeIt89]).
>
> For every $k$, every finite $k$-connected graph has $k$ pairwise independent spanning trees rooted
> at any prescribed vertex.
>
> This is known for $k \leq 4$, see `independent_spanning_trees.variants.le_four`, and open for
> $k \geq 5$ [DFKPY25], [Mo26].

```lean
theorem independent_spanning_trees (V : Type) [Fintype V] (G : SimpleGraph V) (k : ℕ)
    (hG : IsKConnected G k) (r : V) : HasIndependentSpanningTrees G r k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/IndependentSpanningTrees.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/IndependentSpanningTrees.lean#L77).

## `IndependentSpanningTrees.independent_spanning_trees.variants.five`

Open: stated without proof.

> The first open case of the conjecture: every finite $5$-connected graph has five pairwise
> independent spanning trees rooted at any prescribed vertex.

```lean
theorem independent_spanning_trees.variants.five (V : Type) [Fintype V] (G : SimpleGraph V)
    (hG : IsKConnected G 5) (r : V) : HasIndependentSpanningTrees G r 5
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/IndependentSpanningTrees.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/IndependentSpanningTrees.lean#L84).

## `IndependentSpanningTrees.independent_spanning_trees.variants.le_four`

Solved: stated here without proof.

> The conjecture holds for $k \leq 4$. Itai and Rodeh [ItRo88] proved it for $k = 2$, Cheriyan and
> Maheshwari [ChMa88] and, independently, Zehavi and Itai [ZeIt89] for $k = 3$, and Curran, Lee and
> Yu [CLY06] for $k = 4$.

```lean
theorem independent_spanning_trees.variants.le_four (V : Type) [Fintype V] (G : SimpleGraph V)
    (k : ℕ) (hk : k ≤ 4) (hG : IsKConnected G k) (r : V) :
    HasIndependentSpanningTrees G r k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/IndependentSpanningTrees.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/IndependentSpanningTrees.lean#L94).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/IndependentSpanningTrees.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/IndependentSpanningTrees.lean)
- [arXiv:2509.26401](https://arxiv.org/abs/2509.26401)
