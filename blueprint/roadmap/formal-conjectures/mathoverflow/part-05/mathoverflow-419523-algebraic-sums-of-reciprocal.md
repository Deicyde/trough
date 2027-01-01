---
declaration: theorem
origin: cited
lean: Mathoverflow419523.mathoverflow_419523
statement: formalized
---

# Mathoverflow 419523: Algebraic sums of reciprocals of factorials

> For $A \subseteq \mathbb{N}$, let $x_A = \sum_{n \in A} 1/n!$. If $A$ is infinite, then
> $x_A$ is irrational.
>
> Is there an infinite set $A \subseteq \mathbb{N}$ for which $x_A$ is algebraic?
>
> It is expected that the answer is no, but the known transcendence criteria that depend only
> on the decay of the summands require faster growth than $n!$.
>
> *References:*
> - [mathoverflow/419523](https://mathoverflow.net/questions/419523).

*Quoted from [FormalConjectures/Mathoverflow/419523.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419523.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow419523.mathoverflow_419523`

Open: stated without proof.

> Is there an infinite set $A \subseteq \mathbb{N}$ such that $\sum_{n \in A} 1/n!$ is
> algebraic?

```lean
theorem mathoverflow_419523 :
    ∃ A : Set ℕ, A.Infinite ∧
      IsAlgebraic ℚ (∑' n : ℕ, A.indicator (fun m : ℕ ↦ (1 : ℝ) / m.factorial) n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/419523.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419523.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/419523.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/419523.lean)
- [mathoverflow/419523](https://mathoverflow.net/questions/419523)
