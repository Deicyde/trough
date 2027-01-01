---
declaration: theorem
origin: cited
lean: OeisA219842.conjecture, OeisA219842.conjecture.variants.exists, OeisA219842.conjecture.variants.twin, OeisA219842.conjecture.variants.general
statement: formalized
---

# Writing $n = x + y$ with $2xy + 1$ prime

> $a(n)$ is the number of ways to write $n = x + y$ with $0 < x \le y$ such that $2xy + 1$ is prime.
>
> *References:*
> - [A219842](https://oeis.org/A219842)

*Quoted from [FormalConjectures/OEIS/219842.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 open. It also has 5 test statements, counted here but not shown.

## `OeisA219842.conjecture`

Open: stated without proof.

> $a(n) > 0$ for all $n > 1$, i.e. every integer $n > 1$ can be written as $x + y$ with
> $0 < x \le y$ such that $2xy + 1$ is prime.
> This has been verified for $n$ up to $10^8$.
> - Zhi-Wei Sun, Nov 29 2012

```lean
theorem conjecture (n : ℕ) (hn : 1 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219842.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean#L63).

## `OeisA219842.conjecture.variants.exists`

Open: stated without proof.

> Every integer $n > 1$ can be written as $x + y$ with $0 < x \le y$ such that $2xy + 1$ is prime.
> This is `conjecture` stated without the counting function `a`.

```lean
theorem conjecture.variants.exists (n : ℕ) (hn : 1 < n) :
    ∃ x y : ℕ, 0 < x ∧ x ≤ y ∧ x + y = n ∧ (2 * x * y + 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219842.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean#L71).

## `OeisA219842.conjecture.variants.twin`

Open: stated without proof.

> Every integer $n > 357$ can be written as $x + y$ with $x, y > 0$ such that $2xy - 1$ and
> $2xy + 1$ are twin primes. This implies the twin prime conjecture.
> - Zhi-Wei Sun, Nov 29 2012

```lean
theorem conjecture.variants.twin (n : ℕ) (hn : 357 < n) :
    ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧ (2 * x * y - 1).Prime ∧ (2 * x * y + 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219842.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean#L81).

## `OeisA219842.conjecture.variants.general`

Open: stated without proof.

> For each positive odd integer $m$, every sufficiently large integer $n$ can be written as $x + y$
> with $x, y > 0$ such that $2xy + m$ and $2xy - m$ are both prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.general (m : ℕ) (hm : Odd m) :
    ∀ᶠ n in atTop, ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      (2 * x * y + m).Prime ∧ (2 * x * y - m).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219842.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/219842.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/219842.lean)
- [A219842](https://oeis.org/A219842)
