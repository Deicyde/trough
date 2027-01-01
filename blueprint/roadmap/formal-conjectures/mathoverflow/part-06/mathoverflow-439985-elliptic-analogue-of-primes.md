---
declaration: theorem
origin: cited
lean: Mathoverflow439985.mathoverflow_439985
statement: formalized
---

# Mathoverflow 439985: Elliptic analogue of primes of the form $x^2 + 1$

> Landau's problem asks whether there are infinitely many primes of the form $x^2 + 1$, that is,
> primes $p$ for which the multiplicative group of $\mathbb{F}_p$ has square order. The elliptic
> analogue asks, for a non-CM elliptic curve $E$ over $\mathbb{Q}$, whether
> $\#E(\mathbb{F}_p)$ is a square for infinitely many primes $p$ of good reduction.
>
> Every elliptic curve over $\mathbb{Q}$ admits an integral Weierstrass model. The non-CM
> condition uses the classification of rational CM $j$-invariants recorded in
> `SatoTateConjecture.HasCM`.
>
> *References:*
> - [mathoverflow/439985](https://mathoverflow.net/questions/439985).
> - Asked by [*Marty*](https://mathoverflow.net/users/3545/marty).

*Quoted from [FormalConjectures/Mathoverflow/439985.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/439985.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow439985.mathoverflow_439985`

Open: stated without proof.

> For every elliptic curve over $\mathbb{Q}$ without complex multiplication, given by an
> integral Weierstrass model $W$, are there infinitely many primes $p$ of good reduction such that
> $\#E(\mathbb{F}_p)$ is a square?

```lean
theorem mathoverflow_439985 :
    ∀ (W : WeierstrassCurve ℤ) [(W.map (Int.castRingHom ℚ)).IsElliptic],
      ¬ SatoTateConjecture.HasCM (W.map (Int.castRingHom ℚ)) →
        {p : ℕ | p.Prime ∧ ¬ (p : ℤ) ∣ W.Δ ∧ IsSquare (pointCount W p)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/439985.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/439985.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/439985.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/439985.lean)
- [mathoverflow/439985](https://mathoverflow.net/questions/439985)
