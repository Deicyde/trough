---
declaration: theorem
origin: cited
lean: PerrinPrime.infinite_perrin_primes, PerrinPrime.infinite_perrin_primes.variant
statement: formalized
---

# Perrin primes

> The *Perrin sequence* is defined by $P(0) = 3$, $P(1) = 0$, $P(2) = 2$ and
> $P(n) = P(n-2) + P(n-3)$ for $n \ge 3$. It begins
> $3, 0, 2, 3, 2, 5, 5, 7, 10, 12, 17, 22, 29, 39, 51, 68, 90, 119, 158, 209, 277, \dots$
>
> A *Perrin prime* is a Perrin number that is prime. The first few are
> $2, 3, 5, 7, 17, 29, 277, 367, 853, 14197, 43721$, arising at indices
> $0, 2, 3, 4, 5, 6, 7, 10, 12, 20, 21, 24, 34, 38, \dots$. As for the Fibonacci primes, it is not
> known whether there are infinitely many Perrin primes.
>
> (Perrin primes should not be confused with *Perrin pseudoprimes*, composite numbers $n$ that
> divide $P(n)$; the latter are a separate topic.)
>
> *References:*
> - [Wikipedia, Perrin number](https://en.wikipedia.org/wiki/Perrin_number)
> - [Wolfram MathWorld, Perrin Prime](https://mathworld.wolfram.com/PerrinPrime.html)
> - [Wolfram MathWorld, Integer Sequence Primes](https://mathworld.wolfram.com/IntegerSequencePrimes.html)
> - [OEIS A001608](https://oeis.org/A001608)
> - [OEIS A074788](https://oeis.org/A074788)
> - [OEIS A112881](https://oeis.org/A112881)

*Quoted from [FormalConjectures/Wikipedia/PerrinPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PerrinPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 20 test statements and 3 API statements, counted here but not shown.

## `PerrinPrime.infinite_perrin_primes`

Open: stated without proof.

> **Perrin prime problem.** Are there infinitely many Perrin primes?

```lean
theorem infinite_perrin_primes : {p : ℕ | IsPerrinPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PerrinPrime.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PerrinPrime.lean#L62).

## `PerrinPrime.infinite_perrin_primes.variant`

Open: stated without proof.

> The Perrin prime problem, phrased in terms of indices: are there infinitely many $n$ such that
> $P(n)$ is prime?

```lean
theorem infinite_perrin_primes.variant : {n : ℕ | (perrin n).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PerrinPrime.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PerrinPrime.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PerrinPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PerrinPrime.lean)
- [Wikipedia, Perrin number](https://en.wikipedia.org/wiki/Perrin_number)
