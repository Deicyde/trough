---
declaration: theorem
origin: cited
lean: Mathoverflow245115.mathoverflow_245115
statement: formalized
---

# Mathoverflow 245115: Mersenne numbers with small Carmichael function

> Let $\lambda$ be the Carmichael function. This file asks whether
> $\lambda(2^n-1)=2^{o(n)}$ along an infinite set of positive integers $n$. Equivalently, there
> is an infinite set $A$ of positive integers such that, for every $\varepsilon>0$,
> $\lambda(2^n-1)\le 2^{\varepsilon n}$ for all sufficiently large $n\in A$.
>
> *References:*
> - [mathoverflow/245115](https://mathoverflow.net/questions/245115).
> - [Wikipedia, Carmichael function](https://en.wikipedia.org/wiki/Carmichael_function).
> - Asked by *user40023*.

*Quoted from [FormalConjectures/Mathoverflow/245115.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/245115.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow245115.mathoverflow_245115`

Open: stated without proof.

> Is there an infinite set of positive integers $n$ along which the Carmichael function
> satisfies $\lambda(2^n-1)=2^{o(n)}$?

```lean
theorem mathoverflow_245115 :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ n ∈ A, 0 < n) ∧
      ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ∈ A, N ≤ n →
        (ArithmeticFunction.carmichael (2 ^ n - 1) : ℝ) ≤ (2 : ℝ) ^ (ε * (n : ℝ))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/245115.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/245115.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/245115.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/245115.lean)
- [mathoverflow/245115](https://mathoverflow.net/questions/245115)
