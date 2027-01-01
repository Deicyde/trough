---
declaration: theorem
origin: cited
lean: MotzkinPrime.infinite_motzkin_primes, MotzkinPrime.infinite_motzkin_primes.variant
statement: formalized
---

# Motzkin primes

> The *Motzkin numbers* $M_n$ count the ways of drawing any number of non-intersecting chords
> between $n$ labelled points on a circle. They are given by
>
> $$M_n = \sum_{k=0}^{\lfloor n/2 \rfloor} \binom{n}{2k} C_k,$$
>
> where $C_k$ is the $k$-th Catalan number, and begin
> $1, 1, 2, 4, 9, 21, 51, 127, 323, 835, \dots$
>
> A *Motzkin prime* is a Motzkin number that is prime. Four Motzkin primes are known:
> $2, 127, 15511, 953467954114363$, and no further index below $2 \cdot 10^7$ gives a prime.
> Batalov noted that the sequence of Motzkin primes may well be finite, since for large $n$ the
> Motzkin numbers tend to have small prime factors. It is an open question whether there are
> infinitely many Motzkin primes.
>
> *References:*
> - [Wikipedia, Motzkin number](https://en.wikipedia.org/wiki/Motzkin_number#Properties)
> - [OEIS A092832](https://oeis.org/A092832)
> - [OEIS A092831](https://oeis.org/A092831)
> - [OEIS A001006](https://oeis.org/A001006)

*Quoted from [FormalConjectures/Wikipedia/MotzkinPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MotzkinPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 17 test statements and 4 API statements, counted here but not shown.

## `MotzkinPrime.infinite_motzkin_primes`

Open: stated without proof.

> **Motzkin prime problem.** Are there infinitely many Motzkin primes?

```lean
theorem infinite_motzkin_primes : {p : ℕ | IsMotzkinPrime p}.Infinite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MotzkinPrime.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MotzkinPrime.lean#L59).

## `MotzkinPrime.infinite_motzkin_primes.variant`

Open: stated without proof.

> The Motzkin prime problem, phrased in terms of indices: are there infinitely many $n$ such that
> $M_n$ is prime?

```lean
theorem infinite_motzkin_primes.variant : {n : ℕ | (motzkin n).Prime}.Infinite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MotzkinPrime.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MotzkinPrime.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MotzkinPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MotzkinPrime.lean)
- [Wikipedia, Motzkin number](https://en.wikipedia.org/wiki/Motzkin_number#Properties)
