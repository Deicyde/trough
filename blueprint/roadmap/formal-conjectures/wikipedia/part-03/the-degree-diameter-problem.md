---
declaration: theorem
origin: cited
lean: DegreeDiameterProblem.degree_diameter_problem, DegreeDiameterProblem.degreeDiameterMax_le_moore, DegreeDiameterProblem.degreeDiameterMax_one, DegreeDiameterProblem.degreeDiameterMax_two, DegreeDiameterProblem.degreeDiameterMax_three_two
statement: formalized
---

# The degree–diameter problem

> The *degree–diameter problem* asks for the largest number $n(d, k)$ of vertices in a finite simple
> undirected graph of maximum degree at most $d$ and diameter at most $k$.
>
> A breadth-first search from any vertex gives the *Moore bound*
>
> $$n(d, k) \leq 1 + d \sum_{i=0}^{k-1} (d - 1)^i.$$
>
> The bound is attained by the complete graphs $K_{d+1}$ (for $k = 1$) and by the odd cycles
> $C_{2k+1}$ (for $d = 2$). Apart from these and the trivial case $d = 1$, the only known graphs
> attaining the Moore bound are the Petersen graph ($d = 3$, $k = 2$) and the Hoffman–Singleton
> graph ($d = 7$, $k = 2$); whether a Moore graph of degree $57$ and diameter $2$ exists is open.
> The exact value of $n(d, k)$ is unknown for most pairs $(d, k)$.
>
> *References:*
> - [Wikipedia: Degree diameter problem](https://en.wikipedia.org/wiki/Degree_diameter_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - M. Miller and J. Širáň, *Moore graphs and beyond: A survey of the degree/diameter problem*,
>   Electronic Journal of Combinatorics, Dynamic Survey DS14 (2013).

*Quoted from [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open and 4 solved. It also has 3 test statements, counted here but not shown.

## `DegreeDiameterProblem.degree_diameter_problem`

Open: stated without proof.

> **The degree–diameter problem.** What is the largest number $n(d, k)$ of vertices of a finite
> simple undirected graph with maximum degree at most $d$ and diameter at most $k$?

```lean
theorem degree_diameter_problem (d k : ℕ) (hd : 1 ≤ d) (hk : 1 ≤ k) :
    degreeDiameterMax d k = degree_diameter_problem.answer d k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean#L70).

## `DegreeDiameterProblem.degreeDiameterMax_le_moore`

Solved: stated here without proof.

> Every graph of maximum degree at most $d \ge 1$ and diameter at most $k$ has at most
> `mooreBound d k` vertices.

```lean
theorem degreeDiameterMax_le_moore {d k : ℕ} (hd : 1 ≤ d) :
    degreeDiameterMax d k ≤ mooreBound d k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean#L77).

## `DegreeDiameterProblem.degreeDiameterMax_one`

Solved: stated here without proof.

> For diameter $1$, the maximum order is $d + 1$, attained by $K_{d+1}$.

```lean
theorem degreeDiameterMax_one (d : ℕ) (hd : 1 ≤ d) : degreeDiameterMax d 1 = d + 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean#L83).

## `DegreeDiameterProblem.degreeDiameterMax_two`

Solved: stated here without proof.

> For degree $2$, the maximum order is $2k + 1$, attained by the odd cycle $C_{2k+1}$.

```lean
theorem degreeDiameterMax_two (k : ℕ) (hk : 1 ≤ k) : degreeDiameterMax 2 k = 2 * k + 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean#L88).

## `DegreeDiameterProblem.degreeDiameterMax_three_two`

Solved: stated here without proof.

> For degree $3$ and diameter $2$, the maximum order is $10$, attained by the Petersen graph.

```lean
theorem degreeDiameterMax_three_two : degreeDiameterMax 3 2 = 10
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/DegreeDiameterProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DegreeDiameterProblem.lean)
- [Wikipedia: Degree diameter problem](https://en.wikipedia.org/wiki/Degree_diameter_problem)
