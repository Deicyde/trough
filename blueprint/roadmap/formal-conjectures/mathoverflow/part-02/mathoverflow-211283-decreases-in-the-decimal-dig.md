---
declaration: theorem
origin: cited
lean: Mathoverflow211283.mathoverflow_211283
statement: formalized
---

# Mathoverflow 211283: Decreases in the decimal digit sums of successive powers

> Let $S(m)$ denote the sum of the decimal digits of $m$. This file asks whether, for every
> integer $n\ge 2$ that is not a power of $10$, the inequality $S(n^k)>S(n^{k+1})$ holds for
> infinitely many natural numbers $k$.
>
> *References:*
> - [mathoverflow/211283](https://mathoverflow.net/questions/211283).
> - Asked by [*Alessandro Codenotti*](https://mathoverflow.net/users/49381/alessandro-codenotti).

*Quoted from [FormalConjectures/Mathoverflow/211283.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/211283.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow211283.mathoverflow_211283`

Open: stated without proof.

> For every integer $n\ge 2$ that is not a power of $10$, does the decimal digit sum of
> $n^k$ strictly decrease from $k$ to $k+1$ for infinitely many $k$?

```lean
theorem mathoverflow_211283 :
    ∀ n : ℕ, 2 ≤ n → (¬ ∃ j : ℕ, n = 10 ^ j) →
      {k : ℕ | (Nat.digits 10 (n ^ k)).sum > (Nat.digits 10 (n ^ (k + 1))).sum}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/211283.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/211283.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/211283.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/211283.lean)
- [mathoverflow/211283](https://mathoverflow.net/questions/211283)
