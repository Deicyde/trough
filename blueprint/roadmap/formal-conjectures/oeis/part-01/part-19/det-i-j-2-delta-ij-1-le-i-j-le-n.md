---
declaration: theorem
origin: cited
lean: OeisA355175.conjecture
statement: formalized
---

# $\det[(i-j)^2 + \delta_{ij}]_{1 \le i,j \le n}$

> The sequence is the determinant of the $n \times n$ matrix
> $[(i-j)^2 + \delta_{ij}]_{1 \le i,j \le n}$, where $\delta_{ij}$ is $1$ if $i = j$ and $0$
> otherwise.
>
> *References:*
> - [A355175](https://oeis.org/A355175), Zhi-Wei Sun, 2022.
> - [Fr26] S. Fried, *Proofs of several OEIS conjectures on determinants and permanents*,
>   [arXiv:2606.09913](https://arxiv.org/abs/2606.09913), 2026.

*Quoted from [FormalConjectures/OEIS/355175.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355175.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA355175.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000014](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000014).

> "Conjecture: a(n) = (n^2-4)*(n^2+2*n+3)*(n^5-2*n^4-n^3-28*n^2+60*n-90)/1080."
> - Zhi-Wei Sun, Jun 28 2022.
>
> Proved by S. Fried [Fr26]. Formal proof by Wentao Li, with AI assistance.

```lean
theorem conjecture :
    ∀ n : ℕ, (a n : ℚ) = ((n : ℚ) ^ 2 - 4) * ((n : ℚ) ^ 2 + 2 * n + 3) *
      ((n : ℚ) ^ 5 - 2 * (n : ℚ) ^ 4 - (n : ℚ) ^ 3 - 28 * (n : ℚ) ^ 2 + 60 * n - 90) / 1080
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [15 Linear and multilinear algebra; matrix theory](../../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/OEIS/355175.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355175.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/355175.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/355175.lean)
- [A355175](https://oeis.org/A355175)
