---
declaration: theorem
origin: cited
lean: Mathoverflow135608.mathoverflow_135608
statement: formalized
---

# Mathoverflow 135608

> Euler's conjecture: for every positive integer $n$, the number $8n + 3$ can be written as
> $(2k - 1)^2 + 2p$, where $k$ is a positive integer and $p$ is a prime.
>
> *References:*
> - [mathoverflow/135608](https://mathoverflow.net/questions/135608), asked by user
>   [*Ziang Chen*](https://mathoverflow.net/users/36421/ziang-chen).

*Quoted from [FormalConjectures/Mathoverflow/135608.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/135608.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow135608.mathoverflow_135608`

Open: stated without proof.

> Euler's conjecture: every number $8n + 3$ with $n \ge 1$ is the sum of the square of a
> positive odd integer and twice a prime.

```lean
theorem mathoverflow_135608 (n : ℕ) (hn : 0 < n) :
    ∃ k p : ℕ, 0 < k ∧ p.Prime ∧ 8 * n + 3 = (2 * k - 1) ^ 2 + 2 * p
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/135608.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/135608.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/135608.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/135608.lean)
- [mathoverflow/135608](https://mathoverflow.net/questions/135608)
