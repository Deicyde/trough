---
declaration: theorem
origin: cited
lean: PiPrime.infinitely_many_pi_primes
statement: formalized
---

# Pi primes

> A **pi prime** is a prime number formed by the initial digits of the decimal expansion of $\pi$.
> Writing $\pi_n$ for the integer formed by the first $n$ digits of $\pi$, so that
> $\pi_1 = 3$, $\pi_2 = 31$, $\pi_3 = 314$, and so on, the number $\pi_n$ is a pi prime when it is
> prime. Since $\pi = 3.14159265\ldots$, one has $\pi_n = \lfloor \pi \cdot 10^{n-1} \rfloor$.
>
> The known pi primes are $\pi_1 = 3$, $\pi_2 = 31$, $\pi_6 = 314159$, $\pi_{38}$ and
> $\pi_{16208}$ (`OEIS A005042`). The next candidates, with $47577$, $78073$ and $613373$ digits,
> are only known to be probable primes. A heuristic argument suggests that there are infinitely many
> pi primes, but this is not known.
>
> *References:*
> - [Wikipedia, Pi prime](https://en.wikipedia.org/wiki/Pi_prime)
> - [OEIS A005042](https://oeis.org/A005042)
> - [OEIS A060421](https://oeis.org/A060421)
> - [Wolfram MathWorld, Pi-Prime](https://mathworld.wolfram.com/Pi-Prime.html)

*Quoted from [FormalConjectures/Wikipedia/PiPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PiPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements, counted here but not shown.

## `PiPrime.infinitely_many_pi_primes`

Open: stated without proof.

> **Infinitely many pi primes.** Are there infinitely many $n$ such that the integer formed by the
> first $n$ digits of $\pi$ is prime? A heuristic argument suggests that the answer is yes.

```lean
theorem infinitely_many_pi_primes : {n : ℕ | IsPiPrimeIndex n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PiPrime.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PiPrime.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PiPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PiPrime.lean)
- [Wikipedia, Pi prime](https://en.wikipedia.org/wiki/Pi_prime)
