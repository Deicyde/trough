---
declaration: theorem
origin: cited
lean: Arxiv.«2409.17724».forest_cut_of_edges_lt
statement: formalized
---

# Forest cuts in sparse graphs

> A forest cut of a graph $G$ is a set $S$ of vertices such that $G - S$ is disconnected and the
> subgraph induced by $S$ is a forest. Chen and Yu showed that every graph on $n$ vertices with
> fewer than $2n - 3$ edges has an independent cut. The paper conjectures the analogue for forest
> cuts: every graph on $n$ vertices with fewer than $3n - 6$ edges has a forest cut. The bound
> would be sharp, since planar triangulations have $3n - 6$ edges and no forest cut. The conjecture
> was independently proposed by Kaneko in 2003 and is known for planar graphs, for graphs with a
> universal vertex, and for graphs with fewer than $11n/5 - 18/5$ edges.
>
> *Reference:* [arxiv/2409.17724](https://arxiv.org/abs/2409.17724)
> **Forest Cuts in Sparse Graphs**
> by *Vsevolod Chernyshev, Johannes Rauch and Dieter Rautenbach*

*Quoted from [FormalConjectures/Arxiv/2409.17724/ForestCuts.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2409.17724/ForestCuts.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2409.17724».forest_cut_of_edges_lt`

Open: stated without proof.

> Every graph on $n$ vertices with fewer than $3 \cdot n - 6$ edges has a forest cut. The
> inequality is written as `edges + 6 < 3 * n` to avoid truncated subtraction.

```lean
theorem forest_cut_of_edges_lt (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (h : G.edgeFinset.card + 6 < 3 * n) :
    ∃ S : Set (Fin n), IsForestCut G S
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2409.17724/ForestCuts.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2409.17724/ForestCuts.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2409.17724/ForestCuts.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2409.17724/ForestCuts.lean)
- [arxiv/2409.17724](https://arxiv.org/abs/2409.17724)
