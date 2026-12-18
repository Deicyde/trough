---
declaration: theorem
origin: cited
lean: Arxiv.«2406.03497».wolke_conjecture
statement: formalized
---

# Wolke's conjecture on the density of $\sigma(n)/n$

> Let $f(n) = \sigma(n)/n$. The values of $f$ are dense in $[1, \infty)$. Wolke proved in 1977
> that for every $a \ge 1$ and $\varepsilon > 0$ the inequality
> $|f(n) - a| \le n^{-(0.4 - \varepsilon)}$ has infinitely many solutions $n$, and conjectured that
> the exponent $0.4$ can be replaced by $1$.
>
> *Reference:* [Divisor Functions: Train-like Structure and Density Properties](https://arxiv.org/abs/2406.03497)
>
> **Divisor Functions: Train-like Structure and Density Properties**
> by *Evelina Dubovski*

*Quoted from [FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2406.03497».wolke_conjecture`

Open: stated without proof.

> **Wolke's conjecture**: for every real `a ≥ 1` and every `ε > 0`, the inequality
> `|σ(n) / n - a| ≤ n ^ (-(1 - ε))` has infinitely many solutions `n`.

```lean
theorem wolke_conjecture (a : ℝ) (ha : 1 ≤ a) (ε : ℝ) (hε : 0 < ε) :
    {n : ℕ | 0 < n ∧ |(σ 1 n : ℝ) / n - a| ≤ (n : ℝ) ^ (-(1 - ε))}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2406.03497/WolkeConjecture.lean)
- [Divisor Functions: Train-like Structure and Density Properties](https://arxiv.org/abs/2406.03497)
