---
declaration: theorem
origin: cited
lean: Mathoverflow393461.mathoverflow_393461
statement: formalized
---

# Mathoverflow 393461: Highly composite numbers and record aliquot sums

> A positive integer $n$ is highly composite if it has more divisors than every smaller positive
> integer. The aliquot sum of $n$ is the sum of its positive divisors other than $n$ itself.
> This file asks whether every highly composite number has a strictly greater aliquot sum than
> every smaller positive integer.
>
> *References:*
> - [mathoverflow/393461](https://mathoverflow.net/questions/393461).
> - [OEIS A002182](https://oeis.org/A002182).
> - [OEIS A034090](https://oeis.org/A034090).
> - Asked by [*Nandakumar R*](https://mathoverflow.net/users/142600/nandakumar-r).

*Quoted from [FormalConjectures/Mathoverflow/393461.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/393461.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow393461.mathoverflow_393461`

Open: stated without proof.

> Does every highly composite number have a strictly greater aliquot sum than every smaller
> positive integer?

```lean
theorem mathoverflow_393461 :
    ∀ n : ℕ, IsHighlyComposite n →
      ∀ m : ℕ, 0 < m → m < n → aliquotSum m < aliquotSum n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/393461.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/393461.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/393461.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/393461.lean)
- [mathoverflow/393461](https://mathoverflow.net/questions/393461)
