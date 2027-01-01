---
declaration: theorem
origin: cited
lean: CompositeMersenneNumbers.infinitely_many_composite_mersenne_prime_exponent
statement: formalized
---

# Infinitely many composite Mersenne numbers with prime exponent

> A Mersenne number is $M_n = 2^n - 1$. If $M_n$ is prime then $n$ is prime, so the interesting
> exponents are primes. It is not known whether infinitely many $M_p$ with $p$ prime are composite.
> This would follow from widely believed conjectures, for example from the infinitude of Sophie
> Germain primes $p > 3$ congruent to $3 \pmod 4$: for such a prime, the prime $2p + 1$ divides
> $M_p$ and $M_p$ is composite.
>
> The file `Wikipedia/Mersenne.lean` states that there are infinitely many Mersenne primes. This
> file states the separate question about composite values; both statements may be true.
>
> *References:*
> - [Wikipedia: Mersenne prime](https://en.wikipedia.org/wiki/Mersenne_prime)

*Quoted from [FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `CompositeMersenneNumbers.infinitely_many_composite_mersenne_prime_exponent`

Open: stated without proof.

> Are there infinitely many primes $p$ such that $M_p = 2^p - 1$ is composite?

```lean
theorem infinitely_many_composite_mersenne_prime_exponent :
    {p : ℕ | p.Prime ∧ ¬ (mersenne p).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CompositeMersenneNumbers.lean)
- [Wikipedia: Mersenne prime](https://en.wikipedia.org/wiki/Mersenne_prime)
