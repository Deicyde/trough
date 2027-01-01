---
declaration: theorem
origin: cited
lean: Mathoverflow516368.mathoverflow_516368
statement: formalized
---

# Mathoverflow 516368: A digit-sum strengthening of the upper Oppermann inequality

> For $n\ge 1$, let $P(n)$ be the smallest prime strictly greater than $n^2$, and let $s_2(n)$ be
> the number of $1$'s in the binary expansion of $n$. The source asks about the inequality
> $P(n)\lt n^2+n-s_2(n)$ for $n\ge 10$, which is equivalent to $P(n)-n^2\lt \nu_2(n!)$.
> Since $s_2(n)\ge 1$, it implies the upper half of Oppermann's conjecture.
> The source reports no counterexample for $10\le n\le 10^7$.
>
> *References:*
> - [mathoverflow/516368](https://mathoverflow.net/questions/516368).
> - Asked by [*Emmanuel Jorge Lorente Ginarte*](https://mathoverflow.net/users/601635).

*Quoted from [FormalConjectures/Mathoverflow/516368.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516368.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516368.mathoverflow_516368`

Open: stated without proof.

> For every $n\ge 10$, the smallest prime greater than $n^2$ is less than
> $n^2+n-s_2(n)$, where $s_2(n)$ is the binary digit sum of $n$.

```lean
theorem mathoverflow_516368 :
    ∀ n : ℕ, 10 ≤ n → P n + (Nat.digits 2 n).sum < n ^ 2 + n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516368.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516368.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516368.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516368.lean)
- [mathoverflow/516368](https://mathoverflow.net/questions/516368)
