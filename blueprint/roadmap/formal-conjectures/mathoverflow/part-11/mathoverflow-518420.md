---
declaration: theorem
origin: cited
lean: Mathoverflow518420.mathoverflow_518420
statement: formalized
---

# Mathoverflow 518420

> Let $p_n$ denote the $n$-th prime, with $p_1 = 2$, and let $P^+(m)$ denote the largest prime
> factor of $m > 1$. It is conjectured that $P^+(2^n p_n + 1) > p_n$ for every integer $n \geq 1$.
>
> *References:*
> - [mathoverflow/518420](https://mathoverflow.net/questions/518420), asked by user
>   [*MaximkaRpeka123*](https://mathoverflow.net/users/561042/maximkarpeka123).

*Quoted from [FormalConjectures/Mathoverflow/518420.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518420.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow518420.mathoverflow_518420`

Open: stated without proof.

> For every $n \geq 1$, the largest prime factor of $2^n p_n + 1$ is greater than $p_n$.

```lean
theorem mathoverflow_518420 :
    ∀ n : ℕ, 1 ≤ n →
      Nat.nth Nat.Prime (n - 1) <
        Nat.maxPrimeFac (2 ^ n * Nat.nth Nat.Prime (n - 1) + 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518420.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518420.lean#L37).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518420.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518420.lean)
- [mathoverflow/518420](https://mathoverflow.net/questions/518420)
