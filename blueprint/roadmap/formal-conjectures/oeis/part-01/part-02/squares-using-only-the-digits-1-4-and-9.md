---
declaration: theorem
origin: cited
lean: OeisA6716.finite_squares
statement: formalized
---

# Squares using only the digits $1$, $4$ and $9$

> The sequence lists positive squares in which every decimal digit is one of $1$, $4$ or $9$.
> A square may use fewer than three distinct digits.
>
> *References:*
> - [A006716](https://oeis.org/A006716)

*Quoted from [FormalConjectures/OEIS/6716.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/6716.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements, counted here but not shown.

## `OeisA6716.finite_squares`

Open: stated without proof.

> "This is probably a finite sequence, but that is only a conjecture."

```lean
theorem finite_squares : {n : ℕ | A n}.Finite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/6716.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/6716.lean#L83).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/6716.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/6716.lean)
- [A006716](https://oeis.org/A006716)
