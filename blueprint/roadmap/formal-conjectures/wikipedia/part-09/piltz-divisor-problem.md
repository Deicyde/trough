---
declaration: theorem
origin: cited
lean: PiltzDivisorProblem.piltz_divisor_problem
statement: formalized
---

# Piltz divisor problem

> *References:*
> - [Wikipedia: Divisor summatory function](https://en.wikipedia.org/wiki/Divisor_summatory_function#Piltz_divisor_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
>
> Let $d_k(n)$ be the number of ways to write $n$ as an ordered product of $k$ positive integers, and
> let $D_k(x) = \sum_{n \le x} d_k(n)$. Then $D_k(x) = x P_k(\log x) + \Delta_k(x)$, where
> $x P_k(\log x)$ is the residue at $s = 1$ of $\zeta(s)^k x^s / s$ (a polynomial of degree $k - 1$
> in $\log x$, multiplied by $x$). The **Piltz divisor problem** asks for the smallest exponent
> $\alpha_k$ such that $\Delta_k(x) = O(x^{\alpha_k + \varepsilon})$ for every $\varepsilon > 0$.
> Titchmarsh conjectured that $\alpha_k = \frac{k-1}{2k}$ for every $k \ge 2$. The case $k = 2$ is
> the Dirichlet divisor problem (`DirichletDivisorProblem.dirichlet_divisor_problem`).

*Quoted from [FormalConjectures/Wikipedia/PiltzDivisorProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/PiltzDivisorProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements, counted here but not shown.

## `PiltzDivisorProblem.piltz_divisor_problem`

Open: stated without proof.

> **Piltz divisor problem (Titchmarsh's conjecture).** For every $k \ge 2$ and every
> $\varepsilon > 0$, $\Delta_k(x) = O\left(x^{\frac{k-1}{2k} + \varepsilon}\right)$.

```lean
theorem piltz_divisor_problem (k : ℕ) (hk : 2 ≤ k) :
    ∀ ε > (0 : ℝ),
      piltzError k =O[atTop] fun x => x ^ (((k : ℝ) - 1) / (2 * k) + ε)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PiltzDivisorProblem.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/PiltzDivisorProblem.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PiltzDivisorProblem.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/PiltzDivisorProblem.lean)
- [Wikipedia: Divisor summatory function](https://en.wikipedia.org/wiki/Divisor_summatory_function#Piltz_divisor_problem)
