---
declaration: theorem
origin: cited
lean: Mathoverflow503999.mathoverflow_503999
statement: formalized
---

# Mathoverflow 503999: Palindromic products of consecutive primes

> The products $7 \cdot 11 \cdot 13 = 1001$, $5 \cdot 7 \cdot 11 \cdot 13 = 5005$, and
> $7 \cdot 11 \cdot 13 \cdot 17 \cdot 19 = 323323$ are decimal palindromes. The conjecture is that
> these are the only decimal palindromes that are products of three or more consecutive primes.
>
> *References:*
> - [mathoverflow/503999](https://mathoverflow.net/questions/503999).
> - [OEIS A169829](https://oeis.org/A169829).
> - Asked by [*Gol Den Goi*](https://mathoverflow.net/users/578791/gol-den-goi).

*Quoted from [FormalConjectures/Mathoverflow/503999.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503999.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow503999.mathoverflow_503999`

Open: stated without proof.

> The only decimal palindromes that are products of $k \ge 3$ consecutive primes are
> $1001$, $5005$, and $323323$.

```lean
theorem mathoverflow_503999 :
    ∀ n k : ℕ, 3 ≤ k →
      (Nat.digits 10 (consecutivePrimeProduct n k)).reverse =
        Nat.digits 10 (consecutivePrimeProduct n k) →
      consecutivePrimeProduct n k = 1001 ∨ consecutivePrimeProduct n k = 5005 ∨
        consecutivePrimeProduct n k = 323323
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/503999.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503999.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/503999.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503999.lean)
- [mathoverflow/503999](https://mathoverflow.net/questions/503999)
