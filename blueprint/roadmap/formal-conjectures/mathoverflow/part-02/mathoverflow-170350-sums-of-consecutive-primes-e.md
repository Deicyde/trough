---
declaration: theorem
origin: cited
lean: Mathoverflow170350.mathoverflow_170350
statement: formalized
---

# Mathoverflow 170350: Sums of consecutive primes equal to the product of the endpoints

> This file asks whether there are infinitely many pairs of primes $p < q$ such that the sum of
> all primes from $p$ to $q$ equals $p q$. Examples include $(2,5)$, $(3,13)$, and $(5,31)$.
>
> *References:*
> - [mathoverflow/170350](https://mathoverflow.net/questions/170350).
> - Asked by [*Shivam Patel*](https://mathoverflow.net/users/40992/shivam-patel).

*Quoted from [FormalConjectures/Mathoverflow/170350.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/170350.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow170350.mathoverflow_170350`

Open: stated without proof.

> Are there infinitely many pairs of primes $p < q$ such that the sum of all primes from
> $p$ to $q$ equals $p q$?

```lean
theorem mathoverflow_170350 :
    {pq : ℕ × ℕ | IsGoodPair pq.1 pq.2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/170350.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/170350.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/170350.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/170350.lean)
- [mathoverflow/170350](https://mathoverflow.net/questions/170350)
