---
declaration: theorem
origin: cited
lean: PoonenQuadraticPeriodicPoints.poonen_conjecture, PoonenQuadraticPeriodicPoints.poonen_conjecture.variants.preperiodic_bound
statement: formalized
---

# Poonen's Conjecture on Rational Periodic Points of Quadratic Polynomials

> For $c \in \mathbb{Q}$, consider the quadratic polynomial $f_c(z) = z^2 + c$ acting on
> $\mathbb{Q}$. A point $z \in \mathbb{Q}$ is *periodic* of minimal period $N \ge 1$ if
> $f_c^{[N]}(z) = z$ and $f_c^{[k]}(z) \ne z$ for all $1 \le k < N$, and *preperiodic* if its
> forward orbit $\{f_c^{[n]}(z) : n \in \mathbb{N}\}$ is finite.
>
> **Poonen's Conjecture** [Poo98, Conjecture 1] asserts that for every $c \in \mathbb{Q}$,
> $f_c$ has no rational periodic point of minimal period strictly greater than $3$.
> Rational periodic points of minimal periods $1$, $2$, and $3$ all occur (for example,
> $(c, z) = (0, 0)$, $(-1, 0)$, and $(-29/16, -1/4)$, respectively). Minimal periods $4$ and $5$
> were ruled out by Morton [Mor98] and Flynn–Poonen–Schaefer [FPS97], and period $6$ was ruled
> out conditionally on the Birch and Swinnerton-Dyer conjecture by Stoll [Sto08]; the general
> conjecture remains open.
>
> Poonen [Poo98, Theorem 3 & Corollary 1] also showed that Conjecture 1 implies that for every
> $c \in \mathbb{Q}$, $f_c$ has at most $8$ finite rational preperiodic points (i.e., at most $9$
> in $\mathbb{P}^1(\mathbb{Q})$ including $\infty$), with equality attained for instance at
> $c = -29/16$ and $c = -21/16$.
>
> *References:*
> - [Poo98] B. Poonen, *The classification of rational preperiodic points of quadratic
>   polynomials over $\mathbb{Q}$: a refined conjecture*, Math. Z. 228 (1998), 11–29.
>   <https://doi.org/10.1007/PL00004405>
> - [FPS97] E. V. Flynn, B. Poonen, and E. F. Schaefer, *Cycles of quadratic polynomials and
>   rational points on a genus-2 curve*, Duke Math. J. 90 (1997), 435–463.
> - [Mor98] P. Morton, *Arithmetic properties of periodic points of quadratic maps, II*,
>   Acta Arith. 87 (1998), 89–102.
> - [Sto08] M. Stoll, *Rational 6-cycles under iteration of quadratic polynomials*,
>   LMS J. Comput. Math. 11 (2008), 367–380.

*Quoted from [FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements and 1 API statement, counted here but not shown.

## `PoonenQuadraticPeriodicPoints.poonen_conjecture`

Open: stated without proof.

> **Poonen's Conjecture** [Poo98, Conjecture 1]:
> For every $c \in \mathbb{Q}$, the quadratic polynomial $f_c(z) = z^2 + c$ has no rational
> periodic point of minimal period strictly greater than $3$.
> (Recall that `Function.minimalPeriod` returns `0` for non-periodic points.)

```lean
theorem poonen_conjecture (c z : ℚ) :
    Function.minimalPeriod (quadMap c) z ≤ 3
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean#L72).

## `PoonenQuadraticPeriodicPoints.poonen_conjecture.variants.preperiodic_bound`

Open: stated without proof.

> **Poonen's Conjecture (Preperiodic Bound)** [Poo98, Corollary 1]:
> For every $c \in \mathbb{Q}$, the quadratic polynomial $f_c(z) = z^2 + c$ has at most $8$ finite
> rational preperiodic points (equivalently, at most $9$ rational preperiodic points in
> $\mathbb{P}^1(\mathbb{Q})$ including $\infty$).

```lean
theorem poonen_conjecture.variants.preperiodic_bound (c : ℚ) :
    {z : ℚ | IsPreperiodic c z}.encard ≤ 8
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean#L83).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PoonenQuadraticPeriodicPoints.lean)
- [https://doi.org/10.1007/PL00004405](https://doi.org/10.1007/PL00004405)
