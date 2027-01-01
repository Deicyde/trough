---
declaration: theorem
origin: cited
lean: Mathoverflow515573.mathoverflow_515573
statement: formalized
---

# Mathoverflow 515573

> Let $\varphi$ be Euler's totient function. Is every sufficiently large positive integer $N$
> the sum of two distinct positive integers $a$ and $b$ with $\varphi(a)=\varphi(b)$?
>
> *References:*
> - [mathoverflow/515573](https://mathoverflow.net/questions/515573), asked by user
>   [*tianyi_ye*](https://mathoverflow.net/users/600188/tianyi-ye).

*Quoted from [FormalConjectures/Mathoverflow/515573.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515573.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow515573.mathoverflow_515573`

Open: stated without proof.

> Does there exist $N_0$ such that every $N\ge N_0$ is the sum of two distinct positive
> integers with the same Euler totient?

```lean
theorem mathoverflow_515573 :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N : ℕ, N₀ ≤ N →
      ∃ a b : ℕ, 0 < a ∧ a < b ∧ a + b = N ∧ Nat.totient a = Nat.totient b
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515573.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515573.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515573.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515573.lean)
- [mathoverflow/515573](https://mathoverflow.net/questions/515573)
