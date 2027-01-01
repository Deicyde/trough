---
declaration: theorem
origin: cited
lean: Mathoverflow394457.exists_prime_card_eq
statement: formalized
---

# Simultaneous reductions of elliptic curves with the same number of points

> *Reference:* [mathoverflow/394457](https://mathoverflow.net/questions/394457)
> asked by user [*Watson*](https://mathoverflow.net/users/84923/watson)
>
> Every elliptic curve over $\mathbb{Q}$ has a short Weierstrass model $y^2 = x^3 + Ax + B$ with
> $A, B \in \mathbb{Z}$, $4A^3 + 27B^2 \neq 0$, and no prime $\ell$ with $\ell^4 \mid A$ and
> $\ell^6 \mid B$; such a model is minimal at every prime $p \geq 5$. For such a model and a prime
> $p \geq 5$, the curve has good reduction at $p$ iff $p \nmid 4A^3 + 27B^2$. Both curves have one
> point at infinity, so $|E(\mathbb{F}_p)| = |E'(\mathbb{F}_p)|$ iff their affine point counts agree.

*Quoted from [FormalConjectures/Mathoverflow/394457.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/394457.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow394457.exists_prime_card_eq`

Open: stated without proof.

> Let $E, E'$ be elliptic curves over $\mathbb{Q}$. Is there a prime $p \geq 5$ of good reduction for
> both $E$ and $E'$ such that $|E(\mathbb{F}_p)| = |E'(\mathbb{F}_p)|$?

```lean
theorem exists_prime_card_eq :
    ∀ A B A' B' : ℤ, IsMinimalShortModel A B → IsMinimalShortModel A' B' →
      ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧
        ¬ (p : ℤ) ∣ 4 * A ^ 3 + 27 * B ^ 2 ∧ ¬ (p : ℤ) ∣ 4 * A' ^ 3 + 27 * B' ^ 2 ∧
        affineCount p A B = affineCount p A' B'
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/394457.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/394457.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/394457.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/394457.lean)
- [mathoverflow/394457](https://mathoverflow.net/questions/394457)
