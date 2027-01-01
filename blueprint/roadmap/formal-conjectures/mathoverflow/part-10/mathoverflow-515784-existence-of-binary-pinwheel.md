---
declaration: theorem
origin: cited
lean: Mathoverflow515784.mathoverflow_515784
statement: formalized
---

# Mathoverflow 515784: Existence of binary pinwheel squares

> An integer $m>1$ is a pinwheel square if it is a perfect square and its binary digits, written
> row by row, form a square matrix that is invariant under a quarter-turn. The standard binary
> expansion is used, without leading zeros. The asker found no examples up to $10\times10$, and a
> comment reports an exhaustive search up to $15\times15$.
>
> *References:*
> - [mathoverflow/515784](https://mathoverflow.net/questions/515784).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/515784.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515784.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515784.mathoverflow_515784`

Open: stated without proof.

> Does a binary pinwheel square exist?

```lean
theorem mathoverflow_515784 : ∃ m : ℕ, IsPinwheelSquare m
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515784.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515784.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515784.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515784.lean)
- [mathoverflow/515784](https://mathoverflow.net/questions/515784)
