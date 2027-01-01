---
declaration: theorem
origin: cited
lean: Mathoverflow516465.diagonal_unbounded
statement: formalized
---

# Visibility on the diagonal of the two-dimensional city

> *References:*
> - [domotorp, MathOverflow 516465](https://mathoverflow.net/questions/516465)

*Quoted from [FormalConjectures/Mathoverflow/516465.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516465.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow516465.diagonal_unbounded`

Open: stated without proof.

> Is the main diagonal unbounded? The least fixed point exists because visibility
> is nondecreasing in height and bounded by $i+j$. At the first height where
> the count is at most the height, the two must be equal.

```lean
theorem diagonal_unbounded :
    ∃ a : ℕ → ℕ → ℕ, IsCity a ∧ ∀ M : ℕ, ∃ n, M < a n n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/516465.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516465.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516465.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516465.lean)
- [domotorp, MathOverflow 516465](https://mathoverflow.net/questions/516465)
