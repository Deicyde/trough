---
declaration: theorem
origin: cited
lean: Erdos223.erdos_223, Erdos223.erdos_223.variants.planar, Erdos223.erdos_223.variants.spatial, Erdos223.erdos_223.variants.asymptotic
statement: formalized
---

# Erdős Problem 223: diameter pairs

> *References:*
> - [erdosproblems.com/223](https://www.erdosproblems.com/223)
> - [Sw07] Swanepoel, K. J., *Unit distances and diameters in Euclidean spaces*.
>   [arXiv:0707.0213](https://arxiv.org/html/0707.0213), §1.2 and Corollary 3.

*Quoted from [FormalConjectures/ErdosProblems/223.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/223](https://www.erdosproblems.com/223).

The file states 4 research or textbook statements: 4 solved. It also has 3 test statements and 14 API statements, counted here but not shown.

## `Erdos223.erdos_223`

Solved: stated here without proof.

> Let $d\geq 2$ and $n\geq 2$. Let $f_d(n)$ be maximal such that there exists some set of
> $n$ points $A\subseteq \mathbb{R}^d$, with diameter $1$, in which the distance $1$ occurs
> between $f_d(n)$ many pairs of points in $A$. Estimate $f_d(n)$.
>
> For every $d \geq 4$, the maximum number $M_d(n)$ of diameter pairs among $n$ points
> in $\mathbb{R}^d$ equals `exactValue d n` for all sufficiently large $n$, with the
> threshold depending on $d$. These exact values were proved by Swanepoel
> [Sw07, Corollary 3].

```lean
theorem erdos_223 :
    ∀ d : ℕ, 4 ≤ d → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → extremal d n = exactValue d n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/223.lean, line 242](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean#L242).

## `Erdos223.erdos_223.variants.planar`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000326](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000326).

> For $n \geq 3$, the maximum number of diameter pairs among $n$ points in the plane
> is $n$. This result is attributed to Erdős in [Sw07, §1.2]. The restriction excludes
> $n = 2$, where there is only one pair.

```lean
theorem erdos_223.variants.planar :
    ∀ n : ℕ, 3 ≤ n → extremal 2 n = n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/223.lean, line 253](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean#L253).

## `Erdos223.erdos_223.variants.spatial`

Solved: stated here without proof.

> For $n \geq 4$, the maximum number of diameter pairs among $n$ points in
> $\mathbb{R}^3$ is $2n-2$. This was proved independently by Grünbaum, Heppes, and
> Straszewicz; see [Sw07, §1.2]. The restriction excludes the smaller sets, for
> which the formula exceeds the number of unordered pairs.

```lean
theorem erdos_223.variants.spatial :
    ∀ n : ℕ, 4 ≤ n → extremal 3 n = 2 * n - 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/223.lean, line 264](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean#L264).

## `Erdos223.erdos_223.variants.asymptotic`

Solved: stated here without proof.

> For each fixed $d \geq 4$, writing $p = \lfloor d/2 \rfloor$, the maximum number
> of diameter pairs satisfies $M_d(n) = \frac{p-1}{2p}n^2 + o(n^2)$ as $n \to \infty$.
> Erdős proved this asymptotic formula; see [Sw07, §1.2].

```lean
theorem erdos_223.variants.asymptotic :
    ∀ d : ℕ, 4 ≤ d →
      Filter.Tendsto (fun n : ℕ => (extremal d n : ℝ) / (n : ℝ) ^ 2)
        Filter.atTop (nhds (coefficient d))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/223.lean, line 274](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean#L274).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/223.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/223.lean)
- [erdosproblems.com/223](https://www.erdosproblems.com/223)
