---
declaration: theorem
origin: cited
lean: Mathoverflow515132.mathoverflow_515132, Mathoverflow515132.mathoverflow_515132.variants.finite
statement: formalized
---

# Mathoverflow 515132: Prime sums and products in the Ulam spiral

> Consider the $(2n+1)\times(2n+1)$ Ulam spiral with $1$ at the center. Let $S(n)$ be the sum of
> the prime entries on the central row and column, and let $P(n)$ be the product of the prime
> entries on the two main diagonals. The values $n=18$ and $n=19$ satisfy $S(n)\mid P(n)$, and the
> asker found no other solutions up to $n=10^6$.
>
> *References:*
> - [mathoverflow/515132](https://mathoverflow.net/questions/515132).
> - Asked by [*Marco Ripà*](https://mathoverflow.net/users/481829/marco-rip%c3%a0).

*Quoted from [FormalConjectures/Mathoverflow/515132.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515132.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow515132.mathoverflow_515132`

Open: stated without proof.

> Are $18$ and $19$ the only positive integers $n$ for which $S(n)$ divides $P(n)$?

```lean
theorem mathoverflow_515132 :
    ∀ n : ℕ, 0 < n → (S n ∣ P n ↔ n = 18 ∨ n = 19)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515132.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515132.lean#L57).

## `Mathoverflow515132.mathoverflow_515132.variants.finite`

Open: stated without proof.

> Are there only finitely many positive integers $n$ for which $S(n)$ divides $P(n)$?

```lean
theorem mathoverflow_515132.variants.finite :
    {n : ℕ | 0 < n ∧ S n ∣ P n}.Finite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515132.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515132.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515132.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515132.lean)
- [mathoverflow/515132](https://mathoverflow.net/questions/515132)
