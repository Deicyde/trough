---
declaration: theorem
origin: cited
lean: Mathoverflow418927.mathoverflow_418927
statement: formalized
---

# Mathoverflow 418927: Infinitely many integers whose totient divides their divisor sum

> Let $\varphi$ be Euler's totient function and let $\sigma(n)$ be the sum of the positive
> divisors of $n$. This file asks whether there are infinitely many positive integers $n$ such
> that $\varphi(n)$ divides $\sigma(n)$. The first such integers are
> $1, 2, 3, 6, 12, 14, 15, 30$.
>
> *References:*
> - [mathoverflow/418927](https://mathoverflow.net/questions/418927).
> - [OEIS A020492](https://oeis.org/A020492).
> - Asked by [*math110*](https://mathoverflow.net/users/38620/math110).

*Quoted from [FormalConjectures/Mathoverflow/418927.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418927.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow418927.mathoverflow_418927`

Open: stated without proof.

> Are there infinitely many positive integers $n$ such that $\varphi(n) \mid \sigma(n)$?

```lean
theorem mathoverflow_418927 :
    {n : ℕ | 0 < n ∧ Nat.totient n ∣ ArithmeticFunction.sigma 1 n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/418927.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418927.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/418927.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418927.lean)
- [mathoverflow/418927](https://mathoverflow.net/questions/418927)
