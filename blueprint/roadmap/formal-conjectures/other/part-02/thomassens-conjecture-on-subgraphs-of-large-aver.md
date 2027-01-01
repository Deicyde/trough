---
declaration: theorem
origin: cited
lean: ThomassenGirthConjecture.thomassen_girth_conjecture, ThomassenGirthConjecture.thomassen_girth_conjecture.variants.six
statement: formalized
---

# Thomassen's conjecture on subgraphs of large average degree and large girth

> Thomassen [Th83] conjectured that every graph of sufficiently large average degree contains a
> subgraph of large average degree and large girth. Every graph has a bipartite subgraph with at
> least half of its edges, which settles girth greater than $3$. Kühn and Osthus [KO04] proved the
> conjecture for girth greater than $5$. The case of girth greater than $6$ is open [DM24]. The
> conjecture holds for regular graphs, as observed by Alon [KO04], and for graphs whose maximum
> degree is bounded by a suitable function of the average degree [DR11].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/subgraph_of_large_average_degree_and_large_average_degree)
> * [Th83] Thomassen, C. (1983). "Girth in graphs." *J. Combin. Theory Ser. B* 35, pp. 129--141.
> * [KO04] Kühn, D. and Osthus, D. (2004). "Every graph of sufficiently large average degree
>   contains a $C_4$-free subgraph of large average degree." *Combinatorica* 24, pp. 155--162.
> * [DR11] Dellamonica, D. and Rödl, V. (2011). "A note on Thomassen's conjecture."
>   *J. Combin. Theory Ser. B* 101, pp. 509--515.
> * [DM24] Du, X. and McCarty, R. (2024). "A survey of degree-boundedness."
>   [arXiv:2403.05737](https://arxiv.org/abs/2403.05737)

*Quoted from [FormalConjectures/Other/ThomassenGirthConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenGirthConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements and 1 API statement, counted here but not shown.

## `ThomassenGirthConjecture.thomassen_girth_conjecture`

Open: stated without proof.

> **Thomassen's conjecture** [Th83]. For all positive integers $g$ and $k$ there is an integer $d$
> such that every finite graph of average degree at least $d$ contains a subgraph of average degree
> at least $k$ and girth greater than $g$.

```lean
theorem thomassen_girth_conjecture (g k : ℕ) (hg : 0 < g) (hk : 0 < k) :
    ∃ d : ℕ, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      (d : ℚ) ≤ G.averageDegree → HasDenseSubgraphOfLargeGirth G g k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenGirthConjecture.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenGirthConjecture.lean#L60).

## `ThomassenGirthConjecture.thomassen_girth_conjecture.variants.six`

Open: stated without proof.

> The first open case: for every positive integer $k$, every finite graph of sufficiently large
> average degree contains a subgraph of average degree at least $k$ and girth greater than $6$.

```lean
theorem thomassen_girth_conjecture.variants.six (k : ℕ) (hk : 0 < k) :
    ∃ d : ℕ, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      (d : ℚ) ≤ G.averageDegree → HasDenseSubgraphOfLargeGirth G 6 k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenGirthConjecture.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenGirthConjecture.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/ThomassenGirthConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenGirthConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/subgraph_of_large_average_degree_and_large_average_degree)
