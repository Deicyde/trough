---
declaration: theorem
origin: cited
lean: Mathoverflow501356.mathoverflow_501356, Mathoverflow501356.mathoverflow_501356.variants.asymptotic
statement: formalized
---

# Mathoverflow 501356: Sums of primes with square indices

> Let $p_m$ denote the $m$th prime, with $p_1=2$. Zhi-Wei Sun considered the sparse set
> $\{p_{n^2} : n\ge1\}$ and conjectured additive representations of all sufficiently large even
> and odd integers by elements of this set. He verified the conjectures below for $n\le250000$.
>
> *References:*
> - [mathoverflow/501356](https://mathoverflow.net/questions/501356).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/501356.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501356.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow501356.mathoverflow_501356`

Open: stated without proof.

> For every $n>3286$, $2n$ is a sum of four primes with positive square indices, and for every
> $n>3200$, $2n+1=p_{i^2}+p_{j^2}+p_{k^2}+2p_{m^2}$ for positive integers
> $i\ge j\ge k\ge m$.

```lean
theorem mathoverflow_501356 :
    (∀ n : ℕ, 3286 < n →
      ∃ i j k m : ℕ, 0 < i ∧ 0 < j ∧ 0 < k ∧ 0 < m ∧
        2 * n = squareIndexedPrime i + squareIndexedPrime j +
          squareIndexedPrime k + squareIndexedPrime m) ∧
    (∀ n : ℕ, 3200 < n →
      ∃ i j k m : ℕ, 0 < m ∧ m ≤ k ∧ k ≤ j ∧ j ≤ i ∧
        2 * n + 1 = squareIndexedPrime i + squareIndexedPrime j +
          squareIndexedPrime k + 2 * squareIndexedPrime m)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501356.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501356.lean#L45).

## `Mathoverflow501356.mathoverflow_501356.variants.asymptotic`

Open: stated without proof.

> Is every sufficiently large even number a sum of four primes with positive square indices,
> and every sufficiently large odd number a sum of five such primes, two of which are equal?

```lean
theorem mathoverflow_501356.variants.asymptotic :
    ∃ N : ℕ,
      (∀ n : ℕ, N < n →
        ∃ i j k m : ℕ, 0 < i ∧ 0 < j ∧ 0 < k ∧ 0 < m ∧
          2 * n = squareIndexedPrime i + squareIndexedPrime j +
            squareIndexedPrime k + squareIndexedPrime m) ∧
      (∀ n : ℕ, N < n →
        ∃ i j k m : ℕ, 0 < i ∧ 0 < j ∧ 0 < k ∧ 0 < m ∧
          2 * n + 1 = squareIndexedPrime i + squareIndexedPrime j +
            squareIndexedPrime k + 2 * squareIndexedPrime m)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501356.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501356.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/501356.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501356.lean)
- [mathoverflow/501356](https://mathoverflow.net/questions/501356)
