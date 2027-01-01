---
declaration: theorem
origin: cited
lean: Mathoverflow250504.mathoverflow_250504
statement: formalized
---

# Mathoverflow 250504: Sums of a palindrome and a prime

> Helfgott proved that every odd number greater than $5$ is the sum of three primes, and Cilleruelo,
> Luca, and Baxter proved that every positive integer is the sum of three palindromes.
>
> Is every integer greater than $1$ the sum of a prime and a nonnegative palindrome, that is, a
> number whose base-$10$ expansion reads the same forwards and backwards? One-digit numbers and $0$
> are counted as palindromes, so for instance $2 = 2 + 0$. The assertion has been checked up to
> $10^7$, and comments note that binary problems of this kind look intractable.
>
> *References:*
> - [mathoverflow/250504](https://mathoverflow.net/questions/250504).

*Quoted from [FormalConjectures/Mathoverflow/250504.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/250504.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow250504.mathoverflow_250504`

Open: stated without proof.

> Is every integer greater than $1$ the sum of a prime and a nonnegative base-$10$
> palindrome?

```lean
theorem mathoverflow_250504 :
    ∀ n : ℕ, 1 < n → ∃ p m : ℕ, p.Prime ∧ IsPalindrome m ∧ n = p + m
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/250504.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/250504.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/250504.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/250504.lean)
- [mathoverflow/250504](https://mathoverflow.net/questions/250504)
