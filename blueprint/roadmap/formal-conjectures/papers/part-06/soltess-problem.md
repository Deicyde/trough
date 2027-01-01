---
declaration: theorem
origin: cited
lean: SoltesProblem.soltes_problem, SoltesProblem.soltes_problem.variants.regular, SoltesProblem.soltes_problem.variants.vertex_transitive, SoltesProblem.soltes_problem.variants.dense
statement: formalized
---

# Šoltés's problem

> The Wiener index $W(G)$ of a connected graph $G$ is the sum of the distances between all
> unordered pairs of vertices. Šoltés asked for all graphs whose Wiener index does not change when
> any one vertex is deleted. The cycle $C_{11}$ is the only known example. Dobrynin [Do26] found a
> graph on $2400$ vertices in which $1920$ vertices, a fraction of $4/5$, have this property.
>
> *References:*
> - [Wolfram MathWorld](https://mathworld.wolfram.com/SoltesProblem.html)
> - [So91] Šoltés, Ľ., *Transmission in graphs: a bound and vertex removing*. Math. Slovaca 41
>   (1991), 11--16. [dml.cz](https://dml.cz/handle/10338.dmlcz/132387)
> - [KMS18] Knor, M., Majstorović, S. and Škrekovski, R., *Graphs preserving Wiener index upon
>   vertex removal*. Appl. Math. Comput. 338 (2018), 25--32.
> - [BKS23] Bašić, N., Knor, M. and Škrekovski, R., *On regular graphs with Šoltés vertices*.
>   Ars Math. Contemp. 25 (2025), #P2.01. [arXiv:2303.11996](https://arxiv.org/abs/2303.11996)
> - [KST23] Knor, M., Škrekovski, R. and Tepeh, A., *Selected topics on Wiener index*. Ars Math.
>   Contemp. 24 (2024), #P4.07. [arXiv:2303.11405](https://arxiv.org/abs/2303.11405)
> - [Do26] Dobrynin, A. A., *A 4-regular graph with 4/5 of its vertices satisfying the Šoltés
>   property*. [arXiv:2611.09416](https://arxiv.org/abs/2611.09416)

*Quoted from [FormalConjectures/Paper/SoltesProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 3 open and 1 solved. It also has 3 test statements, counted here but not shown.

## `SoltesProblem.soltes_problem`

Open: stated without proof.

> The cycle $C_{11}$ is the only Šoltés graph, that is, the only connected graph $G$ such that
> $W(G - v) = W(G)$ for every vertex $v$.
>
> Šoltés [So91, p. 16] asked for all such graphs and noted that only $C_{11}$ is known. The conjecture
> that there is no other one is [BKS23, Conjecture 16]; see also [KST23, Conjecture 51].

```lean
theorem soltes_problem :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      IsSoltesGraph G → Nonempty (G ≃g cycleGraph 11)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/SoltesProblem.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean#L71).

## `SoltesProblem.soltes_problem.variants.regular`

Open: stated without proof.

> Bašić, Knor and Škrekovski [BKS23, Conjecture 1] conjecture that every Šoltés graph is
> regular.

```lean
theorem soltes_problem.variants.regular :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsSoltesGraph G → ∃ d, G.IsRegularOfDegree d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/SoltesProblem.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean#L79).

## `SoltesProblem.soltes_problem.variants.vertex_transitive`

Open: stated without proof.

> Bašić, Knor and Škrekovski [BKS23, Conjecture 2] conjecture that every Šoltés graph is
> vertex-transitive.

```lean
theorem soltes_problem.variants.vertex_transitive :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      IsSoltesGraph G → ∀ u v : V, ∃ φ : G ≃g G, φ u = v
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/SoltesProblem.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean#L87).

## `SoltesProblem.soltes_problem.variants.dense`

Solved: stated here without proof.

> Knor, Majstorović and Škrekovski [KMS18], see [KST23, Theorem 41]: a graph on $n$ vertices with
> minimum degree at least $n / 2$ has no Šoltés vertex.

```lean
theorem soltes_problem.variants.dense (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : Fintype.card V ≤ 2 * G.minDegree) (v : V) : ¬ IsSoltesVertex G v
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/SoltesProblem.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/SoltesProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SoltesProblem.lean)
- [Wolfram MathWorld](https://mathworld.wolfram.com/SoltesProblem.html)
