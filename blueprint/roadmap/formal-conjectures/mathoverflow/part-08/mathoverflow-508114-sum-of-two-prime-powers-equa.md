---
declaration: theorem
origin: cited
lean: Mathoverflow508114.mathoverflow_508114
statement: formalized
---

# Mathoverflow 508114: Sum of two prime powers equals a third

> Are there infinitely many primitive solutions to $x + y = z$ where $x$, $y$, and $z$ are all
> prime powers? A prime power is $p^k$ with $p$ prime and $k \ge 1$, so primes themselves are
> included. Without the primitivity condition, the solutions $2^a + 2^a = 2^{a+1}$ give infinitely
> many examples.
>
> *References:*
> - [mathoverflow/508114](https://mathoverflow.net/questions/508114).
> - Asked by [*Euro Vidal Sampaio*](https://mathoverflow.net/users/547394/euro-vidal-sampaio).

*Quoted from [FormalConjectures/Mathoverflow/508114.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508114.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow508114.mathoverflow_508114`

Open: stated without proof.

> Are there infinitely many triples of prime powers $(x, y, z)$ with $x + y = z$ and
> $\gcd(x, y, z) = 1$?

```lean
theorem mathoverflow_508114 :
    {t : ℕ × ℕ × ℕ | IsPrimePow t.1 ∧ IsPrimePow t.2.1 ∧ IsPrimePow t.2.2 ∧
      t.1 + t.2.1 = t.2.2 ∧ Nat.gcd (Nat.gcd t.1 t.2.1) t.2.2 = 1}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/508114.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508114.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/508114.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508114.lean)
- [mathoverflow/508114](https://mathoverflow.net/questions/508114)
