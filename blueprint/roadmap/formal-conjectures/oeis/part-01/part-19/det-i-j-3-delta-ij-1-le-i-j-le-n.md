---
declaration: theorem
origin: cited
lean: OeisA355326.conjecture_1
statement: formalized
---

# $\det[(i-j)^3 + \delta_{ij}]_{1 \le i,j \le n}$

> The sequence is the determinant of the $n \times n$ matrix
> $[(i-j)^3 + \delta_{ij}]_{1 \le i,j \le n}$, where $\delta_{ij}$ is $1$ if $i = j$ and $0$
> otherwise.
>
> *References:*
> - [A355326](https://oeis.org/A355326), Zhi-Wei Sun, 2022.
> - [Fr26] S. Fried, *Proofs of several OEIS conjectures on determinants and permanents*,
>   [arXiv:2606.09913](https://arxiv.org/abs/2606.09913), 2026.

*Quoted from [FormalConjectures/OEIS/355326.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355326.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA355326.conjecture_1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000014](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000014).

> "Conjecture 1: a(n) = 1 + P(n^2)*n^2*(n^2-1)/672000, where P(n) = n^6 - 19*n^5 + 123*n^4 -
> 337*n^3 + 12376*n^2 - 44144*n + 40000."
> - Zhi-Wei Sun, Jun 28 2022.
>
> Proved by S. Fried [Fr26]. Formal proof by Wentao Li, with AI assistance.

```lean
theorem conjecture_1 :
    ∀ n : ℕ, (a n : ℚ) = 1 + poly ((n : ℚ) ^ 2) * (n : ℚ) ^ 2 * ((n : ℚ) ^ 2 - 1) / 672000
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [15 Linear and multilinear algebra; matrix theory](../../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/OEIS/355326.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355326.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/355326.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355326.lean)
- [A355326](https://oeis.org/A355326)
