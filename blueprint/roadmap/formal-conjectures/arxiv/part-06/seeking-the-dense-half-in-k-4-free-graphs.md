---
declaration: theorem
origin: cited
lean: Arxiv.«2611.07082».k4_free_balanced_bipartition
statement: formalized
---

# Seeking the dense half in $K_4$-free graphs

> A bipartition $A \cup B$ of the vertices of a graph is *balanced* if $||A| - |B|| \le 1$. Let
> $D(G)$ be the minimum, over all balanced bipartitions $A \cup B$ of $G$, of the larger of the
> numbers of edges inside $A$ and inside $B$. Balogh, Clemen and Lidický conjectured that
> $D(G) \le n^2 / 16$ for every $K_4$-free graph $G$ on $n$ vertices, which Xu and Zhang disproved.
> The paper below proves $D(G) \le 0.0671 n^2 + o(n^2)$ and constructs $K_4$-free graphs with
> $D(G) = 425 n^2 / 6498$. It conjectures that this construction is optimal.
>
> *Reference:* [arxiv/2611.07082](https://arxiv.org/abs/2611.07082)
> **Seeking the dense half in K₄-free graphs**

*Quoted from [FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2611.07082».k4_free_balanced_bipartition`

Open: stated without proof.

> The conjecture of the paper: every $K_4$-free graph on $n$ vertices has a balanced
> bipartition in which each part contains at most $425 n^2 / 6498 + o(n^2)$ edges.

```lean
theorem k4_free_balanced_bipartition (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ G : SimpleGraph (Fin n), G.CliqueFree 4 →
      ∃ A : Finset (Fin n), |(A.card : ℤ) - (Aᶜ.card : ℤ)| ≤ 1 ∧
        (innerEdges G A : ℝ) ≤ (425 / 6498 + ε) * n ^ 2 ∧
        (innerEdges G Aᶜ : ℝ) ≤ (425 / 6498 + ε) * n ^ 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.07082/DenseHalfK4Free.lean)
- [arxiv/2611.07082](https://arxiv.org/abs/2611.07082)
