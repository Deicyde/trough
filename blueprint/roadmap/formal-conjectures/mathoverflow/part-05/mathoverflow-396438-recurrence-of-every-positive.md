---
declaration: theorem
origin: cited
lean: Mathoverflow396438.mathoverflow_396438
statement: formalized
---

# Mathoverflow 396438: Recurrence of every positive integer in a family of recursive sequences

> For each $i\ge 1$, let $a_i(1)=1$, and for $n>1$ let $a_i(n)=a_i(n-1)/(i+1)$ if $i+1$ divides
> $a_i(n-1)$, and $a_i(n)=n-a_i(n-1)$ otherwise. This file asks whether, for every $i\ge 1$,
> every positive integer occurs infinitely often in the sequence $a_i$.
>
> *References:*
> - [mathoverflow/396438](https://mathoverflow.net/questions/396438).
> - [OEIS A345877](https://oeis.org/A345877).
> - [OEIS A345886](https://oeis.org/A345886).
> - Asked by [*Alkan*](https://mathoverflow.net/users/161528/alkan).

*Quoted from [FormalConjectures/Mathoverflow/396438.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/396438.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow396438.mathoverflow_396438`

Open: stated without proof.

> For every $i\ge 1$, does the sequence $a_i$ take every positive integer value infinitely
> often?

```lean
theorem mathoverflow_396438 :
    ∀ i : ℕ, 1 ≤ i → ∀ m : ℤ, 0 < m →
      {n : ℕ | 1 ≤ n ∧ a i n = m}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/396438.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/396438.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/396438.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/396438.lean)
- [mathoverflow/396438](https://mathoverflow.net/questions/396438)
