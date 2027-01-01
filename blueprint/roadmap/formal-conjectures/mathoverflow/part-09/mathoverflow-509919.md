---
declaration: theorem
origin: cited
lean: Mathoverflow509919.mathoverflow_509919
statement: formalized
---

# Mathoverflow 509919

> For a positive integer $n$, let $d_1\lt d_2\lt \dots\lt d_{\tau(n)}$ be its positive divisors.
> For a fixed positive integer $k$, are there only finitely many positive integers $n$ with
> $k\le\tau(n)$ such that $n=d_1^2+\dots+d_k^2$?
>
> The answer is known to be positive for $k\in\{1,2,3,4,5,6\}$. For $k=11$, an example is
> $n=1860$.
>
> *References:*
> - [mathoverflow/509919](https://mathoverflow.net/questions/509919), asked by user
>   [*Lingling Tong*](https://mathoverflow.net/users/520102/lingling-tong).
> - [A185584](https://oeis.org/A185584)
> - [A185873](https://oeis.org/A185873)

*Quoted from [FormalConjectures/Mathoverflow/509919.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509919.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow509919.mathoverflow_509919`

Open: stated without proof.

> For every fixed positive integer $k$, are there only finitely many positive integers $n$
> with at least $k$ divisors that equal the sum of the squares of their $k$ smallest divisors?

```lean
theorem mathoverflow_509919 :
    ∀ k : ℕ, 0 < k →
      {n : ℕ | 0 < n ∧ k ≤ n.divisors.card ∧ n = sumSquaresSmallestDivisors k n}.Finite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509919.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509919.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509919.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509919.lean)
- [mathoverflow/509919](https://mathoverflow.net/questions/509919)
