---
declaration: theorem
origin: cited
lean: BaranyLarmanColoredTverbergConjecture.barany_larman_colored_tverberg_conjecture, BaranyLarmanColoredTverbergConjecture.hasColoredTverbergPartition_dim_one
statement: formalized
---

# The Bárány–Larman colored Tverberg conjecture (1992)

> Let $d, r \ge 1$. Given $d + 1$ color classes of $r$ points each in $\mathbb{R}^d$, the
> Bárány–Larman conjecture asserts that the points can be partitioned into $r$ rainbow
> $(d + 1)$-tuples, each containing one point of every color, whose convex hulls have a
> common point.
>
> Bárány and Larman proved the cases $d = 1$ and $d = 2$, and recorded Lovász's proof of
> the case $r = 2$. Blagojević, Matschke, and Ziegler proved the conjecture when $r + 1$ is
> prime. Soberón proved the topological form when $r$ is prime, which implies the affine
> conjecture for prime $r$. The general case remains open, including composite $r$ for which
> $r + 1$ is also composite. The first open case is $r = 8$, $d = 3$.
>
> *References:*
> * I. Bárány and D. G. Larman, *A colored version of Tverberg's theorem*,
>   J. London Math. Soc. (2) **45** (1992), 314–320.
>   [doi:10.1112/jlms/s2-45.2.314](https://doi.org/10.1112/jlms/s2-45.2.314)
> * P. V. M. Blagojević, B. Matschke, and G. M. Ziegler,
>   *Optimal bounds for the colored Tverberg problem*,
>   J. Eur. Math. Soc. **17** (2015), 739–754.
>   [doi:10.4171/JEMS/516](https://doi.org/10.4171/JEMS/516)
> * P. Soberón, *The topological Bárány–Larman conjecture for prime numbers*,
>   [arXiv:2609.37876](https://arxiv.org/abs/2609.37876) (2026).

*Quoted from [FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 3 test statements and 3 API statements, counted here but not shown.

## `BaranyLarmanColoredTverbergConjecture.barany_larman_colored_tverberg_conjecture`

Open: stated without proof.

> **The Bárány–Larman colored Tverberg conjecture (1992).**
>
> Let $d, r \ge 1$. For any $d + 1$ color classes of $r$ points each in $\mathbb{R}^d$, there
> is a partition of the points into $r$ rainbow sets whose convex hulls intersect.

```lean
theorem barany_larman_colored_tverberg_conjecture {d r : ℕ} (hd : 1 ≤ d) (hr : 1 ≤ r)
    (C : Fin (d + 1) → Fin r → EuclideanSpace ℝ (Fin d)) :
    HasColoredTverbergPartition C
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean#L66).

## `BaranyLarmanColoredTverbergConjecture.hasColoredTverbergPartition_dim_one`

Proved here.

> **The Bárány–Larman conjecture in dimension $1$.**
>
> Sort the first color increasingly and the second color decreasingly. The resulting rainbow
> intervals then have a common point, namely the supremum of their left endpoints.

```lean
theorem hasColoredTverbergPartition_dim_one {r : ℕ} (hr : 1 ≤ r)
    (C : Fin 2 → Fin r → EuclideanSpace ℝ (Fin 1)) :
    HasColoredTverbergPartition C
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean, line 149](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean#L149).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/BaranyLarmanColoredTverbergConjecture.lean)
- [doi:10.1112/jlms/s2-45.2.314](https://doi.org/10.1112/jlms/s2-45.2.314)
