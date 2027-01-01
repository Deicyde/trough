---
declaration: theorem
origin: cited
lean: Mathoverflow326123.mathoverflow_326123
statement: formalized
---

# Mathoverflow 326123: Square-freeness of the integers in OEIS A006517

> All known positive integers $n$ such that $n$ divides $2^n + 2$ are square-free. This file asks
> whether this holds for every such $n$.
>
> *References:*
> - [mathoverflow/326123](https://mathoverflow.net/questions/326123).
> - [OEIS A006517](https://oeis.org/A006517).
> - Asked by [*W-t-P*](https://mathoverflow.net/users/47453/w-t-p).

*Quoted from [FormalConjectures/Mathoverflow/326123.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/326123.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow326123.mathoverflow_326123`

Open: stated without proof.

> Is every positive integer $n$ dividing $2^n + 2$ square-free?

```lean
theorem mathoverflow_326123 :
    ∀ n : ℕ, 0 < n → n ∣ 2 ^ n + 2 → Squarefree n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/326123.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/326123.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/326123.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/326123.lean)
- [mathoverflow/326123](https://mathoverflow.net/questions/326123)
