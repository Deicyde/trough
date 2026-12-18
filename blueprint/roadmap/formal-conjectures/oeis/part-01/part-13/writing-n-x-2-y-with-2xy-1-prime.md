---
declaration: theorem
origin: cited
lean: OeisA220272.conjecture, OeisA220272.conjecture.variants.exists, OeisA220272.conjecture.variants.le, OeisA220272.conjecture.variants.general, OeisA220272.conjecture.variants.two_mul_add_one
statement: formalized
---

# Writing $n = x^2 + y$ with $2xy - 1$ prime

> $a(n)$ is the number of ways to write $n = x^2 + y$ with $x, y > 0$ such that $2xy - 1$ is prime.
>
> *References:*
> - [A220272](https://oeis.org/A220272)
> - Zhi-Wei Sun, *Conjectures involving primes and quadratic forms*,
>   [arXiv:1211.1588](https://arxiv.org/abs/1211.1588)

*Quoted from [FormalConjectures/OEIS/220272.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open. It also has 5 test statements, counted here but not shown.

## `OeisA220272.conjecture`

Open: stated without proof.

> $a(n) > 0$ for all $n > 2$, i.e. every integer $n > 2$ can be written as $x^2 + y$ with
> $x, y > 0$ such that $2xy - 1$ is prime.
> This has been verified for $n$ up to $3 \cdot 10^9$.
> - Zhi-Wei Sun, Dec 09 2012

```lean
theorem conjecture (n : ℕ) (hn : 2 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/220272.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean#L64).

## `OeisA220272.conjecture.variants.exists`

Open: stated without proof.

> Every integer $n > 2$ can be written as $x^2 + y$ with $x, y > 0$ such that $2xy - 1$ is prime.
> This is `conjecture` stated without the counting function `a`.

```lean
theorem conjecture.variants.exists (n : ℕ) (hn : 2 < n) :
    ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ^ 2 + y = n ∧ (2 * x * y - 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/220272.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean#L72).

## `OeisA220272.conjecture.variants.le`

Open: stated without proof.

> A refinement: every integer $n > 2$ can be written as $x^2 + y$ with $0 < x \le y$ such that
> $2xy - 1$ is prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.le (n : ℕ) (hn : 2 < n) :
    ∃ x y : ℕ, 0 < x ∧ x ≤ y ∧ x ^ 2 + y = n ∧ (2 * x * y - 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/220272.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean#L82).

## `OeisA220272.conjecture.variants.general`

Open: stated without proof.

> For each positive integer $m$ and each $r \in \{1, -1\}$, every sufficiently large integer $n$
> can be written as $x^2 + y$ with $x, y > 0$ such that $mxy + r$ is prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.general (m : ℕ) (hm : 0 < m) (r : ℤ) (hr : r = 1 ∨ r = -1) :
    ∀ᶠ n in atTop, ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ^ 2 + y = n ∧
      Prime ((m * x * y : ℤ) + r)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/220272.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean#L92).

## `OeisA220272.conjecture.variants.two_mul_add_one`

Open: stated without proof.

> The case $(m, r) = (2, 1)$ of `conjecture.variants.general` with an explicit bound: every integer
> $n > 488$ can be written as $x^2 + y$ with $x, y > 0$ such that $2xy + 1$ is prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.two_mul_add_one (n : ℕ) (hn : 488 < n) :
    ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ^ 2 + y = n ∧ (2 * x * y + 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/220272.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/220272.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/220272.lean)
- [A220272](https://oeis.org/A220272)
