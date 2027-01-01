---
declaration: theorem
origin: cited
lean: Mathoverflow501247.mathoverflow_501247, Mathoverflow501247.mathoverflow_501247.variants.infinite
statement: formalized
---

# Mathoverflow 501247

> Let $p_n$ denote the $n$th prime, with $p_1=2$. Zhi-Wei Sun conjectures that
>
> $$\{p_{2^m+1}-p_{2^m}:m\in\mathbb{Z}^+\}=\{2n:n\in\mathbb{Z}^+\}.$$
>
> In other words, every positive even integer occurs as the gap between consecutive primes at an
> index that is a power of $2$. A stronger conjecture is that every positive even integer occurs
> for infinitely many such indices.
>
> *References:*
> - [mathoverflow/501247](https://mathoverflow.net/questions/501247), asked by user
>   [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/501247.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501247.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow501247.mathoverflow_501247`

Open: stated without proof.

> Every positive even integer is equal to $p_{2^m+1}-p_{2^m}$ for some positive integer $m$.

```lean
theorem mathoverflow_501247 :
    {g : ℕ | ∃ m : ℕ, 0 < m ∧ gap m = g} = {g : ℕ | ∃ n : ℕ, 0 < n ∧ g = 2 * n}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501247.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501247.lean#L45).

## `Mathoverflow501247.mathoverflow_501247.variants.infinite`

Open: stated without proof.

> Every positive even integer occurs as $p_{2^m+1}-p_{2^m}$ for infinitely many positive
> integers $m$.

```lean
theorem mathoverflow_501247.variants.infinite (n : ℕ) (hn : 0 < n) :
    {m : ℕ | 0 < m ∧ gap m = 2 * n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501247.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501247.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/501247.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501247.lean)
- [mathoverflow/501247](https://mathoverflow.net/questions/501247)
