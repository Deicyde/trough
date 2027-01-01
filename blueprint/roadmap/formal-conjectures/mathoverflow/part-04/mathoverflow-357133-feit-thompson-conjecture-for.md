---
declaration: theorem
origin: cited
lean: Mathoverflow357133.mathoverflow_357133
statement: formalized
---

# Mathoverflow 357133: Feit–Thompson conjecture for square-free integers

> The Feit–Thompson conjecture states that there are no distinct primes $p$ and $q$ such that
> $\frac{p^q-1}{p-1}$ divides $\frac{q^p-1}{q-1}$. This file states the generalization to coprime
> square-free integers greater than $1$. The prime case is recorded in
> `FormalConjectures/Wikipedia/FeitThompsonPrimeConjecture.lean`.
>
> *References:*
> - [mathoverflow/357133](https://mathoverflow.net/questions/357133).
> - Asked by [*user142929*](https://mathoverflow.net/users/142929/user142929).

*Quoted from [FormalConjectures/Mathoverflow/357133.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/357133.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow357133.mathoverflow_357133`

Open: stated without proof.

> There are no distinct coprime square-free integers $p, q > 1$ such that
> $\frac{p^q-1}{p-1}$ divides $\frac{q^p-1}{q-1}$.

```lean
theorem mathoverflow_357133 :
    ∀ p q : ℕ, 1 < p → 1 < q → p ≠ q → Squarefree p → Squarefree q → Nat.Coprime p q →
      ¬ ((p ^ q - 1) / (p - 1) ∣ (q ^ p - 1) / (q - 1))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/357133.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/357133.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/357133.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/357133.lean)
- [mathoverflow/357133](https://mathoverflow.net/questions/357133)
