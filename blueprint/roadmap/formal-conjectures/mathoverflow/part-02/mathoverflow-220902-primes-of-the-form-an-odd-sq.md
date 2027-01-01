---
declaration: theorem
origin: cited
lean: Mathoverflow220902.mathoverflow_220902
statement: formalized
---

# Mathoverflow 220902: Primes of the form an odd square minus an odd power of two

> This file asks whether there are infinitely many primes of the form
> $(2m+1)^2 - 2^{2s+1}$ with integers $m, s \ge 1$. The asker clarified that only positive prime
> values are counted.
>
> *References:*
> - [mathoverflow/220902](https://mathoverflow.net/questions/220902).
> - Asked by [*few_reps*](https://mathoverflow.net/users/39552/few-reps).

*Quoted from [FormalConjectures/Mathoverflow/220902.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/220902.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow220902.mathoverflow_220902`

Open: stated without proof.

> Are there infinitely many primes $p$ of the form $p = (2m+1)^2 - 2^{2s+1}$, where
> $m, s \ge 1$ are integers?

```lean
theorem mathoverflow_220902 :
    {p : ℕ | p.Prime ∧ ∃ m s : ℕ, 1 ≤ m ∧ 1 ≤ s ∧
      (p : ℤ) = (2 * (m : ℤ) + 1) ^ 2 - 2 ^ (2 * s + 1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/220902.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/220902.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/220902.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/220902.lean)
- [mathoverflow/220902](https://mathoverflow.net/questions/220902)
