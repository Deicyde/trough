---
declaration: theorem
origin: cited
lean: OeisA6881.conjecture
statement: formalized
---

# Squarefree semiprimes

> Numbers that are the product of two distinct primes.
>
> *References:*
> - [A006881](https://oeis.org/A006881)

*Quoted from [FormalConjectures/OEIS/6881.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6881.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 1 API statement, counted here but not shown.

## `OeisA6881.conjecture`

Open: stated without proof.

> "Conjecture: The sums of two elements of [the sequence of squarefree semiprimes] forms a set
> that includes all primes greater than or equal to 29 and all integers greater than or
> equal to 83 (and many below 83)."
> - Richard R. Forberg, Mar 04 2015, [A006881](https://oeis.org/A006881)

```lean
theorem conjecture (k : ℕ) (hk : (29 ≤ k ∧ k.Prime) ∨ (83 ≤ k)) :
    ∃ m n : SquarefreeSemiprimes, k = m + n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/6881.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6881.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/6881.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6881.lean)
- [A006881](https://oeis.org/A006881)
