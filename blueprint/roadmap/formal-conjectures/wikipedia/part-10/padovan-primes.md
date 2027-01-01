---
declaration: theorem
origin: cited
lean: PadovanPrime.infinite_padovan_primes, PadovanPrime.infinite_padovan_primes.variant
statement: formalized
---

# Padovan primes

> The *Padovan sequence* is defined by $P(0) = P(1) = P(2) = 1$ and
> $P(n) = P(n-2) + P(n-3)$ for $n \ge 3$. It begins
> $1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21, 28, 37, 49, 65, 86, 114, 151, \dots$
>
> A *Padovan prime* is a Padovan number that is prime. The first few are
> $2, 3, 5, 7, 37, 151, 3329, 23833$, arising at indices
> $3, 4, 5, 7, 8, 14, 19, 30, 37, \dots$. As for the Fibonacci primes, it is not known whether
> there are infinitely many Padovan primes.
>
> *References:*
> - [Wikipedia, Padovan sequence](https://en.wikipedia.org/wiki/Padovan_sequence)
> - [Wolfram MathWorld, Padovan Prime](https://mathworld.wolfram.com/PadovanPrime.html)
> - [OEIS A000931](https://oeis.org/A000931)
> - [OEIS A100891](https://oeis.org/A100891)
> - [OEIS A112882](https://oeis.org/A112882)

*Quoted from [FormalConjectures/Wikipedia/PadovanPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PadovanPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 16 test statements and 4 API statements, counted here but not shown.

## `PadovanPrime.infinite_padovan_primes`

Open: stated without proof.

> **Padovan prime problem.** Are there infinitely many Padovan primes?

```lean
theorem infinite_padovan_primes : {p : ℕ | IsPadovanPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PadovanPrime.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PadovanPrime.lean#L58).

## `PadovanPrime.infinite_padovan_primes.variant`

Open: stated without proof.

> The Padovan prime problem, phrased in terms of indices: are there infinitely many $n$ such that
> $P(n)$ is prime?

```lean
theorem infinite_padovan_primes.variant : {n : ℕ | (padovan n).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PadovanPrime.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PadovanPrime.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PadovanPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PadovanPrime.lean)
- [Wikipedia, Padovan sequence](https://en.wikipedia.org/wiki/Padovan_sequence)
