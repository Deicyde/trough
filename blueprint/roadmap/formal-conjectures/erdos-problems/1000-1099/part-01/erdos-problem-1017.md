---
declaration: theorem
origin: cited
lean: Erdos1017.erdos_1017
statement: formalized
---

# Erdős Problem 1017

> *References:*
> - [erdosproblems.com/1017](https://www.erdosproblems.com/1017)
> - [EGP66] Erdős, Paul and Goodman, A. W. and Pósa, Lajos,
>   *The representation of a graph by set intersections*. Canadian J. Math. (1966), 106–112.
> - [Er71] Erdős, P., *Some unsolved problems in graph theory and combinatorial analysis*.
>   Combinatorial Mathematics and its Applications (Proc. Conf., Oxford, 1969) (1971), 97–109.
> - [GyKe17] Győri, Ervin and Keszegh, Balázs,
>   *On the number of edge-disjoint triangles in $K_4$-free graphs*.
>   Combinatorica (2017), 1113–1124.
> - [Lo68] Lovász, L., *On covering of graphs*.
>   Theory of Graphs (Proc. Colloq., Tihany, 1966) (1968), 231–236.
> - [Pl26] Plasma AI, *An asymptotic formula for clique partitions above the Turán threshold*.
>   [Paper and Lean proof](https://github.com/plasma-ai/erdos-1017), 2026.

*Quoted from [FormalConjectures/ErdosProblems/1017.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1017.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1017](https://www.erdosproblems.com/1017).

The file states 1 research or textbook statement: 1 solved. It also has 2 test statements and 3 API statements, counted here but not shown.

## `Erdos1017.erdos_1017`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-11-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-11-000003).

> Let $f(n,k)$ be such that every graph on $n$ vertices and $k$ edges can be partitioned
> into at most $f(n,k)$ edge-disjoint complete graphs. Estimate $f(n,k)$ for $k>n^2/4$.
>
> Plasma AI [Pl26] gives an explicit function $B$ such that $f(n,k) = n^2 B(k/n^2) + o(n^2)$
> uniformly over all feasible edge counts $k$.

```lean
theorem erdos_1017 :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      ∀ k : ℕ, k ≤ n.choose 2 →
        |(f n k : ℝ) / (n : ℝ) ^ 2 - erdos_1017.answer ((k : ℝ) / (n : ℝ) ^ 2)| < ε
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1017.lean, line 209](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1017.lean#L209).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1017.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1017.lean)
- [erdosproblems.com/1017](https://www.erdosproblems.com/1017)
