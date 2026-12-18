---
declaration: theorem
origin: cited
lean: OeisA219864.conjecture, OeisA219864.conjecture.variants.exists, OeisA219864.conjecture.variants.general, OeisA219864.conjecture.variants.one_and_seven, OeisA219864.conjecture.variants.even
statement: formalized
---

# Writing $n = p + q$ with $p$ and $2pq + 1$ prime

> $a(n)$ is the number of ways to write $n = p + q$ with $p$ and $2pq + 1$ both prime.
> Here $q$ need not be prime.
>
> *References:*
> - [A219864](https://oeis.org/A219864)
> - Zhi-Wei Sun, *Conjectures involving primes and quadratic forms*,
>   [arXiv:1211.1588](https://arxiv.org/abs/1211.1588)

*Quoted from [FormalConjectures/OEIS/219864.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open. It also has 5 test statements, counted here but not shown.

## `OeisA219864.conjecture`

Open: stated without proof.

> $a(n) > 0$ for all $n > 7$, i.e. every integer $n > 7$ can be written as $p + q$ with
> $p$ and $2pq + 1$ both prime.
> This has been verified for $n$ up to $3 \cdot 10^8$.
> - Zhi-Wei Sun, Nov 30 2012

```lean
theorem conjecture (n : ℕ) (hn : 7 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219864.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean#L65).

## `OeisA219864.conjecture.variants.exists`

Open: stated without proof.

> Every integer $n > 7$ can be written as $p + q$ with $p$ and $2pq + 1$ both prime.
> This is `conjecture` stated without the counting function `a`.

```lean
theorem conjecture.variants.exists (n : ℕ) (hn : 7 < n) :
    ∃ p q : ℕ, p.Prime ∧ p + q = n ∧ (2 * p * q + 1).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219864.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean#L73).

## `OeisA219864.conjecture.variants.general`

Open: stated without proof.

> For each odd integer $m$ with $m \not\equiv 5 \pmod 6$, every sufficiently large integer $n$ can be
> written as $p + q$ with $q > 0$ such that $p$ and $2pq + m$ are both prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.general (m : ℤ) (hm : Odd m) (hm6 : m % 6 ≠ 5) :
    ∀ᶠ n in atTop, ∃ p q : ℕ, p.Prime ∧ 0 < q ∧ p + q = n ∧ Prime (2 * p * q + m : ℤ)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219864.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean#L83).

## `OeisA219864.conjecture.variants.one_and_seven`

Open: stated without proof.

> Every integer $n > 4190$ can be written as $p + q$ with $p$, $2pq + 1$ and $2pq + 7$ all prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.one_and_seven (n : ℕ) (hn : 4190 < n) :
    ∃ p q : ℕ, p.Prime ∧ p + q = n ∧ (2 * p * q + 1).Prime ∧ (2 * p * q + 7).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219864.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean#L92).

## `OeisA219864.conjecture.variants.even`

Open: stated without proof.

> Every even integer $n > 1558$ can be written as $p + q$ with $p$, $q$ and $2pq + 3$ all prime.
> - Zhi-Wei Sun

```lean
theorem conjecture.variants.even (n : ℕ) (hn : 1558 < n) (he : Even n) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n ∧ (2 * p * q + 3).Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/219864.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/219864.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/219864.lean)
- [A219864](https://oeis.org/A219864)
