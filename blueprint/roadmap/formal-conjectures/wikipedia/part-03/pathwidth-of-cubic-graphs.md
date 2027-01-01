---
declaration: theorem
origin: cited
lean: CubicPathwidth.cubic_pathwidth, CubicPathwidth.cubic_pathwidth.variants.upper_bound, CubicPathwidth.cubic_pathwidth.variants.lower_bound
statement: formalized
---

# Pathwidth of cubic graphs

> A path decomposition of a graph $G$ is a sequence of bags $X_0, \dots, X_{m-1}$ of vertices. Every
> vertex and every edge lies in some bag, and the bags that contain a given vertex are consecutive.
> Its width is the largest bag size minus $1$. The pathwidth of $G$ is the least width of a path
> decomposition.
>
> Every $n$-vertex graph of maximum degree at most $3$ has pathwidth at most $n/6 + o(n)$, and some
> cubic graphs have pathwidth at least $0.082n$ [FH06]. The upper bound was improved to
> $c_3 n + o(n)$ with $c_3 = \frac{3}{4\pi}\arccos\frac{5}{6} \approx 0.1398$ [Ga26]. What is the
> largest possible pathwidth of an $n$-vertex cubic graph?
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Pathwidth)
> - [FH06] Fomin, F. V. and Høie, K., *Pathwidth of cubic graphs and exact algorithms*.
>   Inform. Process. Lett. 97 (2006), 191-196.
> - [Ga26] Gaspers, S., *Path decompositions of sparse graphs via Gaussian sweeps and faster
>   exponential algorithms*. [arXiv:2611.05146](https://arxiv.org/abs/2611.05146) (2026).

*Quoted from [FormalConjectures/Wikipedia/CubicPathwidth.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CubicPathwidth.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 1 test statement, counted here but not shown.

## `CubicPathwidth.cubic_pathwidth`

Open: stated without proof.

> What is the largest possible pathwidth of an $n$-vertex cubic graph? We ask for the constant
> $c = \limsup_{n \to \infty} p(n)/n$, where $p(n)$ is the largest pathwidth of a cubic graph on
> $n$ vertices. It is known that $0.082 \le c \le \frac{3}{4\pi}\arccos\frac{5}{6}$ [FH06], [Ga26].

```lean
theorem cubic_pathwidth :
    limsup (fun n : ℕ ↦ (maxCubicPathwidth n : ℝ) / n) atTop = cubic_pathwidth.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CubicPathwidth.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CubicPathwidth.lean#L83).

## `CubicPathwidth.cubic_pathwidth.variants.upper_bound`

Solved: stated here without proof.

> Every graph on $n$ vertices with maximum degree at most $3$ has pathwidth at most
> $n/6 + o(n)$ [FH06].

```lean
theorem cubic_pathwidth.variants.upper_bound :
    ∃ f : ℕ → ℝ, f =o[atTop] (fun n ↦ (n : ℝ)) ∧
      ∀ (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], (∀ v, G.degree v ≤ 3) →
        (pathwidth G : ℝ) ≤ n / 6 + f n
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CubicPathwidth.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CubicPathwidth.lean#L92).

## `CubicPathwidth.cubic_pathwidth.variants.lower_bound`

Solved: stated here without proof.

> For infinitely many $n$ there is a cubic graph on $n$ vertices with pathwidth at least
> $0.082n$ [FH06].

```lean
theorem cubic_pathwidth.variants.lower_bound :
    ∃ᶠ n : ℕ in atTop, ∃ (G : SimpleGraph (Fin n)) (_ : DecidableRel G.Adj),
      G.IsRegularOfDegree 3 ∧ (0.082 : ℝ) * n ≤ pathwidth G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/CubicPathwidth.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CubicPathwidth.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CubicPathwidth.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CubicPathwidth.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Pathwidth)
