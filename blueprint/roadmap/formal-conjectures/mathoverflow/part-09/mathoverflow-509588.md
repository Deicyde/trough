---
declaration: theorem
origin: cited
lean: Mathoverflow509588.mathoverflow_509588
statement: formalized
---

# Mathoverflow 509588

> Are there infinitely many positive integers $n$ such that the prime divisors of $n(n+1)$ are
> exactly the first $k$ primes, for some $k$? By Størmer's theorem, for every fixed $k$ there are
> only finitely many $n$ such that all prime divisors of $n(n+1)$ are among the first $k$ primes.
>
> *References:*
> - [mathoverflow/509588](https://mathoverflow.net/questions/509588), asked by user
>   [*Euro Vidal Sampaio*](https://mathoverflow.net/users/547394/euro-vidal-sampaio).
> - [A141399](https://oeis.org/A141399)

*Quoted from [FormalConjectures/Mathoverflow/509588.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509588.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow509588.mathoverflow_509588`

Open: stated without proof.

> Are there infinitely many positive integers $n$ for which the set of prime divisors of
> $n(n+1)$ is exactly the set of the first $k$ primes, for some $k$?

```lean
theorem mathoverflow_509588 :
    {n : ℕ | 0 < n ∧ ∃ k : ℕ,
      (n * (n + 1)).primeFactors = (Finset.range k).image (Nat.nth Nat.Prime)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509588.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509588.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509588.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509588.lean)
- [mathoverflow/509588](https://mathoverflow.net/questions/509588)
