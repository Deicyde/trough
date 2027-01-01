---
declaration: theorem
origin: cited
lean: OeisA103151.conjecture
statement: formalized
---

# Number of decompositions of $2n+1$ into $2p+q$, where $p$ and $q$ are both odd primes

> *References:*
> - [A103151](https://oeis.org/A103151)

*Quoted from [FormalConjectures/OEIS/103151.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103151.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 1 API statement, counted here but not shown.

## `OeisA103151.conjecture`

Open: stated without proof.

> Conjecture: all items for $n \ge 4$ are greater than or equal to $1$. This is a stronger
> conjecture than the Goldbach conjecture.

```lean
theorem conjecture (n : ℕ) (hn : n ≥ 4) : a n ≥ 1
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/103151.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103151.lean#L98).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/103151.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103151.lean)
- [A103151](https://oeis.org/A103151)
