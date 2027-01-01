---
declaration: theorem
origin: cited
lean: Erdos1045.erdos_1045, Erdos1045.erdos_1045.variants.even, Erdos1045.erdos_1045.variants.odd, Erdos1045.erdos_1045.variants.odd_limit, Erdos1045.erdos_1045.variants.pommerenke
statement: formalized
---

# Erdős Problem 1045

> *References:*
> - [erdosproblems.com/1045](https://www.erdosproblems.com/1045)
> - [EHP58] P. Erdős, F. Herzog and G. Piranian, *Metric properties of polynomials*,
>   J. Analyse Math. 6 (1958), 125–148.
> - [Po61] Ch. Pommerenke, *On metric properties of complex polynomials*, Michigan Math. J. 8
>   (1961), 97–115.
> - [So25] N. Sothanaphan, *An improved lower bound to Erdős' problem concerning products of
>   distances for fixed diameter*, [arXiv:2512.14251](https://arxiv.org/abs/2512.14251) (2025).
> - [CDDHT26] S. Cambie, A. Decadt, Y. Dong, T. Hu and Q. Tang, *On the maximum product of distances
>   of diameter $2$ point sets*, [arXiv:2603.07088](https://arxiv.org/abs/2603.07088) (2026).

*Quoted from [FormalConjectures/ErdosProblems/1045.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1045](https://www.erdosproblems.com/1045).

The file states 5 research or textbook statements: 3 open and 2 solved.

## `Erdos1045.erdos_1045`

Open: stated without proof.

> Let $z_1, \ldots, z_n \in \mathbb{C}$ with $\lvert z_i - z_j\rvert \le 2$ for all $i, j$. What is
> the maximum possible value of $\Delta(z_1, \ldots, z_n) = \prod_{i \ne j} \lvert z_i - z_j\rvert$?

```lean
theorem erdos_1045 (n : ℕ) : M n = erdos_1045.answer n
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1045.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean#L56).

## `Erdos1045.erdos_1045.variants.even`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000060).

> Is the maximum attained by the vertices of a regular polygon? For even $n$ these give
> $\Delta = n^n$. Cambie, Hu and Tang showed on the problem page that for every even $n \ge 4$
> the regular polygon is not a maximiser (see [So25] and [CDDHT26]).

```lean
theorem erdos_1045.variants.even (n : ℕ) (hn : 4 ≤ n) (heven : Even n) :
    (n : ℝ) ^ n < M n
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1045.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean#L67).

## `Erdos1045.erdos_1045.variants.odd`

Open: stated without proof.

> For odd $n$ the regular polygon of diameter $2$ gives $\Delta = \cos(\pi/2n)^{-n(n-1)} n^n$.
> Cambie, Decadt, Dong, Hu and Tang [CDDHT26] conjecture that it is a maximiser for odd $n$.

```lean
theorem erdos_1045.variants.odd (n : ℕ) (hn : 3 ≤ n) (hodd : Odd n) :
    M n = Real.cos (Real.pi / (2 * n)) ^ (-((n : ℝ) * (n - 1))) * (n : ℝ) ^ n
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1045.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean#L76).

## `Erdos1045.erdos_1045.variants.odd_limit`

Open: stated without proof.

> Is $\lim M(n) / n^n = e^{\pi^2/8}$ as $n \to \infty$ through odd $n$? This would follow from
> `erdos_1045.variants.odd`.

```lean
theorem erdos_1045.variants.odd_limit :
    Tendsto (fun k : ℕ => M (2 * k + 1) / ((2 * k + 1 : ℕ) : ℝ) ^ (2 * k + 1)) atTop
      (𝓝 (Real.exp (Real.pi ^ 2 / 8)))
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1045.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean#L83).

## `Erdos1045.erdos_1045.variants.pommerenke`

Solved: stated here without proof.

> Pommerenke [Po61]: $\Delta \le 2^{O(n)} n^n$.

```lean
theorem erdos_1045.variants.pommerenke :
    ∃ C : ℝ, ∀ n : ℕ, 1 ≤ n → M n ≤ C ^ n * (n : ℝ) ^ n
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1045.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1045.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1045.lean)
- [erdosproblems.com/1045](https://www.erdosproblems.com/1045)
