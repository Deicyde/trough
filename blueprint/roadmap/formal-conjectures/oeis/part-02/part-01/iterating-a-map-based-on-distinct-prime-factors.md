---
declaration: theorem
origin: cited
lean: OeisA401848.orbit_reaches_two
statement: formalized
---

# Iterating a map based on distinct prime factors

> Let $\omega(x)$ be the number of distinct prime divisors of $x$. The sequence
> [A401848](https://oeis.org/A401848) starts at $30$ and iterates
> $f(x) = x^{\omega(x)-1}+1$. A positive power of a prime maps to $2$, which is fixed.
>
> *References:*
> - [A401848](https://oeis.org/A401848)
> - [A001221](https://oeis.org/A001221)
> - [A246655](https://oeis.org/A246655)

*Quoted from [FormalConjectures/OEIS/401848.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401848.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 1 API statement, counted here but not shown.

## `OeisA401848.orbit_reaches_two`

Open: stated without proof.

> "Conjecture: For every integer k >= 2, the orbit starting at k eventually reaches 2."

```lean
theorem orbit_reaches_two (k : ℕ) (hk : 2 ≤ k) : ∃ m : ℕ, step^[m] k = 2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/401848.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401848.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/401848.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401848.lean)
- [A401848](https://oeis.org/A401848)
