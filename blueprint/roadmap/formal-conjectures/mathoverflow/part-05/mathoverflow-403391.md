---
declaration: theorem
origin: cited
lean: Mathoverflow403391.mathoverflow_403391
statement: formalized
---

# Mathoverflow 403391

> A twin Mersenne exponent pair is a pair of twin primes $(p, p+2)$ such that both
> $2^p - 1$ and $2^{p+2} - 1$ are prime. Such a pair is isolated if neither of the adjacent pairs
> $(p-2, p)$ and $(p+2, p+4)$ is a twin Mersenne exponent pair. It is conjectured that $(17,19)$
> is the largest twin Mersenne exponent pair and the only isolated one.
>
> *References:*
> - [mathoverflow/403391](https://mathoverflow.net/questions/403391), asked by user
>   [*Liang Li*](https://mathoverflow.net/users/361853/liang-li).

*Quoted from [FormalConjectures/Mathoverflow/403391.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/403391.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow403391.mathoverflow_403391`

Open: stated without proof.

> The pair $(17,19)$ is the largest twin Mersenne exponent pair and the only isolated one.

```lean
theorem mathoverflow_403391 :
    (∀ p : ℕ, IsTwinMersenneExponentPair p → p ≤ 17) ∧
      ∀ p : ℕ, IsIsolated p ↔ p = 17
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/403391.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/403391.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/403391.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/403391.lean)
- [mathoverflow/403391](https://mathoverflow.net/questions/403391)
