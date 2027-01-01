---
declaration: theorem
origin: cited
lean: Mathoverflow336569.mathoverflow_336569
statement: formalized
---

# Mathoverflow 336569: Zeroes of a Möbius sum weighted by greatest common divisors

> Let $\mu$ be the Möbius function. This file asks whether there are infinitely many positive
> integers $n$ for which $\sum_{r=1}^{n-1} \mu(r)\gcd(n,r) = 0$.
>
> *References:*
> - [mathoverflow/336569](https://mathoverflow.net/questions/336569).
> - Asked by [*Nilotpal Kanti Sinha*](https://mathoverflow.net/users/23388/nilotpal-kanti-sinha).

*Quoted from [FormalConjectures/Mathoverflow/336569.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/336569.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow336569.mathoverflow_336569`

Open: stated without proof.

> Are there infinitely many positive integers $n$ such that
> $\sum_{r=1}^{n-1} \mu(r)\gcd(n,r) = 0$?

```lean
theorem mathoverflow_336569 :
    {n : ℕ | 0 < n ∧
      ∑ r ∈ Finset.Ico 1 n,
        ArithmeticFunction.moebius r * (Nat.gcd n r : ℤ) = 0}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/336569.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/336569.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/336569.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/336569.lean)
- [mathoverflow/336569](https://mathoverflow.net/questions/336569)
