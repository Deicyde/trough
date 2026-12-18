---
declaration: theorem
origin: cited
lean: OeisA350877.every_positive_integer_occurs
statement: formalized
---

# The Sisyphus sequence

> The Sisyphus sequence starts at $a(1)=1$. An even current value is halved. An odd current
> value is increased by the next prime, using prime addends in increasing order. Terms may repeat.
> We extend the official one-based sequence by $a(0)=0$.
>
> *References:*
> - [A350877](https://oeis.org/A350877)

*Quoted from [FormalConjectures/OEIS/350877.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/350877.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements and 7 API statements, counted here but not shown.

## `OeisA350877.every_positive_integer_occurs`

Open: stated without proof.

> "Will every positive integer appear in S?" — [A350877](https://oeis.org/A350877).

```lean
theorem every_positive_integer_occurs :
    ∀ m : ℕ, 0 < m → ∃ n : ℕ, 1 ≤ n ∧ a n = m
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/350877.lean, line 167](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/350877.lean#L167).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/350877.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/350877.lean)
- [A350877](https://oeis.org/A350877)
