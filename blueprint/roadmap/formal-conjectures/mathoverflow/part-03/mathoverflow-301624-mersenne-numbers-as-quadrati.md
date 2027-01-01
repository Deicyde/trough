---
declaration: theorem
origin: cited
lean: Mathoverflow301624.mathoverflow_301624
statement: formalized
---

# Mathoverflow 301624: Mersenne numbers as quadratic nonresidues

> A Mersenne number is $M_q=2^q-1$ with $q$ prime. Zhi-Wei Sun asked whether every prime
> $p>3$ has a Mersenne number that is a quadratic nonresidue modulo $p$. This would follow
> from his stronger conjecture that every such $p$ has a primitive root $M_q$ with
> $q\lt p/2$ prime.
>
> *References:*
> - [mathoverflow/301624](https://mathoverflow.net/questions/301624).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A236966](https://oeis.org/A236966).
> - [Z.-W. Sun, New observations on primitive roots modulo primes](https://arxiv.org/abs/1405.0290).

*Quoted from [FormalConjectures/Mathoverflow/301624.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/301624.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow301624.mathoverflow_301624`

Open: stated without proof.

> For every prime $p>3$, is there a prime $q$ such that $2^q-1$ is not a square
> modulo $p$?

```lean
theorem mathoverflow_301624 :
    ∀ p : ℕ, p.Prime → 3 < p → ∃ q : ℕ, q.Prime ∧
      ¬ IsSquare (mersenne q : ZMod p)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/301624.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/301624.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/301624.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/301624.lean)
- [mathoverflow/301624](https://mathoverflow.net/questions/301624)
