---
declaration: theorem
origin: cited
lean: OeisA142.triangular_factorials
statement: formalized
---

# Factorial numbers

> The factorials start at $0! = 1$ and satisfy $(n+1)! = (n+1)n!$. The triangular numbers
> are $T_k = k(k+1)/2$ for nonnegative integers $k$.
>
> *References:*
> - [A000142](https://oeis.org/A000142)
> - [A000217](https://oeis.org/A000217)

*Quoted from [FormalConjectures/OEIS/142.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/142.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements, counted here but not shown.

## `OeisA142.triangular_factorials`

Open: stated without proof.

> "Conjecturally, 1, 6, and 120 are the only numbers which are both triangular and factorial."
> - Christopher M. Tomaszewski, Mar 30 2005

```lean
theorem triangular_factorials (n : ℕ) :
    (a n).IsTriangular ↔ a n = 1 ∨ a n = 6 ∨ a n = 120
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/142.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/142.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/142.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/142.lean)
- [A000142](https://oeis.org/A000142)
