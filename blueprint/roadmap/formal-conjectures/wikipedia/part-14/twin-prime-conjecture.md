---
declaration: theorem
origin: cited
lean: TwinPrimes.twin_primes, TwinPrimes.twin_primes.variants.chen, TwinPrimes.twin_primes.variants.bounded_gaps
statement: formalized
---

# Twin prime conjecture

> *References:*
> - [Landau Problems Wikipedia Page](https://en.wikipedia.org/wiki/Landau%27s_problems#Twin_prime_conjecture)
> - [Twin Primes Conjecture Wikipedia Page](https://en.wikipedia.org/wiki/Twin_prime#Twin_prime_conjecture)

*Quoted from [FormalConjectures/Wikipedia/TwinPrimes.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TwinPrimes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements, counted here but not shown.

## `TwinPrimes.twin_primes`

Open: stated without proof.

> Are there infinitely many primes p such that p + 2 is prime?

```lean
theorem twin_primes :
    {p : ℕ | Prime p ∧ Prime (p + 2)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/TwinPrimes.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TwinPrimes.lean#L37).

## `TwinPrimes.twin_primes.variants.chen`

Solved: stated here without proof.

> Chen's Theorem II (Chen 1973): for a positive even $h$, infinitely many primes $p$ have $p + h$
> prime or a product of two primes. This is the case $h = 2$.
>
> [Ch73] Chen, J.-R., "On the representation of a larger even integer as the sum of a prime and
> the product of at most two primes", Sci. Sinica 16 (1973).

```lean
theorem twin_primes.variants.chen :
    {p : ℕ | Prime p ∧ (Prime (p + 2) ∨ ∃ q r : ℕ, Prime q ∧ Prime r ∧ p + 2 = q * r)}.Infinite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/TwinPrimes.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TwinPrimes.lean#L49).

## `TwinPrimes.twin_primes.variants.bounded_gaps`

Solved: stated here without proof.

> Polymath8b (2014): infinitely many primes have the next prime within 246, i.e.
> $\liminf_{n \to \infty} (p_{n+1} - p_n) \le 246$. Maynard's earlier bound by the same method was 600.
>
> [Ma15] Maynard, J., "Small gaps between primes", Ann. of Math. 181 (2015), 383-413.
> [Po14] Polymath, D.H.J., "Variants of the Selberg sieve, and bounded intervals containing many
> primes", Res. Math. Sci. 1 (2014).

```lean
theorem twin_primes.variants.bounded_gaps :
    {p : ℕ | Prime p ∧ ∃ q : ℕ, Prime q ∧ p < q ∧ q ≤ p + 246}.Infinite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/TwinPrimes.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TwinPrimes.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/TwinPrimes.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TwinPrimes.lean)
- [Landau Problems Wikipedia Page](https://en.wikipedia.org/wiki/Landau%27s_problems#Twin_prime_conjecture)
