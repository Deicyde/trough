---
declaration: theorem
origin: cited
lean: Arxiv.«2511.02892».homogeneous_colouring_four, Arxiv.«2511.02892».homogeneous_colouring_bridgeless
statement: formalized
---

# Homogeneous colourings of cubic graphs

> A *$k$-homogeneous colouring* of a graph is a proper vertex colouring in which exactly $k$ colours
> appear in the open neighbourhood of every vertex. A graph without isolated vertices has a
> $1$-homogeneous colouring if and only if it is bipartite. Every bipartite cubic graph has a
> $2$-homogeneous colouring with at most $4$ colours (Hao, Liu and Romaniello), while some cubic
> graphs have no $2$-homogeneous colouring.
>
> *References:*
> - B. Lužar and R. Soták, *Homogeneous coloring of cubic graphs*, Problems 5.1 and 5.2 in
>   A. Onderko (ed.), *Open problems of the 33rd Workshop on Cycles and Colourings*,
>   [arXiv:2511.02892](https://arxiv.org/abs/2511.02892) (2025).
> - M. Janicová, T. Madaras, R. Soták and B. Lužar, *From NMNR-coloring of hypergraphs to
>   homogenous coloring of graphs*, Ars Mathematica Contemporanea 12 (2) (2017), 351–360.
> - R.-X. Hao, J. Liu and F. Romaniello, *On 2-homogeneous colourings of cubic bipartite graphs*,
>   [arXiv:2611.16649](https://arxiv.org/abs/2611.16649) (2026).

*Quoted from [FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 3 test statements, counted here but not shown.

## `Arxiv.«2511.02892».homogeneous_colouring_four`

Open: stated without proof.

> If a cubic graph has a $2$-homogeneous colouring, then it has one with at most $4$ colours.
> ([Problem 5.1](https://arxiv.org/pdf/2511.02892#page=6))
>
> A colouring with any number of colours can be relabelled to take values in `ℕ`. The bipartite
> case is proved in arXiv:2611.16649.

```lean
theorem homogeneous_colouring_four :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      G.IsRegularOfDegree 3 →
      (∃ c : V → ℕ, IsHomogeneousColoring G 2 c) →
      ∃ c : V → Fin 4, IsHomogeneousColoring G 2 c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean#L62).

## `Arxiv.«2511.02892».homogeneous_colouring_bridgeless`

Open: stated without proof.

> There are only finitely many connected bridgeless cubic graphs without a $2$-homogeneous
> colouring. ([Problem 5.2](https://arxiv.org/pdf/2511.02892#page=6))
>
> There are finitely many such graphs up to isomorphism if and only if their orders are bounded.
> We state the bound on the order.

```lean
theorem homogeneous_colouring_bridgeless :
    ∃ N : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      N < Fintype.card V → G.Connected → G.IsRegularOfDegree 3 →
      (∀ u v, G.Adj u v → ¬ G.IsBridge s(u, v)) →
      ∃ c : V → ℕ, IsHomogeneousColoring G 2 c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/HomogeneousColouring.lean)
- [arXiv:2511.02892](https://arxiv.org/abs/2511.02892)
